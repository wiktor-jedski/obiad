<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { jar } from './TarbesSaladFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { slice as chilli } from './NuttyChickenCurryFood.svelte';
  import { stew, feed, feeder, slice, veggies } from './BeefCalderetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const scoops=[{src:51,dest:119},{src:112,dest:143},{src:253,dest:160},{src:253,dest:180},{src:253,dest:197}];
  const t=$derived(5*part(p,.035,.67));
  const i=$derived(Math.min(4,Math.floor(t)));
  const f=$derived(t-i);
  const stir=$derived(part(p,.70,.965));
  const angle=$derived(4*Math.PI*stir);
  const pepper=veggies.slice(0,4),roots=veggies.slice(4);
</script>

{#snippet spoonful(n:number)}
  {#if n===0}
    {#each [-6,0,6] as x,j (x)}<g transform="translate({x} {-2+j%2*4}) rotate({j*24}) scale(.72)">{@render chilli()}</g>{/each}
  {:else if n===1}
    <path d="M-12 0q1 -6 8 -6q3 -4 10 -2q8 1 7 6q.4 6 -8 6q-9 2 -17 -4Z" fill="#986858" stroke="#754d41" stroke-width="1.1"/><path d="M-7 -1q4 -4 9 -3m-7 5q3 -2 6 -2" fill="none" stroke="#c6937d" stroke-width="1.3"/>
  {:else}
    <path d="M-10 -.5q-.5 -4 5 -5q2 -5 9 -3q8 0 8 6q1 5 -7 7q-10 2 -15 -5Z" fill="#bc854a" stroke="#8d5d34" stroke-width="1.1"/><path d="M-7 -1q3 -4 11 -3M0 1q3 .3 6 -1.5" fill="none" stroke="#ebba79" stroke-width="1.4"/>
  {/if}
{/snippet}

{#if step===12}
  <Cooker display="SAUTÉ LOW">{@render stew(1,.60+.40*stir,.15,p,false,angle)}</Cooker>
  {@const leave=ease(p,.656,.71)}
  {#if leave<1}<g transform="translate(0 {-28*leave})" opacity={1-leave}>
    <g transform="translate(51 45) scale(.77)">{@render bowl()}
      <g transform="scale({1-ease(t,.06,.25)})">{@render spoonful(0)}</g>
    </g>
    <g transform="translate(112 41) scale(.81 .74)">
      {@render openedCan('bean',0)}
      <path d="M-19 10q19 6 38 0v21q-19 6 -38 0Z" fill="#ad7a67" stroke="#886152" stroke-width="1"/>
      <text x="0" y="25.5" text-anchor="middle" stroke="none" fill="#fff2cd" font-size="9.3" font-family="sans-serif" font-weight="bold">LIVER</text>
      <ellipse rx={16*(1-.66*ease(t,1.05,1.30))} ry="3.5" fill="#9c7061" stroke="none"/>
    </g>
    <g transform="translate(253 82) scale(.53)">
      {@render jar(0,0,0)}
      <path d="M-29 -52Q0 -47 29 -52V-9q0 7 -8 6h-43q-8 -.6 -7 -8Z" fill="#bd8954" stroke="none"/>
      <path d="M-31 -44q31 7 62 0v25q-31 6 -62 0Z" fill="#efd497" stroke="none"/>
      <g transform="translate(-5 -30) scale(2.2)"><PadThaiBite kind="peanut"/></g><g transform="translate(7 -27) rotate(44) scale(2.1)"><PadThaiBite kind="peanut"/></g>
      <ellipse cy="-78" rx="19" ry="3.1" fill="#b17c42" stroke="none"/>
    </g>
  </g>{/if}
  {#each scoops as s,n (s)}
    {@const drop=part(t,n+.56,n+.79)}
    {@const phase=angle+n*.61}
    {#if drop>0 && stir<1}
      <g transform="translate({s.dest+13*Math.sin(angle)*Math.cos(phase)} {mix(74,95+(n%2?4:-3),drop*drop)+3*Math.sin(angle)}) rotate({n*16+25*Math.sin(angle)}) scale({.86*(1+.35*stir)} {.82*(1-.71*stir)})" opacity={1-stir}>{@render spoonful(n)}</g>
    {/if}
  {/each}
  {#if p<.70}
    {@const pick=ease(f,.04,.22)}
    {@const carry=ease(f,.24,.54)}
    {@const back=ease(f,.78,1)}
    {@const from=scoops[i]}
    {@const next=scoops[Math.min(i+1,4)]}
    {@const sx=mix(mix(from.src,from.dest,carry),next.src,back)}
    {@const sy=mix(mix(37+4*pick,76,carry)-8*Math.sin(carry*Math.PI),37,back)-5*Math.sin(back*Math.PI)}
    <g transform="translate({sx} {sy}) rotate({20+33*ease(f,.51,.63)*(1-back)}) scale(.81)" opacity={1-ease(p,.67,.70)}>
      {@render spoon()}
      {#if f<.56 && pick>0}<g transform="translate(0 -3) scale({pick})">{@render spoonful(i)}</g>{/if}
    </g>
  {/if}
  {#if p>.67 && p<1}
    {@const dip=ease(p,.67,.71)-ease(p,.96,.995)}
    <g opacity={dip}><WoodenSpoon x={160+37*Math.cos(angle)} y={96+8*Math.sin(angle)-27*(1-dip)} angle={33+16*Math.sin(angle)}/></g>
  {/if}
{:else if step===13}
  <Cooker display="SAUTÉ LOW">{@render stew(1,1,.15,p)}</Cooker>
  {#each [pepper,roots] as group,g (group)}
    {@const t=part(p,g?.45:.03,g?.96:.54)}
    {@const side=g?1:-1}
    {@const lx=g?123:197}
    {@render feeder(t,lx,51,side)}
    {#each group as v,i (v)}
      {@const pos=feed(t,i,group.length,[-.62,.35,-.32,.68][i],[-.65,-.42,.65,.59][i],160+v.x,96+v.y,lx,51,side)}
      <g transform="translate({pos.x} {pos.y}) rotate({v.a+side*25*Math.sin(pos.fall*Math.PI)}) scale({mix(.96,.73,pos.fall)} {mix(.91,.66,pos.fall)})">{@render slice(v.k,1,i)}</g>
    {/each}
  {/each}
{/if}
