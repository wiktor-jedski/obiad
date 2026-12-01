<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap, drips, liquid } from './KoshariFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pulses, splitPea, heap, dal } from './DalFryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cupOffsets=[-54,0,54];

  function waterLevel(t:number,lastCup:number){
    const cup=Math.min(2,Math.floor(t*3));
    return (cup+ease(t*3-cup,.20,.73)*(cup===2?lastCup:1))/(2+lastCup);
  }
</script>

{#snippet measuredWater(t:number,x:number,y:number,lastCup:number)}
  {#each cupOffsets as dx,i (dx)}
    {@const pour=Math.min(1,Math.max(0,3*t-i))}
    {#if pour<1}
      <g transform="translate({x+dx} {y}) scale(.83)" opacity={1-ease(pour,.79,1)}>
        {@render pourWater(Math.min(pour,.79),0,0,i===2?lastCup:1)}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet rinse()}
  {@const flow=ease(p,.045,.15)-ease(p,.71,.83)}
  {@const runoff=ease(p,.12,.19)-ease(p,.81,.97)}
  {@const shake=flow*Math.sin(p*32)}
  {@render basin()}
  <g transform="translate({155+5*shake} 109) rotate({1.8*shake}) scale(1.09)">
    {@render sieve()}{@render heap(0,-1,48,7.2,0,.76)}
    {#if flow>0}<g opacity={flow} stroke="#c6e4e0" stroke-width="1.7" fill="none"><path d="M-15 -1q3 2 6 1m5 -6q3 1 4 3m6 0 4 -3"/></g>{/if}
  </g>
  {@render tap(154,44,52,flow)}
  {@render drips(154+4*shake,148,p,runoff)}
{/snippet}

{#snippet soak()}
  {@const pour=part(p,.015,.52)}
  {@const swell=ease(p,.52,.94)}
  {@const wet=waterLevel(pour,1)}
  <g transform="translate(148 123) scale(1.20 1.08)">
    {@render bowl()}
    {@render heap(0,2-2*swell,37+10*swell,5.7+2.7*swell,swell,.76)}
    {@render liquid(0,1.8-2.2*wet,58.4,10.8,wet)}
    <g opacity={.69*swell}>{@render heap(0,-.8,47,8.4,swell,.76)}</g>
  </g>
  {@render measuredWater(pour,148,123,1)}
  {#if p>.52}<g opacity={ease(p,.52,.60)}>{@render clock(246,62,'≥1 h',swell)}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const t=part(p,.035,.91)}
  {@const lipX=153}
  {@const lipY=66}
  {@const left=1-ease(t,.20,.74)}
  {@const fall=ease(t,.16,.28)-ease(t,.66,.80)}
  {@render basin()}
  <g transform="translate(164 113)">{@render sieve()}</g>
  {#if t<1}<g transform={tipPose(Math.min(t,.81),lipX,lipY,48,71)} opacity={1-ease(t,.81,1)}>{@render bowl()}</g>{/if}
  {#if fall>0}<path d="M{lipX} {lipY}Q164 77 165 113" stroke="#9ac8cb" stroke-width={6*fall} fill="none"/>{/if}
  {#each pulses as s (s.i)}
    <g transform="{feedPose(t,lipX,lipY,48,s.x,s.y,s.i/56,164+47*s.x,112+6.6*s.y)} rotate({s.angle*.56}) scale(.79)">{@render splitPea(s.i,1)}</g>
  {/each}
  {#if left>0}<g transform={tipPose(t,lipX,lipY,48,71)}><ellipse cx={56*(1-left)} rx={58*left} ry={10*left} fill="#9cc7c6" fill-opacity=".46" stroke="none"/></g>{/if}
  {@render drips(164,150,p,ease(t,.23,.33)-ease(t,.79,1))}
{/snippet}

{#snippet cook()}
  {@const waterT=part(p,.01,.42)}
  {@const water=waterLevel(waterT,.5)}
  {@const salt=part(p,.40,.55)}
  {@const turmeric=part(p,.53,.68)}
  {@const pigment=ease(turmeric,.36,.95)}
  {@const soft=ease(p,.68,.94)}
  {@const hot=ease(p,.56,.71)}
  {@render burner(160,172,1.15*hot)}
  <g transform="translate(160 105) scale(1.22) translate(-160 -112)">
    <SoupVessel fill="#a9805d"/>
    {@render heap(160,112,49,10,1,.77)}
    {@render liquid(160,112,59.7,14.4,water)}
    {#if pigment>0}<ellipse cx="160" cy="112" rx="60" ry="14.7" opacity={.46*pigment} fill="#e6b448" stroke="none"/>{/if}
    {#if soft>0}<g transform="translate(160 112)" opacity={soft}>{@render dal(0)}</g>{/if}
  </g>
  {@render measuredWater(waterT,160,105,.5)}
  {#if p>=.40 && p<.65}<g opacity={1-ease(p,.55,.65)}>{@render powder(salt,132,107,'#fff7dd',true)}</g>{/if}
  {#if p>=.53 && p<.77}<g opacity={1-ease(p,.68,.77)}>{@render powder(turmeric,177,106,'#e5a618',true)}</g>{/if}
  {@render bubbles(p,160,105,66,13,hot*(1-.55*soft))}
  <g transform="translate(165 88)">{@render steam(p,hot)}</g>
  {#if p>.68}<g opacity={ease(p,.68,.75)}>{@render clock(252,60,'30 min',part(p,.68,.94))}</g>{/if}
{/snippet}

{#if step===1}{@render rinse()}
{:else if step===2}{@render soak()}
{:else if step===3}{@render drain()}
{:else if step===4}{@render cook()}{/if}
