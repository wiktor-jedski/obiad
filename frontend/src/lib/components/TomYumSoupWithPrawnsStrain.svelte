<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { pot, soupBowl, surface } from './PrawnFennelBisqueFood.svelte';
  import { ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { base, food, heads, stockSolids, strained } from './TomYumSoupWithPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=198,cy=97,bowlY=147;
  function local(x:number,y:number,angle:number,k:number){const a=angle*Math.PI/180;return [k*(x*Math.cos(a)-y*Math.sin(a)),k*(x*Math.sin(a)+y*Math.cos(a))];}
</script>

{#if step===11}
  {@const set=ease(p,.025,.32)}
  {@const out=ease(p,.81,.97)}
  {@const ready=ease(p,.15,.33)}
  {@const xx=mix(236,145,set)-31*out}
  {@const yy=mix(109,77,set)}
  {@const angle=44*ease(p,.26,.45)-37*out}
  {@const size=mix(1,.51,set)}
  {@const drain=ease(p,.37,.79)}
  <g transform="translate({cx} {bowlY}) scale(1.05 .89)" opacity={ready}>{@render soupBowl(ease(p,.415,.84),strained)}</g>
  {#if p>.40 && p<.89}
    {@const wet=ease(p,.40,.48)-ease(p,.80,.89)}
    {#each [-13,-3,8,15] as dx,i (dx)}
      {@const f=(p*15+i*.24)%1}
      <path d="M{cx+dx} {128+16*f}l-.4 {3+2*f}" fill="none" stroke={strained} stroke-width="2.5" opacity={wet*(1-.5*f)}/>
    {/each}
  {/if}
  <g transform="translate({cx} {cy}) scale(.9 .82)" opacity={ready}>{@render sieve()}</g>
  <g transform="translate({xx} {yy}) rotate({angle}) scale({size}) translate(-236 -109)" opacity={1-out}>
    {@render pot()}{@render surface(strained,.75*(1-drain))}
  </g>
  {#if p<.83}<g opacity={1-out}>{@render steam(xx-45*size,yy-13,p)}</g>{/if}
  {@render jet(p,.337,.76,xx,yy,180,cy,strained,6.6)}
  {#each stockSolids as s,i (s)}
    {@const start=.33+.22*(1-s.x/75)/2+.008*(i%3)}
    {@const slide=ease(p,start,start+.11)}
    {@const drop=part(p,start+.11,start+.27)}
    {@const xy=local((s.x-76)*(1-slide),(4.75+.75*s.y)*(1-slide),angle,size)}
    <g transform="translate({mix(xx+xy[0],cx+.65*s.x,drop)} {mix(yy+xy[1],cy+.50*s.y,drop*drop)}) rotate({s.a+angle*(1-drop)}) scale({mix(size,.76,drop)} {mix(size*.75,.76,drop)})">{@render food(s.kind,s.i)}</g>
  {/each}
{:else if step===12}
  {@const run=3*part(p,.045,.95)}
  <g transform="translate({cx} {bowlY}) scale(1.05 .89)">{@render soupBowl(1,strained)}</g>
  <g transform="translate({cx} {cy}) scale(.9 .82)">{@render sieve()}</g>
  <g transform="translate(61 133)">
    <path d="M-30 0H30L24 40Q0 47 -24 40Z" fill="#869591" stroke="#596b65"/><ellipse rx="30" ry="8" fill="#41534f" stroke="#bcc8bc" stroke-width="3"/>
    <path d="M-14 10l2 23m12 -22v24m14 -26-2 23" stroke="#bbc8bd" stroke-width="2" fill="none"/>
  </g>
  {#each base as s (s)}<g transform="translate({cx+.65*s.x} {cy+.50*s.y}) rotate({s.a}) scale(.76)">{@render food(s.kind,s.i)}</g>{/each}
  {#each heads as s,i (s)}
    {@const f=part(run-i)}
    {@const grip=ease(f,.01,.18)-ease(f,.72,.95)}
    {@const fly=ease(f,.19,.70)}
    {@const drop=ease(f,.72,.87)}
    {@const x=mix(cx+.65*s.x,61+7*(i-1),fly)}
    {@const y=mix(cy+.5*s.y,112,fly)-32*Math.sin(Math.PI*fly)}
    {#if drop<1}<g transform="translate({x} {y+21*drop}) rotate({s.a+51*drop}) scale(.76)" opacity={1-ease(drop,.90,1)}>{@render food('head',i)}</g>{/if}
    {#if f>0 && f<1}<g transform="translate({x} {y-2-29*(1-grip)}) scale(.58)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{:else if step===13}
  {@const set=ease(p,.025,.25)}
  {@const tilt=-29*ease(p,.24,.39)}
  {@const leave=ease(p,.53,.65)}
  {@const sx=mix(cx-50.4,164,set)}
  {@const sy=mix(cy,88,set)}
  {@const sk=mix(1,.82,set)}
  {@const toLip=ease(p,.54,.70)}
  {@const up=ease(p,.88,1)}
  {@const bx=mix(cx-71*1.05,201,set)-30*toLip}
  {@const by=mix(bowlY,94,set)-10*toLip}
  {@const bowlAngle=-45*ease(p,.67,.76)+37*up}
  {@const drained=ease(p,.728,.92)}
  <g opacity={set}>{@render burner(160,178,.55)}{@render pot()}{@render surface(strained,.75*drained)}</g>
  <g transform="translate({bx} {by}) rotate({bowlAngle}) scale({mix(1.05,.75,set)} {mix(.89,.71,set)}) translate(71 0)" opacity={1-up}>{@render soupBowl(1-drained,strained)}</g>
  {#if leave<1}<g transform="translate({sx} {sy}) rotate({tilt}) scale({.9*sk} {.82*sk}) translate(56 0)" opacity={1-leave}>{@render sieve()}</g>{/if}
  {#each base as s,i (s)}
    {@const start=.255+.073*(s.x+65)/130+.008*(i%3)}
    {@const slide=ease(p,start,start+.10)}
    {@const drop=part(p,start+.10,start+.24)}
    {@const xy=local((50.4+.65*s.x)*(1-slide),s.y*.50*(1-slide),tilt,sk)}
    <g transform="translate({mix(sx+xy[0],160+s.x,drop)} {mix(sy+xy[1],113.75+.75*s.y,drop*drop)}) rotate({s.a+tilt*(1-drop)}) scale({mix(.76*sk,1,drop)} {mix(.76*sk,.75,drop)})">{@render food(s.kind,s.i)}</g>
  {/each}
  {@render jet(p,.714,.865,bx,by,161,114,strained,6.7)}
  {#if drained>0}<g opacity={drained*.7}>{@render steam(147,88,p)}</g>{/if}
{/if}
