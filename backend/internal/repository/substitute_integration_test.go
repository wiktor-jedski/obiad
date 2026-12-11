package repository

import (
	"context"
	"errors"
	"math"
	"testing"

	"github.com/jackc/pgx/v5"

	"obiad/backend/internal/testdb"
)

const nearEqual = 1e-12

type wantCandidate struct {
	id         int32
	similarity float64
}

type wantSubstituteInput struct {
	inputID      int32
	en           string
	pl           string
	macroProfile MacroProfile
	baseUnit     Unit
	serving      *float64
	candidates   []wantCandidate
}

func float64Ptr(v float64) *float64 { return &v }

var wantSubstituteInputs = []wantSubstituteInput{
	{
		inputID:      1,
		en:           "Pizza Margherita",
		pl:           "Pizza margherita",
		macroProfile: MacroProfile{Protein: 10, Carbohydrate: 30, Fat: 10},
		baseUnit:     UnitGram,
		serving:      float64Ptr(350),
		candidates: []wantCandidate{
			/* rank  0, page  0 */ {id: 13, similarity: 1},
			/* rank  1, page  0 */ {id: 29, similarity: 0.926624203821656},
			/* rank  2, page  0 */ {id: 3, similarity: 0.92000000000000004},
			/* rank  3, page  1 */ {id: 26, similarity: 0.91718592964824119},
			/* rank  4, page  1 */ {id: 35, similarity: 0.90993006993006986},
			/* rank  5, page  1 */ {id: 10, similarity: 0.8922834645669292},
			/* rank  6, page  2 */ {id: 21, similarity: 0.88226415094339616},
			/* rank  7, page  2 */ {id: 30, similarity: 0.87478260869565216},
			/* rank  8, page  2 */ {id: 14, similarity: 0.86461538461538456},
			/* rank  9, page  3 */ {id: 33, similarity: 0.85333333333333328},
			/* rank 10, page  3 */ {id: 4, similarity: 0.83025380710659902},
			/* rank 11, page  3 */ {id: 34, similarity: 0.82418250950570338},
			/* rank 12, page  4 */ {id: 15, similarity: 0.81999999999999995},
			/* rank 13, page  4 */ {id: 28, similarity: 0.80867132867132863},
			/* rank 14, page  4 */ {id: 36, similarity: 0.80137931034482757},
			/* rank 15, page  5 */ {id: 24, similarity: 0.79254237288135587},
			/* rank 16, page  5 */ {id: 32, similarity: 0.73931034482758617},
			/* rank 17, page  5 */ {id: 25, similarity: 0.72571428571428576},
			/* rank 18, page  6 */ {id: 31, similarity: 0.71287671232876715},
			/* rank 19, page  6 */ {id: 17, similarity: 0.71047619047619048},
			/* rank 20, page  6 */ {id: 16, similarity: 0.68806722689075639},
			/* rank 21, page  7 */ {id: 12, similarity: 0.68494845360824741},
			/* rank 22, page  7 */ {id: 38, similarity: 0.65793103448275858},
			/* rank 23, page  7 */ {id: 8, similarity: 0.63044247787610619},
			/* rank 24, page  8 */ {id: 22, similarity: 0.62666666666666671},
			/* rank 25, page  8 */ {id: 20, similarity: 0.59859649122807024},
			/* rank 26, page  8 */ {id: 37, similarity: 0.58313901345291475},
			/* rank 27, page  9 */ {id: 27, similarity: 0.54564102564102568},
			/* rank 28, page  9 */ {id: 7, similarity: 0.52000000000000002},
			/* rank 29, page  9 */ {id: 6, similarity: 0.52000000000000002},
			/* rank 30, page 10 */ {id: 9, similarity: 0.50869757174392927},
			/* rank 31, page 10 */ {id: 11, similarity: 0.44802588996763759},
			/* rank 32, page 10 */ {id: 5, similarity: 0.36716112531969314},
			/* rank 33, page 11 */ {id: 18, similarity: 0.36539083557951479},
			/* rank 34, page 11 */ {id: 19, similarity: 0.35999999999999999},
			/* rank 35, page 11 */ {id: 23, similarity: 0.29432835820895531},
		},
	},
	{
		inputID:      5,
		en:           "Chicken breast",
		pl:           "Pierś z kurczaka",
		macroProfile: MacroProfile{Protein: 31, Carbohydrate: 0, Fat: 3.6},
		baseUnit:     UnitGram,
		serving:      nil,
		candidates: []wantCandidate{
			/* rank  0, page  0 */ {id: 23, similarity: 0.92716723288926217},
			/* rank  1, page  0 */ {id: 11, similarity: 0.74110032362459544},
			/* rank  2, page  0 */ {id: 20, similarity: 0.7192982456140351},
			/* rank  3, page  1 */ {id: 6, similarity: 0.66869958685815467},
			/* rank  4, page  1 */ {id: 7, similarity: 0.64230756883433748},
			/* rank  5, page  1 */ {id: 17, similarity: 0.58811350627207404},
			/* rank  6, page  2 */ {id: 12, similarity: 0.57829514593824982},
			/* rank  7, page  2 */ {id: 38, similarity: 0.55198871152658968},
			/* rank  8, page  2 */ {id: 16, similarity: 0.50968213372305438},
			/* rank  9, page  3 */ {id: 22, similarity: 0.50049445865302644},
			/* rank 10, page  3 */ {id: 33, similarity: 0.49882779198635974},
			/* rank 11, page  3 */ {id: 27, similarity: 0.48921240737097516},
			/* rank 12, page  4 */ {id: 10, similarity: 0.47487766075276394},
			/* rank 13, page  4 */ {id: 15, similarity: 0.45716112531969311},
			/* rank 14, page  4 */ {id: 30, similarity: 0.41585677749360617},
			/* rank 15, page  5 */ {id: 29, similarity: 0.41098278137064848},
			/* rank 16, page  5 */ {id: 3, similarity: 0.40716112531969306},
			/* rank 17, page  5 */ {id: 21, similarity: 0.4033875404140328},
			/* rank 18, page  6 */ {id: 34, similarity: 0.38967063102311517},
			/* rank 19, page  6 */ {id: 2, similarity: 0.37971014492753619},
			/* rank 20, page  6 */ {id: 13, similarity: 0.36716112531969314},
			/* rank 21, page  7 */ {id: 1, similarity: 0.36716112531969314},
			/* rank 22, page  7 */ {id: 4, similarity: 0.32898853648720583},
			/* rank 23, page  7 */ {id: 28, similarity: 0.32867132867132876},
			/* rank 24, page  8 */ {id: 26, similarity: 0.32776414039506996},
			/* rank 25, page  8 */ {id: 24, similarity: 0.32203389830508466},
			/* rank 26, page  8 */ {id: 36, similarity: 0.303712849457624},
			/* rank 27, page  9 */ {id: 14, similarity: 0.29507321323178104},
			/* rank 28, page  9 */ {id: 35, similarity: 0.277091195249763},
			/* rank 29, page  9 */ {id: 25, similarity: 0.25714285714285712},
			/* rank 30, page 10 */ {id: 32, similarity: 0.24164388394038272},
			/* rank 31, page 10 */ {id: 31, similarity: 0.23287671232876705},
			/* rank 32, page 10 */ {id: 18, similarity: 0.20985654310945057},
			/* rank 33, page 11 */ {id: 19, similarity: 0.20716112531969311},
			/* rank 34, page 11 */ {id: 8, similarity: 0.15044247787610621},
			/* rank 35, page 11 */ {id: 37, similarity: 0.10313901345291465},
			/* rank 36, page 12 */ {id: 9, similarity: 0.028697571743929284},
		},
	},
	{
		inputID:      10,
		en:           "Milk",
		pl:           "Mleko",
		macroProfile: MacroProfile{Protein: 3.4, Carbohydrate: 4.8, Fat: 2},
		baseUnit:     UnitMillilitre,
		serving:      nil,
		candidates: []wantCandidate{
			/* rank  0, page  0 */ {id: 33, similarity: 0.95538057742782156},
			/* rank  1, page  0 */ {id: 3, similarity: 0.93228346456692912},
			/* rank  2, page  0 */ {id: 21, similarity: 0.9128212746991532},
			/* rank  3, page  1 */ {id: 2, similarity: 0.90483248417477224},
			/* rank  4, page  1 */ {id: 15, similarity: 0.90433070866141729},
			/* rank  5, page  1 */ {id: 13, similarity: 0.8922834645669292},
			/* rank  6, page  2 */ {id: 1, similarity: 0.8922834645669292},
			/* rank  7, page  2 */ {id: 29, similarity: 0.86839861577812327},
			/* rank  8, page  2 */ {id: 34, similarity: 0.84102272387054278},
			/* rank  9, page  3 */ {id: 30, similarity: 0.82143101677507702},
			/* rank 10, page  3 */ {id: 26, similarity: 0.81513868555375302},
			/* rank 11, page  3 */ {id: 17, similarity: 0.81252343457067866},
			/* rank 12, page  4 */ {id: 35, similarity: 0.80221353449699906},
			/* rank 13, page  4 */ {id: 36, similarity: 0.79571001900624494},
			/* rank 14, page  4 */ {id: 16, similarity: 0.79011447098524457},
			/* rank 15, page  5 */ {id: 12, similarity: 0.7869956977027357},
			/* rank 16, page  5 */ {id: 14, similarity: 0.76256814052089639},
			/* rank 17, page  5 */ {id: 38, similarity: 0.75997827857724687},
			/* rank 18, page  6 */ {id: 32, similarity: 0.73364105348900355},
			/* rank 19, page  6 */ {id: 22, similarity: 0.72871391076115488},
			/* rank 20, page  6 */ {id: 4, similarity: 0.72820656301211084},
			/* rank 21, page  7 */ {id: 28, similarity: 0.70662408457684045},
			/* rank 22, page  7 */ {id: 20, similarity: 0.70631302666114104},
			/* rank 23, page  7 */ {id: 24, similarity: 0.69998665421059658},
			/* rank 24, page  8 */ {id: 27, similarity: 0.64768826973551386},
			/* rank 25, page  8 */ {id: 25, similarity: 0.63509561304836892},
			/* rank 26, page  8 */ {id: 7, similarity: 0.62204724409448819},
			/* rank 27, page  9 */ {id: 6, similarity: 0.62204724409448819},
			/* rank 28, page  9 */ {id: 31, similarity: 0.61082946823427897},
			/* rank 29, page  9 */ {id: 11, similarity: 0.5557424254007084},
			/* rank 30, page 10 */ {id: 8, similarity: 0.52839523378161801},
			/* rank 31, page 10 */ {id: 37, similarity: 0.48109176935842646},
			/* rank 32, page 10 */ {id: 5, similarity: 0.47487766075276394},
			/* rank 33, page 11 */ {id: 9, similarity: 0.40665032764944109},
			/* rank 34, page 11 */ {id: 23, similarity: 0.40204489364202611},
			/* rank 35, page 11 */ {id: 18, similarity: 0.35972154424093206},
			/* rank 36, page 12 */ {id: 19, similarity: 0.35433070866141736},
		},
	},
}

func setupSubstituteFixture(t *testing.T) (db *testdb.DB, module *FindSubstitutePage, tracer *stmtTracer, wantSQL string, owner *pgx.Conn) {
	t.Helper()
	db = testdb.NewDB(t)
	runDBSetupCommand(t, db.OwnerURL)
	owner = connect(t, db.OwnerURL)
	db.GrantRuntimeCatalogRead(t, owner)
	tracer = &stmtTracer{}
	runtimeConn := connectWithTracer(t, db.RuntimeURL, tracer)
	var err error
	module, err = NewFindSubstitutePage(runtimeConn)
	if err != nil {
		t.Fatalf("NewFindSubstitutePage: %v", err)
	}
	wantSQL, err = loadCatalogSelect()
	if err != nil {
		t.Fatalf("read embedded catalog SELECT: %v", err)
	}
	return db, module, tracer, wantSQL, owner
}

func pageIDs(page *Page) []int32 {
	ids := make([]int32, len(page.Items))
	for i, item := range page.Items {
		ids[i] = item.FoodObjectID
	}
	return ids
}

func assertPageIDs(t *testing.T, page *Page, want ...int32) {
	t.Helper()
	if len(page.Items) != len(want) {
		t.Fatalf("page %d has %d items with IDs %v, want %d IDs %v", page.PageIndex, len(page.Items), pageIDs(page), len(want), want)
	}
	for i, id := range want {
		if page.Items[i].FoodObjectID != id {
			t.Fatalf("page %d item %d has ID %d, want %d (full order %v)", page.PageIndex, i, page.Items[i].FoodObjectID, id, pageIDs(page))
		}
	}
}

func assertNearEqual(t *testing.T, name string, got, want float64) {
	t.Helper()
	if math.Abs(got-want) > nearEqual {
		t.Fatalf("%s = %.17g, want %.17g (abs difference %.3g exceeds 1e-12)", name, got, want, math.Abs(got-want))
	}
}

func assertSelectedFood(t *testing.T, got SelectedFood, want wantSubstituteInput) {
	t.Helper()
	if got.FoodObjectID != want.inputID {
		t.Fatalf("SelectedFood.FoodObjectID %d, want %d", got.FoodObjectID, want.inputID)
	}
	if got.Names.En != want.en || got.Names.Pl != want.pl {
		t.Fatalf("SelectedFood.Names (%q, %q), want (%q, %q)", got.Names.En, got.Names.Pl, want.en, want.pl)
	}
	if got.MacroProfile != want.macroProfile {
		t.Fatalf("SelectedFood.MacroProfile %+v, want %+v", got.MacroProfile, want.macroProfile)
	}
	if got.BaseUnit != want.baseUnit {
		t.Fatalf("SelectedFood.BaseUnit %q, want %q", got.BaseUnit, want.baseUnit)
	}
	if want.serving == nil {
		if got.Serving != nil {
			t.Fatalf("SelectedFood.Serving %v, want nil", *got.Serving)
		}
	} else {
		if got.Serving == nil || *got.Serving != *want.serving {
			t.Fatalf("SelectedFood.Serving %v, want %v", got.Serving, *want.serving)
		}
	}
}

func assertCandidateItem(t *testing.T, item SubstituteItem, want wantCandidate, candObject foodObject) {
	t.Helper()
	if item.FoodObjectID != want.id {
		t.Fatalf("item.FoodObjectID %d, want %d", item.FoodObjectID, want.id)
	}
	if item.Names != candObject.names {
		t.Fatalf("item %d Names %+v, want %+v", item.FoodObjectID, item.Names, candObject.names)
	}
	if candObject.imageKey == nil {
		if item.ImageKey != nil {
			t.Fatalf("item %d ImageKey %v, want nil", item.FoodObjectID, *item.ImageKey)
		}
	} else {
		if item.ImageKey == nil || *item.ImageKey != *candObject.imageKey {
			t.Fatalf("item %d ImageKey %v, want %v", item.FoodObjectID, item.ImageKey, *candObject.imageKey)
		}
	}
	wantProfile := MacroProfile{Protein: candObject.protein, Carbohydrate: candObject.carbohydrate, Fat: candObject.fat}
	if item.MacroProfile != wantProfile {
		t.Fatalf("item %d MacroProfile %+v, want %+v", item.FoodObjectID, item.MacroProfile, wantProfile)
	}
	wantBaseUnit := candObject.nutritionBasis
	if item.BaseUnit != wantBaseUnit {
		t.Fatalf("item %d BaseUnit %q, want %q", item.FoodObjectID, item.BaseUnit, wantBaseUnit)
	}
	if candObject.serving == nil {
		if item.Serving != nil {
			t.Fatalf("item %d Serving %v, want nil", item.FoodObjectID, *item.Serving)
		}
	} else {
		if item.Serving == nil || *item.Serving != *candObject.serving {
			t.Fatalf("item %d Serving %v, want %v", item.FoodObjectID, item.Serving, *candObject.serving)
		}
	}
	assertNearEqual(t, "manhattanSimilarity", item.Similarity, want.similarity)
	if wantPercent := projectSimilarityPercent(want.similarity); item.SimilarityPercent != wantPercent {
		t.Fatalf("item %d SimilarityPercent %d, want %d", item.FoodObjectID, item.SimilarityPercent, wantPercent)
	}
}

func loadFoodObjectsMap(t *testing.T, module *FindSubstitutePage, ctx context.Context) map[int32]foodObject {
	t.Helper()
	objects, err := module.loader.load(ctx)
	if err != nil {
		t.Fatalf("load catalog through the private Loader: %v", err)
	}
	res := make(map[int32]foodObject, len(objects))
	for _, object := range objects {
		res[object.id] = object
	}
	return res
}

func assertBitIdenticalTie(t *testing.T, module *FindSubstitutePage, ctx context.Context, inputID, aID, bID int32) {
	t.Helper()
	profiles := loadProfiles(t, module, ctx)
	inputProfile, ok := profiles[inputID]
	if !ok {
		t.Fatalf("loaded catalog has no tie input %d", inputID)
	}
	simA := manhattanSimilarity(inputProfile, profiles[aID])
	simB := manhattanSimilarity(inputProfile, profiles[bID])
	if simA != simB {
		t.Fatalf("identical-profile candidates %d and %d must have bit-identical similarity: %.17g vs %.17g", aID, bID, simA, simB)
	}
}

func loadProfiles(t *testing.T, module *FindSubstitutePage, ctx context.Context) map[int32]macroProfile {
	t.Helper()
	objects, err := module.loader.load(ctx)
	if err != nil {
		t.Fatalf("load catalog through the private Loader: %v", err)
	}
	profiles := make(map[int32]macroProfile, len(objects))
	for _, object := range objects {
		profiles[object.id] = macroProfile{protein: object.protein, carbohydrate: object.carbohydrate, fat: object.fat}
	}
	return profiles
}

func TestFindSubstitutePageIntegration(t *testing.T) {
	_, module, tracer, wantSQL, owner := setupSubstituteFixture(t)
	ctx := context.Background()

	run := func(inputID int32, pageIndex int32) *Page {
		t.Helper()
		tracer.reset()
		page, err := module.Run(ctx, inputID, pageIndex)
		if err != nil {
			t.Fatalf("Run(input %d, page %d): %v", inputID, pageIndex, err)
		}
		tracer.assertSingleSelect(t, wantSQL)
		return page
	}

	objectsMap := loadFoodObjectsMap(t, module, ctx)
	excludedByInput := map[int32][]int32{1: {1, 2}, 5: {5}, 10: {10}}

	for _, want := range wantSubstituteInputs {
		totalCandidates := len(want.candidates)
		totalPages := (totalCandidates + pageSize - 1) / pageSize

		var concatenatedIDs []int32
		for p := 0; p < totalPages; p++ {
			pageIndex := int32(p)
			page := run(want.inputID, pageIndex)
			if page.PageIndex != pageIndex {
				t.Fatalf("input %d, page %d: echoed index %d, want %d", want.inputID, p, page.PageIndex, pageIndex)
			}
			if page.TotalEligibleCount != totalCandidates {
				t.Fatalf("input %d, page %d: total eligible count %d, want %d", want.inputID, p, page.TotalEligibleCount, totalCandidates)
			}
			wantHasMore := p < totalPages-1
			if page.HasMore != wantHasMore {
				t.Fatalf("input %d, page %d: hasMore %v, want %v", want.inputID, p, page.HasMore, wantHasMore)
			}
			assertSelectedFood(t, page.SelectedFood, want)

			startRank := p * pageSize
			endRank := min(startRank+pageSize, totalCandidates)
			pageWants := want.candidates[startRank:endRank]
			if len(page.Items) != len(pageWants) {
				t.Fatalf("input %d, page %d: returned %d items, want %d", want.inputID, p, len(page.Items), len(pageWants))
			}

			pageSeen := make(map[int32]bool, len(page.Items))
			for i, cand := range pageWants {
				item := page.Items[i]
				if item.FoodObjectID != cand.id {
					t.Fatalf("input %d, page %d, item %d: ID %d, want %d", want.inputID, p, i, item.FoodObjectID, cand.id)
				}
				if pageSeen[item.FoodObjectID] {
					t.Fatalf("input %d, page %d: duplicate item ID %d", want.inputID, p, item.FoodObjectID)
				}
				pageSeen[item.FoodObjectID] = true
				concatenatedIDs = append(concatenatedIDs, item.FoodObjectID)

				for _, excludedID := range excludedByInput[want.inputID] {
					if item.FoodObjectID == excludedID {
						t.Fatalf("input %d, page %d: excluded Food Object %d appears in page items", want.inputID, p, excludedID)
					}
				}

				candObject := objectsMap[cand.id]
				assertCandidateItem(t, item, cand, candObject)
			}
		}

		if len(concatenatedIDs) != totalCandidates {
			t.Fatalf("input %d: concatenated sequence length %d, want %d", want.inputID, len(concatenatedIDs), totalCandidates)
		}
		allSeen := make(map[int32]bool, len(concatenatedIDs))
		for idx, id := range concatenatedIDs {
			if id != want.candidates[idx].id {
				t.Fatalf("input %d, rank %d: ID %d, want %d", want.inputID, idx, id, want.candidates[idx].id)
			}
			if allSeen[id] {
				t.Fatalf("input %d: duplicate Food Object ID %d in concatenated result sequence", want.inputID, id)
			}
			allSeen[id] = true
		}
		for _, excludedID := range excludedByInput[want.inputID] {
			if allSeen[excludedID] {
				t.Fatalf("input %d: excluded Food Object %d appears in concatenated result sequence", want.inputID, excludedID)
			}
		}
		firstAfterLast := int32(totalPages)
		tracer.reset()
		outPage, err := module.Run(ctx, want.inputID, firstAfterLast)
		if outPage != nil {
			t.Fatalf("input %d, page %d returned page %+v, want CodePageOutOfRange", want.inputID, firstAfterLast, outPage)
		}
		assertStableFailure(t, err, CodePageOutOfRange, "pageIndex")
		tracer.assertSingleSelect(t, wantSQL)

		tracer.reset()
		maxPage, err := module.Run(ctx, want.inputID, math.MaxInt32)
		if maxPage != nil {
			t.Fatalf("input %d, page MaxInt32 returned page %+v, want CodePageOutOfRange", want.inputID, maxPage)
		}
		assertStableFailure(t, err, CodePageOutOfRange, "pageIndex")
		tracer.assertSingleSelect(t, wantSQL)

		tracer.reset()
		negPage, err := module.Run(ctx, want.inputID, -1)
		if negPage != nil {
			t.Fatalf("input %d, page -1 returned page %+v, want CodeInvalidPageIndex", want.inputID, negPage)
		}
		assertStableFailure(t, err, CodeInvalidPageIndex, "pageIndex")
		if len(tracer.stmts) != 0 {
			t.Fatalf("catalog-independent rejection executed %d statements, want zero", len(tracer.stmts))
		}
	}

	if n := countFoodObjects(t, owner); n != 38 {
		t.Fatalf("catalog has %d Food Objects after the Runs, want the unchanged 38 seeded rows", n)
	}
	wantColumns := []string{"id", "names", "nutrition_basis", "protein", "carbohydrate", "fat", "serving", "food_family_id", "image_key", "serving_unit", "source"}
	assertFoodObjectColumns(t, owner, wantColumns)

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
	idTie := run(43, 0)
	if idTie.TotalEligibleCount != 40 {
		t.Fatalf("tie input 43: total eligible count %d, want 40 (38 seeded + 3 fixtures minus the input)", idTie.TotalEligibleCount)
	}
	if !idTie.HasMore {
		t.Fatalf("tie input 43: hasMore false, want true")
	}
	assertPageIDs(t, idTie, 44, 45, 29)
	assertBitIdenticalTie(t, module, ctx, 43, 44, 45)
	if idTie.Items[0].Names.En != "Tie duplicate" || idTie.Items[1].Names.En != "Tie duplicate" {
		t.Fatalf("stable-ID tie fixtures carry names %q and %q, want both \"Tie duplicate\"", idTie.Items[0].Names.En, idTie.Items[1].Names.En)
	}
	if idTie.Items[0].FoodObjectID != 44 || idTie.Items[1].FoodObjectID != 45 {
		t.Fatalf("identical-name tie ordered as %v, want [44 45] by stable Food Object ID", pageIDs(idTie)[:2])
	}

	insertTieObject(53, "Tie zulu input", "Wprowadzenie zulu", 4, 6, 8)
	insertTieObject(54, "Tie zulu", "Zulu wiazania", 4, 6, 8)
	insertTieObject(55, "Tie alpha", "Alfa wiazania", 4, 6, 8)
	nameTie := run(53, 0)
	if nameTie.TotalEligibleCount != 43 {
		t.Fatalf("tie input 53: total eligible count %d, want 43 (38 seeded + 6 fixtures minus the input)", nameTie.TotalEligibleCount)
	}
	if !nameTie.HasMore {
		t.Fatalf("tie input 53: hasMore false, want true")
	}
	assertPageIDs(t, nameTie, 55, 54, 34)
	assertBitIdenticalTie(t, module, ctx, 53, 55, 54)
	if nameTie.Items[0].Names.En != "Tie alpha" || nameTie.Items[1].Names.En != "Tie zulu" {
		t.Fatalf("English-name tie ordered as %q then %q, want \"Tie alpha\" then \"Tie zulu\"", nameTie.Items[0].Names.En, nameTie.Items[1].Names.En)
	}
	if nameTie.Items[0].FoodObjectID != 55 || nameTie.Items[1].FoodObjectID != 54 {
		t.Fatalf("English-name tie ordered as %v, want [55 54]: the pinned English collation must override the ascending stable-ID order",
			pageIDs(nameTie)[:2])
	}

	insertTieObject(66, "Tie case input", "Wprowadzenie wielkosci liter", 2, 2, 2)
	insertTieObject(67, "Tie case", "Wielkosc liter", 2, 2, 2)
	insertTieObject(68, "tie case", "wielkosc liter", 2, 2, 2)
	caseTie := run(66, 0)
	if caseTie.TotalEligibleCount != 46 {
		t.Fatalf("tie input 66: total eligible count %d, want 46 (38 seeded + 9 fixtures minus the input)", caseTie.TotalEligibleCount)
	}
	if !caseTie.HasMore {
		t.Fatalf("tie input 66: hasMore false, want true")
	}
	assertPageIDs(t, caseTie, 68, 67, 16)
	assertBitIdenticalTie(t, module, ctx, 66, 68, 67)
	if caseTie.Items[0].Names.En != "tie case" || caseTie.Items[1].Names.En != "Tie case" {
		t.Fatalf("case tie ordered as %q then %q, want \"tie case\" then \"Tie case\" by the raw English collation", caseTie.Items[0].Names.En, caseTie.Items[1].Names.En)
	}
	if caseTie.Items[0].FoodObjectID != 68 || caseTie.Items[1].FoodObjectID != 67 {
		t.Fatalf("case tie ordered as %v, want [68 67]: the raw stored-name collation must order lowercase before title case",
			pageIDs(caseTie)[:2])
	}

	insertTieObject(76, "Tie whitespace input", "Wprowadzenie spacji", 5, 3, 1)
	insertTieObject(77, "Tie space", "Spacja", 5, 3, 1)
	insertTieObject(78, "Tie  space", "Podwojna spacja", 5, 3, 1)
	spaceTie := run(76, 0)
	if spaceTie.TotalEligibleCount != 49 {
		t.Fatalf("tie input 76: total eligible count %d, want 49 (38 seeded + 12 fixtures minus the input)", spaceTie.TotalEligibleCount)
	}
	if !spaceTie.HasMore {
		t.Fatalf("tie input 76: hasMore false, want true")
	}
	assertPageIDs(t, spaceTie, 78, 77, 20)
	assertBitIdenticalTie(t, module, ctx, 76, 78, 77)
	if spaceTie.Items[0].Names.En != "Tie  space" || spaceTie.Items[1].Names.En != "Tie space" {
		t.Fatalf("whitespace tie ordered as %q then %q, want \"Tie  space\" then \"Tie space\" by the raw English collation", spaceTie.Items[0].Names.En, spaceTie.Items[1].Names.En)
	}
	if spaceTie.Items[0].FoodObjectID != 78 || spaceTie.Items[1].FoodObjectID != 77 {
		t.Fatalf("whitespace tie ordered as %v, want [78 77]: the raw stored-name collation must order the double-space name before the single-space name",
			pageIDs(spaceTie)[:2])
	}

	insertTieObject(95, "Zero result input", "Wprowadzenie zero wynikow", 10, 20, 5)
	if _, err := owner.Exec(ctx, "INSERT INTO food_families (id, names) VALUES (99, '{\"en\":\"Test\",\"pl\":\"Test\"}')"); err != nil {
		t.Fatalf("owner insert food_families 99: %v", err)
	}
	if _, err := owner.Exec(ctx, "UPDATE food_objects SET food_family_id = 99"); err != nil {
		t.Fatalf("owner update food_objects to food_family_id 99: %v", err)
	}
	zeroPage0 := run(95, 0)
	if zeroPage0.PageIndex != 0 {
		t.Fatalf("zero-result page index %d, want 0", zeroPage0.PageIndex)
	}
	if zeroPage0.TotalEligibleCount != 0 {
		t.Fatalf("zero-result total count %d, want 0", zeroPage0.TotalEligibleCount)
	}
	if zeroPage0.HasMore {
		t.Fatalf("zero-result hasMore true, want false")
	}
	if len(zeroPage0.Items) != 0 {
		t.Fatalf("zero-result items length %d, want 0", len(zeroPage0.Items))
	}
	tracer.reset()
	zeroPage1, err := module.Run(ctx, 95, 1)
	if zeroPage1 != nil {
		t.Fatalf("zero-result page 1 returned page %+v, want CodePageOutOfRange", zeroPage1)
	}
	assertStableFailure(t, err, CodePageOutOfRange, "pageIndex")
	tracer.assertSingleSelect(t, wantSQL)

	insertTieObject(90, "Small normal input", "Maly normalny produkt", 0.1, 0, 0)
	insertTieObject(91, "Large candidate", "Duzy kandydat", 1e150, 0, 0)
	insertTieObject(88, "Small candidate", "Maly kandydat", 1e-150, 0, 0)

	extremeCandidatePage := run(90, 0)
	if extremeCandidatePage.TotalEligibleCount != 53 {
		t.Fatalf("input 90 total eligible count %d, want 53", extremeCandidatePage.TotalEligibleCount)
	}
	assertPageIDs(t, extremeCandidatePage, 91, 88, 23)

	extremeInputPage := run(91, 0)
	if extremeInputPage.TotalEligibleCount != 53 {
		t.Fatalf("input 91 total eligible count %d, want 53", extremeInputPage.TotalEligibleCount)
	}
	assertPageIDs(t, extremeInputPage, 88, 90, 23)

	if _, err := owner.Exec(ctx, "ALTER TABLE food_objects DROP CONSTRAINT food_objects_macro_profile_not_all_zero"); err != nil {
		t.Fatalf("drop macro profile constraint: %v", err)
	}
	insertTieObject(92, "All zero profile", "Wszystko zero", 0, 0, 0)
	tracer.reset()
	page, err := module.Run(ctx, 90, 0)
	if page != nil || err == nil {
		t.Fatalf("Run(90) with all-zero candidate 92 returned page %+v, want CodeInternalError", page)
	}
	var moduleErr *Error
	if !errors.As(err, &moduleErr) || moduleErr.Code != CodeInternalError {
		t.Fatalf("Run(90) failure %v, want the stable INTERNAL_ERROR classification", err)
	}
	tracer.assertSingleSelect(t, wantSQL)
}

func countFoodObjects(t *testing.T, owner *pgx.Conn) int {
	t.Helper()
	var n int
	if err := owner.QueryRow(context.Background(), "SELECT count(*) FROM food_objects").Scan(&n); err != nil {
		t.Fatalf("count Food Objects: %v", err)
	}
	return n
}

func assertFoodObjectColumns(t *testing.T, owner *pgx.Conn, want []string) {
	t.Helper()
	rows, err := owner.Query(context.Background(), `SELECT column_name FROM information_schema.columns
		WHERE table_schema = 'public' AND table_name = 'food_objects'
		ORDER BY ordinal_position`)
	if err != nil {
		t.Fatalf("list food_objects columns: %v", err)
	}
	defer rows.Close()
	var columns []string
	for rows.Next() {
		var column string
		if err := rows.Scan(&column); err != nil {
			t.Fatalf("scan food_objects column: %v", err)
		}
		columns = append(columns, column)
	}
	if err := rows.Err(); err != nil {
		t.Fatalf("iterate food_objects columns: %v", err)
	}
	if len(columns) != len(want) {
		t.Fatalf("food_objects has %d columns %v, want exactly %v (ARCH-013 source fields only)", len(columns), columns, want)
	}
	for i, column := range want {
		if columns[i] != column {
			t.Fatalf("food_objects column %d is %q, want %q (full set %v)", i, columns[i], column, columns)
		}
	}
}
