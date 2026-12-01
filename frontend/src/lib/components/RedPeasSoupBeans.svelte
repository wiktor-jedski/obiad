<svelte:options namespace="svg" />
<script lang="ts">
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { basin,colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap } from './KoshariFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { waterPour,point } from './MolassesBakedBeansFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const beans=sites(33);
  const water='#a6d2d3', soakWater='#b29291';
  const profile='M-68 1Q0 24 68 1Q61 34 29 47Q0 57 -29 47Q-60 35 -68 1Z';
  function bed(x:number,y:number,grow:number){return [x*(29+13*grow),37-5*x*x-5*grow+y*(4.5+5*grow)];}
</script>

{#snippet glass(level:number,color:string)}
  {@render bowl()}
  <ellipse rx="65" ry="14.5" fill="#dce8df" stroke="#a4b7ae" stroke-width="1.4"/>
  <clipPath id="{id}-glass"><path d={profile}/></clipPath>
  <g clip-path="url(#{id}-glass)">
    <path d={profile} fill="#deece3" stroke="none"/>
    <path d="M-71 {52-45*level}Q0 {73-45*level} 71 {52-45*level}V64H-71Z" fill={color} stroke="#86a9a7" stroke-width="1.5"/>
  </g>
{/snippet}
{#snippet runoff(x:number,y:number,length:number,strength:number,color:string)}
  {#if strength>0}<g opacity={strength} stroke={color} stroke-width="2.5" fill="none">
    {#each [-18,-8,3,14] as dx (dx)}<path d="M{x+dx} {y} q{-dx*.28} {length*.35} {-dx*.48} {length}" stroke-dasharray="5 5" stroke-dashoffset={-p*140}/>{/each}
    <ellipse cx={x} cy={y+length} rx={10+3*Math.sin(p*29)} ry="2.3" stroke-width="1.3"/>
  </g>{/if}
{/snippet}

{#if step===1}
  {@const flow=ease(p,.08,.19)-ease(p,.71,.83)}
  {@const rinse=part(p,.12,.87)}
  {@const x=158+16*Math.sin(2*Math.PI*rinse)}
  {@render basin()}{@render runoff(x,142,24,ease(p,.17,.26)-ease(p,.80,.98),'#9dced2')}
  <g transform="translate({x} 98)">{@render colander()}
    {#each beans as b (b.i)}<g transform="translate({50*b.x+1.6*flow*Math.sin(p*22+b.i)} {9*b.y}) rotate({b.angle}) scale(.64 .58)">{@render kidney()}</g>{/each}
  </g>
  {@render tap(158,32,53,flow)}
  {#if flow>0}<path d="M141 95l-3 -4m19 5 2 -5m9 8 3 -3" stroke="#bce5e6" opacity={flow} fill="none"/>{/if}
{:else if step===2}
  {@const fill=ease(p,.11,.43)}
  {@const swell=ease(p,.43,.93)}
  {@const color=`rgb(${mix(166,178,swell)} ${mix(210,146,swell)} ${mix(211,145,swell)})`}
  <g transform="translate(146 92) scale(1.33 1.48)">
    {@render glass(fill,color)}
    {#if fill>0}<ellipse rx="63" ry="13.6" fill={color} stroke="none" opacity={fill*.72}/>{/if}
    {#each beans as b (b.i)}{@const q=bed(b.x,b.y,swell)}<g transform="translate({q[0]} {q[1]}) rotate({b.angle}) scale({.52+.24*swell} {.50+.22*swell})">{@render kidney()}</g>{/each}
    <path d="M-54 15q2 5 4 7m97 -3 4 -8" stroke="#f2f9ed" fill="none" stroke-width="2.5"/>
  </g>
  {@render waterPour(part(p,0,.52),159,92)}
  {#if swell>0}<g transform="translate(245 56)" opacity={ease(swell,0,.21)}>
    <path d="M2 -16C-17 -15 -19 9 -3 13Q7 16 15 6Q-3 10 -3 -5Q-4 -12 2 -16Z" fill="#edce82" stroke="#a58e5e" stroke-width="1.7"/>
    <path d="M14 -10v5m-2.5 -2.5h5m5 7v3m-1.5 -1.5h3" fill="none" stroke="#d7b76e"/>
    {@render clock(0,32,'≥5 h',swell)}
  </g>{/if}
{:else if step===3}
  {@const approach=ease(p,0,.17)}
  {@const pour=ease(p,.19,.76)}
  {@const retreat=ease(p,.81,.99)}
  {@const a=29*(ease(p,.10,.26)-ease(p,.76,.9))}
  {@const lx=mix(145,162,approach)-39*retreat}
  {@const ly=67+6*approach-10*retreat}
  {@const size=.86}
  {@render basin()}{@render runoff(183,141,25,ease(p,.29,.39)-ease(p,.78,.95),soakWater)}
  <g transform="translate(183 104) scale(.86)">{@render colander()}</g>
  <g transform="translate({lx} {ly}) rotate({a}) scale({size}) translate(-68 0)" opacity={1-retreat}>
    {@render glass(1-pour,soakWater)}
    {#if pour<1}<ellipse cx={63*pour} rx={63*(1-pour)} ry={13.6*(1-pour)} fill={soakWater} stroke="none"/>{/if}
  </g>
  {@render stream(lx,ly,177,104,soakWater,6,ease(p,.20,.28)-ease(p,.72,.81))}
  {#each beans as b (b.i)}
    {@const at=.24+.39*b.i/beans.length}
    {@const slide=ease(p,at-.14,at)}
    {@const fall=part(p,at,at+.15)}
    {@const q=bed(b.x,b.y,1)}
    {@const from=point(lx,ly,size,a,(q[0]-68)*(1-slide),q[1]*(1-slide))}
    <g transform="translate({mix(from[0],183+42*b.x,fall)} {mix(from[1],104+7*b.y,fall*fall)}) rotate({b.angle+a*(1-fall)}) scale(.68 .63)">{@render kidney()}</g>
  {/each}
{/if}
