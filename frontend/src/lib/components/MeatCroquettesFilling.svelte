<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat, measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cookedDie, chunk, grain, mince, stockColor } from './MeatCroquettesFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dice=grain.slice(0,32);
  const load=grain.slice(0,24);
</script>

{#snippet stir(t:number,x:number,y:number,span=40)}
  {@const enter=ease(t,0,.13)}{@const leave=ease(t,.87,1)}
  {#if t>0 && t<1}<g opacity={enter-leave}><WoodenSpoon x={x+span*Math.sin(t*21)} y={y+6*Math.cos(t*21)-30*(1-enter+leave)} angle={24+15*Math.cos(t*21)}/></g>{/if}
{/snippet}
{#snippet cookedMeat(i:number)}
  <path d="M-12 1 q0 -7 7 -9 l9 2 7 -2 2 7 -7 5 -11 2Z" fill={i%3===0?'#946f54':'#c6a37e'} stroke={i%3===0?'#71543f':'#9e7f60'} stroke-width="1.3"/>
  <path d="M-8 2 q5 -6 12 -5 M-3 5 l8 -5" stroke={i%3===0?'#bd9979':'#efcfaa'} stroke-width="1.45" fill="none"/>
{/snippet}
{#snippet ingredient(i:number)}
  {#if i<13}{@render cookedMeat(i)}{:else if i<19}{@render chunk(0)}{:else}{@render cookedDie(1)}{/if}
{/snippet}
{#if step===16}
  {@const gold=ease(p,.50,.92)}
  {@const spoon=part(p,.36,.95)}
  {@render burner(146,170,1)}<Skillet/>{@render fat(ease(p,.068,.216),.32)}
  <g transform="translate({86-130*ease(p,.42,.55)} 62) rotate({16*ease(p,.16,.34)}) scale(.57)">{@render plate()}</g>
  {#each dice as g (g.i)}
    {@const d=ease(p,.18+g.i*.005,.345+g.i*.005)}
    <g transform="translate({mix(86+g.x*36,146+g.x*74,d)+4*gold*Math.sin(g.i+spoon*20)} {mix(60+g.y*6,120+g.y*20,d*d)+2*gold*Math.cos(g.i+spoon*20)}) rotate({g.angle+26*gold}) scale({.94-.14*gold})">{@render cookedDie(gold)}</g>
  {/each}
  {#if p<.3}{@render oilBottle(p)}{/if}{@render stir(spoon,146,119,51)}
{:else if step===17}
  {@const crank=part(p,.19,.92)}
  {@const angle=crank*Math.PI*10}
  {@const made=ease(p,.26,.92)}
  <!-- Cast grinder: hopper, horizontal auger, perforated die, table clamp and crank. -->
  <path d="M157 144 h108 v9 H157Z" fill="#bd9976" stroke="#816549"/>
  <path d="M193 107 h25 l-4 38 h-23Z M186 149 h10 v13 h22 v-12 h6 v21 h-38Z" fill="#829496" stroke="#516266"/>
  <path d="M202 144 v17 m-8 2 h18" fill="none" stroke="#535f61" stroke-width="3"/>
  <g transform="translate(234 107)"><path d="M0 0 L23 {-26*Math.cos(angle)}" fill="none" stroke="#5d6e72" stroke-width="7"/><ellipse cx="28" cy={-26*Math.cos(angle)} rx="11" ry="4.7" fill="#ae8059"/></g>
  <path d="M140 96 Q171 95 179 90 L186 74 214 73 219 93 231 97 Q237 106 229 115 Q190 123 143 119Z" fill="#a8b8b7" stroke="#596e70"/>
  <path d="M163 57 Q194 53 229 57 L212 79 H185Z" fill="#b9c9c7" stroke="#667b7a"/><ellipse cx="196" cy="57" rx="33" ry="6.8" fill="#718380"/>
  <ellipse cx="140" cy="107" rx="11" ry="15" fill="#d5ded6" stroke="#5f7475"/>
  {#each [-1,0,1] as col (col)}{#each [-1,0,1] as row (row)}<ellipse cx={140+col*4.4} cy={107+row*6} rx="1.5" ry="2" fill="#606f6b" stroke="none"/>{/each}{/each}
  {@const tip=ease(p,.04,.21)}
  {@const leave=ease(p,.76,.87)}
  <g transform="translate({mix(95,124,tip)-44*leave} {35-9*tip}) rotate({16*tip}) scale(.78)" opacity={1-leave}>
    {@render plate()}<ellipse rx={63*(1-ease(p,.62,.75))} ry="9" fill="#d6b465" stroke="none"/>
  </g>
  {#each load as g (g.i)}
    {@const d=ease(p,.16+g.i*.019,.30+g.i*.019)}
    {@const group=g.i<13?-27:g.i<19?4:31}
    {@const x=group+g.x*(g.i<13?46:17)}
    {#if d<1}<g transform="translate({mix(mix(95,124,tip)+x,196+4*g.x,d)} {mix(31-9*tip+x*.28*tip+g.y*11,59,d*d)}) rotate({g.angle+26*tip+15*d}) scale({.72*(1-ease(d,.94,1))})">{@render ingredient(g.i)}</g>{/if}
  {/each}
  {#if p>.62 && p<.77}<path d="M185 44 Q190 47 195 56" stroke="#d7b462" fill="none" stroke-width={3*(ease(p,.62,.66)-ease(p,.73,.77))}/>{/if}
  <g transform="translate(106 155) scale(.74)">{@render bowl()}{#if made>0}<g transform="translate(0 {3-4*made}) scale({Math.sqrt(made)})">{@render mince()}</g>{/if}</g>
  {#each [-1,0,1] as row (row)}
    {@const length=ease(p,.22,.33)-ease(p,.85,.94)}
    {#if length>0}<path d="M136 {107+row*5} q-15 -1 -17 8 t-6 15 q-3 8 -8 12" stroke={row===0?'#977252':'#b59170'} stroke-width="3.4" fill="none" pathLength="1" stroke-dasharray="{length} 2"/>{/if}
  {/each}
{:else if step===18}
  {@const clock=part(p,.035,.94)*3}
  {@const n=Math.min(2,Math.floor(clock))}
  {@const f=clock-n}
  {@const into=ease(f,.16,.40)}
  {@const tip=ease(f,.04,.16)-ease(f,.40,.52)}
  {@const wet=(n+into)/3}
  {@const mixed=(n+ease(f,.44,.89))/3}
  <g transform="translate(157 128)">{@render bowl()}{@render mince(mixed,mixed)}
    <ellipse cx="-9" cy="-2" rx={23*(into-ease(f,.45,.87))} ry={5*(into-ease(f,.45,.87))} fill={stockColor} opacity=".8" stroke="none"/>
  </g>
  <g transform="translate({143+72*ease(p,.90,.99)} {64-27*ease(p,.90,.99)}) rotate({-64*tip}) scale(.7) translate(27 25)" opacity={1-ease(p,.90,.99)}>{@render measuringCup(.63-.49*wet,stockColor)}</g>
  {#if f>.13 && f<.44}<path d="M143 64 q-7 12 -1 61" stroke={stockColor} stroke-width={3.5*(ease(f,.13,.18)-ease(f,.38,.44))} fill="none"/>{/if}
  {@render stir(part(f,.43,.98),157,125,34)}
{:else if step===19}
  <g transform="translate(157 128)">{@render bowl()}{@render mince(1)}</g>
  {@render seasoning(part(p,0,.57),'salt',139,127,29)}
  {#if p>.40}{@render seasoning(part(p,.40,.97),'pepper',170,126,37)}{/if}
{:else if step===28}
  {@const move=ease(p,.05,.43)}
  {@const soften=ease(p,.40,.67)}
  {@const stirred=ease(p,.58,.96)}
  <g transform="translate({121*move} 0)" opacity={1-move}>{@render fridge()}</g>
  <g transform="translate({mix(218,155,move)} {mix(111,126,move)-17*Math.sin(Math.PI*move)}) scale({mix(.49,1,move)})">{@render bowl()}
    <g transform="translate(0 {-2*(1-soften)}) scale({.87+.13*soften} {1.15-.15*soften})">{@render mince(.79+.21*soften,stirred)}</g>
    <path d="M-37 1 q16 -14 30 -9 M6 -6 q12 -2 25 4 M-12 9 q15 -9 26 -6" stroke="#d0ac83" opacity={(1-stirred)*.8} stroke-width="2.1" fill="none"/>
    {#each grain.slice(0,16) as g (g.i)}<circle cx={g.x*49} cy={g.y*9} r="1" fill="#4d4234" stroke="none"/>{/each}
  </g>
  {@render stir(part(p,.53,1),155,124)}
{/if}
