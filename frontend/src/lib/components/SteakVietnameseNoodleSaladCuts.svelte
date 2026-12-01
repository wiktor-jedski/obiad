<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board,bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { napa } from './CabbageKimchiFood.svelte';
  import { cabbage,onion,chilliSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cols=Array.from({length:16},(_,i)=>i);
  const alliums=[117,128,139,150];
  const halves=[91,103];
  const shredCols=Array.from({length:21},(_,i)=>i);
  const leaves=[-1,0,1];
  const cutContact=(c:number)=>.08+.50*(122+.24*(3+6*c)-76)/87;
</script>

{#snippet blade(x:number,y:number,scale:number)}
  <ChefKnife transform="translate({x} {y}) rotate(-105) scale({scale}) translate(48 22)"/>
{/snippet}
{#snippet half()}
  <path d="M0 -3 Q7 -7 33 -2 Q64 5 86 3 Q110 3 124 -3 Q114 5 92 7 Q64 10 39 5 L4 1Z" fill="#d85640" stroke="#a33d2b" stroke-width="1.3"/>
  <path d="M2 -3 Q10 -5 34 0 Q74 9 111 2 Q83 11 42 5 Q15 0 2 -1Z" fill="#f4996d" stroke="none"/>
{/snippet}
{#snippet stalk(i:number)}
  <path d="M0 -2.6 Q5 -5 14 -3.1 L49 -2.3 Q73 -1.6 93 -2.5 L123 {-3+i%2} L124 -.6 L77 1.1 L122 2.8 L119 4.3 L65 2.7 L40 2.4 L11 4 Q3 5 0 2Z" fill="url(#{id}-stem)" stroke="#80965e" stroke-width=".95"/>
  <path d="M13 -.8 Q36 -1.5 65 -.2 L109 -2" fill="none" stroke="#cadca0" stroke-width="1"/>
{/snippet}

{@render board()}
{#if step===2}
  {@const t=15*part(p,.035,.68)}
  {@const k=Math.min(14,Math.floor(t))}
  {@const f=t-k}
  {@const plate=ease(p,.66,.76)}
  {@const scoop=3*part(p,.74,.98)}
  <defs>
    <linearGradient id="{id}-stem"><stop stop-color="#f5ebc7"/><stop offset=".23" stop-color="#ebebbf"/><stop offset=".48" stop-color="#a6c58e"/><stop offset="1" stop-color="#4f884d"/></linearGradient>
    <g id="{id}-pod">{@render half()}</g>
    {#each alliums as row,i (row)}<g id="{id}-stalk{i}">{@render stalk(i)}</g>{/each}
    {#each cols as c (c)}<clipPath id="{id}-col{c}"><rect x={8*c-1} y="-11" width="8" height="24"/></clipPath>{/each}
  </defs>
  {#if plate>0}<g transform="translate(162 {207-40*plate}) scale(1.34 .49)" opacity={plate}>{@render bowl()}</g>{/if}
  {#each cols as c (c)}
    {@const left=104+8*c}
    {#each halves as y,h (y)}
      {@const at=.06+.52*(y+4-73)/87}
      {@const freed=ease(t,Math.min(c,14)+at,Math.min(c,14)+at+.18)}
      {#if freed<1}<g transform="translate(104 {y})" opacity={1-freed}><use href="#{id}-pod" clip-path="url(#{id}-col{c})"/></g>{/if}
      {#if freed>0}<g transform="translate({left+3+(c-15)*2.6*freed} {y+1.6*Math.sin(c*1.8+h)*freed}) rotate({(-18+5*(c%5))*freed}) scale({.73+.06*(c%3)})" opacity={freed}>{@render chilliSlice(c+h)}</g>{/if}
    {/each}
    {#each alliums as y,r (y)}
      {@const at=.06+.52*(y+3-73)/87}
      {@const freed=ease(t,Math.min(c,14)+at,Math.min(c,14)+at+.18)}
      {@const g=Math.min(2,Math.floor(c/6))}
      {@const move=ease(scoop-g,.19,.80)}
      {@const x=left+3+(c-15)*2.6*freed}
      {#if freed<1}<g transform="translate(104 {y})" opacity={1-freed}><use href="#{id}-stalk{r}" clip-path="url(#{id}-col{c})"/></g>{/if}
      {#if freed>0}<g transform="translate({mix(x,162+(c-7.5)*7.4+(r%2)*2,move)} {mix(y,166+(r-1.5)*2.8,move)-11*Math.sin(Math.PI*move)}) rotate({(c%4-2)*5}) scale({.81-.23*move})" opacity={freed}>{@render onion(c<6)}</g>{/if}
    {/each}
  {/each}
  {#if p<.72}
    {@const x=111+8*(k+ease(f,.83,1)*(k<14?1:0))}
    <g opacity={1-ease(p,.68,.72)}>{@render blade(x,73+87*(part(f,.06,.58)-ease(f,.63,.83)),.59)}</g>
  {:else if scoop>0 && scoop<3}
    {@const g=Math.min(2,Math.floor(scoop))}
    {@const u=scoop-g}
    {@const move=ease(u,.19,.80)}
    <g opacity={ease(u,0,.15)-ease(u,.83,1)}><ChefKnife transform="translate({mix(62+g*60,99+g*45,move)} {mix(120,163,move)-11*Math.sin(move*Math.PI)}) rotate(-12) scale(.63) translate(48 22)"/></g>
  {/if}
{:else if step===7}
  {@const t=20*part(p,.035,.95)}
  {@const k=Math.min(19,Math.floor(t))}
  {@const f=t-k}
  {@const detached=k+(f>=cutContact(k)?(k===19?2:1):0)}
  <defs>
    <g id="{id}-head">{@render napa(0,.62)}</g>
    <clipPath id="{id}-uncut"><rect x={-3+6*detached} y="-65" width={126-6*detached} height="130"/></clipPath>
  </defs>
  <g transform="translate(113 122) scale(1.18 .96)">
    {#if detached<21}<use href="#{id}-head" clip-path="url(#{id}-uncut)"/>{/if}
    {#each shredCols as c (c)}
      {#if c<detached}
        {@const local=t-Math.min(c,19)-cutContact(Math.min(c,19))}
        {@const loose=ease(local,0,.34)}
        {@const left=-3+6*c}
        {@const dx=((c-20)*2+5*Math.sin(c*2.3))*loose}
        {#if loose<1}
          <clipPath id="{id}-shred{c}"><rect x={left} y="-65" width="6" height="130"/></clipPath>
          <g transform="translate({dx} 0)" opacity={1-loose}><use href="#{id}-head" clip-path="url(#{id}-shred{c})"/></g>
        {/if}
        {#each leaves as leaf (leaf)}
          <g transform="translate({left+3+dx+leaf*3*loose} {leaf*(3+.58*c)+10*Math.sin(c*2.4)*loose}) rotate({mix(86,37*Math.sin(c*1.7+leaf),loose)}) scale({.30+.032*c} {.64+.29*loose})" opacity={loose}>{@render cabbage(c+leaf)}</g>
        {/each}
      {/if}
    {/each}
  </g>
  {#if p<.99}<g opacity={1-ease(p,.95,.99)}>{@render blade(113+1.18*(3+6*(k+(k<19?ease(f,.82,1):0))),76+87*(part(f,.08,.58)-ease(f,.64,.82)),.6)}</g>{/if}
{/if}
