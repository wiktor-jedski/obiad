<svelte:options namespace="svg" />
<script lang="ts">
  import SpicedTortillaPrep from './SpicedTortillaPrep.svelte';
  import SpicedTortillaFinish from './SpicedTortillaFinish.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { seasoning } from './BeefStroganoffFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { aromatics, tomatoes, potatoes, stalks, contents, transfer, tortilla, mixingBowl } from './SpicedTortillaFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(26);
</script>

{#snippet stirring(t:number,angle:number)}
  {@const down=ease(t,0,.12)-ease(t,.86,1)}
  {#if down>0}
    <g opacity={Math.min(1,3*down)}><WoodenSpoon x={146+53*Math.cos(angle)+15*(1-down)} y={120+15*Math.sin(angle)-40*(1-down)} angle={19+11*Math.cos(angle)}/></g>
  {/if}
{/snippet}

{#snippet spice(t:number,at:number,spread:number)}
  {@const tip=ease(t,.06,.24)}
  {@const leave=ease(t,.66,.97)}
  {#if t>=0 && leave<1}
    <g transform="translate({at+38*leave} {68-47*leave}) rotate({-36*tip}) scale(.79)" opacity={1-leave}>
      {@render spoon()}
      <path d="M-12 1 Q-10 -4 -6 -5 Q-2 -10 3 -8 Q11 -8 12 -4 Q13 -1 4 2 Q-6 7 -12 1Z" fill="#ce892b" stroke="#95652d" stroke-width="1" opacity={1-ease(t,.22,.59)}/>
    </g>
  {/if}
  {#each grains as g (g.i)}
    {@const atTime=.20+g.i*.014}
    {@const fall=part(t,atTime,atTime+.17)}
    {#if t>=atTime && spread<1}
      <ellipse cx={mix(at+2*g.x,at-8+g.x*(9+44*spread),fall)} cy={mix(68+g.y,119+g.y*(3+11*spread),fall*fall)} rx={1.7+.3*(g.i%3)} ry="1.15" fill={g.i%3?'#d29532':'#aa702b'} stroke="#aa762d" stroke-width=".45" opacity={1-spread}/>
    {/if}
  {/each}
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step<=3}
    <SpicedTortillaPrep {step} progress={p}/>
  {:else if step===4}
    {@const oil=ease(p,.096,.45)}
    {@const hot=ease(p,.54,.91)}
    {@render burner(146,169,.8*ease(p,.05,.6))}
    <Skillet metalHandle/>
    <g transform="translate({19*(1-oil)} {5*(1-oil)})">{@render pistoOil(oil)}</g>
    {@render oilBottle(part(p,0,.64)*.305)}
    {#if hot>0}<path d="M{110+13*hot} 116 q12 -4 23 -4 m12 6 q9 0 17 -2" stroke="#ffedac" stroke-width="1.8" fill="none" opacity={hot}/>{/if}
  {:else if step===8}
    {@const salt=part(p,.035,.37)}
    {@const whisk=part(p,.33,.965)}
    <g transform="translate(154 125) scale(1.34 1.13)">{@render mixingBowl(ease(whisk,.12,.83),ease(salt,.18,.72),1,whisk)}</g>
    {@render seasoning(salt,123,185,124)}
    {@render beat(154,125,whisk)}
  {:else if step>=5 && step<=10}
    {@render burner(146,169,step===10?mix(.8,.33,ease(p,.02,.21)):.8)}
    <Skillet metalHandle/>
    {#if step===5}
      {@const load=part(p,0,.42)}
      {@const fry=part(p,.38,.96)}
      {@const stir=ease(fry,.095,.85)*Math.PI*2}
      {@render pistoOil(1-.24*ease(load,.31,.88))}
      <g transform="translate(146 120)">
        {#if load<1}{@render transfer(aromatics,load,-37,-59)}{:else}{@render contents(aromatics,ease(fry,.10,.9),0,stir)}{/if}
      </g>
      {@render stirring(fry,stir)}
      <g opacity={ease(fry,.05,.22)}>{@render clock(263,49,'5 min',fry)}{@render steam(141,95,p)}</g>
    {:else if step===6}
      {@const fry=part(p,.485,.96)}
      {@const blended=ease(fry,.105,.87)}
      {@const stir=blended*Math.PI*2}
      {@render pistoOil(.76)}
      <g transform="translate(146 120)">{@render contents(aromatics,1,blended,stir)}</g>
      {@render spice(p/.28,130,blended)}
      {@render spice((p-.25)/.28,161,blended)}
      {@render stirring(fry,stir)}
      <g opacity={ease(fry,.02,.18)}>{@render clock(263,49,'1 min',fry)}{@render steam(142,95,p)}</g>
    {:else if step===7}
      {@render pistoOil(.76)}
      <g transform="translate(146 120)">
        {@render contents(aromatics)}
        {#if p>=.265}
          {@const enter=ease(p,.265,.31)}
          <g transform="translate({-49*(1-enter)} {-50*(1-enter)})" opacity={enter}>{@render transfer(potatoes,part(p,.31,.675),-38,-63)}</g>
        {/if}
        {@render transfer(tomatoes,part(p,0,.342),39,-60)}
        {#if p>=.602}
          {@const enter=ease(p,.602,.645)}
          <g transform="translate({49*(1-enter)} {-50*(1-enter)})" opacity={enter}>{@render transfer(stalks,part(p,.645,.97),33,-57)}</g>
        {/if}
      </g>
    {:else if step===9}
      {@const fill=part(p,.217,.782)}
      {@const aim=ease(p,.07,.17)}
      {@const leave=ease(p,.80,.966)}
      {@const endX=mix(59,232,fill)}
      {@const lipX=endX+8}
      {@const head=part(p,.164,.217)}
      {@const tail=part(p,.746,.801)}
      {@const tilt=ease(p,.06,.18)-ease(p,.77,.9)}
      {@render pistoOil(.76*(1-fill))}
      <g transform="translate(146 120)">{@render tortilla(id,fill,0,0)}</g>
      {#if head>tail}<path d="M{lipX} 67 Q{endX} 76 {endX} 119" fill="none" stroke="#e9b64b" stroke-width="6.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
      {#if leave<1}
        <g transform="translate({lipX+16*(1-aim)+39*leave} {67-19*(1-aim)-46*leave}) rotate({-41*tilt}) scale(-.64 .52) translate(-71 0)" opacity={1-leave}>{@render mixingBowl(1,1,1-part(p,.164,.748))}</g>
      {/if}
    {:else if step===10}
      {@const setting=ease(p,.09,.925)}
      <g transform="translate(146 120)">{@render tortilla(id,1,.76*setting,0)}
        {#each [-67,-49,-27,11,37,62] as x,i (x)}
          {@const b=(p*3.1+i*.283)%1}
          <ellipse cx={x} cy={(i%2?1:-1)*21*Math.sqrt(1-(x/90)**2)} rx={.9+2.1*b} ry={.65+1.4*b} fill="#ffe6a3" stroke="#d5a555" stroke-width=".8" opacity={Math.sin(Math.PI*b)*(.24+.63*setting)}/>
        {/each}
      </g>
      <g opacity={ease(p,.045,.18)}><g class="time-range">{@render clock(255,48,'8–10 min',setting)}</g>{@render steam(144,94,p)}</g>
    {/if}
  {:else if step>=11 && step<=13}
    <SpicedTortillaFinish {step} progress={p}/>
  {/if}
</g>

<style>
  .time-range :global(rect) { width: 82px; }
  .time-range :global(text) { text-anchor: start; transform: translateX(-11px); }
</style>
