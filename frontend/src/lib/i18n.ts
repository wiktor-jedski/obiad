import type { FoodQuantity, GetFoodSuggestionsData } from "../client/types.gen";

/** Supported interface languages from the API contract. */
export type InterfaceLanguage = GetFoodSuggestionsData["query"]["language"];

/** Localized application labels and validation messages. */
export interface Messages {
  searchLabel: () => string;

  searchPlaceholder: () => string;

  interfaceLanguage: () => string;

  dataSourcesHeading: () => string;

  navigationLabel: () => string;

  mealSearchLabel: () => string;

  macroSearchLabel: () => string;

  macroFormHeading: () => string;

  macroSubmitButtonLabel: () => string;

  yourMealLabel: () => string;

  macroRequiredMessage: () => string;

  macroInvalidMessage: () => string;

  macroZeroSumMessage: () => string;

  macroLimitMessage: () => string;

  foodsHeading: () => string;

  recipesHeading: () => string;

  nutritionHeading: () => string;

  findSubstitutesButtonLabel: () => string;

  feelingLuckyButtonLabel: () => string;

  ingredientsHeading: () => string;
  toTaste: () => string;
  retainedPortion: () => string;
  discardedPortion: () => string;
  estimatedAmount: () => string;
  estimationNote: () => string;

  recipeHeading: () => string;
  animationUnavailable: () => string;
  previousStep: () => string;
  nextStep: () => string;
  stepPosition: (step: number, total: number) => string;
  beforeStep: () => string;
  stepResult: () => string;

  recipeSourceLabel: () => string;

  scaledRecipeNote: () => string;

  loadingRecipeMessage: () => string;

  recipeNotFoundMessage: () => string;

  recipeFailureMessage: () => string;

  dataVersionLabel: () => string;

  suggestionsListLabel: () => string;

  selectedFoodLabel: () => string;

  servingUnit: () => string;

  quantityLabel: () => string;

  unitLabel: () => string;

  servingsLabel: () => string;

  loadingNutritionValues: () => string;

  proteinLabel: () => string;

  carbohydratesLabel: () => string;

  fatLabel: () => string;

  caloriesLabel: () => string;

  similarityLabel: () => string;

  foundSubstitutionsHeading: () => string;

  zeroResultsMessage: () => string;

  retryButtonLabel: () => string;

  endOfResultsMessage: () => string;

  imageUnavailableMessage: () => string;

  positiveNumberMessage: () => string;

  precisionMessage: (places: number) => string;

  portionLimitMessage: (maximum: string) => string;

  retryMessage: () => string;
}

const en = {
  searchLabel: () => "Search",
  searchPlaceholder: () => "Search foods",
  interfaceLanguage: () => "Interface language",
  dataSourcesHeading: () => "Sources",
  navigationLabel: () => "Navigation",
  mealSearchLabel: () => "Meal search",
  macroSearchLabel: () => "Macro search",
  macroFormHeading: () =>
    "Define macronutrient values for your meal per 100 g.",
  macroSubmitButtonLabel: () => "Search",
  yourMealLabel: () => "Your Meal",
  macroRequiredMessage: () => "Enter a value.",
  macroInvalidMessage: () =>
    "Enter a number without a sign, using a dot or comma and at most one decimal place.",
  macroZeroSumMessage: () => "At least one value must be greater than 0 g.",
  macroLimitMessage: () => "The values must sum to at most 100 g.",
  foodsHeading: () => "Foods",
  recipesHeading: () => "Recipes",
  nutritionHeading: () => "Nutrition",
  findSubstitutesButtonLabel: () => "Find substitutes for this meal",
  feelingLuckyButtonLabel: () => "I'm feeling lucky",
  ingredientsHeading: () => "Ingredients",
  toTaste: () => "to taste",
  retainedPortion: () => "retained in food",
  discardedPortion: () => "discarded after cooking",
  estimatedAmount: () => "Estimated amount",
  estimationNote: () => "This is an estimation. Read recipe for details.",
  recipeHeading: () => "Recipe",
  animationUnavailable: () => "Animation not yet available.",
  previousStep: () => "Previous recipe step",
  nextStep: () => "Next recipe step",
  stepPosition: (step, total) => `Step ${step} of ${total}`,
  beforeStep: () => "BEFORE",
  stepResult: () => "RESULT",
  recipeSourceLabel: () => "Source",
  scaledRecipeNote: () =>
    "The ingredient list is scaled. Amounts in the steps are for the original recipe.",
  loadingRecipeMessage: () => "Loading recipe…",
  recipeNotFoundMessage: () => "Recipe not found.",
  recipeFailureMessage: () => "Could not load the recipe.",
  dataVersionLabel: () => "Data version:",
  suggestionsListLabel: () => "Suggestions",
  selectedFoodLabel: () => "Selected food",
  servingUnit: () => "serving",
  quantityLabel: () => "Quantity",
  unitLabel: () => "Unit",
  servingsLabel: () => "servings",
  loadingNutritionValues: () => "Loading nutrition values",
  proteinLabel: () => "Protein",
  carbohydratesLabel: () => "Carbohydrates",
  fatLabel: () => "Fat",
  caloriesLabel: () => "Calories",
  similarityLabel: () => "Similarity",
  foundSubstitutionsHeading: () => "Substitutes",
  zeroResultsMessage: () => "No substitutes found",
  retryButtonLabel: () => "Try again",
  endOfResultsMessage: () => "You have seen all substitutes.",
  imageUnavailableMessage: () => "Image unavailable",
  positiveNumberMessage: () => "Enter a positive number without a unit.",
  precisionMessage: (places: number) => `Allowed decimal places: ${places}.`,
  portionLimitMessage: (maximum: string) =>
    `The value exceeds the portion limit. Maximum for this field: ${maximum}.`,
  retryMessage: () => "Could not load substitutions. Try again.",
} satisfies Messages;

const pl = {
  searchLabel: () => "Szukaj",
  searchPlaceholder: () => "Szukaj potraw",
  interfaceLanguage: () => "Język interfejsu",
  dataSourcesHeading: () => "Źródła",
  navigationLabel: () => "Nawigacja",
  mealSearchLabel: () => "Szukaj potraw",
  macroSearchLabel: () => "Szukaj makro",
  macroFormHeading: () =>
    "Określ wartości makroskładników swojego dania na 100 g.",
  macroSubmitButtonLabel: () => "Szukaj",
  yourMealLabel: () => "Twoja potrawa",
  macroRequiredMessage: () => "Wpisz wartość.",
  macroInvalidMessage: () =>
    "Wpisz liczbę bez znaku, z kropką lub przecinkiem i co najwyżej jednym miejscem po przecinku.",
  macroZeroSumMessage: () =>
    "Co najmniej jedna wartość musi być większa od 0 g.",
  macroLimitMessage: () => "Suma wartości nie może przekraczać 100 g.",
  foodsHeading: () => "Składniki",
  recipesHeading: () => "Przepisy",
  nutritionHeading: () => "Wartości odżywcze",
  findSubstitutesButtonLabel: () => "Znajdź zamienniki dla tego dania",
  feelingLuckyButtonLabel: () => "Szczęśliwy traf",
  ingredientsHeading: () => "Składniki",
  toTaste: () => "do smaku",
  retainedPortion: () => "część pozostająca w daniu",
  discardedPortion: () => "część odrzucana",
  estimatedAmount: () => "Ilość szacunkowa",
  estimationNote: () =>
    "To jest wartość szacunkowa. Szczegóły znajdziesz w przepisie.",
  recipeHeading: () => "Przepis",
  animationUnavailable: () => "Animacja nie jest jeszcze dostępna.",
  previousStep: () => "Poprzedni krok przepisu",
  nextStep: () => "Następny krok przepisu",
  stepPosition: (step, total) => `Krok ${step} z ${total}`,
  beforeStep: () => "PRZED",
  stepResult: () => "WYNIK",
  recipeSourceLabel: () => "Źródło",
  scaledRecipeNote: () =>
    "Ilości na liście składników zostały przeliczone. Ilości podane w instrukcjach dotyczą oryginalnego przepisu.",
  loadingRecipeMessage: () => "Wczytywanie przepisu…",
  recipeNotFoundMessage: () => "Nie znaleziono przepisu.",
  recipeFailureMessage: () => "Nie udało się wczytać przepisu.",
  dataVersionLabel: () => "Wersja danych:",
  suggestionsListLabel: () => "Podpowiedzi",
  selectedFoodLabel: () => "Wybrany produkt",
  servingUnit: () => "porcja",
  quantityLabel: () => "Ilość",
  unitLabel: () => "Jednostka",
  servingsLabel: () => "porcje",
  loadingNutritionValues: () => "Ładowanie wartości odżywczych",
  proteinLabel: () => "Białko",
  carbohydratesLabel: () => "Węglowodany",
  fatLabel: () => "Tłuszcz",
  caloriesLabel: () => "Kalorie",
  similarityLabel: () => "Podobieństwo",
  foundSubstitutionsHeading: () => "Zamienniki",
  zeroResultsMessage: () => "Nie znaleziono zamienników",
  retryButtonLabel: () => "Spróbuj ponownie",
  endOfResultsMessage: () => "To wszystkie zamienniki.",
  imageUnavailableMessage: () => "Obraz niedostępny",
  positiveNumberMessage: () => "Wpisz liczbę większą od zera, bez jednostki.",
  precisionMessage: (places: number) =>
    `Dozwolona liczba miejsc po przecinku: ${places}.`,
  portionLimitMessage: (maximum: string) =>
    `Wartość przekracza limit porcji. Maksimum dla tego pola: ${maximum}.`,
  retryMessage: () => "Nie udało się wczytać zamienników. Spróbuj ponownie.",
} satisfies Messages;

const dictionaries = { pl, en } satisfies Record<InterfaceLanguage, Messages>;

/** Languages offered by the interface selector. */
export const interfaceLanguages = Object.freeze([
  "pl",
  "en",
] satisfies readonly InterfaceLanguage[]);

/** Checks whether a value names a supported interface language. */
export function isInterfaceLanguage(value: string): value is InterfaceLanguage {
  return Object.hasOwn(dictionaries, value);
}

/** Returns labels for one supported language. */
export function getDictionary(language: InterfaceLanguage): Messages {
  return dictionaries[language];
}

/** Formats a quantity and its localized unit. */
export function formatFoodQuantityValue(
  quantity: FoodQuantity,
  language: InterfaceLanguage,
): string {
  const unit =
    quantity.unit === "serving"
      ? getDictionary(language).servingUnit()
      : quantity.unit;
  return `${quantity.value} ${unit}`;
}

/** Formats landing-dialogue macros with one decimal place. */
export function formatMacronutrientValue(
  value: number,
  language: InterfaceLanguage,
): string {
  const locale = language === "en" ? "en" : "pl";
  return `${value.toLocaleString(locale, {
    minimumFractionDigits: 1,
    maximumFractionDigits: 1,
  })} g`;
}
