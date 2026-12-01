<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { defs } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { legs, leg, slashStarts, dippingBowl } from './ThaiDrumsticksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  // Linger over the first piece, then work across the rest of the batch.
  const t=$derived(part(p,.06,.36)+7*part(p,.40,.96));
  const detail=$derived(ease(p,0,.065)-ease(p,.34,.405));
</script>

{#snippet skin()}
  <path d="M-39 6Q-43-6-33-14Q-23-23-9-21Q0-21 8-17Q19-10 29-14L35-6Q29-2 23-3Q21 2 15 2Q7 7 3 12Q-1 18-7 17Q-12 24-19 20Q-24 24-28 18Q-35 19-36 13Q-40 13-39 6Z" fill="#ecd3ae" stroke="#b9957b" stroke-width="1.5"/>
  <path d="M-34-4q4-8 12-10m4-2q8-2 15 1M-29 12q4 4 8 2q6 5 10 1m16-13q7-6 13-6" fill="none" stroke="#fff0cc" stroke-width="2.3"/>
  <path d="m-25-3 1-.7m5 7 1-.2m3-15 1 1m2 13 1.3-.5m1-9 1-.5m7-5 1 .5m1 10 1-.2m11-7 1 .1" fill="none" stroke="#c69f7c" stroke-width="1.9"/>
{/snippet}
{#snippet foldedSkin()}
  <path d="M-15 0q1-5 4-5q1-6 7-5q3-5 7 0q6-2 7 4q6 0 4 6q-1 5-6 4q-3 5-9 2q-8 2-9-4q-4 2-5-2Z" fill="#e9cda6" stroke="#b18a70" stroke-width="1.4"/>
  <path d="M-9-1q2-6 6-5q-3 5 1 7m5-7q-2 4 2 6" fill="none" stroke="#fff0cc" stroke-width="1.9"/>
{/snippet}
{#snippet prepBoard()}
  <g transform="translate(0 -8) scale(1 1.03)">{@render board()}</g>
{/snippet}
{#snippet peelSkin()}
  {@render prepBoard()}
  <g transform="translate(162 38) scale(.51 .47)">{@render bowl()}</g>
  {#each legs as l (l.i)}
    {@const f=t-l.i}
    {@const pull=ease(f,.16,.60)}
    {@const edge=mix(-40,36,pull)}
    {@const discard=ease(f,.64,.90)}
    {@const atX=edge-3*pull}
    {@const atY=mix(4,-17,pull)}
    {@const a=l.a*Math.PI/180}
    {@const sx=l.x+.56*(atX*Math.cos(a)-atY*Math.sin(a))}
    {@const sy=l.y+.56*(atX*Math.sin(a)+atY*Math.cos(a))}
    {@const x=mix(sx,153+(l.i%4)*6,discard)}
    {@const y=mix(sy,38-2*Math.floor(l.i/4),discard)-18*Math.sin(Math.PI*discard)}
    <g transform="translate({l.x} {l.y}) rotate({l.a}) scale(.56)">
      {@render leg(id)}
      {#if pull<1}<clipPath id="{id}-attached-{l.i}"><rect x={edge-1} y="-30" width="85" height="62"/></clipPath>
        <g clip-path="url(#{id}-attached-{l.i})">{@render skin()}</g>
      {/if}
      {#if pull>0 && pull<1}<path d="M{edge} {4-22*pull}q-4 -1 -4 -6" stroke="#ffebc7" fill="none" stroke-width={2.2*Math.sin(Math.PI*pull)}/>{/if}
    </g>
    {#if pull>0}<g transform="translate({x} {y}) rotate({l.a+25*pull-32*discard}) scale({.59*Math.sqrt(pull)})">{@render foldedSkin()}</g>{/if}
    {#if f>0 && f<1}
      {@const grab=ease(f,.015,.16)-ease(f,.90,.995)}
      <g transform="translate({x} {y-16*(1-grab)}) rotate({-21*pull+21*discard}) scale(.54)" opacity={Math.min(1,grab*5)}>{@render tongs(1-grab)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet score()}
  {@render prepBoard()}
  {#each legs as l (l.i)}
    {@const f=2*part(t-l.i)}
    {@const j=Math.min(1,Math.floor(f))}
    {@const phase=f-j}
    {@const stroke=ease(phase,.16,.68)}
    {@const reach=ease(phase,.025,.16)-ease(phase,.68,.94)}
    <g transform="translate({l.x} {l.y}) rotate({l.a}) scale(.56)">
      {@render leg(id,j+stroke)}
      {#if reach>0}
        <g opacity={Math.min(1,reach*5)}><ChefKnife transform="translate({slashStarts[j]+10*stroke} {-12+23*stroke-23*(1-reach)}) rotate(-39) scale(.90) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}
{#snippet turnInSauce()}
  {@render dippingBowl()}
  {#each legs as l (l.i)}
    {@const f=t-l.i}
    {@const rotate=ease(f,.20,.75)}
    {@const lift=Math.sin(Math.PI*rotate)}
    {@const coat=ease(rotate,.34,.71)}
    {@const cy=l.by-10*lift}
    <g transform="translate({l.bx} {cy}) rotate({l.ba+11*lift}) scale(.44 {.44*(1-.82*lift)})">{@render leg(id,2,coat,0,0,rotate>.5)}</g>
    {#if f>0 && f<1}
      {@const grab=ease(f,.015,.19)-ease(f,.76,.98)}
      <g transform="translate({l.bx-6} {cy-18*(1-grab)}) rotate({-26+37*rotate}) scale(.58)" opacity={Math.min(1,grab*4)}>{@render tongs(1-grab)}</g>
      <path d="M{l.bx-14} {l.by+10+3*lift}q8 4 19 1" stroke="#f09d53" stroke-width="1.5" fill="none" opacity={lift}/>
    {/if}
  {/each}
{/snippet}

{@render defs(id)}
{#if step===7 || step===8}
  <g transform="translate({mix(74,141,detail)} {mix(94,117,detail)}) scale({1+1.24*detail}) translate(-74 -94)">
    {#if step===7}{@render peelSkin()}{:else}{@render score()}{/if}
  </g>
{:else if step===9}{@render turnInSauce()}{/if}
