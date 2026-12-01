<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites, lentil } from './MejadraKitchen.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { garlicMash, pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  import { pod } from './LiegeoiseSaladFood.svelte';
  import { halfMoon } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';
  import { strip } from './SukumaWikiHob.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { bubbles, cupPour } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onions = sites(31), vegetables = sites(37), kale = sites(25), lentils = sites(72);
  const oilAmount = .57*2**.68;
  const sauce = '#e9ce9d';
  const first = $derived(step === 11);
  const last = $derived(step === 13);
  const feed = $derived(part(p,.01,.46));
  const addKale = $derived(part(p,.015,.29));
  const addPulses = $derived(part(p,.22,.49));
  const pour = $derived(part(p,.435,.67));
  const arrived = $derived(last ? ease(pour,.24,.8) : 0);
  const stir = $derived(part(p,last ? .63 : .40,.96));
  const turn = $derived(ease(stir,.09,.92)*(first ? 1 : 2)*2*Math.PI);
  const cos = $derived(Math.cos(turn));
  const sin = $derived(Math.sin(turn));
  const contact = $derived(ease(stir,0,.09)-ease(stir,.91,1));
  const softened = $derived(first ? ease(p,.37,.93) : 1);
  const fried = $derived(last ? 1 : ease(p,.40,.94));
  const wilt = $derived(last ? ease(p,.32,.94) : 0);
  const dressed = $derived(last ? ease(stir,.09,.92) : 0);
  const salt = $derived(part(p,.32,.55));

  function pose(x:number, y:number, ix:number, iy:number, order:number, t:number, rim:number, crown=0, right=false) {
    const dx = 146+81*(x*cos-y*sin);
    const dy = 120+23*(x*sin+y*cos)-crown;
    if (t===1) return `translate(${right?320-dx:dx} ${dy})`;
    return feedPose(t,124,56,rim,ix,iy,order,right?320-dx:dx,dy);
  }
</script>

{#snippet source(t:number, rim:number)}
  {#if t<1}<g transform={tipPose(t,124,56,rim,71)}>{@render bowl()}</g>{/if}
{/snippet}

{@render burner(146,169,.77)}<Skillet />
{@render oil(oilAmount,1,p)}
{#if arrived>0}
  <!-- Dressing seeps between the vegetables from the place where the stream lands. -->
  <ellipse cx={mix(161,146,dressed)} cy="117" rx={(24+57*dressed)*Math.sqrt(arrived)} ry={(7+17*dressed)*Math.sqrt(arrived)} fill={sauce} stroke="#c6ac7d" stroke-width="1.1" opacity={1-.43*dressed} />
{/if}
{#if !last}{@render source(feed,first?44:56)}{:else}
  {@render source(addKale,49)}
  <g transform="translate(320 0) scale(-1 1)">{@render source(addPulses,51)}</g>
{/if}
{#each onions as s (s.i)}
  <g transform="{pose(s.x,s.y,s.x,s.y,s.i/30,first?feed:1,44)} rotate({s.angle+13*sin}) scale({1-.13*softened} {1-.23*softened})">
    {@render onionBit(softened)}
    {#if s.i%3===0}<path d="M-4 1.5l3 2 4-.8" fill="none" stroke="#b78154" stroke-width="1.25" opacity={softened}/>{/if}
  </g>
{/each}
{#if !first}
  <defs>
    <clipPath id="{id}-stemhalf"><rect x="-39" y="-17" width="37" height="24" /></clipPath>
    <clipPath id="{id}-pointhalf"><rect x="-2" y="-17" width="35" height="24" /></clipPath>
  </defs>
  {#each vegetables as s (s.i)}
    {@const garlic = s.i%9===0}
    {@const kind = garlic ? 'garlic' : s.i%3===0 ? 'pepper' : s.i%3===1 ? 'bean' : 'courgette'}
    {@const ix = (kind==='garlic'?-.52:kind==='pepper'?-.29:kind==='bean'?.15:.52)+s.x*.31}
    {@const iy = s.y*.78}
    <g transform="{pose(-s.y,s.x,ix,iy,s.i/36,last?1:feed,56)} rotate({s.angle+sin*18})">
      {#if kind==='garlic'}<g transform="scale(.41)">{@render garlicMash()}</g>
      {:else if kind==='pepper'}<g class="ribbon" transform="scale(.68 .69)">{@render pepperRibbon(s.i)}</g>
      {:else if kind==='bean'}<g transform="scale(.65 .75) translate({s.i%2?20:-15} 0)" clip-path="url(#{id}-{s.i%2?'stemhalf':'pointhalf'})">{@render pod(.80*fried)}</g>
      {:else}<g transform="scale(.81)">{@render halfMoon(.46*fried)}</g>{/if}
      {#if dressed>0}<path d={kind==='garlic'?'M-3 -1q1.5 -1 3 .3':kind==='bean'?'M-8 -.6q4 -2 9 -1':'M-6 .1q2 -2 6 -1.6t4 -1'} stroke={sauce} fill="none" stroke-width="1.6" opacity={dressed} />{/if}
    </g>
  {/each}
{/if}
{#if first && salt>0 && stir<.90}<g opacity={1-ease(stir,.46,.88)}>{@render seasoning(salt,'salt',146,117,43)}</g>{/if}
{#if last}
  {#each kale as s (s.i)}
    {@const crown = 1-s.x*s.x-s.y*s.y}
    <g transform="{pose(s.y,-s.x,s.x,s.y,s.i/24,addKale,49,3+crown*(20-14*wilt))} rotate({s.angle*.88+16*sin}) scale({.93-.21*wilt} {1.15-.62*wilt})">{@render strip(s.i,wilt,dressed)}</g>
  {/each}
  <g transform="translate(320 0) scale(-1 1)">
    {#each lentils as s (s.i)}
      {@const crown = 1-s.x*s.x-s.y*s.y}
      <g transform="{pose(-s.x,-s.y,s.x,s.y,s.i/71,addPulses,51,2+crown*6,true)} rotate({s.angle+15*sin}) scale(.78)">
        {@render lentil(s.i,0,1)}
        {#if s.i%3!==0}<path d="M-2.8 -1q1.6 -1.5 3.8 -.8" stroke={sauce} fill="none" stroke-width="1.75" opacity={dressed} />{/if}
      </g>
    {/each}
  </g>
  {#if arrived>0 && dressed<1}<g transform="translate(161 114) scale({Math.sqrt(arrived)})" opacity={1-dressed}>
    <path d="M-16 0q1 -3 8 -4l6 1q8 -3 13 -.2q10 3 2 5l-7 -.2q-7 3 -14 .4q-7 .5 -8 -2Z" fill={sauce} stroke="#c8ae7e" stroke-width="1.1" />
  </g>{/if}
  {#if p>.40 && pour<1}<g opacity={ease(p,.40,.435)-ease(pour,.87,1)}>{@render cupPour(pour,171,58,161,114,sauce,.75,1.05)}</g>{/if}
{/if}
{@render bubbles(p,146,121,79,22,(last?.18:.32)*softened)}
<g opacity={.48*softened}>{@render steam(141,89,p)}</g>
{#if contact>0}<g opacity={Math.min(1,3*contact)}><WoodenSpoon x={146+53*cos} y={117+13*sin-30*(1-contact)} angle={26+13*cos} /></g>{/if}
{#if stir>0}<g opacity={ease(stir,0,.13)}>{@render clock(263,48,step===12?'5 min':'2 min',stir)}</g>{/if}

<style>
  .ribbon :global(path[fill='#c94f35']) { fill: #e2b83e; stroke: #967831; }
  .ribbon :global(path[stroke='#f18d60']) { stroke: #ffdd73; }
</style>
