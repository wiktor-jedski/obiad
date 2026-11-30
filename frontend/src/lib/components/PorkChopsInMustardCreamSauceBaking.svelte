<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { batterBowl, beat } from './PancakeBatter.svelte';
  import { timer } from './PadThai.svelte';
  import { casserole, sauce, seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id=$props.id();
  const colors=['#c7a13c','#e4a032','#ffefcf'];
  const measures=[0,0,1,1,1,2];
  const xs=[79,157,236];
  const into=[133,139,155,163,168,188];
</script>

{#snippet portion(type: number)}
  {#if type===1}
    <ellipse rx="12" ry="4.8" fill={colors[1]} stroke="#b67a31" stroke-width="1" /><path d="M-7 -1 q5 -2 9 -1" stroke="#ffe0a2" fill="none" stroke-width="1.7" />
  {:else}
    <path d="M-12 1 Q-11 -3 -7 -4 Q-4 -9 0 -7 Q3 -11 6 -6 Q10 -6 11 -2 Q15 2 9 3 Q-4 6 -12 1Z" fill={colors[type]} stroke={type===0?'#9d7c36':'#c6af88'} stroke-width="1.2" />
    <path d="M-6 -3 q4 -4 7 -2" fill="none" stroke={type===0?'#ebd17b':'#fffbef'} stroke-width="1.3" />
  {/if}
{/snippet}
{#snippet pouringBowl(remaining: number, sourCream: boolean)}
  {@render bowl()}
  {#if remaining>0}
    {@const size=Math.sqrt(remaining)}
    <g transform="translate({64*(1-size)} {2*(1-size)}) scale({size})">
      <ellipse rx="64" ry="13" fill={sourCream ? '#f9efdc' : sauce} stroke="#aa8e5c" stroke-width="1" />
      <path d="M-48 1 q8 -5 19 -6 M26 6 q9 -.5 14 -3" fill="none" stroke="#fff0c7" stroke-width="1.7" />
      {#if sourCream}
        <path d="M-46 0 Q-38 -9 -24 -8 Q-14 -16 2 -10 Q13 -16 24 -8 Q39 -8 48 1 Q10 11 -36 6Z" fill="#fcf3e4" stroke="#d5c6ae" />
      {:else}
        <path d="M-31 1h.5 m21 -5h1 m9 6h1 m20 -5h1 m7 5h.5" stroke="#786240" stroke-width="2" />
      {/if}
    </g>
  {/if}
{/snippet}
{#snippet base()}
  {@const time=part(t,.02,.62)*6}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const carry=ease(f,.04,.32)}
  {@const drop=ease(f,.35,.68)}
  {@const back=ease(f,.7,.98)}
  {@const whisk=part(t,.60,.99)}
  {@const blend=ease(whisk,.12,.87)}
  {#each xs as x,k (x)}
    {@const count=k===0?2:k===1?3:1}
    {@const first=k===0?0:k===1?2:5}
    {@const remaining=1-(Math.min(count,Math.max(0,n-first))+(measures[n]===k ? carry : 0))/count}
    <g transform="translate({x} {49-15*blend}) scale(.44 .43)" opacity={1-blend}>
      {@render bowl()}
      <g transform="scale({Math.sqrt(remaining)})">
        <ellipse rx="59" ry="11" fill={colors[k]} stroke="none" />
        {#if k!==1}<g transform="scale(2.4 1.65)">{@render portion(k)}</g>{:else}<path d="M-39 1 q10 -6 22 -5" fill="none" stroke="#ffe1a3" stroke-width="3" />{/if}
      </g>
    </g>
  {/each}
  <g transform="translate(161 133) scale(1.13 .98)">{@render bowl()}<g opacity={blend}>{@render batterBowl('#cca752',.66)}</g></g>
  {#each measures as k,i (i)}
    {@const landed=ease(time-i,.52,.73)}
    {#if landed>0}<g transform="translate({into[i]} {134+(i%2)*2}) scale({landed*(1+.3*blend)} {.83*landed})" opacity={1-blend}>{@render portion(k)}</g>{/if}
  {/each}
  {#if t<.66}
    {@const sx=mix(mix(xs[measures[n]],into[n],carry),xs[measures[Math.min(5,n+1)]],back)}
    {@const sy=mix(mix(46,94,carry)-17*Math.sin(Math.PI*carry),46,back)-10*Math.sin(Math.PI*back)}
    <g transform="translate({sx} {sy}) rotate({12-46*drop*(1-back)}) scale(.76)" opacity={1-ease(t,.61,.66)}>{@render spoon()}
      <g transform="scale({1-drop})">{@render portion(measures[n])}</g>
    </g>
    {#if drop>0 && drop<1}
      {#if measures[n]===1}<path d="M{sx-7} {sy+4} Q{sx-11} {sy+18} {into[n]} {mix(sy+5,134,part(drop,0,.49))}" fill="none" stroke={colors[1]} stroke-width={3.7*Math.sin(Math.PI*drop)} />
      {:else}<g transform="translate({mix(sx-5,into[n],drop)} {mix(sy+5,134,drop*drop)}) scale(.67)">{@render portion(measures[n])}</g>{/if}
    {/if}
  {/if}
  {@render beat(160,134,whisk)}
{/snippet}

{#snippet cream()}
  {@const amount=ease(t,.14,.83)}
  {@const tilt=ease(t,.02,.16)-ease(t,.81,.94)}
  {@const leave=ease(t,.84,1)}
  {@const blend=ease(t,.22,.94)}
  <g transform="translate(161 133) scale(1.13 .98)">{@render batterBowl(`hsl(${42+2*blend} ${55+5*blend}% ${56+25*blend}%)`,.66+.34*amount)}</g>
  <g transform="translate({125-22*leave} {68-23*leave}) rotate({44*tilt}) scale(.63) translate(-71 0)" opacity={1-leave}>
    {@render pouringBowl(1-amount,true)}
  </g>
  {#each [0,1,2] as i (i)}
    {@const at=.16+.210*i}
    {@const pour=part(t,at,at+.18)}
    {#if pour>0 && pour<1}
      <path d="M125 68 Q129 78 132 131" fill="none" stroke="#f9efdc" stroke-width={8-2*i} stroke-linecap="round" pathLength="1" stroke-dasharray="{part(pour,0,.32)-part(pour,.62,1)} 2" stroke-dashoffset={-part(pour,.62,1)} />
    {/if}
    {@const swirl=ease(t,at+.045,at+.13)-ease(t,at+.16,at+.31)}
    <path d="M128 132 q10 -5 22 -2 t27 1 q11 -1 16 -4" fill="none" stroke="#fff4de" stroke-width="3.6" opacity={swirl} />
  {/each}
  {@render beat(164,133,part(t,.06,.98))}
{/snippet}

{#snippet seasonSauce()}
  <g transform="translate(161 133) scale(1.13 .98)">{@render batterBowl(sauce)}</g>
  {@render seasoning(part(t,0,.36),'salt',135,133,27)}
  {#if t>.3}{@render seasoning(part(t,.30,.67),'pepper',168,132,34)}{/if}
  {#if t>.61}{@render seasoning(part(t,.61,.98),'nutmeg',184,134,27)}{/if}
{/snippet}

{#snippet pourOver()}
  {@const tilt=ease(t,.035,.20)-ease(t,.77,.94)}
  {@const trail=part(t,.2,.79)}
  {@const cover=ease(trail)}
  {@const x=88+157*cover+10*(1-ease(t,0,.15))}
  {@const angle=44*tilt}
  {@const leave=ease(t,.83,.99)}
  {@render casserole(id,cover)}
  {#if leave<1}
    <g transform="translate({x+2+20*leave} {71-22*leave}) rotate({angle}) scale(.62) translate(-71 0)" opacity={1-leave}>
      {@render pouringBowl(1-cover,false)}
    </g>
  {/if}
  {#if t>.15 && t<.83}
    {@const front=part(t,.15,.22)}
    {@const tail=part(t,.76,.83)}
    <path d="M{x+2} 71 Q{x+6} 82 {x} 122" fill="none" stroke={sauce} stroke-width="7" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} />
  {/if}
{/snippet}

{#snippet bake()}
  {@const slide=ease(t,.04,.26)}
  {@const door=1-ease(t,.26,.38)+ease(t,.82,.97)}
  {@const cook=ease(t,.4,.82)}
  <KitchenOven heat={1} {door} setting="200°C" fanSetting="175°C">
    <g transform="translate(160 {mix(157,109,slide)}) scale({mix(.86,.64,slide)} {mix(.79,.52,slide)}) translate(-160 -123)">{@render casserole(id,1,cook)}</g>
  </KitchenOven>
  <g transform="translate(-12 33) scale(.8)" opacity={ease(t,.28,.40)}>{@render timer('~45 min',cook)}</g>
{/snippet}

{#if step===7}{@render base()}
{:else if step===8}{@render cream()}
{:else if step===9}{@render seasonSauce()}
{:else if step===10}{@render pourOver()}
{:else if step===11}{@render bake()}{/if}
