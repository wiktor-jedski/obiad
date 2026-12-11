<script lang="ts">
  import { actionPillClass } from "../actionPill";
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
  class={actionPillClass}
>
  {dictionary.feelingLuckyButtonLabel()}
</button>
