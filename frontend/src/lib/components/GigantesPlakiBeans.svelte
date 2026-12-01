<svelte:options namespace="svg" />
<script lang="ts">
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { liquid, water, waterPour, point } from './MolassesBakedBeansFood.svelte';
  import { beans, gigante } from './GigantesPlakiFood.svelte';
  import { ease, part, mix, sieve } from './ZucchiniKitchen.svelte';
  let { step, progress:p }: {step:number;progress:number}=$props();
  const cx=151, cy=104;
</script>

{#snippet pulses(plump:number, heat=0)}
  {#each beans as b (b.i)}<g transform="translate({74*b.x} {15*b.y+heat*Math.sin(29*p+b.i)}) rotate({b.angle+heat*2*Math.sin(19*p+b.i)}) scale(.89 .78)">{@render gigante(b.i,plump)}</g>{/each}
{/snippet}
{#snippet boiling(heat:number)}
  <g transform="translate({cx} {cy}) scale({.73+.27*heat})">
    {@render bubbles(p,0,0,70,15,.34+.63*heat)}
    {#each [-46,-23,5,39,58] as x,i (x)}
      {@const f=(p*5+i*.37)%1}
      <ellipse cx={x} cy={-4+5*Math.sin(i*42)-1.8*f} rx={(2.2+4*f)*heat} ry={(1.2+2.6*f)*heat} fill="none" stroke="#e9f2df" stroke-width="1.7" opacity={(1-f)*heat} />
    {/each}
  </g>
{/snippet}

{#if step===1}
  {@const fill=ease(p,.10,.39)}
  {@const night=ease(p,.41,.92)}
  {@render pan(cx,cy,'#887361')}
  <g transform="translate({cx} {cy})">{@render pulses(night)}{@render liquid(fill,water,.53)}</g>
  {@render waterPour(part(p,0,.50),177,cy)}
  {#if p>.38}<g opacity={ease(p,.38,.48)} transform="translate(62 28)">
    <rect width="101" height="42" rx="8" fill={`hsl(${223-14*night} ${24+17*night}% ${29+24*night}%)`} stroke="#596e7c" />
    <path d="M4 35q21 -5 43 -2t50 0v5H4Z" fill="#65837c" stroke="none" />
    <g transform="translate({19+38*night} {14+15*night})" opacity={1-ease(night,.43,.78)}><path d="M3 -9C-8 -10 -12 4 -2 9Q5 13 10 5C1 7 -4 -2 3 -9Z" fill="#fae4a4" stroke="#ecce89" stroke-width="1" /></g>
    <path d="M43 7v4m-2 -2h4m24 3v3m-1.5 -1.5h3" stroke="#f5ebc8" stroke-width="1.4" opacity={1-night} />
    <g transform="translate(80 {35-18*night})" opacity={ease(night,.43,.86)}><circle r="6.4" fill="#f6ca75" stroke="#ecc080" /><path d="M0 -12v2m11 10h-2m-18 0h-2m2 -7 2 1m13 -1 -2 1" stroke="#ffe49d" /></g>
  </g>{/if}
{:else if step===3}
  {@const arrive=ease(p,0,.10)}
  {@const away=ease(p,.34,.47)}
  {@const tilt=36*(ease(p,.08,.19)-ease(p,.34,.45))}
  {@const sx=mix(129,149,arrive)-100*away}
  {@const sy=mix(56,60,arrive)-45*away}
  {@const fill=ease(p,.51,.73)}
  {@const heat=ease(p,.71,.95)}
  {@render burner(cx,176,.96*heat)}{@render pan(cx,cy,'#847365')}
  {#if away<1}<g transform="translate({sx} {sy}) rotate({tilt}) scale(.75) translate(-60 0)" opacity={1-away}>{@render sieve()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.15+.11*b.i/(beans.length-1)}
    {@const slide=ease(p,at-.075,at)}
    {@const drop=part(p,at,at+.10)}
    {@const start=point(sx,sy,.75,tilt,(-60+50*b.x)*(1-slide),7*b.y*(1-slide))}
    <g transform="translate({mix(start[0],cx+74*b.x,drop)} {mix(start[1],cy+15*b.y,drop*drop)}) rotate({b.angle+tilt*(1-drop)}) scale({.65+.24*drop} {.6+.18*drop})">{@render gigante(b.i)}</g>
  {/each}
  <g transform="translate({cx} {cy})">{@render liquid(fill,water,.57)}</g>
  {#if p>.40 && p<.82}<g opacity={ease(p,.40,.45)}>{@render waterPour(part(p,.43,.82),176,cy)}</g>{/if}
  {#if heat>0}<g opacity={heat}>{@render boiling(heat)}{@render steam(109,81,p)}{@render steam(185,83,p+.24)}</g>{/if}
{:else if step===4}
  {@const lower=ease(p,.045,.36)}
  {@const heat=1-.78*lower}
  {@render burner(cx,176,heat)}{@render pan(cx,cy,'#847365')}
  <g transform="translate({cx} {cy})">{@render pulses(1,heat)}{@render liquid(1,water,.57)}</g>
  {@render boiling(heat)}<g opacity={.45+.53*heat}>{@render steam(109,81,p)}{@render steam(185,83,p+.24)}</g>
  {#if lower>0}<g opacity={lower}>{@render clock(247,46,'50 min',part(p,.19,.95))}</g>{/if}
{:else if step===5}
  {@const lifted=ease(p,.025,.22)}
  {@const tip=30*ease(p,.17,.37)}
  {@const empty=ease(p,.29,.63)}
  {@const potOff=ease(p,.60,.77)}
  {@const aside=ease(p,.69,.97)}
  {@const s=mix(.77,.63,lifted)}
  {@const lipX=mix(173,164,lifted)-12*potOff}
  {@const lipY=mix(92,75,lifted)-4*potOff}
  {@const basketX=mix(201,150,aside)}
  {@const basketY=112-11*Math.sin(Math.PI*aside)+9*aside}
  {@const flow=ease(p,.26,.33)-ease(p,.57,.65)}
  {@const drip=ease(p,.31,.38)-ease(p,.63,.77)}
  <g opacity={1-aside} transform="translate({104*aside} 0)">{@render basin()}</g>
  {#if aside>0}<g transform="translate({basketX} {basketY+32+22*(1-aside)}) scale(.85 .70)" opacity={aside}>{@render plate()}</g>{/if}
  <g transform="translate({basketX} {basketY}) scale(.88)">{@render sieve()}</g>
  {#if potOff<1}<g transform="translate({lipX} {lipY}) rotate({tip}) scale({s}) translate(-81 0)" opacity={1-potOff}>
    {@render pan(0,0,'#887766')}<g transform="translate({76*empty} 0) scale({1-empty})">{@render liquid(1,water,.74)}</g>
  </g>{/if}
  {@render stream(lipX,lipY,194,basketY,'#add0cd',6,flow)}
  {#each beans as b (b.i)}
    {@const at=.32+.18*b.i/(beans.length-1)}
    {@const slide=ease(p,at-.10,at)}
    {@const drop=part(p,at,at+.11)}
    {@const start=point(lipX,lipY,s,tip,(-81+74*b.x)*(1-slide),15*b.y*(1-slide))}
    <g transform="translate({mix(start[0],basketX+44*b.x,drop)} {mix(start[1],basketY+7*b.y,drop*drop)}) rotate({b.angle+tip*(1-drop)}) scale({mix(.89*s,.65,drop)})">{@render gigante(b.i)}</g>
  {/each}
  {#if drip>0}<g stroke="#a4ccd2" fill="none" stroke-width="2.3" opacity={drip}>{#each [-14,-5,7,16] as x (x)}<path d="M{basketX+x} {basketY+32}l{x*.14} 21" stroke-dasharray="3 5" stroke-dashoffset={-p*140} />{/each}</g>{/if}
{/if}
