<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { beans, chickpea, water } from './LeblebiSoupFood.svelte';
  let { step, progress:p }: {step:number;progress:number} = $props();
</script>

{#if step===1}
  {@const pour=part(p,.035,.59)}
  {@const fill=ease(pour,.22,.80)}
  {@const plump=ease(p,.53,.94)}
  <g transform="translate(153 121) scale(1.27)">
    {@render bowl()}
    <ellipse cx={13*(1-fill)} rx={63*Math.sqrt(fill)} ry={13.7*Math.sqrt(fill)} fill={water} stroke="none"/>
    {#each beans as b (b.i)}
      <g transform="translate({b.x*(44+14*plump)} {b.y*(7+3*plump)}) rotate({b.angle}) scale(1.07)">{@render chickpea(plump)}</g>
    {/each}
    <ellipse rx={63*fill} ry={13.6*fill} fill="#b2d8d2" opacity={.35*fill} stroke="none"/>
    <path d="M-48 -4q6 -3 13 -3m56 15q10 -.5 17 -3" fill="none" stroke="#e9f4e7" stroke-width="1.7" opacity={fill}/>
  </g>
  {#if p<.66}<g opacity={1-ease(p,.56,.66)}>{@render cupPour(pour,178,68,162,121,water,1,1.02)}</g>{/if}
{:else if step===5}
  {@const tip=part(p,.04,.82)}
  {@const x=149}
  {@const y=53+21*ease(tip,.04,.24)}
  {@const wet=1-ease(tip,.22,.70)}
  {@const drain=ease(tip,.25,.36)-ease(p,.70,.90)}
  {@const lipY=111-13*ease(p,.68,.94)}
  {@render basin()}
  {#each [-21,-7,7,18] as dx,i (dx)}
    {@const f=(p*7+i*.23)%1}
    <path d="M{175+dx} {lipY+29+f*(163-lipY-29)}q-1 3 0 6" fill="none" stroke="#b2c9c0" stroke-width={2.2+i%2} opacity={Math.sin(Math.PI*f)*drain}/>
  {/each}
  <g transform="translate(175 {lipY}) scale(.98 .83)">{@render sieve()}</g>
  {#if tip<1}
    <g transform={tipPose(tip,x,y,53,71)} opacity={1-ease(tip,.86,1)}>
      {@render bowl()}<ellipse cx={44*(1-wet)} rx={64*wet} ry={13.5*wet} fill="#b9cbc0" stroke="none"/>
    </g>
  {/if}
  {@render stream(x,y,169,lipY,'#b7c8b7',5.5,ease(tip,.18,.27)-ease(tip,.63,.74))}
  {#each beans as b (b.i)}
    <g transform={feedPose(tip,x,y,53,b.x,b.y,b.i/(beans.length-1),175+47*b.x,lipY+6*b.y)}>
      <g transform="rotate({b.angle}) scale(.94)">{@render chickpea()}</g>
    </g>
  {/each}
{/if}
