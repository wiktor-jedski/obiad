<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Prep from './BraisedBeefChilliPrep.svelte';
  import Sear from './BraisedBeefChilliSear.svelte';
  import Hob from './BraisedBeefChilliHob.svelte';
  import Braise from './BraisedBeefChilliBraise.svelte';
  import Serve from './BraisedBeefChilliServe.svelte';
  import { ease } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#493a30" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="120°C" heat={ease(progress,.04,.90)}/>
  {:else if step===2 || step===3}<Prep {step} {progress}/>
  {:else if step===4 || step===5}<Sear {step} {progress}/>
  {:else if step>=6 && step<=10}<Hob {step} {progress}/>
  {:else if step>=11 && step<=14}<Braise {step} {progress}/>
  {:else if step===15}<Serve {progress}/>{/if}
</g>
