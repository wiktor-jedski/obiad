<script module lang="ts">
  import type { Component } from "svelte";

  type SceneRange = readonly [
    lastStep: number,
    load: () => Promise<{
      default: Component<{ step: number; progress: number }>;
    }>,
  ];

  // Alternate catalogs can assign the same meal ID to a different recipe.
  const scenes: Record<string, readonly SceneRange[]> = {
    "https://en.wikibooks.org/wiki/Cookbook:Pork_Gyoza": [
      [11, () => import("./PorkGyoza.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Rice_and_Lentils_(Mejadra)": [
      [13, () => import("./Mejadra.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Risotto_(Basic)": [
      [15, () => import("./Risotto.svelte")],
    ],
    "https://en.wikibooks.org/wiki/Cookbook:Spaghetti_alla_Carbonara": [
      [12, () => import("./Carbonara.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/186-placki-z-cukinii": [
      [25, () => import("./ZucchiniPancakes.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/469-frittata-z-bobem": [
      [14, () => import("./FavaFrittata.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/470-ratatouille": [
      [18, () => import("./Ratatouille.svelte")],
    ],
    "https://kuchnia-domowa.pl/dania-glowne/481-pierogi-ruskie": [
      [21, () => import("./PierogiRuskie.svelte")],
    ],
    "https://www.themealdb.com/meal/52773": [
      [7, () => import("./TeriyakiSalmon.svelte")],
    ],
    "https://www.themealdb.com/meal/52780": [
      [15, () => import("./ChickenGratin.svelte")],
    ],
    "https://www.themealdb.com/meal/52797": [
      [12, () => import("./PotatoSalad.svelte")],
    ],
    "https://www.themealdb.com/meal/52820": [
      [22, () => import("./KatsuChicken.svelte")],
    ],
    "https://www.themealdb.com/meal/52850": [
      [13, () => import("./ChickenCouscous.svelte")],
    ],
    "https://www.themealdb.com/meal/53059": [
      [3, () => import("./SoupPrep.svelte")],
      [10, () => import("./SoupPot.svelte")],
      [17, () => import("./SoupFinish.svelte")],
    ],
    "https://www.themealdb.com/meal/53067": [
      [20, () => import("./StuffedPeppers.svelte")],
    ],
    "https://www.themealdb.com/meal/53076": [
      [7, () => import("./BreadOmelette.svelte")],
    ],
    "https://www.themealdb.com/meal/53091": [
      [12, () => import("./FalafelPita.svelte")],
    ],
    "https://www.themealdb.com/meal/53160": [
      [13, () => import("./PistoVegetables.svelte")],
      [18, () => import("./PistoEggs.svelte")],
    ],
    "https://www.themealdb.com/meal/53191": [
      [15, () => import("./PadThai.svelte")],
    ],
    "https://www.themealdb.com/meal/53248": [
      [14, () => import("./SalmonAndNoodleParcels.svelte")],
    ],
  };
</script>

<script lang="ts">
  import type { Messages } from "../i18n";
  import type { MealRecipe } from "../recipes";
  import RecipeAnimation from "./RecipeAnimation.svelte";

  let { recipe, dictionary }: { recipe: MealRecipe; dictionary: Messages } =
    $props();
  const steps = $derived(recipe.steps);
  let index = $state(0);
  let viewer: HTMLDivElement;
  const step = $derived(index + 1);
  const loadScene = $derived(
    scenes[recipe.source]?.find(([last]) => step <= last)?.[1],
  );
  const sceneModule = $derived(loadScene?.());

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
          {#if sceneModule}
            {#await sceneModule then { default: Scene }}
              {#key step}<RecipeAnimation {Scene} {step} {dictionary} />{/key}
            {:catch}
              <span>{dictionary.animationUnavailable()}</span>
            {/await}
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
