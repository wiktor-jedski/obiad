<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { morsel, feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  const dice = sites(34), leaves = sites(46), flecks = sites(25);
  export { aromatic, filling };
</script>

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const brown = $derived(step===7 ? ease(p,.48,.96) : 1);
  const wilt = $derived(step===8 ? ease(p,.46,.91) : step===9 ? 1 : 0);
  const water = $derived(step===8 ? ease(p,.41,.62)-ease(p,.63,.94) : 0);
  const stir = $derived(step===7 ? part(p,.36,.95) : step===8 ? part(p,.43,.97) : part(p,.80,.97));
  const theta = $derived(.54*Math.sin(4*Math.PI*stir));
</script>

{#snippet aromatic(i:number, toast:number)}
  {#if i%4===0}
    <path d="M-2.7 -.8l2.2 -1.9 3.1 1.1 .2 2.2-3.1 1.4-2.4 -1Z" fill={`hsl(42 61% ${87-24*toast}%)`} stroke="#ab915e" stroke-width=".7" />
  {:else}
    <path d="M-4 -1.7l3.8 -2.4 4.3 1.8-.5 4-3.2 1.4-4.1 -1.7Z" fill={`hsl(${46-12*toast} 55% ${87-21*toast}%)`} stroke={`hsl(36 34% ${62-12*toast}%)`} stroke-width=".9" />
    <path d="M-3 -1.4l2.5 1.6 3.2 -1.4" fill="none" stroke="#f9e5b7" stroke-width=".9" />
  {/if}
{/snippet}

{#snippet spinachMound()}
  <path d="M-43 2 Q-44 -5 -36 -6 Q-36 -14 -26 -12 Q-20 -20 -10 -15 Q-2 -21 7 -16 Q14 -20 20 -13 Q31 -16 35 -9 Q45 -9 43 -2 Q48 4 38 7 Q35 14 26 11 Q18 18 10 13 Q1 19 -8 14 Q-18 17 -24 12 Q-39 16 -40 8Z" fill="#46643a" stroke="#354f34" stroke-width="1.7" />
{/snippet}

<!-- The same wilted filling moves from the skillet into the pepper cavities. -->
{#snippet filling()}
  {@render spinachMound()}
  {#each flecks as s (s.i)}
    <g transform="translate({38*s.x} {13*s.y-1}) rotate({s.angle}) scale(.67)">{@render morsel('spinach',s.i,1)}</g>
    {#if s.i%3===0}<g transform="translate({35*s.x+1} {14*s.y-1}) rotate({s.angle}) scale(.49)">{@render aromatic(s.i,1)}</g>{/if}
  {/each}
{/snippet}

{@render burner(146,176,1)}<Skillet />
{#if water>0}
  <ellipse cx="146" cy="122" rx={82*Math.sqrt(water)} ry={24*Math.sqrt(water)} fill="#94a88a" stroke="#b6c2a2" fill-opacity=".8" stroke-width="1.2" />
{/if}
{#if wilt>0}
  <g transform="translate(146 120) scale({1.42*Math.sqrt(wilt)} {1.1*Math.sqrt(wilt)})" opacity={wilt}>{@render spinachMound()}</g>
{/if}
{#if step===7 || step===8}
  <g transform={tipPose(p,115,53,42,71)}>{@render bowl()}</g>
{/if}
{#each dice as s (s.i)}
  {@const x=146+(81-22*wilt)*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
  {@const y=120+(23-7*wilt)*(s.x*Math.sin(theta)+s.y*Math.cos(theta))}
  {@const toasted = step===7 ? ease(p,.43+.36*s.i/33,.96) : brown}
  <g transform={step===7 ? feedPose(p,115,53,42,s.x,s.y,s.i/33,x,y) : `translate(${x} ${y})`}>
    <g transform="rotate({s.angle+40*theta})"><g transform="scale({1-.10*wilt})">{@render aromatic(s.i,toasted)}</g></g>
  </g>
{/each}
{#if step>=8}
  {#each leaves as s (s.i)}
    {@const x=146+(78-17*wilt)*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const y=118+(25-7*wilt)*(s.x*Math.sin(theta)+s.y*Math.cos(theta))}
    {@const softened=step===8 ? ease(p,.43+.36*s.i/45,.93) : wilt}
    <g transform={step===8 ? feedPose(p,115,53,42,s.x,s.y,s.i/45,x,y) : `translate(${x} ${y})`}>
      <g transform="rotate({s.angle+theta*35}) scale(1.12)">{@render morsel('spinach',s.i,softened)}</g>
    </g>
  {/each}
{/if}
{#if step===9}
  {@render seasoning(part(p,0,.29),'salt',119,121,26)}
  {#if p>=.27}{@render seasoning(part(p,.27,.54),'pepper',168,119,30)}{/if}
  {#if p>=.54}{@render lemonSqueeze(part(p,.54,.80),148,63,119,.84)}{/if}
{/if}
{#if stir>0 && stir<1}
  {@const dip=ease(stir,0,.09)-ease(stir,.9,1)}
  <g opacity={dip}><WoodenSpoon x={146+48*Math.cos(stir*Math.PI*4)} y={118+14*Math.sin(stir*Math.PI*4)-19*(1-dip)} angle={31+17*Math.sin(stir*Math.PI*4)} /></g>
{/if}
<g transform="translate(144 95)" opacity={step===7 ? brown*.46 : step===8 ? .26+.64*water : .32}>{@render steam(p,1)}</g>
