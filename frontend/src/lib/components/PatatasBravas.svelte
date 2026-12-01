<svelte:options namespace="svg" />
<script lang="ts">
  import Alliums from './ChickenTortillaAlliums.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import FryOnion from './ChiliConCarne.svelte';
  import Preheat from './ChickpeaFajitas.svelte';
  import DicePotato from './PotatoMoussakaRecipePrep.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { part, ease } from './ZucchiniKitchen.svelte';
  import Sauce from './PatatasBravasSauce.svelte';
  import Potatoes from './PatatasBravasPotatoes.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const droplets = [[98,91],[119,87],[159,97],[184,96],[80,114],[115,116],[146,119],[173,129],[93,135],[120,146],[161,146],[180,143]];
</script>

<g fill="none" stroke="#493c31" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const move=ease(p,.50,.66)}
    <g transform="translate(160 {120-69*move}) scale({.99-.20*move}) translate(-160 -120)">
      <Alliums progress={.4+.6*part(p,0,.56)}/>
    </g>
    <g opacity={ease(p,.57,.65)} transform="translate(160 143) scale(.79) translate(-160 -120)">
      <Parsley step={7} progress={part(p,.65,.985)}/>
    </g>
  {:else if step===2}
    <FryOnion step={2} progress={p}/>
    {#if p>.53}<g opacity={ease(p,.53,.62)}>{@render clock(263,173,'5 min',part(p,.58,.96))}</g>{/if}
  {:else if step>=3 && step<=6}
    <Sauce {step} progress={p}/>
  {:else if step===7}
    <Preheat step={1} progress={p}/>
  {:else if step===8 || step===9}
    <g transform="translate(6.4 27) scale(.96)">
    <DicePotato step={3} progress={step===8?p:1}/>
    {#if step===9}
      {@const sweep=ease(p,.41,.58)}
      {@const press=ease(p,.06,.24)-ease(p,.32,.44)+ease(p,.57,.73)-ease(p,.78,.94)}
      {@const wet=.50*ease(p,.21,.32)+.50*ease(p,.70,.79)}
      {#each droplets as d,i (d)}
        {@const dry=ease(p,d[0]<135?.21:.7,d[0]<135?.32:.79)}
        <g transform="translate({d[0]} {d[1]}) rotate({(i%3-1)*23})" opacity={1-dry}><path d="M0 -3.2 Q-4 .9 -1.7 2.2 Q2.6 3.8 2.3 1Z" fill="#b7d9de" stroke="#76a5b0" stroke-width=".85"/></g>
      {/each}
      <g transform="translate({98+61*sweep+65*ease(p,.82,.98)} {62+58*press-20*ease(p,.81,.97)}) rotate({-5+9*sweep}) scale(1.02 {1.55+.53*press})">{@render paper(wet)}</g>
    {/if}
    </g>
  {:else if step>=10 && step<=14}
    <Potatoes {step} progress={p}/>
  {/if}
</g>
