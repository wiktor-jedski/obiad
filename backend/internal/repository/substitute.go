package repository

import (
	"context"
	"errors"
	"fmt"
	"math"
	"sort"

	"github.com/jackc/pgx/v5"
	"golang.org/x/text/collate"
	"golang.org/x/text/language"
)

// MacroProfile stores source macronutrient values.
type MacroProfile struct {
	// Protein is the protein amount in grams.
	Protein float64
	// Carbohydrate is the carbohydrate amount in grams.
	Carbohydrate float64
	// Fat is the fat amount in grams.
	Fat float64
}

// SelectedFood is the calculation basis for the selected food.
type SelectedFood struct {
	// FoodObjectID identifies the food.
	FoodObjectID int32
	// Names contains both localized names.
	Names LocalizedNames
	// ImageKey identifies the optional image.
	ImageKey *string
	// MacroProfile stores the canonical profile.
	MacroProfile MacroProfile
	// BaseUnit is the base quantity unit.
	BaseUnit Unit
	// Serving is the optional serving base quantity.
	Serving *float64
}

// SubstituteItem is one candidate substitution.
type SubstituteItem struct {
	// FoodObjectID identifies the substitute.
	FoodObjectID int32
	// Names contains both localized names.
	Names LocalizedNames
	// ImageKey identifies the optional image.
	ImageKey *string
	// MacroProfile stores the canonical profile.
	MacroProfile MacroProfile
	// BaseUnit is the base quantity unit.
	BaseUnit Unit
	// Serving is the optional serving base quantity.
	Serving *float64
	// Similarity is the unrounded Nutritional Similarity.
	Similarity float64
	// SimilarityPercent is the displayed similarity.
	SimilarityPercent int32
}

// Page contains one substitution result page.
type Page struct {
	// PageIndex is the requested zero-based page.
	PageIndex int32
	// TotalEligibleCount is the number of eligible items.
	TotalEligibleCount int
	// HasMore reports whether another page exists.
	HasMore bool
	// SelectedFood is the calculation basis of the input food.
	SelectedFood SelectedFood
	// Items contains the page results.
	Items []SubstituteItem
}

// ProfilePage contains one profile-based substitution result page.
type ProfilePage struct {
	// MacroProfile is the echoed transient profile.
	MacroProfile MacroProfile
	// PageIndex is the requested zero-based page.
	PageIndex int32
	// TotalEligibleCount is the number of eligible items.
	TotalEligibleCount int
	// HasMore reports whether another page exists.
	HasMore bool
	// Items contains the page results.
	Items []SubstituteItem
}

// FindSubstitutePage loads and ranks substitution results.
type FindSubstitutePage struct {
	loader *loader
}

// rankExclusion removes the selected Food Object and its Food Family.
type rankExclusion struct {
	foodObjectID int32
	foodFamilyID *int32
}

// rankedSubstitute stores an eligible candidate before paging.
type rankedSubstitute struct {
	object     foodObject
	profile    macroProfile
	similarity float64
	enName     string
}

// macroProfile stores source macronutrient values.
type macroProfile struct {
	protein      float64
	carbohydrate float64
	fat          float64
}

// pageSize is the number of results per page.
const pageSize = 3

const (
	// CodeInvalidRequest identifies an invalid request.
	CodeInvalidRequest Code = "INVALID_REQUEST"
	// CodeInvalidPageIndex identifies a negative page index.
	CodeInvalidPageIndex Code = "INVALID_PAGE_INDEX"
	// CodeFoodObjectNotFound identifies an absent food object.
	CodeFoodObjectNotFound Code = "FOOD_OBJECT_NOT_FOUND"
	// CodePageOutOfRange identifies an unavailable page.
	CodePageOutOfRange Code = "PAGE_OUT_OF_RANGE"
	// CodeInvalidMacroProfile identifies an out-of-bounds transient profile.
	CodeInvalidMacroProfile Code = "INVALID_MACRO_PROFILE"
)

// profileSumTolerance absorbs float64 addition noise at the 100 g limit.
const profileSumTolerance = 1e-9

// manhattanSimilarity computes full-precision calorie-share similarity.
func manhattanSimilarity(a, b macroProfile) float64 {
	energyA := 4*a.protein + 4*a.carbohydrate + 9*a.fat
	energyB := 4*b.protein + 4*b.carbohydrate + 9*b.fat
	if !isFiniteDerived(energyA) || !isFiniteDerived(energyB) || energyA <= 0 || energyB <= 0 {
		return math.NaN()
	}
	distance := math.Abs(4*a.protein/energyA-4*b.protein/energyB) +
		math.Abs(4*a.carbohydrate/energyA-4*b.carbohydrate/energyB) +
		math.Abs(9*a.fat/energyA-9*b.fat/energyB)
	similarity := 1 - distance/2
	return math.Min(math.Max(similarity, 0), 1)
}

func projectSimilarityPercent(similarity float64) int32 {
	return int32(math.Round(similarity * 100))
}

// isFiniteDerived rejects nonfinite calculated values.
func isFiniteDerived(v float64) bool {
	return !math.IsNaN(v) && !math.IsInf(v, 0)
}

// rankCandidates ranks every catalog object not removed by exclusion.
func rankCandidates(inputProfile macroProfile, objects []foodObject, exclusion *rankExclusion) ([]rankedSubstitute, error) {
	collator := collate.New(language.English)
	rankedList := make([]rankedSubstitute, 0, len(objects))
	for _, object := range objects {
		if exclusion != nil {
			if object.id == exclusion.foodObjectID {
				continue
			}
			if exclusion.foodFamilyID != nil && object.foodFamilyID != nil && *object.foodFamilyID == *exclusion.foodFamilyID {
				continue
			}
		}
		profile := macroProfile{protein: object.protein, carbohydrate: object.carbohydrate, fat: object.fat}
		similarity := manhattanSimilarity(inputProfile, profile)
		if !isFiniteDerived(similarity) {
			return nil, fmt.Errorf("food object %d: Nutritional Similarity %v is not finite for the seeded Macro Profile", object.id, similarity)
		}
		rankedList = append(rankedList, rankedSubstitute{
			object:     object,
			profile:    profile,
			similarity: similarity,
			enName:     object.names.En,
		})
	}
	sort.Slice(rankedList, func(i, j int) bool {
		a, b := rankedList[i], rankedList[j]
		if a.similarity != b.similarity {
			return a.similarity > b.similarity
		}
		if compared := collator.CompareString(a.enName, b.enName); compared != 0 {
			return compared < 0
		}
		return a.object.id < b.object.id
	})
	return rankedList, nil
}

// NewFindSubstitutePage creates a substitution module for conn.
func NewFindSubstitutePage(conn *pgx.Conn) (*FindSubstitutePage, error) {
	l, err := newLoader(conn)
	if err != nil {
		return nil, err
	}
	return &FindSubstitutePage{loader: l}, nil
}

// Run returns one requested substitution page.
// It validates input before loading one catalog snapshot.
func (f *FindSubstitutePage) Run(ctx context.Context, foodObjectID int32, pageIndex int32) (*Page, error) {
	if foodObjectID <= 0 {
		return nil, &Error{
			Code:  CodeInvalidRequest,
			Field: "foodObjectId",
			cause: fmt.Errorf("food object ID %d must be positive", foodObjectID),
		}
	}
	if err := validatePageIndex(pageIndex); err != nil {
		return nil, err
	}
	objects, err := f.loadCatalog(ctx)
	if err != nil {
		return nil, err
	}

	var inputObject *foodObject
	for i := range objects {
		if objects[i].id == foodObjectID {
			inputObject = &objects[i]
			break
		}
	}
	if inputObject == nil {
		return nil, &Error{
			Code:  CodeFoodObjectNotFound,
			Field: "foodObjectId",
			cause: fmt.Errorf("food object %d is absent from the catalog", foodObjectID),
		}
	}

	inputProfile := macroProfile{protein: inputObject.protein, carbohydrate: inputObject.carbohydrate, fat: inputObject.fat}
	ranked, err := rankCandidates(inputProfile, objects, &rankExclusion{
		foodObjectID: inputObject.id,
		foodFamilyID: inputObject.foodFamilyID,
	})
	if err != nil {
		return nil, &Error{Code: CodeInternalError, cause: err}
	}
	start, end, err := pageBounds(pageIndex, len(ranked))
	if err != nil {
		return nil, err
	}

	return &Page{
		PageIndex:          pageIndex,
		TotalEligibleCount: len(ranked),
		HasMore:            end < len(ranked),
		SelectedFood: SelectedFood{
			FoodObjectID: inputObject.id,
			Names:        inputObject.names,
			ImageKey:     inputObject.imageKey,
			MacroProfile: MacroProfile{
				Protein:      inputObject.protein,
				Carbohydrate: inputObject.carbohydrate,
				Fat:          inputObject.fat,
			},
			BaseUnit: inputObject.nutritionBasis,
			Serving:  inputObject.serving,
		},
		Items: substituteItems(ranked[start:end]),
	}, nil
}

// RunProfile returns one requested substitution page for a transient profile.
func (f *FindSubstitutePage) RunProfile(ctx context.Context, profile MacroProfile, pageIndex int32) (*ProfilePage, error) {
	if err := validateTransientProfile(profile); err != nil {
		return nil, err
	}
	if err := validatePageIndex(pageIndex); err != nil {
		return nil, err
	}
	objects, err := f.loadCatalog(ctx)
	if err != nil {
		return nil, err
	}

	inputProfile := macroProfile{protein: profile.Protein, carbohydrate: profile.Carbohydrate, fat: profile.Fat}
	ranked, err := rankCandidates(inputProfile, objects, nil)
	if err != nil {
		return nil, &Error{Code: CodeInternalError, cause: err}
	}
	start, end, err := pageBounds(pageIndex, len(ranked))
	if err != nil {
		return nil, err
	}

	return &ProfilePage{
		MacroProfile:       profile,
		PageIndex:          pageIndex,
		TotalEligibleCount: len(ranked),
		HasMore:            end < len(ranked),
		Items:              substituteItems(ranked[start:end]),
	}, nil
}

// validateTransientProfile enforces the accepted per-100 g input bounds.
func validateTransientProfile(profile MacroProfile) error {
	fields := []struct {
		name  string
		value float64
	}{
		{name: "protein", value: profile.Protein},
		{name: "carbohydrate", value: profile.Carbohydrate},
		{name: "fat", value: profile.Fat},
	}
	for _, field := range fields {
		if !isFiniteDerived(field.value) || field.value < 0 {
			return &Error{
				Code:  CodeInvalidMacroProfile,
				Field: "macroProfile." + field.name,
				cause: fmt.Errorf("%s must be a finite nonnegative number", field.name),
			}
		}
	}
	sum := profile.Protein + profile.Carbohydrate + profile.Fat
	if !(sum > 0) || sum > 100+profileSumTolerance {
		return &Error{
			Code:  CodeInvalidMacroProfile,
			Field: "macroProfileSum",
			cause: fmt.Errorf("profile sum %v must be greater than 0 and at most 100", sum),
		}
	}
	return nil
}

// validatePageIndex rejects a negative page index before catalog access.
func validatePageIndex(pageIndex int32) error {
	if pageIndex < 0 {
		return &Error{
			Code:  CodeInvalidPageIndex,
			Field: "pageIndex",
			cause: fmt.Errorf("page index %d must be nonnegative", pageIndex),
		}
	}
	return nil
}

// pageBounds validates one page index and returns its rank window.
func pageBounds(pageIndex int32, total int) (start, end int, err error) {
	startIndex := int64(pageIndex) * pageSize
	if pageIndex > 0 && startIndex >= int64(total) {
		return 0, 0, &Error{
			Code:  CodePageOutOfRange,
			Field: "pageIndex",
			cause: fmt.Errorf("page index %d is out of range for %d eligible substitutes", pageIndex, total),
		}
	}
	start = int(startIndex)
	end = min(start+pageSize, total)
	return start, end, nil
}

// loadCatalog maps one catalog snapshot failure to a stable module error.
func (f *FindSubstitutePage) loadCatalog(ctx context.Context) ([]foodObject, error) {
	objects, err := f.loader.load(ctx)
	if err != nil {
		var catalogErr *loadError
		if errors.As(err, &catalogErr) && catalogErr.kind == kindStorage {
			return nil, &Error{Code: CodeCatalogUnavailable, cause: err}
		}
		return nil, &Error{Code: CodeInternalError, cause: err}
	}
	return objects, nil
}

// substituteItems maps ranked candidates to result items.
func substituteItems(ranked []rankedSubstitute) []SubstituteItem {
	items := make([]SubstituteItem, 0, len(ranked))
	for _, r := range ranked {
		items = append(items, SubstituteItem{
			FoodObjectID: r.object.id,
			Names:        r.object.names,
			ImageKey:     r.object.imageKey,
			MacroProfile: MacroProfile{
				Protein:      r.object.protein,
				Carbohydrate: r.object.carbohydrate,
				Fat:          r.object.fat,
			},
			BaseUnit:          r.object.nutritionBasis,
			Serving:           r.object.serving,
			Similarity:        r.similarity,
			SimilarityPercent: projectSimilarityPercent(r.similarity),
		})
	}
	return items
}
