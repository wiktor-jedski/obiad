<svelte:options namespace="svg" />
<script lang="ts">
  import Cuts from './ChickenFriedRiceCuts.svelte';
  import Fry from './ChickenFriedRiceFry.svelte';
  import Rice from './ChickenFriedRiceWok.svelte';
  import Transfer from './ChickenFriedRiceTransfer.svelte';
  import DiceVegetables from './PoultryHeartGoulashPrep.svelte';
  import WhiskEggs from './CabbageAndMincedMeatCasseroleBake.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { grains, piece, riceBase, chicken } from './ChickenFriedRiceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet chill()}
  {@const sweep=part(p,.12,.43)}
  {@const flat=ease(p,.12,.43)}
  {@const shelf=ease(p,.48,.85)}
  <g transform="translate({310*(1-ease(p,.42,.64))} 0)">{@render fridge()}</g>
  <g transform="translate({mix(149,218,shelf)} {mix(120,132,shelf)-14*Math.sin(Math.PI*shelf)}) scale({mix(1,.398,shelf)})">
    <g transform="translate(-158 -113)">{@render tray()}</g>
    <g transform="translate({-21*(1-flat)} {-7-1*flat}) scale({.48+.65*flat} {.77+.12*flat})">{@render riceBase(0)}</g>
    {#each grains as s (s.i)}
      {@const spread=ease(p,.10+.035*(s.x/76),.44+.025*(s.x/76))}
      <g transform="translate({mix(-21+s.x*.46,s.x*1.14,spread)} {mix(-10+s.y*.92,s.y*1.06-8,spread)}) rotate({s.angle+spread*17})">{@render piece('rice',s.i,1)}</g>
    {/each}
    {#if p<.48}
      {@const contact=ease(p,.02,.12)-ease(p,.42,.48)}
      <g transform="translate({-28+109*sweep} {-6-34*(1-contact)+7*Math.sin(sweep*Math.PI)}) rotate(11) scale(.8)" opacity={1-ease(p,.43,.48)}>{@render spatula()}</g>
    {/if}
  </g>
  {#if shelf>.72}<g opacity={ease(shelf,.72,1)}>{@render timer('1–2 h',part(p,.80,.99))}</g>{/if}
{/snippet}
{#snippet seasonChicken()}
  {@const tossed=part(p,.37,.69)}
  {@const bob=Math.sin(tossed*Math.PI*2)**2}
  {@const aside=ease(p,.71,.85)}
  <g transform="translate({146+55*aside+8*Math.sin(tossed*4*Math.PI)} {120-10*bob}) rotate({7*Math.sin(tossed*4*Math.PI)})">
    {@render bowl()}
    {#each chicken as s (s.i)}
      <g transform="translate({.74*s.x+5*Math.sin(tossed*4*Math.PI+s.i)*bob} {.74*s.y-3-(15+s.i%4*3)*bob}) rotate({s.angle+32*bob}) scale(.79)">{@render piece('chicken',s.i,0)}</g>
    {/each}
    <g transform="translate(-146 -120)" opacity={1-ease(p,.37,.49)}>{@render powder(p/.38,146,117,'#fff6df',true)}</g>
  </g>
  {#if aside>0}<g opacity={aside}>{@render timer('10 min',part(p,.80,1))}</g>{/if}
{/snippet}

<g stroke="#41382d" stroke-width="2.05" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render chill()}
  {:else if step===2||step===5||step===6}<Cuts {step} progress={p}/>
  {:else if step===3}{@render seasonChicken()}
  {:else if step===4}<DiceVegetables step={4} progress={p}/>
  {:else if step===7}<WhiskEggs step={12} progress={p}/>
  {:else if step===10||step===12||step===22}<Transfer {step} progress={p}/>
  {:else if step>=8&&step<=13}<Fry {step} progress={p}/>
  {:else if step>=14&&step<=21}<Rice {step} progress={p}/>{/if}
</g>
