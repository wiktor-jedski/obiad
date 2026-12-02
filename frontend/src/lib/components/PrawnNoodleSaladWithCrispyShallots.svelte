<svelte:options namespace="svg" />
<script lang="ts">
  import Shallots from './PrawnNoodleSaladWithCrispyShallotsFry.svelte';
  import Prep from './PrawnNoodleSaladWithCrispyShallotsPrep.svelte';
  import Noodles from './PrawnNoodleSaladWithCrispyShallotsNoodles.svelte';
  import Salad from './PrawnNoodleSaladWithCrispyShallotsServe.svelte';
  import Garlic from './BelgianMeatballsInLiegeSyrupSaucePrep.svelte';
  import Limes from './TomKhaGaiPrep.svelte';
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  import Peanuts from './VietnameseChickenSaladPeanuts.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#483b31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 5}<Shallots {step} {progress}/>
  {:else if step === 6}<Garlic step={3} {progress}/>
  {:else if step === 7}<Limes step={6} {progress}/>
  {:else if step === 8 || step === 13 || step === 14}<Prep {step} {progress}/>
  {:else if step === 9}<RiceNoodlePrep action="soak" minutes={2} {progress}/>
  {:else if step >= 10 && step <= 12}<Noodles {step} {progress}/>
  {:else if step === 17}<g transform="translate(0 12)"><Peanuts step={15} {progress}/></g>
  {:else if step === 15 || step === 16 || step === 18}<Salad {step} {progress}/>{/if}
</g>
