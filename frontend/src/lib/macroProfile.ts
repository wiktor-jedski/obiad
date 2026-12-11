import type { MacroProfile } from "../client/types.gen";
import { getDictionary, type InterfaceLanguage } from "./i18n";

/** Editable macro fields in display and URL order. */
export const MACRO_FIELDS = ["protein", "carbohydrate", "fat"] as const;

/** One editable macro field. */
export type MacroField = (typeof MACRO_FIELDS)[number];

/** Field-level macro validation failure. */
export type MacroFieldError = "required" | "invalid";

/** Group-level macro profile failure. */
export type MacroGroupError = "zero" | "limit";

/** Raw macro form values keyed by field. */
export interface MacroFormValues {
  readonly protein: string;
  readonly carbohydrate: string;
  readonly fat: string;
}

/** Parsed and validated macro form state. */
export interface MacroProfileValidation {
  readonly fieldErrors: Readonly<Partial<Record<MacroField, MacroFieldError>>>;
  readonly groupError?: MacroGroupError;
  readonly complete: boolean;
  readonly valid: boolean;
  readonly profile?: MacroProfile;
}

/** One parsed macro value or its field error. */
export type MacroValueParse =
  { readonly value: number } | { readonly error: MacroFieldError };

const QUERY_KEYS = {
  protein: "protein",
  carbohydrate: "carbohydrates",
  fat: "fat",
} as const;

/** Parses one raw macro value with a dot or comma and at most one decimal. */
export function parseMacroValue(raw: string): MacroValueParse {
  const text = raw.trim();
  if (text === "") return { error: "required" };
  if (!/^\d*(?:[.,]\d)?$/.test(text) || !/\d/.test(text)) {
    return { error: "invalid" };
  }
  const value = Number(text.replace(",", "."));
  if (!Number.isFinite(value)) return { error: "invalid" };
  return { value };
}

/** Validates all macro fields and the transient per-100 g profile bounds. */
export function validateMacroProfile(
  values: MacroFormValues,
): MacroProfileValidation {
  const fieldErrors: Partial<Record<MacroField, MacroFieldError>> = {};
  const parsed: Partial<Record<MacroField, number>> = {};
  for (const field of MACRO_FIELDS) {
    const result = parseMacroValue(values[field]);
    if ("error" in result) fieldErrors[field] = result.error;
    else parsed[field] = result.value;
  }
  const complete = MACRO_FIELDS.every((field) => parsed[field] !== undefined);
  if (!complete) return { fieldErrors, complete: false, valid: false };

  const profile: MacroProfile = {
    protein: parsed.protein!,
    carbohydrate: parsed.carbohydrate!,
    fat: parsed.fat!,
  };
  const sum = profile.protein + profile.carbohydrate + profile.fat;
  const groupError = sum <= 0 ? "zero" : sum > 100 + 1e-9 ? "limit" : undefined;
  return {
    fieldErrors,
    groupError,
    complete: true,
    valid: groupError === undefined,
    profile,
  };
}

/** Builds canonical decimal-dot query parameters for one profile. */
export function macroProfileQuery(profile: MacroProfile): string {
  const query = new URLSearchParams();
  query.set(QUERY_KEYS.protein, String(profile.protein));
  query.set(QUERY_KEYS.carbohydrate, String(profile.carbohydrate));
  query.set(QUERY_KEYS.fat, String(profile.fat));
  return query.toString();
}

/** Reads raw macro form values from one URL query string. */
export function macroFormValuesFromQuery(search: string): MacroFormValues {
  const query = new URLSearchParams(search);
  return {
    protein: query.get(QUERY_KEYS.protein) ?? "",
    carbohydrate: query.get(QUERY_KEYS.carbohydrate) ?? "",
    fat: query.get(QUERY_KEYS.fat) ?? "",
  };
}

/** Returns the valid profile encoded by a URL query, or undefined. */
export function macroProfileFromQuery(
  search: string,
): MacroProfile | undefined {
  const validation = validateMacroProfile(macroFormValuesFromQuery(search));
  return validation.valid ? validation.profile : undefined;
}

/** Formats one field-level macro error in the active language. */
export function formatMacroFieldError(
  error: MacroFieldError,
  language: InterfaceLanguage,
): string {
  const dictionary = getDictionary(language);
  return error === "required"
    ? dictionary.macroRequiredMessage()
    : dictionary.macroInvalidMessage();
}

/** Formats one group-level macro error in the active language. */
export function formatMacroGroupError(
  error: MacroGroupError,
  language: InterfaceLanguage,
): string {
  const dictionary = getDictionary(language);
  return error === "zero"
    ? dictionary.macroZeroSumMessage()
    : dictionary.macroLimitMessage();
}
