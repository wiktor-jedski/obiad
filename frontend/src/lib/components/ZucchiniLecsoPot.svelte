<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, cover } from './ChickenCouscousTools.svelte';
  import { bay, cupPour, bubbles } from './OssobucoFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { clock, herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { mix, part, ease, spoon } from './ZucchiniKitchen.svelte';
  import { pieces, site, morsel, vessel, waterColor } from './ZucchiniLecsoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tau=Math.PI*2;
  const foliage=[[-38,-1,-19],[37,1,16]];
  const spices=['salt','pepper','paprika','fresh','dried'] as const;
  type Spice=typeof spices[number];
  const colors={salt:'#f9f1d8', pepper:'#484237', paprika:'#d56132', fresh:'#528849',dried:'#8a9256'};
  const grains=Array.from({length:18},(_,i)=>({i, x:Math.cos(i*2.4)*Math.sqrt((i+.5)/18),y:Math.sin(i*2.4)*Math.sqrt((i+.5)/18)}));
  const zukeLoad=$derived(step===12?part(p,0,.40):1);
  const tomatoLoad=$derived(step<16?0:step===16?part(p,.19,.56):1);
  const stir=$derived(step===16?part(p,.56,.98):0);
  const water=$derived(step===12?ease(part(p,.75,.98),.22,.81):1);
  const red=$derived(step<16?0:step===16?.18*ease(tomatoLoad,.24,.84)+.82*ease(stir):1);
  const soft=$derived(step<=13?0:step===14?.56*ease(p,.27,.95):step===16?.56+.28*ease(stir):step===17?.84:.84+.16*ease(p,.03,.95));
  const finish=$derived(step===18?ease(p,.03,.95):0);
</script>

{#snippet pinch(kind:Spice,t:number,tool:boolean)}
  {@const at=spices.indexOf(kind)}
  {@const scatter=ease(t,.17,.76)}
  {@const tilt=ease(t,.03,.24)-ease(t,.78,.94)}
  {@const x=123+68*scatter}
  {@const y=53+3*Math.sin(t*37)*tilt}
  {#if tool && t>0 && t<1}
    {#if kind==='salt' || kind==='pepper'}{@render salt(x,y,t,kind==='pepper')}
    {:else}
      <g transform="translate({x} {y}) rotate({-36*tilt}) scale(.89)" opacity={ease(t,0,.08)-ease(t,.86,.98)}>
        {@render spoon()}
        <ellipse rx={12*(1-scatter)} ry={4.9*(1-scatter)} fill={colors[kind]} stroke="none" />
        {#if kind==='fresh' && scatter<.89}<g transform="scale({1-scatter})">{@render herbs(1)}</g>{/if}
      </g>
    {/if}
  {/if}
  {#each grains as s (s.i)}
    {@const release=.15+.5*s.i/(grains.length-1)}
    {@const travel=part(t,release,release+.22)}
    {@const angle=at*.97}
    {@const gx=160+78*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const gy=102+18*(s.x*Math.sin(angle)+s.y*Math.cos(angle))}
    {#if travel>0}<g transform="translate({mix(123+68*ease(release,.17,.76),gx,travel)} {mix(54,gy,travel*travel)}) rotate({s.i*47})">
      {#if kind==='fresh' && s.i%3!==0}<g transform="scale(.7)">{@render herbs(s.i)}</g>
      {:else if kind==='dried' || kind==='fresh'}<path d="M-2.7 .6 L.3 -1.6 2.8 -.8 .6 .8Z" fill={colors[kind]} stroke="none" />
      {:else}<ellipse rx={kind==='paprika'?2.4:1.55} ry={kind==='paprika'?1.5:1.1} fill={colors[kind]} stroke={kind==='salt'?'#9b9273':'none'} stroke-width=".45" />{/if}
    </g>{/if}
  {/each}
{/snippet}


<g>
  {@render burner(160,182,.49)}
  {@render vessel(water,red,finish)}
  {#if step===12 && zukeLoad<1}{@render feeder(zukeLoad)}{/if}
  {#if step===16 && p>=.19 && tomatoLoad<1}{@render feeder(tomatoLoad)}{/if}
  {#each pieces as s (s.key)}
    {@const at=site(s,false,stir)}
    {@const isTomato=s.kind==='tomato'}
    {@const load=s.kind==='zucchini'?zukeLoad:isTomato?tomatoLoad:1}
    {@const scale=.85-.14*soft}
    {#if !isTomato || step>16 || (step===16 && p>=.19)}
      <g transform={transfer(load,s.i,s.n,at.x,at.y,s.angle+16*Math.sin(stir*tau),scale)}>
        {@render morsel(s,1,s.kind==='zucchini'||isTomato?soft:1)}
      </g>
    {/if}
  {/each}
  {#if step>12 || p>=.40}
    {@const leaves=step===12?part(p,.40,.55):1}
    {#if leaves<1}<g transform="translate({145+33*leaves} {55+6*leaves}) rotate({-29*ease(leaves,.03,.49)})" opacity={1-ease(leaves,.74,.98)}>{@render spoon()}</g>{/if}
    {#each foliage as xy,i (xy)}
      {@const fall=part(leaves,.18+i*.22,.59+i*.22)}
      <g transform="translate({mix(145+10*leaves+(i-.5)*8,160+xy[0]+7*Math.sin(stir*tau),fall)} {mix(54+3*leaves,103+xy[1]+4*Math.sin(stir*tau),fall*fall)}) rotate({xy[2]+26*Math.sin(fall*Math.PI)}) scale(.74)">{@render bay()}</g>
    {/each}
  {/if}
  {#if step===12}
    {@render pinch('salt',part(p,.54,.75),true)}
    {#if p>.75}<g opacity={ease(p,.75,.77)-ease(p,.977,1)}>{@render cupPour(part(p,.75,.98),177,52,162,100,waterColor,.52,.78)}</g>{/if}
  {/if}
  {#if step>=13}
    {#each [0,1] as i (i)}
      {@const load=step===13?ease(p*2-i,.64,.78):1}
      <g transform="translate({145+i*16+8*Math.sin(stir*tau)} {102+i*4}) scale({(.64-.31*soft)*load})" opacity={1-.58*soft}>{@render garlicMash()}</g>
    {/each}
  {/if}
  {#if step===13}
    <!-- Show the approved two-clove press above the pot instead of its original receiving bowl. -->
    <clipPath id="{id}-press"><rect width="320" height="122" /></clipPath>
    <g transform="translate(161 103) scale(.88) translate(-145 -122)"><g clip-path="url(#{id}-press)"><GarlicPress step={8} progress={p} /></g></g>
  {/if}
  {#if step>=14}
    {@const heat=step===14?ease(p,.17,.68):1}
    {@render bubbles(p,160,103,84,17,.92*heat)}
    <g opacity={.75*heat}>{@render steam(133,86,p)}</g>
  {/if}
  {#if step===14 || (step===16 && p<.2)}
    <g transform="translate(160 103) scale(1.04 .91) translate(-146 -120)">
      {@render cover(step===14?1-ease(p,.02,.28):ease(p,.01,.20),step===14?ease(p,.32,.82):1)}
    </g>
  {/if}
  {#if step===16 && stir>0 && stir<1}
    {@const dip=ease(stir,.0,.10)-ease(stir,.89,1)}
    <g opacity={dip}><WoodenSpoon x={160+54*Math.cos(stir*tau)} y={103+15*Math.sin(stir*tau)-31*(1-dip)} angle={33+15*Math.sin(stir*tau)} /></g>
  {/if}
  {#if step>=17}
    {#each spices as k,i (k)}{@render pinch(k,step===17?part(p*5-i):1,step===17)}{/each}
  {/if}
</g>
{#if step===14}<g opacity={ease(p,.24,.34)}>{@render clock(57,42,'15 min',part(p,.28,.97))}</g>{/if}
{#if step===18}{@render clock(57,42,'5 min',p)}{/if}
