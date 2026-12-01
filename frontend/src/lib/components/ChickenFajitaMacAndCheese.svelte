<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import PepperStrips from './BahiaStyleMoquecaPrawnStewVegetables.svelte';
  import GarlicPrep from './ChickenParmentierPrep.svelte';
  import ParsleyPrep from './ShopskaSalad.svelte';
  import ChickenBreast from './ChickenBreast.svelte';
  import ChickenPrep from './ChickenCouscousPrep.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, ease, mix, onionDie, part } from './ZucchiniKitchen.svelte';
  import Pan from './ChickenFajitaMacAndCheesePan.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const pepperEdges = [-61,-40,-24,-8,8,24,40,61];
  const pepperCenters = [99,221];
  const onionCuts = [119,132,146,159,173,184];
  const breasts = [[93,91],[227,91],[164,150]];
</script>

{#snippet worktop(meat = false)}
  <g class:poultry={meat} transform="translate(-18 -49) scale(1.11 1.36)">{@render board()}</g>
{/snippet}

{#snippet finePepper(cut:number, i:number)}
  {@const strips = `${id}-strips-${i}`}
  <g>
    <defs><g class="pepper-station" id={strips}><PepperStrips step={5} progress={part(cut,0,.53)} /></g></defs>
    {#if cut<.53}
      <use href="#{strips}" />
    {:else}
      {@const chops = 12*part(cut,.53,.98)}
      {#each pepperCenters as cx,h (cx)}
        {#each pepperEdges.slice(1) as right,c (right)}
          {@const left = pepperEdges[c]}
          {@const n = 6*h+Math.min(c,5)}
          {@const freed = ease(chops,n+.62,n+.84)}
          {@const clear = c===6 ? 0 : Math.max(0, Math.min(5-c,chops-n-1))}
          {@const clip = `${strips}-${h}-${c}`}
          <clipPath id={clip}><rect x={cx+left} y="67" width={right-left} height="115"/></clipPath>
          <g transform="translate({(c===6?3:-3)*freed-2*clear} {(c%2?3:-3)*freed}) rotate({(c%3-1)*7*freed} {cx+(left+right)/2} 124)">
            <use href="#{strips}" clip-path="url(#{clip})" />
          </g>
        {/each}
      {/each}
      {#if cut<.99}
        {@const n = Math.min(11,Math.floor(chops))}
        {@const f = chops-n}
        {@const at = (k:number) => pepperCenters[Math.floor(k/6)]+pepperEdges[k%6+1]}
        {@const y = 85+78*(part(f,.08,.65)-ease(f,.72,.90))}
        <g opacity={ease(cut,.53,.54)-ease(cut,.98,.99)}><ChefKnife transform="translate({mix(at(n),at(Math.min(11,n+1)),ease(f,.82,1))} {y}) rotate(-98) scale(.60) translate(48 22)"/></g>
      {/if}
    {/if}
  </g>
{/snippet}

{#snippet vegetables()}
  {@const t = part(p,0,.29)}
  {@render worktop()}
  <g transform="translate(77 118) scale(.88) translate(-148 -115)">
    <!-- Preserve the onion's clip-path ID when the viewer rewinds. -->
    <g class="station" display={t < .85 ? undefined : 'none'}><OnionPrep action="dice" progress={part(t,0,.85)} /></g>
    {#if t >= .85}
      {@const apart = ease(t,.85,1)}
      {#each onionCuts as x,col (x)}
        {#each [0,1,2,3,4,5] as bit (bit)}
          {@const odd = bit%2}
          {@const row = Math.floor(bit/2)}
          <g transform="translate({mix(x-15+odd*3,98+col*15.3+odd*7.2,apart)} {mix(123+row*8+(odd?7:-2),107+row*17+odd*8,apart)}) rotate({(odd?21:-14)*(1-.6*apart)}) scale({1-.18*apart})">{@render onionDie()}</g>
        {/each}
      {/each}
    {/if}
  </g>
  {#each [0,1] as i (i)}
    {@const cut = part(p,.29+i*.35,.64+i*.35)}
    <g transform="translate(190 {i?148:85}) scale(.65) translate(-145 -117)">
      {#if cut===0}<g transform="translate(145 117) scale(1.05)">{@render whole('pepper',1)}</g>
      {:else}{@render finePepper(cut,i)}{/if}
    </g>
  {/each}
{/snippet}

<g class="cooking-scene" stroke="#493c33" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render vegetables()}
  {:else if step===2}
    {@render board()}
    {#each [96,219] as x,i (x)}
      {@const t = part(p,.015+i*.48,.495+i*.48)}
      <g transform="translate({x} 131) scale(.95) translate(-157 -131)">
        {#if t===0}<g transform="translate(157 131) scale(1.82)">{@render garlic()}</g>
        {:else}<g class="station"><GarlicPrep step={8} progress={t}/></g>{/if}
      </g>
    {/each}
  {:else if step===3}<ParsleyPrep step={7} progress={p}/>
  {:else if step===4}
    {@render worktop(true)}
    {#each breasts as b,i (b)}
      {@const t = part(p,.01+i*.327,.337+i*.327)}
      <g transform="translate({b[0]} {b[1]}) scale(.83) translate(-151 -121)">
        {#if t===0}<ChickenBreast />{:else}<g class="station"><ChickenPrep step={3} progress={t}/></g>{/if}
      </g>
    {/each}
  {:else if step>=5 && step<=12}<Pan {step} progress={p} />{/if}
</g>

<style>
  /* The complete cut scenes share this work surface; keep their cut geometry and knife. */
  .station > :global(path), .station > :global(ellipse),
  .pepper-station :global(path[fill='#a6774e']), .pepper-station :global(path[fill='#dfb889']),
  .pepper-station :global(path[stroke='#be946b']), .pepper-station :global(ellipse[fill='#a37c58']) { display:none }
  .cooking-scene :global(.poultry [fill='#a6774e']) { fill:#517b84 }
  .cooking-scene :global(.poultry [fill='#dfb889']) { fill:#acd0cb }
  .cooking-scene :global(.poultry [stroke='#be946b']) { stroke:#86aea9 }
  .cooking-scene :global(.poultry [fill='#a37c58']) { fill:#60898e }
</style>
