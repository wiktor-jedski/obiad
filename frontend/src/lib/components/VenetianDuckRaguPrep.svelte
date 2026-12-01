<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import Garlic from './FalafelPitaPrep.svelte';
  import Rosemary from './BakedChickenDrumsticksWithPotatoesHerbs.svelte';
  import { board, ease, mix, onionDie, part, spoon } from './ZucchiniKitchen.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sites=[119,132,146,159,173,184];
</script>

{#snippet dicedOnion(dx:number)}
  <g transform="translate({dx} 0)">
    {#each sites as x (x)}{#each [0,1,2,3,4,5] as j (j)}
      <g transform="translate({x-15+(j%2)*3} {123+Math.floor(j/2)*8+(j%2?7:-2)}) rotate({j%2?21:-14})">{@render onionDie()}</g>
    {/each}{/each}
  </g>
{/snippet}

{#if step===1}
  {@const first=part(p,.015,.39)}
  {@const sweep=ease(p,.405,.48)}
  {@const roll=ease(p,.43,.50)}
  {@const second=part(p,.50,.975)}
  {#if first>0 && first<1}
    <OnionPrep action="dice" progress={first}/>
  {:else if second>0 && second<1}
    <OnionPrep action="dice" progress={second}/>
  {:else}
    {@render board()}
    {#if first===0}{@render peeledOnion()}{/if}
    {#if second===1}{@render dicedOnion(0)}{/if}
  {/if}
  {#if first===1}{@render dicedOnion(76*sweep)}{/if}
  {#if second===0}<g transform="translate({-73*(1-roll)} {12*(1-roll)})">{@render peeledOnion()}</g>{/if}
  {#if p>.39 && p<.495}
    <g opacity={ease(p,.39,.405)-ease(p,.48,.495)}><ChefKnife transform="translate({99+76*sweep} 148) rotate(-83) scale(.63) translate(48 22)"/></g>
  {/if}
{:else if step===2}<Garlic step={4} progress={p}/>
{:else if step===3}
  <!-- Stripping and chopping meet at the same spot on the board. -->
  {@const blend=ease(p,.53,.58)}
  <!-- Keep both herb scenes mounted so their SVG clip IDs survive the loop. -->
  <g transform="translate(327 3) scale(-1 1)" opacity={1-blend}><Rosemary step={3} progress={part(p,0,.53)}/></g>
  <g opacity={blend}><Rosemary step={4} progress={part(p,.57,1)}/></g>
{:else if step===4}
  {@const tip=ease(p,.045,.18)}
  {@const fall=ease(p,.16,.34)}
  {@const stir=part(p,.39,.87)}
  {@const dissolve=ease(stir,.02,.94)}
  {@const swirl=Math.sin(stir*5*Math.PI)}
  {@const lift=ease(p,.30,.40)-ease(p,.86,.98)}
  <g transform="translate(153 127) scale(1.95)">{@render measuringCup(.97,`color-mix(in srgb,#bfd3d4,#d6b35c ${100*dissolve}%)`)}</g>
  <text x="146" y="156" fill="#5b5944" stroke="none" text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="10">250 ml</text>
  <g transform="translate(147 83) scale(.8)">{@render steam(0,0,p)}</g>
  {#if fall<1}<g transform="translate({130+10*tip+40*fall} {54+3*tip-30*fall}) rotate({-30*tip}) scale(.92)" opacity={1-fall}>{@render spoon()}</g>{/if}
  {#if dissolve<1}<g transform="translate({mix(130+4*tip,147,fall)+swirl*6} {mix(48+3*tip,119,fall*fall)}) rotate({-8+30*fall}) scale({1.7*(1-dissolve)})">{@render stockCube()}</g>{/if}
  {#if lift>0}<g transform="translate({155+swirl*11+23*(1-lift)} {100-45*(1-lift)+2*Math.cos(stir*5*Math.PI)}) rotate(-39) scale(.82)" opacity={lift}>{@render spoon()}</g>{/if}
  <path d="M124 92q12 4 25 1m5 -1 8 -1" fill="none" opacity={lift*.7} stroke="#f9e4a5" stroke-width="2"/>
{/if}
