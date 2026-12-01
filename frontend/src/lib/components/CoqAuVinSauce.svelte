<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { spoon, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { softButter } from './PaprikaCreamPorkStewFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { pool } from './CoqAuVinFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const crumbs=[[-23,3],[-25,0],[-13,-7],[-13,-2],[-5,4],[2,1],[-29,6],[-8,2],[-22,-4]];
  const portions=[-13,-5,4,13];
</script>

{#snippet paste()}
  <path d="M-23 5q-5 -3 1 -8q1 -6 8 -6q6 -7 12 -3q10 -4 15 1q8 1 8 7q3 6 -5 9q-12 5 -19 2q-12 2 -20 -2Z" fill="#e4c487" stroke="#b4925b" stroke-width="1.4"/><path d="M-16 -2q8 -5 16 -4m-10 10q8 -5 18 -3m-4 -9 6 .5" stroke="#f8e2a8" stroke-width="2.3" fill="none"/>
{/snippet}
{#snippet mash()}
  {@const t=3*part(p,.12,.87)}
  {@const pass=Math.min(2,Math.floor(t))}
  {@const f=t-pass}
  {@const push=ease(f,.15,.68)}
  {@const together=(pass+push)/3}
  {@const press=ease(f,0,.16)-ease(f,.72,.99)}
  {@const lift=ease(p,.87,.97)}
  <g transform="translate(153 121) scale(1.38)">
    {@render bowl()}
    {#if together<1}<g opacity={1-together}>
      <g transform="translate({-6+10*together} 0) scale({1-.4*together})"><path d="M-34 5q2 -5 8 -6q6 -8 12 -8q5 -7 11 0q8 2 14 12q-19 8 -45 2Z" fill="#f6ecd4" stroke="#cebfa1" stroke-width="1.2"/>{#each crumbs as c (c)}<circle cx={c[0]} cy={c[1]} r="1.3" fill="#dbcaab" stroke="none"/>{/each}</g>
      <ellipse cx={22-13*together} cy="5" rx="18" ry="4.9" fill="#d5b14f" stroke="#b99a45" stroke-width="1"/><g transform="translate({22-22*together} {-4+5*together}) scale(.63)">{@render softButter(0)}</g>
    </g>{/if}
    {#if together>0}<g transform="scale({.55+.81*together} {.68+.12*together})" opacity={Math.min(1,together*1.6)}>{@render paste()}</g>{/if}
  </g>
  {#if lift<1}
    {@const sx=153+mix(pass%2?-26:28,pass%2?25:-24,push)}
    <g transform="translate({sx+48*lift} {121-34*(1-press)-24*(1-ease(p,0,.13))-19*lift}) rotate({-24+10*press}) scale(.91 {.92-.35*press})" opacity={1-lift}>{@render spoon()}<path d="M-11 0Q-3 -8 9 -5" stroke="#f3f5ec" stroke-width="1.8" fill="none"/></g>
  {/if}
{/snippet}
{#snippet thickening()}
  {@const whisk=step===20}
  {@const t=4*part(p,.19,.95)}
  {@const index=Math.min(3,Math.floor(t))}
  {@const f=t-index}
  {@const stir=ease(f,.35,.47)-ease(f,.90,1)}
  {@const rotation=part(f,.38,.94)*Math.PI*4}
  {@const thick=whisk?.37+.20*(index+ease(f,.36,.83))/4:.57+.43*ease(p,.12,.83)}
  <g transform="translate(146 115) scale(.83) translate(-160 -93)">{@render casserole(whisk?.37+.21*ease(p,.04,.16):.39)}
    <g transform="translate(160 93)">{@render pool(1-.12*(thick-.37),thick)}{@render bubbling(p,whisk?.30+.18*ease(p,.02,.17):.27)}{@render vapour(p,.31)}</g>
  </g>
  {#if whisk}
    <g transform="translate(65 68) scale(.56)">{@render bowl()}</g>
    {#each portions as dx,i (dx)}
      {@const u=t-i}
      {@const scoop=ease(u,0,.093)}
      {@const across=ease(u,.093,.24)}
      {@const fall=ease(u,.23,.38)}
      {@const blend=ease(u,.41,.83)}
      {@const x=mix(65+dx,139,across)}
      {@const y=68-13*scoop-8*Math.sin(Math.PI*across)+60*fall}
      {#if u>=0 && u<.42 && p>.17}<g transform="translate({x+24*ease(u,.24,.42)} {68-13*scoop-8*Math.sin(Math.PI*across)-4*ease(u,.27,.42)}) rotate({-38*ease(u,.18,.27)}) scale(.64)" opacity={1-ease(u,.29,.42)}>{@render spoon()}</g>{/if}
      {#if blend<1}<g transform="translate({x+19*Math.sin(Math.PI*blend)} {y}) scale({.29*(1-.84*blend)} {.34*(1-.84*blend)})" opacity={1-blend}>{@render paste()}</g>{/if}
    {/each}
    {@const enter=ease(p,.14,.23)-ease(p,.95,.99)}
    {#if enter>0}<g transform="translate({139+23*Math.sin(rotation)*stir+28*(1-stir)} {112+4*Math.sin(rotation*2)*stir-18*(1-enter)-8*(1-stir)}) rotate({20+14*Math.sin(rotation)}) scale(.96)" opacity={enter}><BalloonWhisk/></g>{/if}
    {#if stir>0}<path d="M127 114q6 5 17 2t17 -3" fill="none" stroke="#d5a28c" stroke-width="1.8" opacity={stir*(1-ease(f,.65,.86))}/>{/if}
  {:else}
    {@render clock(59,50,'1–2 min',part(p,.04,.82))}
    {@const dip=ease(p,.56,.67)}
    {@const lift=ease(p,.72,.89)}
    {#if dip>0}
      <g transform="translate({185-17*dip+9*lift} {83+31*dip-33*lift}) rotate(19) scale(.82)" opacity={Math.min(1,4*dip)}>{@render spoon()}<ellipse rx="12.4" ry="6.4" transform="rotate(-22)" fill="#693a33" stroke="#8c5346" stroke-width="1.1" opacity={ease(p,.66,.72)}/></g>
      {#if lift>0 && lift<.94}<path d="M{175+6*lift} {111-30*lift}Q{177+4*lift} 106 174 114" stroke="#814a3d" fill="none" stroke-width={4*(1-lift)}/>{/if}
    {/if}
  {/if}
{/snippet}
{#if step===19}{@render mash()}{:else}{@render thickening()}{/if}
