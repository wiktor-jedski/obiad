<svelte:options namespace="svg" />
<script lang="ts">
  import Parsley from './ShopskaSalad.svelte';
  import Peel from './TunaNicoiseEggs.svelte';
  import Cuts from './ChorizoSoftBoiledEggSaladCuts.svelte';
  import Pot from './ChorizoSoftBoiledEggSaladPot.svelte';
  import Pan from './ChorizoSoftBoiledEggSaladPan.svelte';
  import Serve from './ChorizoSoftBoiledEggSaladServe.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>
<g stroke="#49392f" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {#if step<=3 || step===16}<Cuts {step} {progress}/>
  {:else if step===4}<g transform="translate(16 19) scale(.9)"><Parsley step={7} {progress}/></g>
  {:else if step>=5 && step<=9}<Pot {step} {progress}/>
  {:else if step>=10 && step<=13}<Pan {step} {progress}/>
  {:else if step===14 || step===17}<Serve {step} {progress}/>
  {:else if step===15}<Peel step={9} {progress}/>{/if}
</g>
