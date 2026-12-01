<svelte:options namespace="svg" />

<script lang="ts">
  import Broccoli from './PastaWithPorkAndBroccoliInMushroomSauceBroccoli.svelte';
  import Pan from './PastaWithPorkAndBroccoliInMushroomSaucePan.svelte';
  import Serving from './PastaWithPorkAndBroccoliInMushroomSauceServing.svelte';
  import PorkPrep from './PaprikaCreamPorkStewPrep.svelte';
  import PorkFry from './PaprikaCreamPorkStew.svelte';
  import Onion from './MushroomCroquettePrep.svelte';
  import Mushrooms from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import Pasta from './PastaWithMincedMeatAndSpinachPasta.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#493e33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 3}<Broccoli {step} {progress} />
  {:else if step === 4}<PorkPrep step={11} progress={.28 + .72 * progress} />
  {:else if step === 5}<PorkFry step={13} {progress} />
  {:else if step === 6 || (step >= 9 && step <= 14)}<Pan {step} {progress} />
  {:else if step === 7}<Onion step={1} {progress} />
  {:else if step === 8}<Mushrooms step={1} {progress} />
  {:else if step === 15 || step === 16}<Pasta step={step - 4} {progress} />
  {:else if step === 17 || step === 18}<Serving {step} {progress} />{/if}
</g>
