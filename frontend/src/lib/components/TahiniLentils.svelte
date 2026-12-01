<svelte:options namespace="svg" />
<script lang="ts">
  import Dressing from './TahiniLentilsDressing.svelte';
  import RedOnion from './RadishPiePrep.svelte';
  import Garlic from './PotatoMoussakaRecipePrep.svelte';
  import Pepper from './BahiaStyleMoquecaPrawnStewVegetables.svelte';
  import Beans from './TahiniLentilsBeans.svelte';
  import Courgette from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import Kale from './SukumaWikiPrep.svelte';
  import MeasuredOil from './RiceWithMincedMeatAndBroccoli.svelte';
  import Fry from './TahiniLentilsSkillet.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}
    <Dressing {step} {progress} />
  {:else if step === 4}
    <!-- End on the diced red onion, before the second board for parsley. -->
    <g class="chopped-onion" style:--knife-opacity={1 - ease(progress, .94, .99)}>
      <RedOnion step={10} progress={.42 * progress} />
    </g>
  {:else if step === 5}
    <Garlic step={6} {progress} />
  {:else if step === 6}
    <g class="yellow-pepper"><Pepper step={5} {progress} /></g>
  {:else if step === 7}
    <Beans {progress} />
  {:else if step === 8}
    <Courgette step={6} progress={.39 + .61 * progress} />
  {:else if step === 9}
    <Kale step={3} {progress} />
  {:else if step === 10}
    <MeasuredOil step={11} {progress} />
  {:else if step >= 11 && step <= 13}
    <Fry {step} {progress} />
  {/if}
</g>

<style>
  .chopped-onion :global(g[stroke='#342d27']) { opacity: var(--knife-opacity); }
  .yellow-pepper :global(path[fill='#cf5543']) { fill: #ecc347; stroke: #ad882d; }
  .yellow-pepper :global(path[stroke='#f28b65']) { stroke: #ffdf72; }
  /* The cut walls are SVG instances; tint the instance, not the path inside its shadow tree. */
  .yellow-pepper :global(use[href$='-pepper']) { filter: sepia(1) saturate(2.8) brightness(1.22); }
  .yellow-pepper :global(path[stroke='#f3a277']) { stroke: #fff09c; }
  .yellow-pepper :global(g[style*='hue-rotate']) { filter: hue-rotate(-38deg) saturate(1.6) !important; }
</style>
