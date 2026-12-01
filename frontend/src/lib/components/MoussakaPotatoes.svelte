<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const cubes=sites(18);
  const water='#a6cdd1';
  const heat=$derived(ease(p,.02,.28));
  const check=$derived(ease(p,.28,.36)-ease(p,.39,.45));
  const lift=$derived(ease(p,.45,.60));
  const empty=$derived(ease(p,.61,.834));
  const gone=$derived(ease(p,.845,.96));
  const lx=$derived(221-70*lift-135*gone);
  const ly=$derived(112-40*lift-30*gone);
  const size=$derived(1-.18*lift);
  const angle=$derived(35*(ease(p,.55,.69)-ease(p,.831,.946)));
  const rad=$derived(angle*Math.PI/180);
  const bx=$derived(218-25*ease(p,.80,.99));
  const by=$derived(123-11*ease(p,.81,.97));
  const tested=cubes[6];
  const head=$derived(part(p,.61,.665));
  const tail=$derived(part(p,.785,.847));
</script>

{#if lift<1}<g opacity={1-lift}>{@render burner(160,172,.83*heat)}</g>{/if}
{#if lift>0}<g opacity={lift}>{@render basin()}<g transform="translate({bx} {by}) scale(.89)">{@render colander()}</g></g>{/if}
{#if gone<1}
  <g transform="translate({lx} {ly}) rotate({angle}) scale({size}) translate(-221 -112)" opacity={1-gone}>
    <SoupVessel/>
    {#if empty<1}<ellipse cx={160+60*empty} cy="112" rx={60*(1-empty)} ry={15*Math.sqrt(1-empty)} fill={water} stroke="none"/>{/if}
  </g>
{/if}
{#if head>tail}<path d="M{lx} {ly} Q{lx+32} {ly+4} {bx-10} {by+2}" fill="none" stroke={water} stroke-width="6.2" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{#each cubes as s (s.i)}
  {@const at=.618+.12*s.i/17}
  {@const slip=1-ease(p,at-.085,at)}
  {@const drop=part(p,at,at+.098)}
  {@const x=(-61+48*s.x)*slip}
  {@const y=(8*s.y+.8*Math.sin(40*p+s.i)*heat*(1-lift))*slip}
  {@const sx=lx+size*(x*Math.cos(rad)-y*Math.sin(rad))}
  {@const sy=ly+size*(x*Math.sin(rad)+y*Math.cos(rad))}
  <g transform="translate({mix(sx,bx+42*s.x,drop)} {mix(sy,by+7*s.y-1.6,drop*drop)}) rotate({s.angle+angle*(1-drop)}) scale(.76)">{@render potatoCube()}</g>
{/each}
{#if lift<1}
  <g opacity={1-lift}><ellipse cx="160" cy="112" rx="60" ry="15" stroke="none" fill={water} fill-opacity=".22"/>{@render bubbles(p,heat)}<g transform="translate(162 95)">{@render steam(p,.76*heat)}</g></g>
{/if}
{#if check>0}<g transform="translate({160+48*tested.x+11*(1-check)} {111+8*tested.y-29*(1-check)}) scale(.83)" opacity={Math.min(1,check*4)}>{@render fork()}</g>{/if}
{#each [-27,-12,4,19,32] as dx,i (dx)}
  {@const f=(p*11+i*.32)%1}
  <ellipse cx={bx+dx} cy={by+32+f*20} rx="1.6" ry="2.6" fill={water} stroke="none" opacity={(ease(p,.66,.72)-ease(p,.87,.96))*Math.sin(Math.PI*f)}/>
{/each}
{#if lift>0}<g transform="translate({mix(lx-38,bx,empty)} {mix(ly-12,by-16,empty)})">{@render steam(p,.61*lift)}</g>{/if}
