import { searchSubstitutes } from "../../substitutionSearch";
import {
  projectSubstitutePage,
  type ProjectedMacronutrients,
  type ProjectedSubstitutePage,
} from "../../substituteProjection";
import {
  formatNutritionError,
  type NutritionEditError,
  type NutritionField,
} from "../../nutritionEditing";
import type {
  AllowedQuantity,
  FoodSuggestion,
  LocalizedNames,
  SubstituteSearchResponse,
} from "../../../client/types.gen";

/** Portion unit shown next to a food amount. */
export type PrototypeUnit = "serving" | "g" | "ml";

/** A food amount with its unit. */
export interface PrototypePortion {
  readonly value: number;
  readonly unit: PrototypeUnit;
}

/** The searched food with its calculated portion. */
export interface PrototypeSelected {
  /** Stable catalog id. */
  readonly foodObjectId: number;
  /** Localized food names. */
  readonly names: LocalizedNames;
  /** Optional bundled image key. */
  readonly imageKey?: string;
  /** Portion shown on the selected food card. */
  readonly portion: PrototypePortion;
  /** Calories of the shown portion. */
  readonly calories: number;
  /** Macronutrients of the shown portion in grams. */
  readonly macros: ProjectedMacronutrients;
  /** Whether the food defines a serving. */
  readonly hasServing: boolean;
  /** Serving size in base units. */
  readonly serving?: number;
  /** Base unit of the food. */
  readonly baseUnit: "g" | "ml";
}

/** One substitute candidate with its equal-calorie matched portion. */
export interface PrototypeSubstitute {
  /** Stable catalog id. */
  readonly foodObjectId: number;
  /** Localized food names. */
  readonly names: LocalizedNames;
  /** Optional bundled image key. */
  readonly imageKey?: string;
  /** Equal-calorie matched portion. */
  readonly portion: PrototypePortion;
  /** Calories of the matched portion. */
  readonly calories: number;
  /** Macronutrients of the matched portion in grams. */
  readonly macros: ProjectedMacronutrients;
  /** Macro similarity to the searched food. */
  readonly similarityPercent: number;
}

/** Request state of the prototype results. */
export type PrototypeStatus = "idle" | "loading" | "ready" | "empty" | "error";

/** One editable field of the searched food. */
export interface PrototypeField {
  /** Field identifier. */
  readonly field: NutritionField;
  /** Current value. */
  readonly value: number;
  /** Whether the value cannot change. */
  readonly readonly: boolean;
  /** Allowed decimal places. */
  readonly precision: number;
}

/** The searched food as the prototype stores it. */
export interface PrototypeFood {
  /** Stable catalog id. */
  readonly foodObjectId: number;
  /** Localized food names. */
  readonly names: LocalizedNames;
  /** Default portion of the food. */
  readonly quantity: PrototypePortion;
  /** Units the food allows. */
  readonly allowedQuantities: readonly AllowedQuantity[];
}

const STORAGE_KEY = "obiad.prototype.food";
const BASE_MAXIMUM = 100_000;

function readStoredFood(): PrototypeFood | undefined {
  try {
    const raw = window.sessionStorage.getItem(STORAGE_KEY);
    if (raw === null) return undefined;
    // SAFETY: only this module writes the key, and it writes a PrototypeFood.
    return JSON.parse(raw) as PrototypeFood;
  } catch {
    return undefined;
  }
}

function writeStoredFood(food: PrototypeFood): void {
  try {
    window.sessionStorage.setItem(STORAGE_KEY, JSON.stringify(food));
  } catch {}
}

/** Shared prototype state for the searched food and its substitutes. */
export class PrototypeSession {
  /** The searched food, restored from the last selection. */
  food = $state<PrototypeFood | undefined>(readStoredFood());
  /** Request state of the results. */
  status = $state<PrototypeStatus>("idle");
  /** Loaded substitute pages. */
  pages = $state.raw<SubstituteSearchResponse[]>([]);
  /** Whether a later page is being loaded. */
  loadingMore = $state(false);
  /** Canonical portion in base units. */
  enteredBaseQuantity = $state<number | undefined>(undefined);
  /** Displayed unit of the portion. */
  chosenUnit = $state<PrototypeUnit | undefined>(undefined);
  /** Validation message of the last rejected edit. */
  editorError = $state<NutritionEditError | undefined>(undefined);
  /** Page index of the failed request. */
  failedPage = $state<number | undefined>(undefined);

  /** Total number of eligible substitutes. */
  totalCount = $derived(this.pages[0]?.totalEligibleCount ?? 0);
  /** Whether a later page of substitutes exists. */
  hasMore = $derived(this.pages.at(-1)?.hasMore ?? false);
  /** Canonical portion in base units. */
  baseQuantity = $derived.by(() => {
    if (this.enteredBaseQuantity !== undefined) return this.enteredBaseQuantity;
    const quantity = this.food?.quantity;
    if (!quantity) return 100;
    const serving = this.pages[0]?.selectedFood.serving;
    return quantity.unit === "serving"
      ? quantity.value * (serving ?? 1)
      : quantity.value;
  });
  /** Projection of the loaded pages for the current portion. */
  projection = $derived.by((): ProjectedSubstitutePage | undefined => {
    const basis = this.pages[0]?.selectedFood;
    if (!basis) return undefined;
    return projectSubstitutePage(
      basis,
      this.pages.flatMap((page) => page.items),
      { value: this.baseQuantity, unit: basis.baseUnit },
    );
  });
  /** The searched food with its calculated portion. */
  selected = $derived.by((): PrototypeSelected | undefined => {
    const basis = this.pages[0]?.selectedFood;
    if (!basis || !this.projection || !this.food) return undefined;
    return {
      foodObjectId: basis.foodObjectId,
      names: basis.names,
      imageKey: basis.imageKey,
      portion: {
        value:
          this.displayUnit === "serving"
            ? this.baseQuantity / (basis.serving ?? 1)
            : this.baseQuantity,
        unit: this.displayUnit,
      },
      calories: this.projection.inputCalories,
      macros: this.projection.inputMacronutrients,
      hasServing: basis.serving !== undefined,
      serving: basis.serving,
      baseUnit: basis.baseUnit,
    };
  });
  /** Loaded substitutes in ranked order. */
  substitutes = $derived<readonly PrototypeSubstitute[]>(
    (this.projection?.items ?? []).map((item) => ({
      foodObjectId: item.foodObjectId,
      names: item.names,
      imageKey: item.imageKey,
      portion: {
        value: item.matchedQuantity.value,
        unit: item.matchedQuantity.unit,
      },
      calories: item.calories,
      macros: item.macronutrients,
      similarityPercent: item.similarityPercent,
    })),
  );
  /** Unit shown next to the portion. */
  displayUnit = $derived<PrototypeUnit>(
    this.chosenUnit ?? this.food?.quantity.unit ?? "g",
  );
  /** Units the searched food allows. */
  availableUnits = $derived<readonly AllowedQuantity[]>(
    this.food?.allowedQuantities ?? [],
  );
  /** Fields the searched food exposes for editing. */
  fields = $derived.by((): readonly PrototypeField[] => {
    const basis = this.pages[0]?.selectedFood;
    if (!basis || !this.selected) return [];
    const profile = basis.macroProfile;
    return [
      {
        field: "quantity",
        value: this.selected.portion.value,
        readonly: false,
        precision: this.displayUnit === "serving" ? 2 : 0,
      },
      {
        field: "calories",
        value: this.selected.calories,
        readonly: false,
        precision: 0,
      },
      {
        field: "protein",
        value: this.selected.macros.protein,
        readonly: profile.protein === 0,
        precision: 1,
      },
      {
        field: "carbohydrate",
        value: this.selected.macros.carbohydrate,
        readonly: profile.carbohydrate === 0,
        precision: 1,
      },
      {
        field: "fat",
        value: this.selected.macros.fat,
        readonly: profile.fat === 0,
        precision: 1,
      },
    ];
  });

  /** Commits one suggested food as the searched food. */
  select(item: FoodSuggestion): void {
    this.remember(item);
    void this.loadPage(0);
  }

  /** Stores one suggested food without loading its substitutes. */
  remember(item: FoodSuggestion): void {
    this.setFood({
      foodObjectId: item.foodObjectId,
      names: item.names,
      quantity: item.defaultQuantity,
      allowedQuantities: item.allowedQuantities,
    });
  }

  /** Loads one food directly, without a suggestion lookup. */
  selectById(foodObjectId: number): void {
    void (async () => {
      this.status = "loading";
      try {
        const response = await searchSubstitutes({
          foodObjectId,
          pageIndex: 0,
        });
        const basis = response.selectedFood;
        const maximum = Math.max(
          1,
          Math.floor(BASE_MAXIMUM / (basis.serving ?? BASE_MAXIMUM)),
        );
        const allowedQuantities: AllowedQuantity[] =
          basis.serving === undefined
            ? [{ unit: basis.baseUnit, maximumValue: BASE_MAXIMUM }]
            : [
                { unit: "serving", maximumValue: maximum },
                { unit: basis.baseUnit, maximumValue: BASE_MAXIMUM },
              ];
        this.setFood({
          foodObjectId,
          names: basis.names,
          quantity:
            basis.serving === undefined
              ? { value: 100, unit: basis.baseUnit }
              : { value: 1, unit: "serving" },
          allowedQuantities,
        });
        this.pages = [response];
        this.status = response.items.length === 0 ? "empty" : "ready";
      } catch {
        this.status = "error";
      }
    })();
  }

  /** Loads the first page of the stored food when the surface opens. */
  async ensureLoaded(): Promise<void> {
    if (!this.food || this.pages.length > 0) return;
    await this.loadPage(0);
  }

  /** Loads the next page of substitutes. */
  loadMore(): void {
    if (this.loadingMore || !this.hasMore) return;
    this.loadingMore = true;
    void this.loadPage(this.pages.length);
  }

  /** Repeats the failed request. */
  retry(): void {
    void this.loadPage(this.failedPage ?? 0);
  }

  /** Switches the displayed unit without changing the amount. */
  switchUnit(unit: PrototypeUnit): void {
    this.chosenUnit = unit;
  }

  /** Applies one edited portion or nutrition target. */
  commit(field: NutritionField, value: number): NutritionEditError | undefined {
    const basis = this.pages[0]?.selectedFood;
    if (!basis) return undefined;
    const profile = basis.macroProfile;
    const perHundred =
      field === "calories"
        ? 4 * profile.protein + 4 * profile.carbohydrate + 9 * profile.fat
        : field === "quantity"
          ? 0
          : profile[field];
    const maximum =
      field === "quantity"
        ? (this.availableUnits.find(
            (option) => option.unit === this.displayUnit,
          )?.maximumValue ?? BASE_MAXIMUM)
        : (this.baseMaximum * perHundred) / 100;
    const nextBase =
      field === "quantity"
        ? value * (this.displayUnit === "serving" ? (basis.serving ?? 1) : 1)
        : (value * 100) / perHundred;
    if (!Number.isFinite(nextBase) || nextBase <= 0 || value > maximum) {
      const error: NutritionEditError = { field, reason: "limit", maximum };
      this.editorError = error;
      return error;
    }
    this.enteredBaseQuantity = nextBase;
    this.editorError = undefined;
    return undefined;
  }

  /** Returns the localized message of the last rejected edit. */
  message(language: "en" | "pl"): string {
    return formatNutritionError(this.editorError, language);
  }

  private get baseMaximum(): number {
    return (
      this.availableUnits.find((option) => option.unit !== "serving")
        ?.maximumValue ?? BASE_MAXIMUM
    );
  }

  private setFood(food: PrototypeFood): void {
    this.food = food;
    this.pages = [];
    this.enteredBaseQuantity = undefined;
    this.chosenUnit = undefined;
    this.editorError = undefined;
    writeStoredFood(food);
  }

  private async loadPage(pageIndex: number): Promise<void> {
    const food = this.food;
    if (!food) return;
    if (pageIndex === 0) this.status = "loading";
    try {
      const response = await searchSubstitutes({
        foodObjectId: food.foodObjectId,
        pageIndex,
      });
      const index = this.pages.findIndex(
        (page) => page.pageIndex === response.pageIndex,
      );
      if (index === -1) this.pages = [...this.pages, response];
      else {
        this.pages = this.pages.map((page, position) =>
          position === index ? response : page,
        );
      }
      this.failedPage = undefined;
      this.status = response.items.length === 0 ? "empty" : "ready";
    } catch {
      this.failedPage = pageIndex;
      this.status = "error";
    } finally {
      this.loadingMore = false;
    }
  }
}

/** The shared prototype session used by every candidate. */
export const prototypeSession = new PrototypeSession();
