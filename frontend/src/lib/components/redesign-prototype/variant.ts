import { writable } from "svelte/store";

/** Design candidates under review. */
export type VariantKey = "A" | "B" | "C";

/** One reviewable design candidate. */
export interface VariantDescriptor {
  readonly key: VariantKey;
  readonly name: string;
  readonly tagline: string;
}

/** Every candidate in switch order. */
export const VARIANTS: readonly VariantDescriptor[] = [
  {
    key: "A",
    name: "Refined",
    tagline: "Moderate redesign on the current identity",
  },
  {
    key: "B",
    name: "Paper",
    tagline: "Editorial light redesign",
  },
  {
    key: "C",
    name: "Console",
    tagline: "Dense keyboard-first operations console",
  },
];

const VARIANT_KEYS = VARIANTS.map((variant) => variant.key);

/** Reads the requested candidate from the query string. */
export function readVariantParam(): VariantKey | undefined {
  const value = new URLSearchParams(window.location.search).get("variant");
  return VARIANT_KEYS.find((key) => key === value);
}

/** The candidate currently under review. */
export const activeVariant = writable<VariantKey>(readVariantParam() ?? "A");

/** Replaces the candidate in the query string and the shared store. */
export function setActiveVariant(key: VariantKey): void {
  activeVariant.set(key);
  const url = new URL(window.location.href);
  url.searchParams.set("variant", key);
  window.history.replaceState(window.history.state, "", url);
}

/** Moves to the next or previous candidate, wrapping around. */
export function cycleActiveVariant(step: number): void {
  const index = VARIANT_KEYS.indexOf(readVariantParam() ?? "A");
  const next = (index + step + VARIANT_KEYS.length) % VARIANT_KEYS.length;
  setActiveVariant(VARIANT_KEYS[next]);
}

/** Builds a link to one prototype route that keeps the active candidate. */
export function currentVariantHref(path: string): string {
  const url = new URL(path, window.location.origin);
  url.searchParams.set("variant", readVariantParam() ?? "A");
  return `${url.pathname}${url.search}`;
}
