import type { InterfaceLanguage } from "../../i18n";

/** Labels that only the redesign prototypes use. */
export interface PrototypeLabels {
  /** Headline of the search page hero. */
  readonly heroHeadline: string;
  /** Headline of the search page hero. */
  readonly heroSubline: string;
  /** Control that loads the next page of substitutes. */
  readonly loadMore: string;
  /** Message shown when the suggestion list has no entries. */
  readonly noSuggestions: string;
  /** Label of the selected food section. */
  readonly selectedFood: string;
  /** Label of the substitute section. */
  readonly substitutes: string;
  /** Label of the similarity column. */
  readonly similarity: string;
  /** Label of the nutrition summary. */
  readonly nutrition: string;
  /** Label of the recipe source. */
  readonly source: string;
  /** Label of the recipe yield. */
  readonly yieldLabel: string;
  /** Message shown while substitutes load. */
  readonly loadingResults: string;
  /** Label of the data version line. */
  readonly dataVersion: string;
}

const en: PrototypeLabels = {
  heroHeadline: "Swap it without a second thought",
  heroSubline: "Find the closest substitute for any dish.",
  loadMore: "Load more",
  noSuggestions: "No matching foods",
  selectedFood: "Selected food",
  substitutes: "Substitutes",
  similarity: "Similarity",
  nutrition: "Nutrition",
  source: "Source",
  yieldLabel: "Yield",
  loadingResults: "Loading substitutes…",
  dataVersion: "Data version",
};

const pl: PrototypeLabels = {
  heroHeadline: "Zamień bez namysłu",
  heroSubline: "Znajdź najbliższy zamiennik każdego dania.",
  loadMore: "Wczytaj więcej",
  noSuggestions: "Brak pasujących potraw",
  selectedFood: "Wybrany produkt",
  substitutes: "Zamienniki",
  similarity: "Podobieństwo",
  nutrition: "Wartości odżywcze",
  source: "Źródło",
  yieldLabel: "Wydajność",
  loadingResults: "Wczytywanie zamienników…",
  dataVersion: "Wersja danych",
};

/** Returns the prototype labels for one interface language. */
export function prototypeLabels(language: InterfaceLanguage): PrototypeLabels {
  return language === "pl" ? pl : en;
}
