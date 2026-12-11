package repository

import (
	"context"
	"math"
	"testing"
)

func assertProfilePageIDs(t *testing.T, page *ProfilePage, want ...int32) {
	t.Helper()
	if len(page.Items) != len(want) {
		t.Fatalf("page %d has %d items, want %d IDs %v", page.PageIndex, len(page.Items), len(want), want)
	}
	for i, id := range want {
		if page.Items[i].FoodObjectID != id {
			t.Fatalf("page %d item %d has ID %d, want %d", page.PageIndex, i, page.Items[i].FoodObjectID, id)
		}
	}
}

func TestFindProfileSubstitutePageIntegration(t *testing.T) {
	_, module, tracer, wantSQL, owner := setupSubstituteFixture(t)
	ctx := context.Background()

	run := func(profile MacroProfile, pageIndex int32) *ProfilePage {
		t.Helper()
		tracer.reset()
		page, err := module.RunProfile(ctx, profile, pageIndex)
		if err != nil {
			t.Fatalf("RunProfile(%+v, page %d): %v", profile, pageIndex, err)
		}
		tracer.assertSingleSelect(t, wantSQL)
		return page
	}

	profile := MacroProfile{Protein: 10, Carbohydrate: 30, Fat: 10}
	page0 := run(profile, 0)
	if page0.MacroProfile != profile {
		t.Fatalf("echoed profile %+v, want %+v", page0.MacroProfile, profile)
	}
	if page0.PageIndex != 0 || page0.TotalEligibleCount != 38 || !page0.HasMore {
		t.Fatalf("page 0 metadata = index %d, total %d, hasMore %v; want 0, 38, true", page0.PageIndex, page0.TotalEligibleCount, page0.HasMore)
	}
	assertProfilePageIDs(t, page0, 13, 1, 2)
	if page0.Items[0].SimilarityPercent != 100 || page0.Items[1].SimilarityPercent != 100 || page0.Items[2].SimilarityPercent != 96 {
		t.Fatalf("page 0 percentages %d, %d, %d, want 100, 100, 96", page0.Items[0].SimilarityPercent, page0.Items[1].SimilarityPercent, page0.Items[2].SimilarityPercent)
	}

	page1 := run(profile, 1)
	if page1.TotalEligibleCount != 38 || !page1.HasMore {
		t.Fatalf("page 1 metadata = total %d, hasMore %v; want 38, true", page1.TotalEligibleCount, page1.HasMore)
	}
	assertProfilePageIDs(t, page1, 29, 3, 26)

	lastPage := run(profile, 12)
	if lastPage.TotalEligibleCount != 38 || lastPage.HasMore {
		t.Fatalf("page 12 metadata = total %d, hasMore %v; want 38, false", lastPage.TotalEligibleCount, lastPage.HasMore)
	}
	assertProfilePageIDs(t, lastPage, 19, 23)

	tracer.reset()
	outPage, err := module.RunProfile(ctx, profile, 13)
	if outPage != nil {
		t.Fatalf("page 13 returned page %+v, want CodePageOutOfRange", outPage)
	}
	assertStableFailure(t, err, CodePageOutOfRange, "pageIndex")
	tracer.assertSingleSelect(t, wantSQL)

	tracer.reset()
	negPage, err := module.RunProfile(ctx, profile, -1)
	if negPage != nil {
		t.Fatalf("page -1 returned page %+v, want CodeInvalidPageIndex", negPage)
	}
	assertStableFailure(t, err, CodeInvalidPageIndex, "pageIndex")
	if len(tracer.stmts) != 0 {
		t.Fatalf("page rejection executed %d statements, want zero", len(tracer.stmts))
	}

	allProfiles := run(profile, 0)
	seen := make(map[int32]bool, allProfiles.TotalEligibleCount)
	for pageIndex := int32(0); ; pageIndex++ {
		page := run(profile, pageIndex)
		for _, item := range page.Items {
			if seen[item.FoodObjectID] {
				t.Fatalf("Food Object %d appears more than once across profile pages", item.FoodObjectID)
			}
			seen[item.FoodObjectID] = true
		}
		if !page.HasMore {
			break
		}
	}
	if len(seen) != 38 {
		t.Fatalf("profile search returned %d unique Food Objects, want every one of the 38 catalog objects", len(seen))
	}

	invalidProfiles := []struct {
		name    string
		profile MacroProfile
		field   string
	}{
		{"negative protein", MacroProfile{Protein: -0.1, Carbohydrate: 10, Fat: 10}, "macroProfile.protein"},
		{"negative carbohydrate", MacroProfile{Protein: 10, Carbohydrate: -1, Fat: 10}, "macroProfile.carbohydrate"},
		{"negative fat", MacroProfile{Protein: 10, Carbohydrate: 10, Fat: -1}, "macroProfile.fat"},
		{"NaN protein", MacroProfile{Protein: math.NaN(), Carbohydrate: 10, Fat: 10}, "macroProfile.protein"},
		{"infinite fat", MacroProfile{Protein: 10, Carbohydrate: 10, Fat: math.Inf(1)}, "macroProfile.fat"},
		{"zero sum", MacroProfile{}, "macroProfileSum"},
		{"over 100 g", MacroProfile{Protein: 40, Carbohydrate: 40, Fat: 30}, "macroProfileSum"},
	}
	for _, tc := range invalidProfiles {
		t.Run("reject "+tc.name, func(t *testing.T) {
			tracer.reset()
			page, err := module.RunProfile(ctx, tc.profile, 0)
			if page != nil {
				t.Fatalf("RunProfile(%+v) returned page %+v, want CodeInvalidMacroProfile", tc.profile, page)
			}
			assertStableFailure(t, err, CodeInvalidMacroProfile, tc.field)
			if len(tracer.stmts) != 0 {
				t.Fatalf("profile rejection executed %d statements, want zero", len(tracer.stmts))
			}
		})
	}

	exactLimit := MacroProfile{Protein: 33.3, Carbohydrate: 33.3, Fat: 33.4}
	limitPage := run(exactLimit, 0)
	if limitPage.TotalEligibleCount != 38 {
		t.Fatalf("exact-100 g profile total %d, want 38", limitPage.TotalEligibleCount)
	}

	zeroMember := MacroProfile{Protein: 31, Carbohydrate: 0, Fat: 3.6}
	zeroMemberPage := run(zeroMember, 0)
	if zeroMemberPage.TotalEligibleCount != 38 {
		t.Fatalf("zero-member profile total %d, want 38", zeroMemberPage.TotalEligibleCount)
	}
	assertProfilePageIDs(t, zeroMemberPage, 5, 23, 11)

	preciseProfile := MacroProfile{Protein: 10.25, Carbohydrate: 30.5, Fat: 9.75}
	precisePage := run(preciseProfile, 0)
	if precisePage.MacroProfile != preciseProfile || precisePage.TotalEligibleCount != 38 {
		t.Fatalf("precise profile echo/metadata = %+v, total %d; want the exact profile and 38", precisePage.MacroProfile, precisePage.TotalEligibleCount)
	}

	insertTieObject := func(id int32, en, pl string, protein, carbohydrate, fat float64) {
		t.Helper()
		if _, err := owner.Exec(ctx,
			`INSERT INTO food_objects (id, names, nutrition_basis, protein, carbohydrate, fat) VALUES ($1, $2::jsonb, 'g', $3, $4, $5)`,
			id, `{"en": "`+en+`", "pl": "`+pl+`"}`, protein, carbohydrate, fat,
		); err != nil {
			t.Fatalf("owner tie-fixture insert for ID %d: %v", id, err)
		}
	}
	insertTieObject(43, "Tie input", "Wprowadzenie wiazania", 10, 20, 5)
	insertTieObject(44, "Tie duplicate", "Duplikat wiazania", 10, 20, 5)
	insertTieObject(45, "Tie duplicate", "Duplikat wiazania", 10, 20, 5)
	tiePage := run(MacroProfile{Protein: 10, Carbohydrate: 20, Fat: 5}, 0)
	if tiePage.TotalEligibleCount != 41 {
		t.Fatalf("tie profile total %d, want 41 (38 seeded + 3 fixtures with no exclusion)", tiePage.TotalEligibleCount)
	}
	assertProfilePageIDs(t, tiePage, 44, 45, 43)
	if tiePage.Items[0].Similarity != tiePage.Items[1].Similarity || tiePage.Items[1].Similarity != tiePage.Items[2].Similarity {
		t.Fatalf("identical-profile candidates did not tie bit-for-bit: %.17g, %.17g, %.17g", tiePage.Items[0].Similarity, tiePage.Items[1].Similarity, tiePage.Items[2].Similarity)
	}
}
