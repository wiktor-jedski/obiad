<svelte:options namespace="svg" />
<script lang="ts">
  import Bechamel from './CannelloniWithPumpkinAndBechamelSauce.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { mustard } from './FlemishHutsepotFood.svelte';
  import { vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { cream } from './VeganLasagnaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const rounds=$derived(3*part(p,.035,.87));
  const n=$derived(Math.min(2,Math.floor(rounds)));
  const pulse=$derived(rounds-n);
  const tilt=$derived(ease(pulse,.03,.20)-ease(pulse,.66,.85));
  const flow=$derived(ease(pulse,.19,.25)-ease(pulse,.60,.69));
  const milk=$derived(step===10?(n+ease(pulse,.24,.68))/3:1);
  const smooth=$derived(step===11?ease(p,.52,.93):0);
</script>

{#if step===10}<Bechamel step={14} progress={1}/>
{:else}{@render burner(160,182,.68)}{@render pan(160,113,'#756d60')}{/if}
{#if milk>0}
  <g transform="translate({mix(177,160,milk)} 113) scale({Math.sqrt(milk)})">
    <ellipse rx="80.6" ry="18.4" fill={cream} stroke="#c8ae7e" stroke-width="1"/>
    <ellipse rx="80.6" ry="18.4" fill="#ebdbb3" opacity={smooth*.77} stroke="none"/>
    <path d="M-65 -4q11 -5 28 -6m57 23q19 -1 29 -6" stroke="#fffae7" fill="none" stroke-width="2.2"/>
  </g>
{/if}
{#if step===10}
  {@const leave=ease(p,.85,.96)}
  {@const whisk=part(p,.04,.94)}
  {@const theta=whisk*6*Math.PI}
  {@const dip=ease(p,.01,.09)-ease(p,.9,.98)}
  {#if milk>0 && milk<1}
    <g transform="translate(160 113) scale({Math.sqrt(milk)})" opacity={.88*(1-milk)}>
      <path d="M-59 2Q-53 -11 -28 -6T16 -4Q37 -11 48 -5M-29 9Q-14 3 -2 6T38 4" fill="none" stroke="#c99e63" stroke-width="3.2"/>
    </g>
  {/if}
  {#if leave<1}
    {@render stream(184,59,177,113,'#fbf5dc',4.4,flow)}
    <g transform="translate({184+65*leave} {59-30*leave}) rotate({-64*tilt}) scale(.94) translate(27 25)" opacity={1-leave}>{@render measuringCup(1-milk,'#f9f1d8')}</g>
  {/if}
  <g transform="translate({151+39*Math.cos(theta)} {111+10*Math.sin(theta)-24*(1-dip)}) rotate({-18+17*Math.sin(theta)})" opacity={Math.min(1,dip*4)}><BalloonWhisk/></g>
{:else if step===11}
  {#if p<.58}<g transform="translate(264 65) scale(.74)" opacity={1-ease(p,.48,.58)}>{@render vinegarFlask()}</g>{/if}
  {#each [0,1,2] as i (i)}
    {@const start=i*.153}
    {@const t=part(p,start,start+.18)}
    {@const bring=ease(t,0,.32)}
    {@const tip=ease(t,.28,.48)}
    {@const fall=ease(t,.47,.71)}
    {@const leave=ease(t,.72,.99)}
    {@const x=151+i*12}
    {@const y=65}
    {@const size=i===1?.59:.84}
    {#if (i===0 || t>0) && t<1}
      <g transform="translate({x+32*(1-bring)+36*leave} {y-17*(1-bring)-19*leave}) rotate({-30*tip}) scale(.86)" opacity={1-leave}>
        {@render spoon()}
        {#if i===2}<ellipse rx={10*(1-fall)} ry={4*(1-fall)} fill="#d3d9b2" stroke="#9ba88f" stroke-width="1"/>{/if}
      </g>
    {/if}
    {#if i===2}
      {#if fall>0 && fall<1}{@render stream(x-7,y+2,x-6,113,'#cbd6b6',2.8,Math.sin(Math.PI*fall))}{/if}
      {#if t>.53}<ellipse cx={x-6} cy="113" rx={10*fall} ry={2.2*fall} stroke="#bec3a6" fill="none" opacity={1-smooth}/>{/if}
    {:else if (i===0 || t>0) && smooth<1}
      <g transform="translate({x+32*(1-bring)-6*fall+13*smooth} {mix(y-17*(1-bring)-2,113,fall*fall)}) scale({size*(1-smooth)} {size*(1-smooth)})">{@render mustard()}</g>
    {/if}
  {/each}
  {@const theta=part(p,.48,.94)*4*Math.PI}
  {@const dip=ease(p,.43,.51)-ease(p,.93,1)}
  {#if p>.52}<g opacity={Math.sin(Math.PI*smooth)}><path d="M119 114q19 -8 38 -3t36 -2m-55 10q18 4 35 -1" stroke="#cfb36d" fill="none" stroke-width="2.6"/></g>{/if}
  {@render bubbles(p,160,113,72,12,.24+.26*smooth)}
  <g transform="translate(151 96)">{@render steam(p,.27+.38*smooth)}</g>
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+46*Math.cos(theta)} y={113+10*Math.sin(theta)-30*(1-dip)} angle={26+17*Math.sin(theta)}/></g>{/if}
{/if}
