<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { steak } from './SteakDianeFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { coldCabinet } from './PrawnFennelBisqueFood.svelte';
  import { filmSheet, filmWrap } from './BeefWellingtonFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slice } from './BeefPhoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const columns=Array.from({length:12},(_,i)=>i);
  const fat='M-36 0C-37 -9 -27 -16 -16 -17C-6 -19 0 -15 7 -16C20 -18 33 -12 35 -5Q31 -19 17 -22Q5 -24 -2 -22Q-16 -26 -27 -18Q-38 -11 -36 0Z';
  const seam=[0,-10,-15,-17,-17,-16,-16,-15,-11,-5];
  function seamY(t:number){const u=t*(seam.length-1), n=Math.min(seam.length-2,Math.floor(u));return mix(seam[n],seam[n+1],u-n);}
</script>

{#snippet wrap(close:number)}
  <g transform="scale(.54 .84)" opacity={close}>{@render filmWrap(close)}</g>
{/snippet}
{#if step===7}
  {@const trim=part(p,.12,.69)}
  {@const loosen=ease(p,.69,.93)}
  {@const cutX=mix(-36,35,trim)}
  {@render board()}
  <g transform="translate(161 122) scale(1.86)">
    <defs><g id="{id}-cap"><path d={fat} fill="#f2dcbc" stroke="#b89b81" stroke-width=".95"/><path d="M-30 -14q8 -7 17 -7m16 1q8 -1 16 1" stroke="#fff0d5" fill="none" stroke-width="1.3"/></g></defs>
    {@render steak(0,0)}
    {#if trim<1}<clipPath id="{id}-attached"><rect x={cutX} y="-29" width="79" height="34"/></clipPath><use href="#{id}-cap" clip-path="url(#{id}-attached)"/>{/if}
    {#if trim>0}<clipPath id="{id}-freed"><rect x="-38" y="-29" width={cutX+38} height="34"/></clipPath>
      <g transform="translate({-9*loosen} {-10*loosen}) rotate({-4*loosen} 34 -5)"><use href="#{id}-cap" clip-path="url(#{id}-freed)"/></g>{/if}
    {#if p<.85}<g opacity={1-ease(p,.72,.85)}><ChefKnife transform="translate({cutX} {seamY(trim)-12*(1-ease(p,.015,.12))-9*ease(p,.69,.83)}) rotate(-162) scale(.43) translate(48 22)"/></g>{/if}
  </g>
{:else if step===8}
  {@const close=ease(p,.11,.44)}
  {@const cold=ease(p,.49,.79)}
  {@const tuck=ease(p,.23,.47)}
  <g opacity={cold}>{@render coldCabinet()}</g>
  {#if cold<1}<g transform="translate({-62*cold} {24*cold})" opacity={1-cold}>{@render board()}</g>{/if}
  <g transform="translate({mix(155,215,cold)} {mix(120,41,cold)-13*Math.sin(cold*Math.PI)}) scale({mix(1.67,.67,cold)} {mix(1.67,.39,cold)})">
    {#if close<1}<g transform="scale({.77-.22*close} {.76-.21*close})" opacity={1-close}>{@render filmSheet()}</g>{/if}
    {@render steak(0,0)}
    {#if close>0}<g transform="scale({1+.34*(1-close)} {1+.38*(1-close)})">{@render wrap(close)}</g>{/if}
  </g>
  {#if tuck===1}<g transform="translate(28 29)" opacity={ease(p,.68,.80)}>{@render timer('15 min',part(p,.79,.97))}</g>{/if}
{:else if step===9}
  {@const peel=ease(p,.035,.175)}
  {@const cuts=11*part(p,.19,.68)}
  {@const n=Math.min(10,Math.floor(cuts))}
  {@const f=cuts-n}
  {@const cover=ease(p,.70,.83)}
  {@const cold=ease(p,.84,.97)}
  {@const startX=192}
  {@const size=1.48}
  <g opacity={cold}>{@render fridge()}</g>
  {#if cold<1}<g transform="translate({-59*cold} 0)" opacity={1-cold}>{@render board()}</g>{/if}
  <g transform="translate({mix(156,218,cold)} {mix(120,133,cold)}) scale({1-.63*cold} {1-.60*cold}) translate(-156 -120)">
    {#if cover>0}<g transform="translate(154 125) scale(1.29 1.05)" opacity={cover}>{@render plate()}</g>{/if}
    <defs><g id="{id}-beef">{@render steak(0,0)}</g></defs>
    {#each columns as c (c)}
      {@const left=-39+6.5*c}
      {@const at=Math.min(c,10)+.57}
      {@const s=ease(cuts,at,at+.28)}
      {@const h=.55+.47*Math.sin(Math.PI*(c+.5)/12)}
      {@const x=startX+size*(left+3.25)}
      {@const target=54+c*18.1}
      {#if s<1}
        <clipPath id="{id}-strip{c}"><rect x={left} y="-24" width="6.5" height="48"/></clipPath>
        <g transform="translate({(target-x)*s} {3*s})" opacity={1-s}><g transform="translate({startX} 117) scale({size})"><use href="#{id}-beef" clip-path="url(#{id}-strip{c})"/></g></g>
      {/if}
      {#if s>0}<g transform="translate({mix(x,target,s)} {117+(3+(c%2)*2)*s}) rotate({(c%3-1)*5*s}) scale({(.62+.52*s)*h} {1.8*h})" opacity={s}>{@render slice(0)}</g>{/if}
    {/each}
    {#if peel<1}<g transform="translate({192-46*peel} {117-36*peel}) rotate({-13*peel}) scale({size})" opacity={1-peel}>{@render wrap(1-.7*peel)}</g>{/if}
    {#if p>=.175 && p<.714}
      {@const next=n+(n<10?ease(f,.81,1):0)}
      <g opacity={ease(p,.175,.19)-ease(p,.68,.714)}><ChefKnife transform="translate({startX+size*(-32.5+6.5*next)} {77+60*(part(f,.04,.57)-ease(f,.62,.82))}) rotate(-103) scale(.61) translate(48 22)"/></g>
    {/if}
    {#if cover>0}<g transform="translate(154 {119-36*(1-cover)}) scale(1.02 .70)" opacity={cover}>{@render filmSheet()}</g>{/if}
  </g>
{/if}
