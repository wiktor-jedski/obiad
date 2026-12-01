<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { filling as cottage } from './CheeseBurekFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { curd } from './PierogiFood.svelte';
  export { herb, mound };
  const flecks = sites(16);
</script>

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { salt } from './RatatouilleFood.svelte';

  let { progress: p }: { progress: number } = $props();
  // Match the resting feta crumbs in the preceding CheeseBurekPrep scene.
  const crumbs = Array.from({length:44},(_,i) => ({i,x:Math.cos(i*2.4)*Math.sqrt(i/44)*57,y:Math.sin(i*2.4)*Math.sqrt(i/44)*10-3}));
  const heaps = [[-15,-2,-29,-3], [0,-5,2,-6], [14,0,29,1], [-3,1,-1,4]];
  const stir = $derived(part(p,.62,.94));
  const blended = $derived(ease(stir,.02,.94));
</script>

{#snippet herb(i: number)}
  {#if i%2}<g transform="scale(.7)">{@render chopped()}</g>
  {:else}
    <path d="M-3.5 .2 l5-2.7 2 2.4 -5.3 2.5Z" fill="#658e51" stroke="#3e6741" stroke-width=".65" />
    <ellipse cx="-2.5" cy="1.3" rx="1" ry="1.25" transform="rotate(-35 -2.5 1.3)" fill="#a6bd75" stroke="#467544" stroke-width=".65" />
  {/if}
{/snippet}

{#snippet mound()}
  <g transform="scale(1.58 1.06)">{@render cottage()}</g>
  {#each flecks as b (b.i)}
    <g transform="translate({b.x*31} {b.y*9-1}) rotate({b.angle}) scale(.7)">
      {#if b.i%3 === 0}{@render curd()}{:else}{@render herb(b.i)}{/if}
    </g>
  {/each}
{/snippet}

<g transform="translate(160 125)">{@render bowl()}</g>
{#if blended<1}
  <g opacity={1-blended}>
    {#each crumbs as c (c.i)}
      <g transform="translate({160+c.x*(1-.38*blended)} {125+c.y}) rotate({(c.i%7-3)*14}) scale({.65+.13*(c.i%4)})">{@render curd()}</g>
    {/each}
  </g>
{/if}

{#snippet cottageCheese()}
  {@const t = part(p,0,.26)}
  {@const tilt = ease(t,.06,.36)-ease(t,.82,1)}
  {@const angle = 55*tilt*Math.PI/180}
  {#if t<1}
    <g transform="translate(112 {55-24*ease(t,.82,1)}) rotate({55*tilt}) translate(-28 0) scale(.97)" opacity={1-ease(t,.82,1)}>
      {@render prepBowl()}
    </g>
  {/if}
  {#if blended<1}
    {#each heaps as h,i (h)}
      {@const slide = ease(t,.10+i*.068,.30+i*.068)}
      {@const fall = part(t,.30+i*.068,.55+i*.068)}
      {@const dx = (h[0]-28)*(1-slide)}
      {@const dy = h[1]*(1-slide)}
      {@const x = mix(112+dx*Math.cos(angle)-dy*Math.sin(angle),160+h[2],fall)}
      {@const y = mix(55+dx*Math.sin(angle)+dy*Math.cos(angle),122+h[3],fall*fall)}
      <g transform="translate({x+5*Math.sin(stir*Math.PI*4)} {y}) rotate({55*tilt*(1-fall)}) scale({mix(.62,1.04,fall)} {mix(.70,.8,fall)})" opacity={1-blended}>{@render cottage()}</g>
    {/each}
  {/if}
{/snippet}

{#snippet lemonJuice()}
  {@const t = part(p,.235,.435)}
  {@const tip = ease(t,.64,.78)-ease(t,.88,1)}
  {@const fill = ease(t,.24,.55)-ease(t,.66,.85)}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.09)-ease(t,.92,1)}>
      {@render lemonSqueeze(part(t,0,.66),165,41,82,.85)}
      <g transform="translate(165 83) rotate({-43*tip}) scale(.91)">
        {@render spoon()}
        {#if fill>0}<ellipse rx={10.8*Math.sqrt(fill)} ry={4.6*fill} fill="#e8d585" stroke="#bfa961" stroke-width=".8" />{/if}
      </g>
      {#each [0,1,2,3] as i (i)}
        {@const drop = part(t,.68+i*.03,.81+i*.03)}
        {#if drop>0 && drop<1}<ellipse cx={155-3*drop+i%2} cy={89+33*drop*drop} rx="1.7" ry="3" fill="#ead88b" stroke="#b7a56c" stroke-width=".65" />{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet season()}
  {@const seasoning = part(p,.396,.514)}
  {@const t = part(p,.477,.645)}
  {@const angle = -55*(ease(t,.06,.32)-ease(t,.78,1))}
  {@const rad = angle*Math.PI/180}
  {#if seasoning>0 && seasoning<1}
    {@render salt(178,69,seasoning)}
    {#each flecks as b (b.i)}
      {@const drop = part(seasoning,.16+b.i*.026,.41+b.i*.026)}
      {#if drop>0 && drop<1}<circle cx={177+b.x*(2+10*drop)} cy={69+(51+b.y*6)*drop*drop} r="1.2" fill="#fffdf3" stroke="#b9ac92" stroke-width=".6" />{/if}
    {/each}
  {/if}
  {#if t>0 && t<1}
    <g transform="translate(195 {65-28*ease(t,.81,1)}) rotate({angle}) translate(20 0) scale(.72)" opacity={ease(t,0,.10)-ease(t,.8,1)}>{@render prepBowl()}</g>
  {/if}
  {#if t>0 && blended<1}
    {#each flecks as b (b.i)}
      {@const slide = ease(t,.09+b.i*.012,.30+b.i*.012)}
      {@const fall = part(t,.30+b.i*.012,.56+b.i*.012)}
      {@const dx = (20+b.x*12)*(1-slide)}
      {@const dy = b.y*2*(1-slide)}
      <g transform="translate({mix(195+dx*Math.cos(rad)-dy*Math.sin(rad),172+b.x*14,fall)-13*blended} {mix(65+dx*Math.sin(rad)+dy*Math.cos(rad),120+b.y*6,fall*fall)}) rotate({b.angle+angle*(1-fall)}) scale(.85)" opacity={(1-blended)*ease(t,0,.1)}>{@render herb(b.i)}</g>
    {/each}
  {/if}
{/snippet}

{@render cottageCheese()}
{@render lemonJuice()}
{@render season()}
{#if blended>0}
  <g transform="translate({160+2*Math.sin(stir*4*Math.PI)} 123) scale({1.33+.14*blended} .99)" opacity={blended}>{@render mound()}</g>
{/if}
{#if p>.595 && p<.99}
  {@const angle = stir*4*Math.PI}
  {@const lift = 1-ease(p,.595,.63)+ease(p,.94,.99)}
  <g opacity={ease(p,.595,.615)-ease(p,.96,.99)}>
    <WoodenSpoon x={160+35*Math.cos(angle)} y={122+7*Math.sin(angle)-35*lift} angle={24+18*Math.sin(angle)} />
  </g>
{/if}
