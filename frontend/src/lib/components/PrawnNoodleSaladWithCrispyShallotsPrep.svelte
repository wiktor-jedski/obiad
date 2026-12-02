<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import Onion from './ThaiRiceNoodleSaladPrep.svelte';
  import Chilli from './LaksaKingPrawnNoodlesPrep.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { soupBowl } from './PrawnFennelBisqueFood.svelte';
  import { juice, fish } from './TomKhaGaiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { cucumber } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  import { ribbon } from './VietnameseChickenSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crystals=sites(19), garlic=sites(9);
  const strips=[0,1,2,3,4,5];
</script>

{#snippet dressing()}
  {@const set=ease(p,.905,.99)}
  {@const ready=ease(p,.01,.095)}
  {@const cx=mix(229,161,ready)+64*set}
  {@const cy=mix(111,132,ready)-23*set}
  {@const k=.8+.24*ready-.24*set}
  {@const add=4*part(p,.10,.55)}
  {@const stir=part(p,.55,.905)}
  {@const dissolve=ease(stir,.1,.84)}
  {@const a=stir*Math.PI*5}
  {@const seasoning=(ease(add,2.38,2.78)+ease(add,3.38,3.78))*.5}
  {@render board()}
  <g transform="translate({cx} {cy}) scale({k})">
    {@render soupBowl(1,juice)}
    <ellipse rx="63" ry="13.6" fill="#b7944b" stroke="none" opacity={seasoning*(.15+.79*dissolve)}/>
    {#each [0,1] as i (i)}
      {@const amount=ease(add,2+i+.32,2+i+.76)}
      {#if amount>0 && dissolve<1}<ellipse cx={10+i*12+Math.sin(a)*8} cy={i?-3:1} rx={13*amount} ry={4.5*amount} fill={fish} stroke="none" opacity={.88*(1-dissolve)}/>{/if}
    {/each}
    {#each [0,1] as sugar (sugar)}
      {@const t=part(add-sugar)}
      {@const sx=sugar?4:-18}
      {@const arrival=ease(t,0,.15)}
      {#if add>=sugar && t<1}<g transform="translate({sx+20*(1-arrival)+25*ease(t,.78,1)} {-44-12*(1-arrival)-16*ease(t,.78,1)}) rotate({-42*ease(t,.17,.43)}) scale(.89)" opacity={1-ease(t,.78,1)}>{@render spoon()}</g>{/if}
      {#if add>=sugar}
        {#each sugar?crystals:garlic as q (q.i)}
          {@const fall=part(t,.29+.012*q.i,.53+.012*q.i)}
          {@const dx=mix(sx+20*(1-arrival)+6*q.x,sx+8*q.x,fall)}
          {@const dy=mix(-46-12*(1-arrival)+2*q.y,3.2*q.y,fall*fall)}
          {@const xx=mix(dx,51*q.x*Math.cos(a)-40*q.y*Math.sin(a),dissolve)}
          {@const yy=mix(dy,9*(q.x*Math.sin(a)+q.y*Math.cos(a)),dissolve)}
          <g transform="translate({xx} {yy}) rotate({q.angle+35*stir})" opacity={sugar?1-dissolve:1}>
            {#if sugar}<path d="m-1.6 -.8 1.4 -1 1.8 .7 .2 1.8 -1.7 .6 -1.4 -.8Z" fill={q.i%2?'#b27b40':'#d5a261'} stroke="#876134" stroke-width=".55"/>
            {:else}<g transform="scale({.23-.13*dissolve})">{@render garlicMash()}</g>{/if}
          </g>
        {/each}
      {/if}
    {/each}
    {#each [0,1] as i (i)}{#if add>=2+i && add<3+i}<g transform="translate({10+i*12} {i?-3:1}) scale(.79)">{@render spoonPour(add-2-i,0,0,fish,false)}</g>{/if}{/each}
    {#if stir>0 && stir<1}
      {@const touch=ease(stir,0,.10)-ease(stir,.87,1)}
      <g opacity={touch}><path d="M-36 2q9 5 24 3m29 -10q8 -1 14 2" fill="none" stroke="#e9d493" stroke-width="1.7"/></g>
      <g transform="translate({32*Math.cos(a)} {5*Math.sin(a)-2-36*(1-touch)}) rotate({18+10*Math.cos(a)}) scale(.83)" opacity={touch}><BalloonWhisk/></g>
    {/if}
  </g>
{/snippet}

{#snippet vegetableBoards()}
  {@const tracking=ease(p,.57,.67)}
  {@const finish=ease(p,.90,.99)}
  {@const scale=1-.09*finish}
  <!-- Keep both finished cuts at nearly their working size. -->
  <g transform="translate({mix(-320*tracking,14,finish)} {-66*finish}) scale({scale})">
    <Onion step={7} progress={part(p,.015,.565)}/>
  </g>
  <g transform="translate({mix(320*(1-tracking),14,finish)} {32*finish}) scale({scale})">
    <Chilli step={1} progress={part(p,.657,.90)}/>
  </g>
{/snippet}

{#snippet shaveCucumber()}
  {@const time=6*part(p,.035,.95)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {@const sweep=ease(f,.08,.68)}
  {@const reset=ease(f,.72,1)}
  {@render board()}
  <defs><g id="{id}-cuke">{@render cucumber()}</g></defs>
  {#each strips as i (i)}
    {@const s=ease(time-i,.08,.68)}
    {@const drop=ease(time-i,.68,.98)}
    {@const top=-15+5*i}
    {@const y=97+(top+2.5)*.98}
    {#if s<1}
      <clipPath id="{id}-layer{i}"><rect x="-50" y={top} width={100*(1-s)} height="5"/></clipPath>
      <g transform="translate(159 97) scale(1.65 .98)"><use href="#{id}-cuke" clip-path="url(#{id}-layer{i})"/></g>
    {/if}
    {#if s>0}
      <g transform="translate({mix(241.5-165*s,75+(i%2)*9,drop)} {mix(y,117+8.6*i,drop)-7*Math.sin(Math.PI*s)-4*Math.sin(Math.PI*drop)})">
        {@render ribbon(true,(150+i%3*3)*s,4.7*s,i)}
      </g>
    {/if}
  {/each}
  {#if p<.99}
    {@const from=97+(-12.5+5*n)*.98}
    {@const ey=mix(from,Math.min(109.3,from+4.9),reset)}
    <g transform="translate({241.5-165*sweep+165*reset} {ey-12*Math.sin(Math.PI*reset)-15*(1-ease(p,0,.035))}) rotate(88) scale(1.13) translate(0 -3)" opacity={1-ease(p,.94,.99)}>{@render peeler()}</g>
  {/if}
{/snippet}

{#if step===8}{@render dressing()}
{:else if step===13}{@render vegetableBoards()}
{:else if step===14}{@render shaveCucumber()}{/if}
