<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { board, part } from './ZucchiniKitchen.svelte';
  import Casserole from './TunisianLambSoupCasserole.svelte';
  import Broth from './TunisianLambSoupBroth.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493c33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <g transform="translate(-16 27) scale(.75)">
      {#if progress<.44}{@render board()}{@render peeledOnion()}
      {:else}<OnionPrep action="dice" progress={part(progress,.44,.97)}/>{/if}
    </g>
    <g transform="translate(149 15) scale(.66)">
      <GarlicPress step={8} progress={part(progress,0,.44)}/>
    </g>
  {:else if step>=2 && step<=6}<Casserole {step} {progress}/>
  {:else if step>=7 && step<=9}<Broth {step} {progress}/>{/if}
</g>
