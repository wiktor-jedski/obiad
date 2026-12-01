<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { waterPour, liquid, water } from './MolassesBakedBeansFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { beans, butterBean, xAt, yAt } from './BeanSausageHotpotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cloudy='#bec7b1', broth='#d8c8a4';
</script>

{#snippet night(t:number)}
  <g transform="translate(45 32)">
    <rect width="69" height="39" rx="6" fill={`hsl(${225-34*t} 34% ${30+32*t}%)`} stroke="#768889"/>
    <g opacity={1-ease(t,.47,.86)}><path d="M22 6a9 9 0 1 0 7 11q-12 1 -7 -11Z" fill="#f2d89b" stroke="none"/><path d="M42 8v4m-2 -2h4m10 5v3m-1.5 -1.5h3" stroke="#e9deb5" stroke-width="1.2"/></g>
    <circle cx="48" cy={35-16*t} r="8" fill="#ffd488" stroke="none" opacity={ease(t,.41,.81)}/><path d="M2 32q15 -7 33 -3t32 -3v8q0 3 -5 3H7q-5 0 -5 -5Z" fill="#708a79" stroke="none"/>
  </g>
{/snippet}

{#snippet soak()}
  {@const fill=ease(p,.117,.415)}
  {@const rest=ease(p,.46,.94)}
  <g transform="translate(152 116) scale(1.25)">
    {@render bowl()}
    {#each beans as b (b.i)}<g transform="translate({54*b.x} {10*b.y}) rotate({b.angle}) scale(.79 .72)">{@render butterBean(b.i,rest)}</g>{/each}
    <g transform="scale(.794 .744)">{@render liquid(fill,`color-mix(in srgb, ${water}, ${cloudy} ${rest*100}%)`,.49)}</g>
  </g>
  {@render waterPour(part(p,0,.53),175,116)}
  {#if p>.45}<g opacity={ease(p,.45,.54)}>{@render night(rest)}</g>{/if}
{/snippet}

{#snippet boil()}
  {@const fill=ease(p,.10,.354)}
  {@const heat=ease(p,.37,.58)}
  {@const cook=ease(p,.51,.96)}
  {@render burner(153,177,.79*heat)}
  <g transform="translate(153 105)">
    {@render pan(0,0,'#887361')}
    {#each beans as b (b.i)}
      <g transform="translate({72*b.x+heat*1.6*Math.sin(p*32+b.i)} {14*b.y+heat*1.1*Math.cos(p*38+b.i)}) rotate({b.angle+heat*4*Math.sin(p*29+b.i)}) scale(.89 .80)">{@render butterBean(b.i,1+.12*cook)}</g>
    {/each}
    {@render liquid(fill,`color-mix(in srgb, ${water}, ${broth} ${cook*100}%)`,.49)}
  </g>
  {@render waterPour(part(p,0,.45),176,105)}
  {#if heat>0}
    {@render bubbles(p*1.65,153,105,73,15,.97*heat)}
    <g opacity={heat}>{@render steam(113,81,p)}{@render steam(179,79,p+.46)}</g>
  {/if}
{/snippet}

{#snippet drain(cooked:boolean)}
  {@const bring=ease(p,.018,.29)}
  {@const tip=(cooked?30:37)*(ease(p,.14,.38)-ease(p,.72,.90))}
  {@const rad=tip*Math.PI/180}
  {@const exit=ease(p,.72,.94)}
  {@const startSize=cooked?1:1.25}
  {@const size=mix(startSize,cooked?.64:.80,bring)}
  {@const rim=cooked?84:70}
  {@const lipX=mix((cooked?153:152)+rim*startSize,150,bring)-8*exit}
  {@const lipY=mix(cooked?105:116,85,bring)-7*exit}
  {@const wet=ease(p,.30,.71)}
  {@const flow=ease(p,.295,.355)-ease(p,.675,.75)}
  {@const drainFlow=ease(p,.34,.43)-ease(p,.725,.90)}
  {@const color=cooked?broth:cloudy}
  <g opacity={bring}>{@render basin()}</g>
  {#if drainFlow>0}
    <g opacity={drainFlow} fill="none" stroke={color}>
      {#each [-13,-5,4,13] as dx (dx)}<path d="M{189+dx} {144-Math.abs(dx)*.08}q{dx*.2} 7 {dx*.12-2} 19" stroke-width="2.4" stroke-dasharray="5 5" stroke-dashoffset={-p*140}/>{/each}
      <path d="M165 165q10 -4 23 -1t17 1m-4 3q-7 4 -19 2t-13 0" stroke-width="1.6"/>
    </g>
  {/if}
  <g transform="translate(189 109) scale(.93)" opacity={bring}>{@render colander()}</g>
  {#if exit<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale({size}) translate({-rim} 0)" opacity={1-exit}>
    {#if cooked}{@render pan(0,0,'#887361')}{:else}{@render bowl()}{/if}
    {#if wet<1}<ellipse cx={(rim-6)*wet} rx={(cooked?81:64)*(1-wet)} ry={(cooked?18.7:14)*(1-wet)} fill={color} opacity=".77" stroke="none"/>{/if}
  </g>{/if}
  {@render stream(lipX,lipY,178,109,color,6,flow)}
  {#each beans as b (b.i)}
    {@const at=.31+.28*b.i/(beans.length-1)}
    {@const slide=ease(p,at-.115,at)}
    {@const fall=part(p,at,at+.139)}
    {@const dx=(-rim+(cooked?72:54)*b.x)*size*(1-slide)}
    {@const dy=(cooked?14:10)*b.y*size*(1-slide)}
    <g transform="translate({mix(lipX+xAt(dx,dy,rad),189+47*b.x,fall)} {mix(lipY+yAt(dx,dy,rad),109+8*b.y,fall*fall)}) rotate({b.angle+tip*(1-fall)}) scale({mix((cooked?.89:.79)*size,.73,fall)} {mix((cooked?.8:.72)*size,.65,fall)})">
      {@render butterBean(b.i,cooked?1.12:1)}
    </g>
  {/each}
  {#if cooked}<g opacity={.75*(1-ease(p,.70,.97))}>{@render steam(mix(153,188,bring),mix(81,88,bring),p)}</g>{/if}
{/snippet}

{#if step===1}{@render soak()}{:else if step===2 || step===4}{@render drain(step===4)}{:else if step===3}{@render boil()}{/if}
