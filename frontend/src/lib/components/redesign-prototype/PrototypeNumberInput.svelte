<script lang="ts">
  import type {
    NutritionEditError,
    NutritionField,
  } from "../../nutritionEditing";

  let {
    field,
    value,
    precision,
    label,
    readonly = false,
    oncommit,
    onerror,
  }: {
    field: NutritionField;
    value: number;
    precision: number;
    label: string;
    readonly?: boolean;
    oncommit: (value: number) => NutritionEditError | undefined;
    onerror: (error: NutritionEditError | undefined) => void;
  } = $props();

  const formatted = $derived(
    value.toLocaleString("en", {
      useGrouping: false,
      maximumFractionDigits: precision,
    }),
  );
  let draft = $state<string | undefined>(undefined);
  let invalid = $state(false);
  let edited = false;

  function commit(): boolean {
    if (draft === undefined || !edited) return true;
    const text = draft.trim().replace(",", ".");
    const number = Number(text);
    let error: NutritionEditError | undefined;
    if (
      !/^\d+(?:\.\d+)?$/.test(text) ||
      !Number.isFinite(number) ||
      number <= 0
    ) {
      error = { field, reason: "positive" };
    } else if ((text.split(".")[1]?.length ?? 0) > precision) {
      error = { field, reason: "precision", places: precision };
    } else {
      error = oncommit(number);
    }
    invalid = error !== undefined;
    onerror(error);
    return !invalid;
  }
</script>

{#if readonly}
  <span aria-label={`${label}: ${formatted}`}>{formatted}</span>
{:else}
  <span class="relative inline-grid min-w-0 items-center">
    <span aria-hidden="true" class="invisible whitespace-pre"
      >{draft ?? formatted}</span
    >
    <input
      type="text"
      inputmode={precision === 0 ? "numeric" : "decimal"}
      autocomplete="off"
      spellcheck="false"
      aria-label={label}
      aria-invalid={invalid || undefined}
      value={draft ?? formatted}
      onfocus={(event) => {
        edited = false;
        draft = formatted;
        invalid = false;
        event.currentTarget.select();
      }}
      oninput={(event) => {
        draft = event.currentTarget.value;
        edited = true;
      }}
      onblur={() => {
        commit();
        draft = undefined;
        invalid = false;
      }}
      onkeydown={(event) => {
        if (event.key === "Escape") {
          event.preventDefault();
          draft = undefined;
          invalid = false;
          onerror(undefined);
          event.currentTarget.blur();
        } else if (event.key === "Enter") {
          event.preventDefault();
          if (commit()) {
            draft = undefined;
            event.currentTarget.blur();
          }
        }
      }}
      class="absolute inset-0 size-full min-w-0 appearance-none rounded-none border-0 bg-transparent p-0 text-inherit underline decoration-current/40 underline-offset-2 outline-none hover:decoration-current focus:font-bold focus:decoration-current aria-invalid:decoration-current"
    />
  </span>
{/if}
