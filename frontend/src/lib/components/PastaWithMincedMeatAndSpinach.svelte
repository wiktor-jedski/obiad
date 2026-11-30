<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { bowl, ease } from './ZucchiniKitchen.svelte';
  import Prep from './PastaWithMincedMeatAndSpinachPrep.svelte';
  import Pasta from './PastaWithMincedMeatAndSpinachPasta.svelte';
  import Pan from './PastaWithMincedMeatAndSpinachPan.svelte';
  let { step, progress }: { step:number; progress:number }=$props();
</script>

{#snippet pressThree()}
  {@const loads=3*progress}
  <!-- The press scene handles two loads. Run its first stroke once more; during
       that stroke the spare clove moves to the vacated loading position. -->
  <GarlicPress step={8} progress={(loads<1 ? loads : loads-1)/2} />
  {#if loads<1}
    {@const move=ease(loads,.48,.95)}
    <g transform="translate({35+56*move} {55-22*Math.sin(move*Math.PI)}) rotate({-14-19*(1-move)}) scale(.52)">{@render garlic()}</g>
  {/if}
  <!-- Keep one receiving bowl with all three deposits as the press reloads. -->
  <g transform="translate(145 140) scale(.97 .88)">{@render bowl()}</g>
  {#each [0,1,2] as i (i)}
    {@const amount=ease(loads-i,.58,.76)}
    {#if amount>0}<g transform="translate({133+12*i} 138) scale({.88*amount})">{@render garlicMash()}</g>{/if}
  {/each}
{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2}<g transform="translate(-12 0)"><OnionPrep action={step===1 ? 'peel' : 'dice'} {progress} /></g>
  {:else if (step>=3 && step<=5) || step===14}<Prep {step} {progress} />
  {:else if step===6}{@render pressThree()}
  {:else if step===11 || step===12}<Pasta {step} {progress} />
  {:else if (step>=7 && step<=10) || step===13 || (step>=15 && step<=17)}<Pan {step} {progress} />{/if}
</g>
