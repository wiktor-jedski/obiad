<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { shells } from './CrackedEgg.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { wok, bowl as smallBowl } from './KitchenWok.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { riceBase } from './ChickenFriedRiceFood.svelte';
  import { egg, eggSites, leaf, morsel, portion, rice, aromatics, peas, prawns, herbs, pepperSpots } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[[78,106],[218,106],[94,160],[238,160]];
  const quads=[[-39,-13],[39,-13],[-39,4],[39,4]];
  const sourceScale=.58, sourceX=95, sourceY=46;
  const foods=[...rice,...aromatics,...peas,...prawns,...herbs];
  const time=$derived(4*part(p,.035,step===11?.79:.949));
  const active=$derived(Math.min(3,Math.floor(time)));
  function carry(i:number){
    const [bx,by]=bowls[i], riceStep=step===9, f=part(time-i);
    const dx=riceStep?quads[i][0]:eggSites[i][0]-146, dy=riceStep?quads[i][1]:eggSites[i][1]-120;
    const sx=sourceX+sourceScale*dx, sy=sourceY+sourceScale*dy;
    const travel=ease(f,.23,.79), settle=ease(f,.67,.86);
    const x=mix(sx,bx,travel), y=mix(sy,by-(riceStep?3:9),travel)-27*Math.sin(travel*Math.PI);
    return {f,sx,sy,x,y,travel,settle};
  }
</script>

{#snippet oilFilm(spread:number)}
  <g transform="translate({mix(159,146,spread)} 120) scale(1.05 1.34)" opacity={mix(.72,.33,spread)}>{@render oil(spread)}</g>
{/snippet}

{#snippet fry()}
  {@const load=4*part(p,.17,.59)}
  {@const season=4*part(p,.60,.81)}
  {@render burner(146,174,.81*ease(p,0,.115))}<Skillet/>
  {@render oilFilm(ease(p,.035,.15))}
  {#if p<.18}{@render oilBottle(p/.18*.31)}{/if}
  {#each eggSites as pt,i (pt)}
    {@const f=part(load-i)}
    {@const fall=part(f,.32,.62)}
    {@const cooked=ease(p,.285+.083*i,.75+.034*i)}
    {@const spread=ease(f,.60,.85)}
    {#if fall>0}<g transform="translate({pt[0]} {mix(62,pt[1],fall*fall)}) rotate({pt[2]*spread}) scale({.22+.78*spread} {.71+.29*spread})">{@render egg(cooked,ease(season-i,.41,.81))}</g>{/if}
    {#if load>=i && f<1 && p>=.17}<g transform="translate({pt[0]} 56) scale(.71) translate(-179 -58)" opacity={ease(f,0,.09)}>{@render shells(f)}</g>{/if}
    {#if cooked>0 && p<.87}
      {#each [-1,1] as side (side)}
        {@const b=(p*7+i*.41+side*.35+1)%1}
        <ellipse cx={pt[0]+side*(19+3*b)} cy={pt[1]+4-2*b} rx={1.2+1.9*b} ry={.8+.65*b} fill="none" stroke="#f2dca3" stroke-width="1" opacity={.75*cooked*(1-b)}/>
      {/each}
    {/if}
  {/each}
  {#if p>=.59 && p<.84}
    {@const k=Math.min(3,Math.floor(season))}
    {@const f=season-k}
    {@const pt=eggSites[k]}
    {@const reset=ease(f,.78,1)}
    {@const x=mix(pt[0],eggSites[Math.min(3,k+1)][0],reset)}
    <g opacity={ease(p,.59,.605)-ease(p,.81,.84)}>{@render shaker(x,true,season/4)}</g>
    {#each pepperSpots as off,j (off)}
      {@const fall=part(f,.12+j*.056,.48+j*.056)}
      {#if fall>0 && fall<1}<circle cx={x+mix(4*Math.sin(season/4*7*Math.PI),off[0],fall)} cy={mix(64,pt[1]+off[1],fall*fall)} r="1" fill="#5a4939" stroke="none"/>{/if}
    {/each}
  {/if}
  {#if p>=.84}<g transform="translate(6 -5)">{@render thermometer(.68+.32*part(p,.84,.985),'71°C')}</g>{/if}
{/snippet}

{#snippet bowlRow(i:number)}
  <g transform="translate({bowls[i][0]} {bowls[i][1]}) scale(.75 .70)">{@render bowl()}</g>
{/snippet}
{#snippet batch()}
  <g transform="translate(0 -3)">{@render riceBase(1.30)}</g>
  {#each foods as v (v.kind+v.i)}<g transform="translate({v.x} {v.y-(v.kind==='rice'?4:6)}) rotate({v.a}) scale({v.s})">{@render morsel(v.kind,v.i,1,1.3)}</g>{/each}
{/snippet}
{#snippet transferMeal()}
  {@const isRice=step===9}
  <g transform="translate({sourceX} {sourceY}) scale({sourceScale})">
    {#if isRice}{@render wok(0)}{:else}<g transform="translate(-146 -120)"><Skillet/>{@render oilFilm(1)}</g>{/if}
  </g>
  {#if isRice}<defs><g id="{id}-batch">{@render batch()}</g></defs>{/if}
  {#each bowls as _,i (i)}
    {@render bowlRow(i)}
    {#if !isRice}<g transform="translate({bowls[i][0]} {bowls[i][1]-3}) scale(1.06)">{@render portion(i)}</g>{/if}
  {/each}
  {#if time<4}
    {@const c=carry(active)}
    {@const next=carry(Math.min(3,active+1))}
    {@const reset=ease(c.f,.84,1)}
    {@const reach=ease(c.f,.035,.19)}
    <g transform="translate({mix(c.x,next.sx,reset)+5+15*(1-reach)} {mix(c.y,next.sy,reset)+4-14*(1-reach)-22*Math.sin(reset*Math.PI)}) rotate({-14*c.settle}) scale({.59+.24*c.travel})" opacity={ease(p,0,.034)*(active===3?1-reset:1)}>{@render spatula()}</g>
  {/if}
  {#each bowls as pt,i (pt)}
    {@const c=carry(i)}
    {#if isRice}
      {@const scooped=ease(c.f,.17,.34)}
      {#if scooped<1}
        <clipPath id="{id}-quarter{i}"><rect x={i%2?0:-100} y={i<2?-40:-4} width="100" height={i<2?36:40}/></clipPath>
        <g transform="translate({c.x} {c.y}) scale({sourceScale*(1-.28*scooped)}) translate({-quads[i][0]} {-quads[i][1]})" opacity={1-scooped}><use href="#{id}-batch" clip-path="url(#{id}-quarter{i})"/></g>
      {/if}
      {#if scooped>0}<g transform="translate({c.x} {c.y}) scale({mix(.49,1.06,c.settle)})" opacity={scooped}>{@render portion(i)}</g>{/if}
    {:else}
      <g transform="translate({c.x} {c.y}) rotate({eggSites[i][2]*(1-c.travel)}) scale({mix(sourceScale,1,c.travel)})">{@render egg(1,1)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet garnish()}
  {@const sauce=ease(p,.77,.95)}
  {@const remove=ease(p,.79,.96)}
  <g transform="translate({98-130*remove} 51) scale(.89)" opacity={1-remove}>{@render smallBowl()}</g>
  <g transform="translate({mix(350,271,sauce)} 65) scale(.80)">{@render smallBowl('#b74630')}
    <g fill="#f0c17a" stroke="none"><ellipse cx="-8" cy="-1.6" rx="1.9" ry=".8"/><ellipse cx="5" rx="1.4" ry=".8"/><ellipse cx="12" cy="-2" rx="1.6" ry=".8"/></g>
  </g>
  {#each bowls as pt,i (pt)}
    {@render bowlRow(i)}
    <g transform="translate({pt[0]} {pt[1]-3}) scale(1.06)">{@render portion(i)}</g>
    <g transform="translate({pt[0]} {pt[1]-9})">{@render egg(1,1)}</g>
  {/each}
  {#each bowls as pt,i (pt)}
    {@const f=part(time-i)}
    {@const lift=ease(f,.17,.57)}
    {@const drop=ease(f,.57,.84)}
    {@const bx=86+i*7}
    {@const by=50+(i%2)*2}
    {@const x=mix(bx,pt[0]+(i%2?-6:6),lift)+4*drop}
    {@const y=mix(by,pt[1]-32,lift)-21*Math.sin(lift*Math.PI)+20*drop}
    <g transform="translate({x} {y}) rotate({(i-1)*21+drop*(i%2?29:-35)}) scale(.76)">{@render leaf()}</g>
    {#if time>=i && f<1}
      {@const release=ease(f,.54,.73)}
      <g transform="translate({x-4*drop} {y-20*drop-21*(1-ease(f,0,.14))-12*release}) scale(.59)" opacity={1-ease(f,.67,.86)}>{@render tongs(1-ease(f,.03,.17)+release)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===8}{@render fry()}{:else if step===9 || step===10}{@render transferMeal()}{:else if step===11}{@render garnish()}{/if}
