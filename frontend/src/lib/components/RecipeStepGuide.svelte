<script lang="ts">
  import { scenes } from "@catalog-animations";
  import { getDictionary, type InterfaceLanguage } from "../i18n";
  import type { MealRecipe } from "../recipes";
  import RecipeAnimation from "./RecipeAnimation.svelte";

  let {
    recipe,
    language,
  }: { recipe: MealRecipe; language: InterfaceLanguage } = $props();
  const dictionary = $derived(getDictionary(language));
  const steps = $derived(recipe.steps);
  let index = $state(0);
  let viewer = $state<HTMLDivElement>();
  const step = $derived(index + 1);
  const sceneModule = $derived(scenes.get(recipe.id)?.());

  function fromList(next: number) {
    index = next;
    if (!viewer) return;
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
        {#key steps[index][language]}
          <span class="flex h-[3lh] flex-col overflow-y-auto wrap-anywhere">
            <span class="my-auto shrink-0">{steps[index][language]}</span>
          </span>
        {/key}
      </figcaption>
    </figure>
  </div>
  <ol class="mt-6 border-t border-dark-secondary/30">
    {#each steps as instruction, i (instruction)}
      <li class="border-b border-dark-secondary/20">
        <button
          type="button"
          aria-current={i === index ? "step" : undefined}
          onclick={() => fromList(i)}
          class="flex min-h-11 w-full cursor-pointer items-baseline gap-3 rounded-sm border-l-2 px-3 py-2 text-left hover:bg-dark-surface {i ===
          index
            ? 'border-dark-primary bg-dark-surface text-dark-primary'
            : 'border-transparent'}"
        >
          <span aria-hidden="true" class="min-w-[2ch] text-right">{i + 1}</span>
          <span class="wrap-anywhere">{instruction[language]}</span>
        </button>
      </li>
    {/each}
  </ol>
</div>
