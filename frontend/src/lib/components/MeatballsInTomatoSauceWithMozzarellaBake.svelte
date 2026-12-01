<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { portions, casserole, cheese, sauceColor, scatter } from './MeatballsInTomatoSauceWithMozzarellaFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const edges=[-43,-28,-17,-5,7,18,29,43];
  const cuts=edges.slice(1,-1);
  const places=[[66,100],[111,99],[155,102],[65,148],[112,145],[157,146],[230,125]];
  const cheesePlate=[[81,57],[113,54],[145,52],[178,52],[100,69],[135,68],[170,68]];
  const size=(i:number)=>.67+.40*Math.sin(Math.PI*(i+.5)/7);
</script>

{#if step===13}
  {@const tilt=ease(p,.02,.22)-ease(p,.77,.94)}
  {@const flow=ease(p,.20,.25)-ease(p,.74,.80)}
  {@const level=ease(p,.235,.79)}
  {@const away=ease(p,.81,.99)}
  {@const sx=86+73*level}
  <g transform="translate(0 22)">{@render casserole(id,level)}</g>
  {#if flow>0}<path d="M{sx} 76 Q{sx-1} 110 {sx+1} {76+69*flow}" fill="none" stroke="#b7563d" stroke-width={5+5*flow} /><path d="M{sx+.8} 76 Q{sx} 109 {sx+2} {76+67*flow}" fill="none" stroke="#e88a60" stroke-width={2.2+2*flow} />{/if}
  {#if away<1}
    <g transform="translate({sx+33*away} {76-93*away}) rotate({-17*tilt}) scale(.60) translate(-45 -120)">
      <Skillet />
      {#if level<1}
        <g transform="translate({mix(146,49,level)} 120) scale({1-level} {Math.sqrt(1-level)})">
          <ellipse rx="94" ry="29.5" fill={sauceColor} stroke="#aa4936" />
          <path d="M-85 0 q17 -10 36 -11 M-29 17 q13 3 28 2" fill="none" stroke="#f49a73" stroke-width="2.2" />
          <g transform="translate(-146 -120)">{#each [1,2] as kind (kind)}{@render scatter(1,kind,108+35*kind,121,33,true,1)}{/each}</g>
        </g>
      {/if}
    </g>
  {/if}
{:else if step===14}
  {@const clock=cuts.length*part(p,.035,.92)}
  {@const k=Math.min(cuts.length-1,Math.floor(clock))}
  {@const f=clock-k}
  {@const done=Math.min(cuts.length,Math.floor(clock+.5))}
  {@render board()}
  <defs>
    <g id="{id}-ball">
      <path d="M-40 5 C-42 -6 -34 -19 -20 -24 Q-10 -28 -4 -28 Q2 -32 8 -27 C25 -28 40 -14 40 4 C42 22 27 29 4 30 C-17 32 -37 25 -40 5Z" fill="#f5f2df" stroke="#9da393" />
      <path d="M-36 11 Q-23 30 3 26 Q26 27 37 10 Q36 27 11 29 Q-22 34 -36 16Z" fill="#d5d9c8" stroke="none" />
      <path d="M-29 -6 Q-25 -17 -11 -20 M-8 -8 Q-6 -19 -1 -24 M6 -23 q7 3 9 9" fill="none" stroke="#fffdf2" stroke-width="3" />
    </g>
    {#each places as pos,i (pos)}<clipPath id="{id}-cheese{i}"><rect x={edges[i]} y="-35" width={edges[i+1]-edges[i]} height="68" /></clipPath>{/each}
    <clipPath id="{id}-uncut"><rect x={edges[done]} y="-35" width={43-edges[done]} height="68" /></clipPath>
  </defs>
  {#if done<cuts.length}<g transform="translate(207 122)"><use href="#{id}-ball" clip-path="url(#{id}-uncut)" /></g>{/if}
  {#each places as pos,i (pos)}
    {#if i<done || (done===cuts.length && i===cuts.length)}
      {@const cut=Math.min(i,cuts.length-1)}
      {@const release=part(clock,cut+.5,cut+.94)}
      {@const slide=ease(release)}
      {@const center=(edges[i]+edges[i+1])/2}
      {@const face=ease(release,.13,.61)}
      <g transform="translate({mix(207+center,pos[0],slide)} {mix(122,pos[1],slide)-8*Math.sin(Math.PI*slide)})">
        {#if face<1}<g transform="translate({-center} 0)" opacity={1-face}><use href="#{id}-ball" clip-path="url(#{id}-cheese{i})" /></g>{/if}
        {#if face>0}<g transform="rotate({mix(-78,(i%3-1)*11,face)}) scale({size(i)} {size(i)*(.3+.70*face)})" opacity={face}>{@render cheese()}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if p<.975}
    {@const press=ease(f,.04,.5)-ease(f,.55,.80)}
    <g opacity={1-ease(p,.92,.975)}><ChefKnife transform="translate({207+mix(cuts[k],cuts[Math.min(k+1,cuts.length-1)],ease(f,.80,1))} {88+65*press}) rotate(-92) scale(.60) translate(48 22)" /></g>
  {/if}
{:else if step===15}
  {@const clock=portions.length*part(p,.025,.955)}
  {@const k=Math.min(portions.length-1,Math.floor(clock))}
  {@const f=clock-k}
  {@const placed=k+Number(f>=.75)}
  {@const moving=ease(f,.16,.75)}
  {@const end=moving>=1}
  {@const sx=cheesePlate[k][0]}
  {@const sy=cheesePlate[k][1]}
  {@const tx=portions[k][0]+2}
  {@const ty=portions[k][1]+14}
  {@const x=mix(sx,tx,moving)}
  {@const y=mix(sy,ty,moving)-25*Math.sin(moving*Math.PI)}
  <g transform="translate(134 {63-90*ease(p,.955,1)}) scale(1.0 .88)">{@render plate()}</g>
  {#each cheesePlate as pos,i (pos)}
    {#if i>k}<g transform="translate({pos[0]} {pos[1]}) rotate({(i%3-1)*9}) scale(.72)">{@render cheese()}</g>{/if}
  {/each}
  <g transform="translate(0 22)">{@render casserole(id,1,placed)}</g>
  {#if !end}<g transform="translate({x} {y}) rotate({(k%3-1)*9}) scale({.72+.28*moving})">{@render cheese()}</g>{/if}
  {#if p<.988}
    {@const back=ease(f,.79,1)}
    {@const next=cheesePlate[Math.min(portions.length-1,k+1)]}
    <g transform="translate({mix(x+5,next[0]+5,back)} {mix(y+2,next[1]+2,back)-19*Math.sin(Math.PI*back)-15*(1-ease(f,0,.14))*(k===0?1:0)}) scale(.78)" opacity={1-ease(p,.955,.988)}>{@render tongs(1-ease(f,.01,.16)+ease(f,.75,.9))}</g>
  {/if}
{:else if step===16}
  {@const inserted=ease(p,.02,.25)-ease(p,.82,.985)}
  {@const door=1-ease(p,.25,.36)+ease(p,.72,.82)}
  {@const cook=ease(p,.38,.72)}
  <KitchenOven setting="200°C" timing="≈30 min" heat={1} {door}>
    <g transform="translate(160 {mix(153,116,inserted)}) scale({mix(1,.70,inserted)} {mix(.85,.62,inserted)}) translate(-160 -123)">
      {@render casserole(id,1,portions.length,cook)}
      {#if cook>0}<g opacity={cook*.8}>{@render steam(155,99,p)}</g>{/if}
    </g>
  </KitchenOven>
{/if}
