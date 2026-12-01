<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PoultryHeartGoulashPrep.svelte';
  import Hob from './PoultryHeartGoulashHob.svelte';
  import { slurryBowl } from './PoultryHeartGoulashFood.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import ShopskaSalad from './ShopskaSalad.svelte';
  import { pot, lid } from './OssobucoFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const crumbs = [-9,-6,-2,2,5,8,11];
</script>

{#snippet flourWater()}
  {@const load = ease(p,.20,.34)}
  {@const tip = ease(p,.08,.19)-ease(p,.36,.45)}
  {@const stir = part(p,.45,.90)}
  {@const turn = stir*6*Math.PI}
  {@const smooth = ease(p,.48,.88)}
  <ellipse cx="154" cy="173" rx="62" ry="6" fill="#d5c6ad" stroke="none" />
  <g transform="translate(154 119) scale(1.09 1.02)">{@render slurryBowl(1,smooth)}</g>
  {#each crumbs as x,i (x)}
    {@const fall = ease(p,.19+.012*i,.28+.012*i)}
    {@const dissolve = ease(p,.47+.036*i,.64+.036*i)}
    {#if fall>0 && dissolve<1}<g transform="translate({mix(129,152+x*2,fall)+4*dissolve} {mix(79,119-2*Math.cos(i),fall*fall)}) scale({Math.sqrt(1-dissolve)})">
      <path d="M-6 2 q-3 -3 1 -5 q3 -4 5 -1 q5 -.8 6 4 q-4 3 -12 2Z" fill="#fff7de" stroke="#cabb9c" stroke-width="1.1" />
    </g>{/if}
  {/each}
  {#if p<.45}<g transform="translate({121-34*ease(p,.34,.45)} {77-12*ease(p,.34,.45)}) rotate({42*tip}) scale(.98)" opacity={1-ease(p,.34,.45)}>
    {@render spoon()}
    {#if load<1}<g transform="scale({Math.sqrt(1-load)})"><path d="M-12 1 q0 -4 4 -5 q3 -4 6 -3 q4 -4 8 -.3 q5 -.3 7 3 q-10 7 -25 5.3Z" fill="#fff7df" stroke="#beae93" stroke-width="1.3" /></g>{/if}
  </g>{/if}
  {#if p>.38}
    {@const down = ease(p,.38,.45)-ease(p,.91,.98)}
    <path d="M109 119 Q119 126 154 126 Q187 126 196 119 Q203 113 172 114 C153 113 144 116 147 119 Q151 122 163 120" fill="none" stroke="#c5b99d" stroke-width="1.7" pathLength="1" stroke-dasharray="{smooth} 2" opacity={.75*ease(p,.47,.9)} />
    <g transform="translate({161+27*Math.sin(turn)+30*(1-down)} {85+34*down+3*Math.sin(turn*2)}) rotate({24+11*Math.sin(turn)})" opacity={ease(p,.38,.42)-ease(p,.94,.99)}><BalloonWhisk /></g>
  {/if}
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}<Prep {step} progress={p} />
  {:else if step===10}
    <g transform="translate(191 -3) scale(.41)">{@render burner(160,172,.38)}{@render pot()}
      <g transform="translate(160 93)">{@render lid()}</g>{@render steam(224,83,p)}
    </g>
    <g transform="translate(-5 30) scale(.88)"><ShopskaSalad step={7} progress={p} /></g>
  {:else if step===12}{@render flourWater()}
  {:else if (step>=5 && step<=9) || step===11 || (step>=13 && step<=15)}<Hob {step} progress={p} />{/if}
</g>
