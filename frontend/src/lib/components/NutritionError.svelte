<script lang="ts">
  import type { InterfaceLanguage } from "../i18n";
  import {
    formatNutritionError,
    type NutritionEditError,
  } from "../nutritionEditing";

  let {
    error,
    language,
  }: {
    error: NutritionEditError | undefined;
    language: InterfaceLanguage;
  } = $props();
</script>

<div class="py-2 text-sm text-dark-error">
  <div class="h-[3lh] overflow-y-auto sm:h-[2lh] md:h-[1lh]">
    {#if error}
      <p id="nutrition-edit-error" data-validation-error role="status">
        {formatNutritionError(error, language)}
      </p>
    {/if}
  </div>
</div>
