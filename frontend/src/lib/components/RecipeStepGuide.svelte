<script lang="ts">
  import type { Messages } from "../i18n";
  import type { MealRecipe } from "../recipes";
  import RecipeAnimation from "./RecipeAnimation.svelte";
  import PierogiRuskie from "./PierogiRuskie.svelte";
  import Carbonara from "./Carbonara.svelte";
  import BreadOmelette from "./BreadOmelette.svelte";
  import PotatoSalad from "./PotatoSalad.svelte";
  import ChickenCouscous from "./ChickenCouscous.svelte";
  import Risotto from "./Risotto.svelte";
  import ZucchiniPancakes from "./ZucchiniPancakes.svelte";
  import StuffedPeppers from "./StuffedPeppers.svelte";
  import PadThai from "./PadThai.svelte";
  import SalmonAndNoodleParcels from "./SalmonAndNoodleParcels.svelte";
  import PistoEggs from "./PistoEggs.svelte";
  import PistoVegetables from "./PistoVegetables.svelte";
  import SoupPrep from "./SoupPrep.svelte";
  import SoupPot from "./SoupPot.svelte";
  import SoupFinish from "./SoupFinish.svelte";

  let { recipe, dictionary }: { recipe: MealRecipe; dictionary: Messages } =
    $props();
  const steps = $derived(recipe.steps);
  let index = $state(0);
  let viewer: HTMLDivElement;
  const step = $derived(index + 1);
  const Scene = $derived.by(() => {
    if (recipe.id === 1 && step <= 21) return PierogiRuskie;
    if (recipe.id === 15 && step <= 12) return Carbonara;
    if (recipe.id === 318 && step <= 7) return BreadOmelette;
    if (recipe.id === 369 && step <= 12) return PotatoSalad;
    if (recipe.id === 371 && step <= 13) return ChickenCouscous;
    if (recipe.id === 13 && step <= 15) return Risotto;
    if (recipe.id === 76 && step <= 25) return ZucchiniPancakes;
    if (recipe.id === 367 && step <= 20) return StuffedPeppers;
    if (recipe.id === 414 && step <= 15) return PadThai;
    if (recipe.id === 480 && step <= 14) return SalmonAndNoodleParcels;
    if (recipe.id === 399) {
      if (step <= 13) return PistoVegetables;
      if (step <= 18) return PistoEggs;
      return;
    }
    if (recipe.id !== 280) return;
    if (step <= 3) return SoupPrep;
    if (step <= 10) return SoupPot;
    if (step <= 17) return SoupFinish;
  });

  function fromList(next: number) {
    index = next;
    viewer.scrollIntoView({ block: "start", behavior: "instant" });
    viewer.focus({ preventScroll: true });
  }
</script>

<div class="mx-auto max-w-3xl">
  <div
    bind:this={viewer}
    tabindex="-1"
    role="group"
    aria-label={dictionary.stepPosition(step, steps.length)}
    class="scroll-mt-3 outline-none"
  >
    <p class="mb-3 text-center text-xl font-semibold">
      {index + 1}/{steps.length}
    </p>
    <figure>
      <div
        class="relative isolate rounded-xl border-2 border-dark-secondary/60 bg-[#303236] text-dark-text-primary"
      >
        <div
          class="mx-auto flex min-h-44 max-w-2xl items-center justify-center px-10 py-3 text-center sm:min-h-64"
        >
          {#if Scene}
            {#key step}<RecipeAnimation {Scene} {step} {dictionary} />{/key}
          {:else}
            <span>{dictionary.animationUnavailable()}</span>
          {/if}
        </div>
        {#if index > 0}
          <button
            type="button"
            aria-label={dictionary.previousStep()}
            onclick={() => index--}
            class="absolute top-1/2 left-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
            >‹</button
          >
        {/if}
        {#if step < steps.length}
          <button
            type="button"
            aria-label={dictionary.nextStep()}
            onclick={() => index++}
            class="absolute top-1/2 right-0.5 size-10 -translate-y-1/2 cursor-pointer rounded-full text-2xl font-bold hover:bg-white/10"
            >›</button
          >
        {/if}
      </div>
      <figcaption
        aria-live="polite"
        class="mx-auto mt-3 max-w-prose text-center text-lg font-semibold"
      >
        {steps[index]}
      </figcaption>
    </figure>
  </div>
  <ol class="mt-6 border-t border-dark-secondary/30">
    {#each steps as text, i}
      <li class="border-b border-dark-secondary/20">
        <button
          type="button"
          aria-current={i === index ? "step" : undefined}
          onclick={() => fromList(i)}
          class="flex min-h-11 w-full cursor-pointer items-baseline gap-3 rounded-sm border-l-2 px-3 py-2 text-left hover:bg-dark-surface {i ===
          index
            ? 'border-dark-primary bg-dark-surface font-bold text-dark-primary'
            : 'border-transparent'}"
        >
          <span aria-hidden="true" class="min-w-[2ch] text-right">{i + 1}</span
          >{text}
        </button>
      </li>
    {/each}
  </ol>
</div>
