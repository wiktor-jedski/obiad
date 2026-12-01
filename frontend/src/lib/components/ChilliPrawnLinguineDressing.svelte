<svelte:options namespace="svg" />
<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { lime, limeHalf } from './ThaiSteamedFishFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { zest, zestSites, dressingBowl, ids } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fruit=[73,248];
  const spoons=[{x:111,size:.80,sugar:false},{x:132,size:.80,sugar:false},{x:189,size:.60,sugar:true},{x:201,size:.60,sugar:true}];
</script>

{#snippet zestLimes()}
  {@const lift=ease(p,.85,.99)}
  {@render board()}
  <g transform="translate(161 136) scale(.8 .76)">{@render bowl()}</g>
  {#each zestSites as s (s.i)}
    {@const release=(s.i<16?.11:.53)+(s.i%16)*.017}
    {@const fall=part(p,release,release+.09)}
    {#if p>=release}<g transform="translate({mix(149+s.i%7*3,161+14*s.x,fall)} {mix(99+s.i%4*2,136+3.1*s.y,fall*fall)}) rotate({s.angle+65*(1-fall)}) scale(.83)">{@render zest(s.i)}</g>{/if}
  {/each}
  {#if lift<1}<g transform="translate({38+78*lift} {2-116*lift}) scale(.76)"><BoxGrater/></g>{/if}
  {#each fruit as x,i (x)}
    {@const t=part(p,i*.42,.45+i*.42)}
    {@const contact=ease(t,0,.18)-ease(t,.82,1)}
    {@const stroke=(1-Math.cos(4*Math.PI*part(t,.18,.82)))*.5}
    <g transform="translate({mix(x,156-10*stroke,contact)} {mix(139,53+39*stroke,contact)}) rotate({i*36-18+39*stroke}) scale(.82)">{@render lime(ease(t,.18,.82))}</g>
  {/each}
{/snippet}

{#snippet juiceLimes()}
  {@const cutting=2*part(p,.015,.29)}
  {@const k=Math.min(1,Math.floor(cutting))}
  {@const f=cutting-k}
  {@const squeeze=4*part(p,.31,.98)}
  {@render board()}
  <defs>{#each ids as side (side)}<clipPath id="{id}-lime{side}"><rect x={side===-1?-34:0} y="-30" width="34" height="60"/></clipPath>{/each}</defs>
  {@const juice=(ease(squeeze,.34,.65)+ease(squeeze,1.34,1.65)+ease(squeeze,2.34,2.65)+ease(squeeze,3.34,3.65))/4}
  <g transform="translate(161 136)">{@render dressingBowl(juice,0)}</g>
  {#each fruit as fx,i (fx)}
    {@const split=ease(cutting-i,.49,.79)}
    {#each ids as side,j (side)}
      {@const t=part(squeeze-i*2-j)}
      {@const raised=ease(t,0,.27)-ease(t,.74,1)}
      {@const press=ease(t,.29,.49)-.52*ease(t,.62,.75)}
      {@const rx=fx+side*17*split}
      {@const cx=mix(rx,159+side*6,raised)}
      {@const cy=mix(139,72,raised)}
      <g transform="translate({cx} {cy}) rotate({(i*36-18)*(1-split)+side*(19*split+140*raised)}) scale({.82*(1-.28*press)} {.82*(1-.10*press)})">
        {#if split<1}<g opacity={1-split} clip-path="url(#{id}-lime{side})">{@render lime(1)}</g>{/if}
        {#if split>0}<g opacity={split} transform="scale(.9 .82)">{@render limeHalf(true)}</g>{/if}
      </g>
      {@render stream(`M${159+side*6} 73 Q${162+side*9} 99 ${161+side*4} 135`,.30,.65,t,'#c7ce79',2.9)}
    {/each}
  {/each}
  {#if p<.31}
    {@const hit=ease(f,.08,.49)-ease(f,.55,.80)}
    {@const cx=mix(fruit[k],fruit[1],ease(f,.8,1))}
    <g opacity={1-ease(p,.29,.31)}><ChefKnife transform="translate({cx} {106+47*hit}) rotate({-101+k*7}) scale(.72) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet portion(sugar:boolean)}
  {#if sugar}<path d="M-11 0 Q-8 -3 -5 -5 Q-2 -10 2 -7 Q7 -3 10 -.8 Q4 3 -8 3Z" fill="#fffcdf" stroke="#cabb9a" stroke-width="1"/><path d="m-4 -1 1 -1 m4 -1 .8 -.5" stroke="#d7cdb5"/>
  {:else}<path d="M-13 1 Q-15 -4 -7 -5 Q-4 -10 1 -10 Q1 -6 6 -6 Q13 -6 14 -1 Q10 4 2 4 Q-9 5 -13 1Z" fill="#fff7de" stroke="#c4b799" stroke-width="1.3"/><path d="M-8 -2 q3 -3 7 -3" stroke="#e3d9bb" fill="none"/>{/if}
{/snippet}

{#snippet whiskDressing()}
  {@const t=4*part(p,.015,.405)}
  {@const stir=part(p,.56,.87)}
  {@const cream=ease(stir,.12,.87)}
  {@const aside=ease(p,.88,1)}
  {@render board()}
  <g transform="translate({161+60*aside} {136-17*aside})">
    {@render dressingBowl(1,cream,ease(p,.49,.6))}
    {#each spoons as s,i (s)}
      {@const drop=ease(t-i,.38,.72)}
      {#if drop>0 && cream<1}<g transform="translate({(s.x-161)*.56 + 8*Math.sin(stir*18)*cream} {mix(-71,(i%2?3:-2),drop*drop)}) scale({s.size*drop} {s.size*drop*(1-.42*drop)})" opacity={1-cream}>{@render portion(s.sugar)}</g>{/if}
    {/each}
    {#if stir>0 && stir<1}<path d="M-29 -1q12 -6 31 -4t23 3 M-1 6q12 2 23 -2" fill="none" stroke="#fff8da" stroke-width="2" opacity={Math.sin(Math.PI*stir)}/>{/if}
  </g>
  {#each spoons as s,i (s)}
    {@const f=t-i}
    {#if f>=0 && f<1}
      {@const drop=ease(f,.32,.49)}
      {@const sx=mix(s.x+45,161+(s.x-161)*.56,ease(f,0,.26))}
      <g transform="translate({sx+54*ease(f,.72,1)} {65-27*ease(f,.72,1)}) rotate({12+42*ease(f,.25,.44)}) scale({s.size})" opacity={1-ease(f,.72,1)}>
        {@render spoon()}{#if drop<1}<g transform="scale({1-drop})">{@render portion(s.sugar)}</g>{/if}
      </g>
    {/if}
  {/each}
  {@render season(part(p,.38,.505),146,135)}{@render season(part(p,.475,.60),174,136,true)}
  {@render beat(160,134,stir)}
{/snippet}

{#if step===1}{@render zestLimes()}{:else if step===2}{@render juiceLimes()}{:else if step===3}{@render whiskDressing()}{/if}
