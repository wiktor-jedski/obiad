<script lang="ts">
  import { getDictionary } from "../i18n";
  import { interfaceLanguage } from "../interfaceLanguage";
  import { selectRandomMealId } from "../feelingLucky";
  import { mealPath } from "../route";

  const dictionary = $derived(getDictionary($interfaceLanguage));

  /** Opens one random catalog meal page without a request. */
  function openRandomMeal(): void {
    window.location.assign(mealPath(selectRandomMealId()));
  }
</script>

<button
  type="button"
  data-feeling-lucky
  onclick={openRandomMeal}
  class="inline-flex min-h-11 cursor-pointer items-center rounded-full border border-dark-primary px-6 text-base font-semibold text-dark-primary transition-colors duration-200 hover:bg-dark-primary hover:text-dark-text-on-bright focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-dark-primary"
>
  {dictionary.feelingLuckyButtonLabel()}
</button>
