<svelte:options namespace="svg" />

<script lang="ts">
  import ThreeCloves from './PastaWithMincedMeatAndSpinach.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { strip, garlicBit, sprinkle, mushrooms, soupColor, vinegarColor } from './OysterMushroomSoupFood.svelte';

  let { step, progress:p }: {step:number;progress:number} = $props();
  const flecks=sites(24);
  const bowls=[{x:85,y:118},{x:234,y:131}];
  const pour=$derived(part(p,0,.53));
  const liquid=$derived(ease(pour,.22,.80));
  const stir=$derived(part(p,.43,.94));
  const spread=$derived(ease(stir,.02,.72));
  const a=$derived(6*Math.PI*stir);
</script>

{#snippet dress(t:number,x:number,y:number)}
  {@const fill=ease(t,.36,.78)}
  {#if fill>0}
    <g transform="translate({x} {y})" stroke-width="1.7" stroke-linecap="round">
      <g transform="scale({Math.sqrt(fill)})">
        <path d="M0 0q-10 -2 -17 1q-12 5 -19 2q-7 -3 0 -5q8 -3 16 -1 M4 0q13 -4 23 -2q8 2 3 4q-5 3 -14 2" stroke="#b97a5b" fill="none"/>
        <path d="M-3 -1q5 -2 9 -.5q7 2 3 3q-8 2 -15 -.2Z" fill="#b37356" stroke="none"/>
      </g>
    </g>
  {/if}
  {#if t<1}{@render spoonPour(t,x,y,vinegarColor,false)}{/if}
  {#each flecks.slice(0,8) as s (s.i)}
    {@const at=.31+.040*s.i}
    {@const fall=part(t,at,at+.135)}
    {@const disperse=ease(t,at+.135,at+.29)}
    {#if fall>0}<g transform="translate({x+1.6*s.x+27*s.x*disperse} {mix(y-33,y,fall*fall)+4.8*s.y*disperse}) rotate({s.angle}) scale(.78)">{@render garlicBit(s.i)}</g>{/if}
  {/each}
{/snippet}

{#if step===10}
  <ThreeCloves step={6} progress={p}/>
{:else if step===11}
  <!-- Start with the same bowl, and the same three deposits, as the press scene. -->
  <g transform="translate(145 140) scale(.97 .88)">{@render bowl()}</g>
  {#if liquid>0}<ellipse cx={mix(161,145,liquid)} cy="139.5" rx={60*Math.sqrt(liquid)} ry={11.5*Math.sqrt(liquid)} fill={vinegarColor} stroke="#813e38" stroke-width="1.15"/>{/if}
  {#each [0,1,2] as i (i)}
    {#if spread<1}<g transform="translate({133+12*i+11*spread*Math.sin(a+i)} {138+1.6*spread*Math.cos(a+i)}) scale({.88*(1-spread)})">{@render garlicMash()}</g>{/if}
  {/each}
  {#if spread>0}
    {#each flecks as s (s.i)}
      {@const turn=.83*Math.sin(a)}
      <g transform="translate({mix(133+12*(s.i%3),145+52*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),spread)} {mix(138,140+8*(s.y*Math.cos(turn)+s.x*Math.sin(turn)),spread)}) rotate({s.angle+45*turn}) scale({.9*Math.sqrt(spread)})">{@render garlicBit(s.i)}</g>
    {/each}
  {/if}
  {#if pour<1}<g opacity={1-ease(pour,.84,1)}>{@render cupPour(pour,181,70,158,138,vinegarColor,1/3,.83)}</g>{/if}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.11)-ease(stir,.88,1)}
    <path d="M108 140q11 6 36 5t30 -6q-4 -5 -20 -3" fill="none" stroke="#cb8371" stroke-width="1.9" opacity={reach*spread}/>
    <g transform="translate({148+35*Math.sin(a)} {140+4*Math.cos(a)-29*(1-reach)}) rotate({-4+15*Math.sin(a)}) scale(.83)" opacity={reach}>{@render spoon()}</g>
  {/if}
{:else if step===12}
  {#each bowls as b,i (b.x)}
    {@const t=part(p,i*.49,i*.49+.49)}
    {@const dressing=part(t,.015,.52)}
    {@const pepper=part(t,.51,.97)}
    <g transform="translate({b.x} {b.y}) scale(.94)">
      {@render bowl()}
      <ellipse rx="63" ry="13.5" fill={soupColor} stroke="#c8ae8a" stroke-width="1.1"/>
      {#each mushrooms as s (s.i)}
        {#if s.i%2===i}<g transform="translate({49*s.x} {8.4*s.y}) rotate({s.angle*.56}) scale(.70)">{@render strip(s.i,1)}</g>{/if}
      {/each}
    </g>
    <g opacity=".46">{@render steam(b.x,b.y-19,p+i*.13)}</g>
    {#if !i || p>.49}{@render dress(dressing,b.x,b.y)}{/if}
    {#if pepper>0}{@render sprinkle(pepper,b.x+2,b.y,true,39)}{/if}
  {/each}
{/if}
