<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import GarlicPrep from './BelgianMeatballsInLiegeSyrupSaucePrep.svelte';
  import BeefPrep from './BeefStewPrep.svelte';
  import CarrotSlices from './KatsuVegetables.svelte';
  import PeelRoots from './PotatoAndCarrotPancakesPrep.svelte';
  import DicePotato from './PaprikaCreamPorkStewPrep.svelte';
  import Start from './BeefPumpkinStewStart.svelte';
  import Finish from './BeefPumpkinStewFinish.svelte';
  import { soup, bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { part, ease, mix, onionDie, board } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const onionCuts=[119,132,146,159,173,184];
</script>

{#snippet measureOnion()}
  {@const lift=ease(p,.69,.79)}
  {@const gone=ease(p,.935,.99)}
  {@const rimX=mix(276,218,lift)}
  {@const rimY=mix(156,86,lift)}
  {@const angle=27*lift*Math.PI/180}
  {@const size=1-.33*lift}
  {@const cupX=227+130*(1-lift)-67*gone}
  <g display={p<.69 ? 'inline' : 'none'}>
    <OnionPrep action="dice" progress={part(p,0,.68)} />
  </g>
  {#if p>=.69}
    <g transform="translate({rimX-86*gone} {rimY-78*gone}) rotate({27*lift}) scale({size}) translate(-276 -156)" opacity={1-gone}>{@render board()}</g>
    <g transform="translate({cupX} 132) scale(1.43)">{@render measuringCup(0)}</g>
    {#each onionCuts as site,i (site)}
      {#each [0,1,2,3,4,5] as bit (bit)}
        {@const n=35-(i*6+bit)}
        {@const slide=ease(p,.785+.0022*n,.833+.0022*n)}
        {@const fall=ease(p,.832+.0022*n,.908+.0022*n)}
        {@const dx=(site-15+(bit%2)*3-276)*size*(1-slide)}
        {@const dy=(123+Math.floor(bit/2)*8+(bit%2?7:-2)-156)*size*(1-slide)}
        {@const x=mix(rimX+dx*Math.cos(angle)-dy*Math.sin(angle),cupX-19+(n%6)*7.4,fall)}
        {@const y=mix(rimY+dx*Math.sin(angle)+dy*Math.cos(angle),154-Math.floor(n/6)*9-(n%2)*1.3,fall*fall)}
        <g transform="translate({x} {y}) rotate({mix(bit%2?21:-14,(n%3-1)*17,fall)}) scale({mix(size,.87,fall)})">{@render onionDie()}</g>
      {/each}
    {/each}
    <g transform="translate({cupX} 132) scale(1.43)" fill="none" stroke="#577175" stroke-width="1.5"><path d="M8 -19 h10 M12 -9 h6 M8 0 h10 M12 9 h5" /></g>
    <text x={cupX} y="184" text-anchor="middle" stroke="none" fill="#f3e7d2" font-size="15" font-weight="600" font-family="sans-serif">1 cup</text>
  {/if}
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render measureOnion()}
  {:else if step===2}<GarlicPrep step={3} progress={p} />
  {:else if step===3}<BeefPrep step={2} progress={p} />
  {:else if step>=4 && step<=8}<Start {step} progress={p} />
  {:else if step>=9 && step<=11}<Finish {step} progress={p} />
  {:else if step===12}
    <g transform="translate(248 36) scale(.34)">{@render soup(.31,1,1)}{@render bubbling(p,.27)}{@render vapour(p,.63)}</g>
    <g transform="translate(0 11)"><PeelRoots step={1} progress={p} /></g>
  {:else if step===13}<DicePotato step={16} progress={.5+.5*p} />
  {:else if step===14}<CarrotSlices step={2} progress={p} />
  {:else if step>=15 && step<=18}<Finish {step} progress={p} />{/if}
</g>
