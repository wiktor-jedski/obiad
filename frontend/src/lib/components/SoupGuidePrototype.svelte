<script lang="ts">
  // Throwaway: compare three visual instructions on /meals/280?variant=A|B|C.
  import { MediaQuery } from "svelte/reactivity";
  import RecipePrototypeSwitcher from "./RecipePrototypeSwitcher.svelte";
  import SoupPlayerPrototype from "./SoupPlayerPrototype.svelte";

  let { steps }: { steps: string[] } = $props();
  const initial = new URLSearchParams(location.search).get("variant");
  let variant = $state<"A" | "B" | "C">(
    initial === "B" || initial === "C" ? initial : "A",
  );
  let index = $state(0);
  let viewer: HTMLDivElement;
  const reducedMotion = new MediaQuery("prefers-reduced-motion: reduce");

  function fromList(next: number) {
    index = next;
    viewer.scrollIntoView({ block: "start", behavior: "instant" });
    viewer.focus({ preventScroll: true });
  }
</script>

<div class="mx-auto max-w-3xl pb-16">
  <div
    bind:this={viewer}
    tabindex="-1"
    role="group"
    aria-label="Recipe step viewer"
    class="scroll-mt-3 outline-none"
  >
    <p
      class="mb-3 text-center text-xl font-semibold"
      aria-label={`Step ${index + 1} of ${steps.length}`}
    >
      {index + 1}/{steps.length}
    </p>
    <SoupPlayerPrototype
      {variant}
      step={index + 1}
      caption={steps[index]}
      total={steps.length}
      reduced={reducedMotion.current}
      onstep={(next) => (index = next - 1)}
    />
  </div>
  <ol class="mt-6 border-t border-dark-secondary/30">
    {#each steps as text, i (text)}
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
<RecipePrototypeSwitcher {variant} onchange={(next) => (variant = next)} />
