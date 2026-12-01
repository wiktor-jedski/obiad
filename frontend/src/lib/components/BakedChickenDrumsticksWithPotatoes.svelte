<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { defs, bigBowl, legs, drumstick } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import Herbs from './BakedChickenDrumsticksWithPotatoesHerbs.svelte';
  import Marinade from './BakedChickenDrumsticksWithPotatoesMarinade.svelte';
  import Vegetables from './BakedChickenDrumsticksWithPotatoesVegetables.svelte';
  import Roast from './BakedChickenDrumsticksWithPotatoesRoast.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet looseSkin()}
  <path d="M-34 12 Q-24 19 -16 18 Q-10 18 -5 16 L-7 23 Q-11 27 -17 25 Q-19 30 -25 26 Q-29 31 -34 26 Q-38 25 -37 20Z" fill="#ebc9a6" stroke="#b78d72" stroke-width="1.3"/>
  <path d="M-34 21 q3 -4 5 0 q4 -4 7 0 q4 -3 6 -1" fill="none" stroke="#f9e3bf" stroke-width="3"/>
{/snippet}
{#snippet trim()}
  {@const t=3*part(progress,.02,.925)}
  {@const settle=ease(progress,.925,1)}
  {@const cx=mix(233,160,settle)}
  {@const cy=mix(118,119,settle)}
  {@const bs=mix(.75,1,settle)}
  <g class="poultry-board" transform="translate({74-194*settle} 110) scale(.5 1.59) translate(-160 -125)">{@render board()}</g>
  <g transform="translate({cx} {cy}) scale({bs}) translate(-160 -119)">{@render bigBowl(0)}</g>
  {#each legs as leg,i (leg)}
    {@const f=t-i}
    {@const cut=ease(f,.09,.38)}
    {@const edge=-39+36*cut}
    {@const peel=ease(f,.38,.53)}
    {@const lift=ease(f,.58,.86)}
    {@const grab=ease(f,.48,.58)-ease(f,.86,.97)}
    {@const sx=81+i*2}
    {@const sy=64+i*43}
    {@const x=mix(sx,cx+(leg.bx-160)*bs,lift)}
    {@const y=mix(sy,cy+(leg.by-119)*bs,lift)-29*Math.sin(Math.PI*lift)}
    {@const size=mix(.85,.76*bs,lift)}
    <g transform="translate({x} {y}) rotate({mix(-6,leg.ba,lift)}) scale({size})">
      {@render drumstick(id)}
      {#if cut<1}
        <clipPath id="{id}-attached{i}"><rect x={edge} y="9" width="40" height="25"/></clipPath>
        <g clip-path="url(#{id}-attached{i})">{@render looseSkin()}</g>
      {/if}
    </g>
    {#if cut>0 && settle<1}
      <clipPath id="{id}-trim{i}"><rect x="-40" y="9" width={edge+40} height="25"/></clipPath>
      <g transform="translate({sx-30*peel-194*settle} {sy+6*cut+4*peel}) rotate({-6-14*peel}) scale(.85)"><g clip-path="url(#{id}-trim{i})">{@render looseSkin()}</g></g>
    {/if}
    {#if f>=0 && f<.5}
      <g transform="translate({sx} {sy}) rotate(-6) scale(.85)" opacity={1-ease(f,.38,.49)}><ChefKnife transform="translate({edge} {12+6*Math.sin(Math.PI*cut)-24*(1-ease(f,0,.09))-16*peel}) scale(-.64 .64) translate(48 22)"/></g>
    {/if}
    {#if f>.48 && f<.98}<g transform="translate({x-9} {y-16*(1-grab)}) scale(.63)" opacity={Math.min(1,grab*5)}>{@render tongs(1-grab)}</g>{/if}
  {/each}
{/snippet}

<g stroke="#57483b" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {@render defs(id)}
  {#if step===1}{@render trim()}
  {:else if step>=2 && step<=4}<Herbs {step} {progress}/>
  {:else if step>=5 && step<=8}<Marinade {step} {progress} {id}/>
  {:else if step>=9 && step<=11}<Vegetables {step} {progress}/>
  {:else if step===12}<KitchenOven setting="200°C" heat={ease(progress,.04,.94)}/>
  {:else if step>=13 && step<=16}<Roast {step} {progress} {id}/>
  {/if}
</g>

<style>
  .poultry-board :global([fill='#dfb889']) { fill: #df9d95 }
  .poultry-board :global([fill='#a6774e']) { fill: #a36361 }
</style>
