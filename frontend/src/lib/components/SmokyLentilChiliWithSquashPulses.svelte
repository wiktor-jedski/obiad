<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { cashew } from './LambBiryaniFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { tap, drips, seed, pile, liquid, lentils, rangeClock } from './KoshariFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { nuts } from './SmokyLentilChiliWithSquashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bubbles=lentils.slice(0,14);
</script>

{#snippet soak()}
  {@const tilt=ease(p,.025,.165)-ease(p,.49,.61)}
  {@const fill=ease(p,.16,.50)}
  {@const out=ease(p,.53,.69)}
  {@const soaking=ease(p,.62,.97)}
  <g transform="translate(143 127) scale(1.17 1.03)">{@render bowl()}
    {#each nuts as n (n.i)}<g transform="translate({54*n.x} {9*n.y-1}) rotate({n.angle*2.7}) scale({.59+.10*soaking})">{@render cashew(0)}</g>{/each}
    {@render liquid(0,0,64,14,fill*.92)}
  </g>
  {#if out<1}<g transform="translate({169+92*out} {63-49*out}) rotate({-44*tilt}) scale(.72) translate(66 42)" opacity={1-out}>{@render kettle(.85-.76*fill,1,p,id+'-kettle',tilt)}</g>{/if}
  {@render stream(169,63,151,125,'#9cc9ce',5.1,ease(p,.151,.20)-ease(p,.46,.51))}
  {#if p>.17}<g transform="translate(137 111)">{@render steam(p,.65*(ease(p,.17,.27)-ease(p,.61,.89)))}</g>{/if}
  {#if p>.60}<g opacity={ease(p,.60,.69)}>{@render clock(241,62,'4 h+',soaking)}</g>{/if}
{/snippet}
{#snippet rinse()}
  {@const run=ease(p,.07,.17)-ease(p,.76,.87)}
  {@const jig=run*Math.sin(p*24)}
  {@render basin()}
  <g transform="translate({153+3.9*jig} {117+jig}) scale(1.06)">{@render sieve()}{@render pile(false,0,-1,50,6,0,.96)}</g>
  {@render tap(154,44,59,run)}
  {@render drips(151,149,p,ease(p,.15,.25)-ease(p,.87,.99))}
{/snippet}
{#snippet boil()}
  {@const pour=part(p,0,.40)}
  {@const level=ease(pour,.19,.73)}
  {@const lowering=ease(p,.58,.68)}
  {@const activity=ease(p,.33,.50)*(1-.68*lowering)}
  {@const swollen=ease(p,.63,.95)}
  {@render burner(160,177,1-.67*lowering)}
  <g transform="translate(160 110) scale(1.30 1.13) translate(-160 -112)"><SoupVessel fill="#83725f"/></g>
  {@render pile(false,160,110,66,12,swollen,.97)}
  {@render liquid(160,110,77,16.3,level*(1-.18*swollen))}
  {#if activity>0}
    {#each bubbles as b (b.i)}
      {@const f=(p*6+b.i*.29)%1}
      <ellipse cx={160+69*b.x} cy={110+13*b.y-f*1.7} rx={1+5*f*activity} ry={.70+2*f*activity} fill="none" stroke="#e9eedb" stroke-width="1.5" opacity={(1-f*.68)*Math.min(1,activity*2)}/>
    {/each}
    <g transform="translate(162 92)">{@render steam(p,activity*.9)}</g>
  {/if}
  {#if pour<1}{@render pourWater(pour,178,109)}{/if}
  {#if lowering>0}<g opacity={lowering}>{@render rangeClock(73,51,'20–30 min',swollen)}</g>{/if}
{/snippet}
{#snippet drain(isNut:boolean)}
  {@const t=part(p,.035,.965)}
  {@const flow=ease(t,.17,.29)-ease(t,.69,.79)}
  {@const water=1-ease(t,.18,.73)}
  {@const rx=isNut?71:65}
  {@const lipX=157}
  {@const lipY=64}
  {@const rim=46}
  {@render basin()}
  <g transform="translate(162 120) scale(1.03 .99)">{@render sieve()}</g>
  {#if t<1}
    <g transform={tipPose(t,lipX,lipY,rim,rx)} opacity={1-ease(t,.81,1)}>
      {#if isNut}{@render bowl()}{:else}<g transform="translate(-160 -112)"><SoupVessel fill="#827566"/></g>{/if}
      {#if water>0}<g transform="translate({(1-water)*25} 0)">{@render liquid(0,0,rx*.89*water,rx*.19*water,water)}</g>{/if}
    </g>
  {/if}
  {@render stream(lipX,lipY,161,120,isNut?'#aec9c2':'#a9b5a2',5.8,flow)}
  {#each isNut?nuts:lentils as s (s.i)}
    <g transform="{feedPose(t,lipX,lipY,rim,s.x,s.y,s.i/((isNut?nuts:lentils).length-1),162+48*s.x,118+7*s.y)} rotate({s.angle*(isNut?2.3:1)}) scale({isNut?.64:.91})">
      {#if isNut}{@render cashew(0)}{:else}{@render seed(false,s.i,1)}{/if}
    </g>
  {/each}
  {@render drips(162,149,p,ease(t,.24,.35)-ease(t,.80,.99))}
{/snippet}
{#if step===1}{@render soak()}{:else if step===6}{@render rinse()}{:else if step===7}{@render boil()}{:else if step===15 || step===18}{@render drain(step===18)}{/if}
