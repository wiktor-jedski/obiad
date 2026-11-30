<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './GyrosWithPastaAndVegetablesPrep.svelte';
  import Carrots from './GyrosWithPastaAndVegetablesCarrots.svelte';
  import Pan from './GyrosWithPastaAndVegetablesPan.svelte';
  import { definitions } from './GyrosWithPastaAndVegetablesFood.svelte';
  import BroccoliPrep from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import Pasta from './PastaWithMincedMeatAndSpinachPasta.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step>=1 && step<=4}<Prep {step} {progress} {id} />
  {:else if step===5}
    {@const move=ease(progress,.25,.30)}
    {#if move<1}<g opacity={1-move}><BroccoliPrep step={1} progress={part(progress,0,.255)} /></g>{/if}
    {#if move>0}<g opacity={move}><BroccoliPrep step={2} progress={part(progress,.29,.985)} /></g>{/if}
  {:else if step===6}<Carrots {progress} />
  {:else if step===7}
    {@const salt=part(progress,.01,.23)}
    <Pasta step={11} progress={part(progress,.225,.985)} />
    {#if salt>0 && salt<1}<g opacity={ease(salt,0,.1)-ease(salt,.84,1)}>{@render shaker(190,false,salt)}</g>{/if}
    {#each [0,1,2,3,4,5,6,7,8,9] as i (i)}
      {@const fall=part(salt,.1+.044*i,.40+.044*i)}
      {#if fall>0 && fall<1}<ellipse cx={mix(190+3*Math.sin(i),184+14*Math.cos(i),fall)} cy={62+54*fall*fall} rx="1.5" ry="1.2" fill="#fff9e6" stroke="none" />{/if}
    {/each}
  {:else if step===8}<Pasta step={12} {progress} />
  {:else if step>=9 && step<=16}<Pan {step} {progress} {id} />{/if}
</g>
