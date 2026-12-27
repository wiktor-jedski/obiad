<script lang="ts">
  import { untrack } from "svelte";
  import { actionPillClass } from "../actionPill";
  import { getDictionary } from "../i18n";
  import { interfaceLanguage } from "../interfaceLanguage";
  import {
    MACRO_FIELDS,
    formatMacroFieldError,
    formatMacroGroupError,
    macroFormValuesFromQuery,
    validateMacroProfile,
    type MacroField,
    type MacroFormValues,
  } from "../macroProfile";
  import { macroFormPath, macroSubstitutionsPath } from "../route";

  let {
    search = "",
    revealErrors = false,
  }: { search?: string; revealErrors?: boolean } = $props();

  const dictionary = $derived(getDictionary($interfaceLanguage));
  const initial = untrack(() => {
    const values = macroFormValuesFromQuery(search);
    const touched: Partial<Record<MacroField, true>> = {};
    if (revealErrors) {
      for (const field of MACRO_FIELDS) touched[field] = true;
    }
    return { values, touched };
  });
  let values = $state<MacroFormValues>({ ...initial.values });
  let touched = $state<Partial<Record<MacroField, true>>>(initial.touched);
  const validation = $derived(validateMacroProfile(values));
  const groupError = $derived(
    validation.groupError !== undefined &&
      MACRO_FIELDS.some((field) => touched[field])
      ? validation.groupError
      : undefined,
  );

  function fieldLabel(field: MacroField): string {
    switch (field) {
      case "protein":
        return dictionary.proteinLabel();
      case "carbohydrate":
        return dictionary.carbohydratesLabel();
      case "fat":
        return dictionary.fatLabel();
    }
  }

  function fieldError(field: MacroField) {
    return touched[field] ? validation.fieldErrors[field] : undefined;
  }

  function errorId(field: MacroField): string {
    return `macro-${field}-error`;
  }

  function onInput(field: MacroField, event: Event): void {
    const input = event.currentTarget;
    if (!(input instanceof HTMLInputElement)) return;
    values = { ...values, [field]: input.value };
  }

  function onSubmit(event: SubmitEvent): void {
    event.preventDefault();
    touched = { protein: true, carbohydrate: true, fat: true };
    const current = validateMacroProfile(values);
    if (!current.valid || current.profile === undefined) return;
    history.replaceState(history.state, "", macroFormPath(current.profile));
    window.location.assign(macroSubstitutionsPath(current.profile));
  }
</script>

<section
  data-macro-search-page
  class="mx-auto w-full max-w-[640px] pb-12 pt-8 text-dark-text-primary"
>
  <h1 class="mb-6 text-center text-xl font-semibold">
    {dictionary.macroFormHeading()}
  </h1>
  <form data-macro-form novalidate onsubmit={onSubmit}>
    <div
      class="rounded-[28px] border border-dark-secondary/25 bg-dark-surface p-5 sm:p-7"
    >
      <div class="grid grid-cols-3 gap-x-2 gap-y-1 font-nutrition">
        {#each MACRO_FIELDS as field (field)}
          {@const error = fieldError(field)}
          <div
            data-macro-column={field}
            class="row-span-2 grid min-w-0 grid-rows-subgrid"
          >
            <label
              for={`macro-${field}`}
              class="min-w-0 text-xs wrap-anywhere text-dark-text-muted"
              >{fieldLabel(field)}</label
            >
            <div class="flex min-w-0 items-baseline gap-1 text-lg">
              <input
                id={`macro-${field}`}
                data-macro-field={field}
                aria-label={fieldLabel(field)}
                aria-invalid={error !== undefined || undefined}
                aria-describedby={error !== undefined
                  ? errorId(field)
                  : undefined}
                type="text"
                inputmode="decimal"
                autocomplete="off"
                spellcheck="false"
                value={values[field]}
                oninput={(event) => onInput(field, event)}
                onblur={() => {
                  touched = { ...touched, [field]: true };
                }}
                class="w-full min-w-0 appearance-none rounded-none border-0 bg-transparent p-0 text-inherit underline decoration-solid decoration-dark-text-muted underline-offset-2 hover:text-dark-secondary hover:decoration-dark-secondary focus:font-bold focus:text-dark-primary focus:decoration-dark-primary focus:outline-none aria-invalid:no-underline aria-invalid:inset-shadow-[0_-2px_var(--color-dark-error)]"
              />
              <span aria-hidden="true">g</span>
            </div>
          </div>
        {/each}
      </div>
    </div>
    <div class="mt-6 flex justify-center">
      <button
        data-macro-submit
        type="submit"
        disabled={!validation.valid}
        class="{actionPillClass} disabled:cursor-not-allowed disabled:opacity-50 disabled:hover:bg-transparent disabled:hover:text-dark-primary"
      >
        {dictionary.macroSubmitButtonLabel()}
      </button>
    </div>
    <div
      role="status"
      class="space-y-2 text-center text-sm text-dark-error not-empty:mt-4"
    >
      {#each MACRO_FIELDS as field (field)}
        {@const error = fieldError(field)}
        {#if error !== undefined}
          <p id={errorId(field)} data-macro-field-error={field}>
            {fieldLabel(field)}: {formatMacroFieldError(
              error,
              $interfaceLanguage,
            )}
          </p>
        {/if}
      {/each}
      {#if groupError !== undefined}
        <p data-macro-group-error>
          {formatMacroGroupError(groupError, $interfaceLanguage)}
        </p>
      {/if}
    </div>
  </form>
</section>
