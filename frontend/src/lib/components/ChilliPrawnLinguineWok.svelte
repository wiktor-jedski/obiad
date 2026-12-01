<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, wok } from './KitchenWok.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { foodDefs } from './MediterraneanPastaSaladFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { prawns,tomatoes,aromatics,basilSites,basil,pasta,chip,topping } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const lip={x:132,y:63,r:71,s:.7};
  function swirl(x:number,y:number,t:number){
    const a=2*Math.PI*t,c=Math.cos(a),s=Math.sin(a);
    return {x:146+x*c-4.3*y*s,y:115+x*s/4.3+y*c};
  }
</script>

{#snippet pan(oil:number)}<g transform="translate(146 115)">{@render wok(oil)}</g>{/snippet}
{#snippet source(t:number)}
  {@const leave=ease(t,.83,1)}
  {#if leave<1}<g transform="translate({-96*leave} {-43*leave})" opacity={1-leave}><g transform={tipped(t,lip)}>{@render bowl()}</g></g>{/if}
{/snippet}
{#snippet spoon(t:number,turn:number)}
  {@const touch=ease(t,0,.08)-ease(t,.90,1)}
  {@const at=swirl(-40,-1,turn)}
  {#if touch>0}<g opacity={Math.min(1,3*touch)}><WoodenSpoon x={at.x+13*(1-touch)} y={at.y-53*(1-touch)} angle={24+12*Math.sin(turn*2*Math.PI)}/></g>{/if}
{/snippet}
{#snippet bits(t:number,turn:number)}
  {#each aromatics as s (s.i)}
    {@const here=swirl(s.x*67,s.y*14,turn)}
    {@const at=transfer(t,lip,s.x*42,s.y*9,here.x,here.y,s.i)}
    <g transform="translate({at.x} {at.y}) rotate({s.angle+at.turn+21*Math.sin(turn*6.283)}) scale({mix(.78,1,at.fall)})">{@render chip(s.i)}</g>
  {/each}
{/snippet}
{#snippet seafood(kind:'prawn'|'tomato',t:number,cook:number,turn:number)}
  {#each (kind==='prawn'?prawns:tomatoes) as v,i (v)}
    {@const here=swirl(v[0],v[1],turn)}
    {@const at=transfer(t,lip,v[0]*.78,v[1],here.x,here.y,i)}
    <g transform="translate({at.x} {at.y}) rotate({v[2]+at.turn+18*Math.sin(turn*6.283)}) scale({mix(.77,1,at.fall)})">{@render topping(kind,cook)}</g>
  {/each}
{/snippet}
{#snippet aromaticsStage()}
  {@const t=part(p,.26,.61)}
  {@const stir=part(p,.55,.95)}
  {@const turn=ease(stir,.07,.87)}
  {@render burner(.49)}{@render pan(ease(p,.05,.22))}
  <g transform="translate(-13 -5)">{@render oilBottle(p)}</g>
  {#if p>=.22}
    {@const enter=ease(p,.22,.26)}
    <g transform="translate({-130*(1-enter)} {-40*(1-enter)})">{@render source(t)}{@render bits(t,turn)}</g>
  {/if}
  {@render spoon(stir,turn)}
  {#if stir>0}<g opacity={ease(stir,0,.16)}>{@render clock(62,49,'30 s',stir)}</g>{/if}
{/snippet}
{#snippet cookPrawnsOrTomatoes()}
  {@const shrimp=step===11}
  {@const t=part(p,.015,.44)}
  {@const stir=part(p,.34,shrimp?.74:.93)}
  {@const turn=(shrimp?2:1)*ease(stir,.06,.91)}
  {@const cook=ease(p,.37,shrimp?.77:.92)}
  {@render burner(shrimp?mix(.49,1.08,ease(p,.12,.32)):1.08)}{@render pan(1)}
  {@render source(t)}{@render bits(1,turn)}
  {@render seafood('prawn',shrimp?t:1,shrimp?cook:1,turn)}
  {#if !shrimp}{@render seafood('tomato',t,cook,turn)}{/if}
  <g transform="translate(187 99)">{@render steam(p,cook*.70)}</g>
  {@render spoon(stir,turn)}
  {#if p>.40}<g opacity={ease(p,.40,.52)}>{@render clock(59,50,'3 min',cook)}</g>{/if}
  {#if shrimp}<g transform="translate(-13 -12)">{@render thermometer(part(p,.30,.985),'63°C')}</g>{/if}
{/snippet}
{#snippet tossPasta()}
  {@const tilt=ease(p,.04,.22)}
  {@const slide=ease(p,.11,.24)}
  {@const fall=ease(p,.22,.43)}
  {@const exit=ease(p,.43,.58)}
  {@const toss=part(p,.52,.946)}
  {@const ang=4*Math.PI*toss}
  {@const lift=Math.sin(ang/2)**2}
  {@const dx=8*Math.sin(ang)}
  {@const flight=Math.sin(ang/2)**2}
  {@const a=.68*tilt}
  {@render burner(.58)}
  <g transform="translate({dx} {-7*lift}) rotate({-7*Math.sin(ang)} 146 115)">
    {@render pan(1)}
    {#if exit<1}<g transform="translate({89-94*exit} {54-50*exit}) rotate({39*tilt}) scale(.72)" opacity={1-exit}>{@render colander()}</g>{/if}
    <g transform="translate({mix(89+39*slide*Math.cos(a),146,fall)-5*Math.sin(ang)} {mix(54+39*slide*Math.sin(a),115,fall*fall)-23*flight}) rotate({39*tilt*(1-fall)+5*Math.sin(ang)}) scale({mix(.66,1,fall)} {mix(.70,1,fall)+.57*Math.sin(Math.PI*fall)+.30*flight})">{@render pasta(true,fall)}</g>
    <g transform="translate({-5*Math.sin(ang)} {-23*flight})">
      {@render bits(1,.08*Math.sin(ang))}{@render seafood('prawn',1,1,.08*Math.sin(ang))}{@render seafood('tomato',1,1,.08*Math.sin(ang))}
    </g>
  </g>
{/snippet}
{#snippet finishBasil()}
  {@const stir=part(p,.43,.77)}
  {@const turn=ease(stir,.05,.89)}
  {@const spice=ease(p,.82,.96)}
  {@render foodDefs(id)}{@render burner(.52)}{@render pan(1)}
  <g transform="translate({146+5*Math.sin(turn*6.283)} 115) rotate({6*Math.sin(turn*6.283)})">{@render pasta(true,1)}</g>
  {@render bits(1,turn)}{@render seafood('prawn',1,1,turn)}{@render seafood('tomato',1,1,turn)}
  {#each basilSites as s (s.i)}
    {@const n=Math.floor(s.i/2)}
    {@const sign=s.i%2?1:-1}
    {@const rip=ease(p,.035+.036*n,.15+.036*n)}
    {@const fall=part(p,.15+.036*n,.34+.036*n)}
    {@const at=swirl(s.x*65,s.y*12,turn)}
    <g transform="translate({mix(101+n%3*49+sign*rip*10,at.x,fall)} {mix(45+Math.floor(n/3)*28-sign*5*rip,at.y,fall*fall)}) rotate({mix(n*13-23+sign*rip*16,s.angle+s.i*17,fall)}) scale({mix(.83,.45,fall)})">{@render basil(id,s.i)}</g>
  {/each}
  {@render spoon(stir,turn)}
  {@render season(part(p,.72,.865),125,116)}{@render season(part(p,.815,.978),166,116,true)}
  {#each aromatics as s (s.i)}{#if s.i%3===0}<ellipse cx={155+s.x*45} cy={115+s.y*9} rx="1" ry=".8" fill="#514435" stroke="none" opacity={spice}/>{/if}{/each}
{/snippet}

{#if step===10}{@render aromaticsStage()}
{:else if step===11 || step===12}{@render cookPrawnsOrTomatoes()}
{:else if step===14}{@render tossPasta()}
{:else if step===15}{@render finishBasil()}{/if}
