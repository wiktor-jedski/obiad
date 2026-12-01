<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { tomatoChunk } from './GigantesPlakiFood.svelte';
  import { cilantro, masala } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { aromatic, aromatics, herbBits, seed, seeds } from './DalFryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tomatoes=sites(24);
  const portions=[130,151,169];
  const soft=$derived(step===10?ease(p,.54,.94):Number(step>10));
  const stir=$derived(step===9?part(p,.53,.97):step===10?part(p,.50,.96):step===11?part(p,.43,.84):0);
  const angle=$derived(2*Math.PI*2*ease(stir,.08,.91));
  const cs=$derived(Math.cos(angle)), sn=$derived(Math.sin(angle));
  const ax=(x:number,y:number)=>x*cs-y*sn;
  const ay=(x:number,y:number)=>x*sn+y*cs;
</script>

{#snippet gheeMound()}
  <path d="M-12 1Q-13 -2 -8 -4Q-7 -8 -2 -7Q1 -10 6 -7Q10 -7 10 -3Q15 -.4 11 2.5Q3 6 -9 4.1Z" fill="#f2d077" stroke="#b38c44" stroke-width="1.1"/>
  <path d="M-7 -.8q2 -2.3 5 -2m2 -2.4q2.8 -1.6 5 -.3" fill="none" stroke="#fff0ad" stroke-width="1.6"/>
{/snippet}
{#snippet heatGhee()}
  {@const melt=ease(p,.23,.90)}
  {@render oil(melt*.98,ease(p,.48,.94),p)}
  {#each portions as x,i (x)}
    {@const start=.017+i*.175}
    {@const t=part(p,start,start+.234)}
    {@const fall=ease(t,.32,.67)}
    {@const gone=ease(t,.67,1)}
    {@const residue=1-ease(p,start+.235,start+.45)}
    {#if p>=start && gone<1}
      <g transform="translate({x+32*gone} {mix(65,68,ease(t,.1,.4))-14*gone}) rotate({-36*ease(t,.1,.49)}) scale(.78)" opacity={1-gone}>{@render spoon()}</g>
    {/if}
    {#if p>=start && residue>0}
      <g transform="translate({x-4*fall} {mix(62,119+i%2*4,fall*fall)}) scale({.75*residue})">{@render gheeMound()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet toastedSeeds()}
  {#each [0,1] as kind (kind)}
    {@const t=step===8?part(p,kind?.23:.015,kind?.60:.38):1}
    {@const x=kind?170:128}
    {@const tip=ease(t,.08,.3)}
    {@const gone=ease(t,.72,.99)}
    {#if step===8 && gone<1 && (kind===0 || p>=.23)}
      <g transform="translate({x+22*gone} {65-15*gone}) rotate({-32*tip}) scale(.79)" opacity={1-gone}>{@render spoon()}</g>
    {/if}
    {#if step!==8 || kind===0 || p>=.23}
      {#each seeds as s (s.i)}
        {#if s.i%2===kind}
          {@const fall=part(t,.23+s.i*.007,.49+s.i*.007)}
          {@const crack=step===8?ease(p,.54,.69)*(1-ease(p,.86,.98)):0}
          {@const hop=Math.max(0,Math.sin(p*61+s.i*7.9))**6*crack*(3+s.i%5)}
          {@const tx=149+69*ax(s.x,s.y)}
          {@const ty=120+14*ay(s.x,s.y)}
          <g transform="translate({mix(x+s.x*8,tx,fall)+hop*.32} {mix(63+s.y*2,ty,fall*fall)-hop}) rotate({s.angle+13*hop}) scale({.68+.32*fall})">{@render seed(s.i)}</g>
          {#if hop>2.7 && s.i%3===0}<path d="M{tx-3} {ty-3}l-1.6 -2.2m6.8 1.8 1.7 -2" fill="none" stroke="#f7dc96" stroke-width="1.15"/>{/if}
        {/if}
      {/each}
    {/if}
  {/each}
{/snippet}

{#snippet tippingBowl(t:number,x:number,y:number,r:number)}
  {#if t<1}<g transform={tipPose(Math.min(t,.81),x,y,r,71)} opacity={1-ease(t,.81,1)}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet fragrant()}
  {@const t=step===9?part(p,.015,.43):1}
  {#if step===9}{@render tippingBowl(t,137,64,44)}{/if}
  {#each aromatics as s (s.i)}
    {@const x=s.i<2?(s.i?1:-1)*.39:s.x}
    {@const y=s.i<2?(s.i?1:-1)*.38:s.y}
    {@const tx=146+73*ax(x,y)}
    {@const ty=120+17.5*ay(x,y)}
    <g transform={step===9?feedPose(t,137,64,44,x,y,s.i/28,tx,ty):`translate(${tx} ${ty})`}>
      <g transform="rotate({s.i<2?(s.i?21:-21):s.angle+sn*21}) scale({s.i<2?1-.19*soft:.88})" opacity={s.i<2?1:.99-.75*soft}>
        {@render aromatic(s.i)}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet tomatoesIn()}
  {@const t=step===10?part(p,.015,.40):1}
  {#if step===10}{@render tippingBowl(t,138,63,45)}{/if}
  {#if soft<1}
    {#each tomatoes as s (s.i)}
      {@const tx=146+77*ax(s.x,s.y)}
      {@const ty=120+19*ay(s.x,s.y)}
      <g transform={feedPose(t,138,63,45,s.x,s.y,s.i/23,tx,ty)} opacity={1-soft**1.7}>
        <g transform="scale({.82-.14*soft})">{@render tomatoChunk(s.i,soft)}</g>
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet herbsIn()}
  {@const t=part(p,.015,.38)}
  {@render tippingBowl(t,136,68,34)}
  {#each herbBits as s (s.i)}
    <g transform={feedPose(t,136,68,34,s.x,s.y,s.i/16,146+77*ax(s.x,s.y),120+18*ay(s.x,s.y))}>
      <g transform="scale({.80-.13*ease(p,.52,.9)})">{@render cilantro(s.i,ease(p,.52,.9))}</g>
    </g>
  {/each}
{/snippet}

{#snippet seasoning(from:number,to:number,x:number,y:number,color:string,small:boolean,disperse:number)}
  {#if p>=from && p<disperse}
    <g opacity={1-ease(p,to,disperse)}>{@render powder(part(p,from,to),x,y,color,small)}</g>
  {/if}
{/snippet}
{#snippet stirPan()}
  {@const reach=ease(stir,0,.08)-ease(stir,.91,1)}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={146+52*cs} y={120+12*sn-31*(1-reach)} angle={24+14*cs}/></g>{/if}
{/snippet}

{@render burner(146,169,step===7?.83*ease(p,.02,.30):.83)}<Skillet metalHandle/>
{#if step===7}{@render heatGhee()}
{:else}
  {@const infused=step===9?ease(p,.45,.79):Number(step>9)}
  <g style:filter={infused ? `hue-rotate(${-42*infused}deg) saturate(${1+.6*infused})` : 'none'}>{@render oil(.98,1,p)}</g>
  {@render toastedSeeds()}
  {#if step>=10 && soft>0}<g transform="translate(146 120)" opacity={soft}>{@render masala(soft,.55+.25*soft,soft)}</g>{/if}
  {#if step>=9}{@render fragrant()}{/if}
  {#if step===9}{@render seasoning(.31,.53,172,121,'#c24d2f',true,.83)}{/if}
  {#if step===10}
    {@render tomatoesIn()}
    {@render seasoning(.25,.43,156,117,'#fff8df',true,.62)}
    {@render seasoning(.40,.58,184,121,'#f1e2b9',false,.74)}
  {:else if step===11}
    {@render herbsIn()}
    {@render seasoning(.27,.49,174,118,'#885636',true,.75)}
    {#if p>.58}<g opacity={ease(p,.58,.67)}>{@render clock(261,57,'1 min',part(p,.58,.95))}</g>{/if}
  {/if}
  {#if step>=9}{@render stirPan()}{/if}
  <g transform="translate(143 91)">{@render steam(p,step===8?.35*ease(p,.48,.76):.53)}</g>
{/if}
