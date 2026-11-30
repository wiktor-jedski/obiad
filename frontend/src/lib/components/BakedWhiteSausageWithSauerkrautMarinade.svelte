<svelte:options namespace="svg" />

<script lang="ts">
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { oilMeasure, sauceBowl, spiceBits } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  const herbs=sites(18);
  let {progress:p}:{progress:number}=$props();
  const measures=$derived(part(p,.012,.30)*3);
  const oil=$derived((ease(measures,.65,.82)+ease(measures,1.65,1.82)+ease(measures,2.65,2.82))/3);
  const add=$derived(part(p,.30,.62)*3);
  const stir=$derived(part(p,.795,.957));
  const spin=$derived(stir*5*Math.PI);
  const garnishX=[-19,9,23];
</script>

{#snippet dollop(honey:boolean)}
  {#if honey}
    <path d="M-10 -.6 Q-9 -4 -4 -4 Q1 -5 5 -4 Q11 -3 11 0 Q10 4 2 4.5 Q-8 5 -10 -.6Z" fill="#d68b32" stroke="#b67931" stroke-width="1" />
    <path d="M-7 -.5 Q-4 -3 1 -2.6" stroke="#ffe2a0" stroke-width="1.7" fill="none" />
  {:else}
    <path d="M-13 1 Q-14 -3 -9 -5 Q-4 -6 -3 -10 Q-1 -8 3 -7 Q10 -7 12 -2 Q15 3 6 5 Q-7 7 -13 1Z" fill="#cfaa45" stroke="#a88b36" stroke-width="1.3" />
    <path d="M-9 .7 q4 -4 9 -3" stroke="#f4d276" stroke-width="1.8" fill="none" />
  {/if}
{/snippet}

<g transform="translate(160 120) scale(2.42 2.15)">{@render bowl()}</g>
{#if oil>0}<ellipse cx="160" cy="120" rx={57*Math.sqrt(oil)} ry={9*Math.sqrt(oil)} fill="#ddc16c" stroke="#c2a151" stroke-width="1" />{/if}
{#if measures<3}{@render oilMeasure(measures-Math.floor(measures),160,120)}{/if}

{#each garnishX as site,i (site)}
  {@const t=part(add-i)}
  {@const approach=ease(t,0,.19)}
  {@const release=part(t,.29,.70)}
  {@const landing=ease(t,i===0?.60:.39,.72)}
  {@const leave=ease(t,.75,.99)}
  {@const tip=ease(t,.19,.41)-ease(t,.76,.93)}
  {@const sx=160+site}
  {@const sy=68-32*(1-approach)-28*leave}
  {#if p>=.30 && t>0 && t<1}
    <g transform="translate({sx+32*leave} {sy}) rotate({-17+65*tip}) scale({i===2?.99:.72})" opacity={approach*(1-leave)}>
      {@render spoon()}
      {#if release<1}<g transform="scale({1-.59*release} {1-release})">{#if i===2}{@render spiceBits()}{:else}{@render dollop(i===1)}{/if}</g>{/if}
    </g>
    {#if release>0 && release<1}
      {#if i===0}
        <g transform="translate({sx} {mix(69,120,release*release)}) scale(.69 {.73+.16*Math.sin(release*Math.PI)})">{@render dollop(false)}</g>
      {:else if i===1}
        <path d="M{sx} 69 Q{sx+2} 86 {sx} {mix(70,120,ease(release,0,.27))}" fill="none" stroke="#d49138" stroke-width={3.6*Math.sin(Math.PI*release)} />
      {:else}
        {#each herbs as h (h.i)}
          {@const fall=part(release,h.i*.014,.67+h.i*.014)}
          {#if fall>0 && fall<1}<path transform="translate({sx+h.x*(3+11*fall)} {mix(67,119+4*h.y,fall*fall)}) rotate({h.angle+90*fall})" d="m-1.6 .3 1 -1.2 2 .3 -.9 1.1Z" fill={h.i%2?'#7b8045':'#666b3e'} stroke="none" />{/if}
        {/each}
      {/if}
    {/if}
  {/if}
  {#if landing>0 && stir<1}
    <g transform="translate({160+site*Math.cos(spin)} {120+site*.19*Math.sin(spin)}) scale({Math.sqrt(landing)*(1+.9*stir)} {Math.sqrt(landing)})" opacity={1-stir}>
      {#if i===2}{@render spiceBits()}{:else}{@render dollop(i===1)}{/if}
    </g>
  {/if}
{/each}
{#if p>.62 && stir<1}
  <g opacity={1-stir}>{@render seasoning(part(p,.62,.708),'salt',142,120,25)}
    {#if p>.702}{@render seasoning(part(p,.702,.79),'pepper',177,119,25)}{/if}
  </g>
{/if}
{#if stir>0}<g opacity={stir} transform="translate(160 120) scale(2.42 2.15)">{@render sauceBowl(1)}</g>{/if}
{#if p>.77 && p<1}
  {@const contact=ease(p,.77,.80)-ease(p,.946,1)}
  <g transform="translate({160+39*Math.sin(spin)} {119-5*Math.cos(spin)-28*(1-contact)}) rotate({-9+14*Math.sin(spin)}) scale(.88)" opacity={Math.min(1,contact*4)}>{@render spoon()}</g>
{/if}
