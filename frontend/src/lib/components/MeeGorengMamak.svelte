<svelte:options namespace="svg" />
<script lang="ts">
  import PotatoPrep from './FishStewWithRouillePrep.svelte';
  import GarlicPrep from './ChickenMandiPrep.svelte';
  import Paste from './MeeGorengMamakPaste.svelte';
  import Cuts from './MeeGorengMamakCuts.svelte';
  import Liquids from './MeeGorengMamakLiquids.svelte';
  import Wok from './MeeGorengMamakWok.svelte';
  import Serve from './MeeGorengMamakServe.svelte';
  import { part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#483c32" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Paste {step} {progress}/>
  {:else if step===5}
    {@const peeling=progress<.43}
    <g transform={peeling?undefined:'translate(-4 4)'}>
      <PotatoPrep step={peeling?9:10} progress={peeling?part(progress,0,.43):part(progress,.43,1)}/>
    </g>
  {:else if step===6 || step===11 || step===12}<Liquids {step} {progress}/>
  {:else if step===7 || step===9 || step===10}<Cuts {step} {progress}/>
  {:else if step===8}<GarlicPrep step={5} {progress} {id}/>
  {:else if step>=13 && step<=17}<Wok {step} {progress}/>
  {:else if step===18}<Serve {progress}/>{/if}
</g>
