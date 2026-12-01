<svelte:options namespace="svg" />
<script lang="ts">
  import { defs } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import Prep from './CoqAuVinPrep.svelte';
  import Poultry from './CoqAuVinPoultry.svelte';
  import Fry from './CoqAuVinFry.svelte';
  import Braise from './CoqAuVinBraise.svelte';
  import Sauce from './CoqAuVinSauce.svelte';
  import Serve from './CoqAuVinServe.svelte';
  import Leftovers from './CoqAuVinLeftovers.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{@render defs(id)}
<g stroke="#49392f" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===8 || step===16}<Prep {step} {progress}/>
  {:else if step===3 || step===5 || step===6}<Poultry {step} {progress} {id}/>
  {:else if step===2 || step===4 || step===7 || step===17}<Fry {step} {progress} {id}/>
  {:else if step>=9 && step<=15}<Braise {step} {progress} {id}/>
  {:else if step>=19 && step<=21}<Sauce {step} {progress}/>
  {:else if step===18 || (step>=22 && step<=24)}<Serve {step} {progress} {id}/>
  {:else if step===25 || step===26}<Leftovers {step} {progress} {id}/>{/if}
</g>
