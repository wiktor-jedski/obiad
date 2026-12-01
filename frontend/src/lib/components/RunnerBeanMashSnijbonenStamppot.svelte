<svelte:options namespace="svg" />

<script lang="ts">
  import Beans from './RunnerBeanMashSnijbonenStamppotBeans.svelte';
  import Pot from './RunnerBeanMashSnijbonenStamppotPot.svelte';
  import Pan from './RunnerBeanMashSnijbonenStamppotPan.svelte';
  import Finish from './RunnerBeanMashSnijbonenStamppotFinish.svelte';
  import PotatoPrep from './BakedChickenDrumsticksWithPotatoesVegetables.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import ClovePrep from './ChickenParmentierPrep.svelte';
  import CheesePrep from './PastaWithMincedMeatAndSpinachPrep.svelte';
  import DiceBacon from './MolassesBakedBeansBacon.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493e31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Beans {step} {progress}/>
  {:else if step===5}
    <g transform="translate(248 87) scale(.65) translate(-160 -112)"><Pot {step} {progress}/></g>
    <g transform="translate(107 128) scale(.77) translate(-160 -118)"><PotatoPrep step={9} progress={.445*progress}/></g>
  {:else if step===6}<PotatoPrep step={10} {progress}/>
  {:else if step===4 || step===7 || step===8 || step===14 || step===15}<Pot {step} {progress}/>
  {:else if step===9}
    {@const next=ease(progress,.445,.545)}
    {@const hold=ease(progress,.95,1)}
    <g transform="translate({mix(103,65,next)+16*hold} 118) scale({mix(.72,.45,next)+.11*hold}) translate(-160 -117)"><OnionPrep action="dice" progress={part(progress,.015,.48)}/></g>
    <g transform="translate({mix(256,210,next)+25*hold} 118) scale({mix(.44,.74,next)-.14*hold}) translate(-160 -117)">
      {#if progress<.5}{@render board()}<g transform="translate(157 131) scale(1.82)">{@render garlic()}</g>
      {:else}<ClovePrep step={8} progress={part(progress,.5,.98)}/>{/if}
    </g>
  {:else if (step>=10 && step<=13) || step===20}<Pan {step} {progress}/>
  {:else if step===16}<CheesePrep step={14} {progress}/>
  {:else if step===19}<DiceBacon {progress}/>
  {:else if step===17 || step===18 || step===21}<Finish {step} {progress}/>{/if}
</g>
