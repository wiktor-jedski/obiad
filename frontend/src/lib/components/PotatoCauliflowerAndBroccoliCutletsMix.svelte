<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { oil, pouringBowl } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { bowl, sieve, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { crown, dough, florets } from './PotatoCauliflowerAndBroccoliCutletsFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const rings=sites(28), dust=sites(30);
  const bowlX=160, bowlY=128;
</script>

{#snippet onion(i:number,cooked:number)}
  <g transform="scale({1.57-.19*cooked} {1.55-.33*cooked})" opacity={1-.24*cooked}>{@render ring(i)}</g>
{/snippet}

{#snippet container()}
  <g transform="translate({bowlX} {bowlY}) scale(1.22 1.02)">{@render bowl()}</g>
{/snippet}

{#snippet panOnions()}
  {@const measure=part(p,0,.24)}
  {@const add=part(p,.235,.49)}
  {@const stir=part(p,.42,.71)}
  {@const soft=ease(p,.46,.74)}
  {@const cool=ease(p,.74,.98)}
  {@const off=ease(p,.72,.86)}
  {@const reach=ease(p,.39,.45)-ease(p,.71,.76)}
  {@render burner(146+81*off,173,.61*(1-off))}
  <g transform="translate({-26*off} {-9*Math.sin(Math.PI*off)-8*off})">
    <Skillet/>{@render oil(ease(measure,.66,.85),1-cool,p)}
    {#if measure<1}{@render oilMeasure(measure,155,120)}{/if}
    {#if p>=.235}
      {#if add<1}{@render pouringBowl(add)}{/if}
      {#each rings as s (s.i)}
        {@const at=.24+s.i*.012}
        {@const slide=1-ease(add,at-.14,at)}
        {@const fall=part(add,at,at+.24)}
        {@const a=.59*ease(add,.02,.34)}
        {@const dx=(-39+25*s.x)*slide}
        {@const dy=4*s.y*slide}
        {@const angle=3.7*stir}
        <g transform="translate({mix(114+dx*Math.cos(a)-dy*Math.sin(a),146+69*(s.x*Math.cos(angle)-s.y*Math.sin(angle)),fall)} {mix(65+dx*Math.sin(a)+dy*Math.cos(a),120+17*(s.x*Math.sin(angle)+s.y*Math.cos(angle)),fall*fall)}) rotate({s.angle+angle*10})">{@render onion(s.i,soft)}</g>
      {/each}
    {/if}
    {#if reach>0}<g opacity={Math.min(1,reach*3)}><WoodenSpoon x={146+47*Math.sin(2*Math.PI*stir)*reach} y={119+11*Math.cos(2*Math.PI*stir)*reach-36*(1-reach)} angle={22+24*Math.sin(2*Math.PI*stir)}/></g>{/if}
    <g transform="translate(153 95)">{@render steam(p,.73*soft*(1-cool))}</g>
  </g>
{/snippet}

{#snippet addOnionEgg()}
  {@const add=part(p,.015,.345)}
  {@const tip=ease(add,.03,.35)}
  {@const exit=ease(add,.76,1)}
  {@const egg=part(p,.32,.61)}
  {@const drop=part(egg,.28,.59)}
  {@const blend=ease(p,.62,.92)}
  {@const stir=part(p,.59,.93)}
  {@const reach=ease(p,.54,.625)-ease(p,.92,.99)}
  {@render container()}
  <g transform="translate(160 126) scale(1.13 1)">{@render dough(blend)}</g>
  {#if exit<1}
    <g transform="translate({138-22*exit} {73-18*exit}) rotate({tip*31}) scale(.52 .48) translate(-243 -120)" opacity={1-exit}>
      <g transform="translate(292 0) scale(-1 1)"><Skillet/>{@render oil(.9,0,p)}</g>
    </g>
  {/if}
  {#if blend<1}
    {#each rings as s (s.i)}
      {@const at=.29+.012*s.i}
      {@const slide=1-ease(add,at-.19,at)}
      {@const fall=part(add,at,at+.21)}
      {@const dx=.52*(-97+69*s.x)*slide}
      {@const dy=.48*17*s.y*slide}
      {@const a=.541*tip}
      {@const spread=mix(18,56,blend)}
      <g transform="translate({mix(138+dx*Math.cos(a)-dy*Math.sin(a),mix(142,160,blend)+s.x*spread,fall)} {mix(73+dx*Math.sin(a)+dy*Math.cos(a),123+s.y*mix(6,13,blend),fall*fall)}) rotate({s.angle+31*tip*(1-fall)}) scale({mix(.62,1,fall)*(1-.52*blend)})" opacity={1-blend}>{@render onion(s.i,1)}</g>
    {/each}
  {/if}
  {#if p>=.32 && blend<1}
    {#if drop>0}<g transform="translate({180-14*blend} {mix(61,124,drop*drop)}) scale({mix(.43,1,drop)*(1+blend*.85)} {mix(.79,1,drop)*(1-.83*blend)})" opacity={1-blend}>{@render eggContents()}</g>{/if}
    {#if egg<1}{@render shells(egg)}{/if}
  {/if}
  {#if reach>0}<g opacity={Math.min(1,reach*3)}><WoodenSpoon x={160+37*Math.sin(4*Math.PI*stir)*reach} y={125+7*Math.cos(4*Math.PI*stir)*reach-37*(1-reach)} angle={26+22*Math.sin(4*Math.PI*stir)}/></g>{/if}
{/snippet}

{#snippet spices(t:number)}
  {@render seasoning(part(t,0,.33),'salt',135,124,33)}
  {#if t>=.33}{@render seasoning(part(t,.33,.65),'pepper',177,124,37)}{/if}
  {#if t>=.65}{@render seasoning(part(t,.65,.99),'nutmeg',159,121,42)}{/if}
{/snippet}

{#snippet knead()}
  {@const pour=part(p,0,.39)}
  {@const tip=ease(pour,.03,.31)}
  {@const add=ease(pour,.26,.84)}
  {@const gone=ease(pour,.81,1)}
  {@const folds=part(p,.37,.93)*3}
  {@const wave=Math.sin(folds*Math.PI)**2}
  {@const press=Math.sin(Math.PI*part(folds%1,.42,.94))}
  {@const smooth=ease(p,.42,.92)}
  {@render container()}
  <g transform="translate({160+6*Math.sin(folds*2*Math.PI)} {126+2*press}) rotate({-4*Math.sin(folds*2*Math.PI)}) scale({1.13*(1-.12*wave+.10*press)} {1+.28*wave-.2*press})">
    {@render dough(1,smooth)}
    {#if smooth<1}
      <g transform="translate(-160 -126)" opacity={1-smooth}>{@render spices(1)}</g>
      {#if add>0}<g transform="translate(-11 -4) scale({add*(1-.35*smooth)} {add*(1-.7*smooth)})" opacity={1-smooth}>
        <path d="M-36 4 Q-30 -2 -23 -3 Q-15 -6 -5 -14 Q0 -18 7 -13 Q13 -7 21 -4 Q31 -1 36 4 Q13 12 -11 10 Q-29 10 -36 4Z" fill="#f2e7ca" stroke="#c2b190" stroke-width="1.2"/>
        <path d="m-15 -4 9 -5 m12 0 8 5" fill="none" stroke="#fff7e2"/>
      </g>{/if}
    {/if}
    {#if wave>.001}
      <!-- The near edge lifts, folds across the floured centre and is compressed back into the mass. -->
      <path d="M-45 8 Q-31 {5-27*wave} -10 {7-31*wave} Q12 {-20*wave} 36 {6-10*wave} Q25 {11-10*press} 0 12 Q-24 18 -45 8Z" fill="#ead39b" stroke="#b89b6d" stroke-width="1.4" opacity={Math.min(1,wave*4)}/>
      <path d="M-26 {8-14*wave} q13 {-11*wave} 26 {-10*wave}" fill="none" stroke="#f8eaca" opacity={wave}/>
    {/if}
  </g>
  {#if gone<1}
    <g transform="translate({143-14*gone} {55-10*gone}) rotate({tip*46}) scale(.61 .56) translate(-70 0)" opacity={1-gone}>
      {@render bowl()}
      {#if add<1}<path d="M-61 1 Q-43 -4 -28 -11 Q-9 -28 3 -23 Q14 -21 27 -12 Q46 -5 61 1 Q23 16 -28 11Z" transform="translate({38*add} 0) scale({1-.49*add} {1-add})" fill="#f5ebd2" stroke="#c3b397"/>{/if}
    </g>
  {/if}
  {#each dust as s (s.i)}
    {@const at=.22+.014*s.i}
    {@const fall=part(pour,at,at+.2)}
    {#if fall>0 && fall<1}<ellipse cx={143+fall*(4+16*s.x)} cy={55+64*fall*fall+4*s.y*fall} rx="2.3" ry="2.1" fill="#f3e7c9" stroke="#c6b895" stroke-width=".55"/>{/if}
  {/each}
{/snippet}

{#snippet foldFlorets()}
  {@const add=part(p,.02,.56)}
  {@const angle=.51*ease(add,.02,.32)}
  {@const gone=ease(add,.78,.99)}
  {@const fold=part(p,.55,.93)}
  {@const reach=ease(p,.48,.59)-ease(p,.91,.99)}
  {@const roll=Math.sin(Math.PI*fold*2)}
  {@render container()}
  <g transform="translate(160 126) scale(1.13 1)">{@render dough(1,1)}</g>
  {#if gone<1}<g transform="translate({143-18*gone} {66-21*gone}) rotate({angle*180/Math.PI}) scale(-.74 .68) translate(60 0)" opacity={1-gone}>{@render sieve()}</g>{/if}
  {#each florets as d,i (d)}
    {@const at=.28+i*.08}
    {@const slide=1-ease(add,at-.16,at)}
    {@const fall=part(add,at,at+.18)}
    {@const dx=(-43+d[0]*.63)*slide}
    {@const dy=d[1]*.54*slide}
    {@const tuck=ease(fold,i*.045,.65+i*.045)}
    <g transform="translate({mix(143+dx*Math.cos(angle)-dy*Math.sin(angle),160+mix(.85,1.13,tuck)*d[0]+7*roll,fall)} {mix(66+dx*Math.sin(angle)+dy*Math.cos(angle),123+d[1]-4*Math.sin(Math.PI*tuck),fall*fall)}) rotate({mix(d[2]*.7+angle*58,d[2],fall)+18*roll}) scale({mix(.61,.39,tuck)} {mix(.61,.33,tuck)})">{@render crown(i>=3)}</g>
  {/each}
  {#if fold>0 && fold<1}<path d="M117 129 Q139 {120-4*roll} 153 126 T198 129 Q186 138 164 134 Q147 136 135 133Z" fill="#ebd39b" stroke="#bc9f69" stroke-width="1" opacity={.88*Math.sin(Math.PI*fold)}/>{/if}
  {#if reach>0}<g opacity={Math.min(1,reach*3)}><WoodenSpoon x={160+40*roll} y={126+6*Math.cos(2*Math.PI*fold)-41*(1-reach)} angle={20+31*roll}/></g>{/if}
{/snippet}

{#if step===11}{@render panOnions()}
{:else if step===12}{@render addOnionEgg()}
{:else if step===13}{@render container()}<g transform="translate(160 126) scale(1.13 1)">{@render dough(1)}</g>{@render spices(p)}
{:else if step===14}{@render knead()}
{:else if step===15}{@render foldFlorets()}{/if}
