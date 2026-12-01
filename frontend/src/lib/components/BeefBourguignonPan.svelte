<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bubbles,cupPour,stream } from './OssobucoFood.svelte';
  import { vapour } from './BeefPumpkinStewFood.svelte';
  import { seasoning } from './SeswaaFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { cover, oilBottle } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { timer } from './PadThai.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { roots, die, crushed, oil, herb, herbSites } from './BeefBourguignonFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pressSites=[[-49,-10],[-3,-14],[43,-8],[-46,9],[5,14],[51,11]];
  const groups=[0,1,1,2,0,0,1,2,2,3,3,4,4,5,4];
  const herbDest=[[227,135],[244,138],[265,69],[249,131],[228,128],[242,126],[258,130],[254,139]];
</script>

{#snippet pan(heat:number, greased=1)}
  {#if heat>=0}{@render burner(146,164,heat)}{/if}<Skillet/>
  <g transform="translate(146 120) scale(1 1.35)">{@render oil(greased)}</g>
{/snippet}
{#snippet water(level:number)}
  {#if level>0}<g transform="translate(146 120) scale({Math.sqrt(level)})"><ellipse rx="94" ry="29.5" fill="#b7cbba" fill-opacity=".87" stroke="#d0dac0" stroke-width="1"/><path d="M-76 -7q11 -8 28 -9m50 37q17 3 28 -2m27 -36q10 3 14 7" fill="none" stroke="#e9ead0" stroke-width="1.7"/></g>{/if}
{/snippet}
{#snippet cubes(depth:number,soft=0)}
  {#each roots as s,i (s)}
    <g transform="translate({146+s[0]} {120+s[1]}) rotate({(i%3-1)*9}) scale(.89 .88)">
      <clipPath id="{id}-water{i}"><rect x="-18" y="-15" width="36" height={30-12*depth}/></clipPath><g clip-path="url(#{id}-water{i})">{@render die(1,soft)}</g>
    </g>
  {/each}
{/snippet}
{#snippet herbs(wilt=0)}
  {#each herbSites as s,i (s)}<g transform="translate({146+s[0]} {120+s[1]}) rotate({s[2]})">{@render herb(i,wilt)}</g>{/each}
{/snippet}
{#snippet fry()}
  {@const t1=part(p,.01,.14)}
  {@const t2=part(p,.14,.27)}
  {@const heat=ease(p,.02,.28)}
  {@const feed=part(p,.27,.54)}
  {@const cook=ease(p,.52,.94)}
  {@const stir=part(p,.50,.96)}
  {@const phase=stir*4*Math.PI}
  {@render pan(heat,.5*ease(t1,.65,.82)+.5*ease(t2,.65,.82))}
  {#if p<.14}{@render oilMeasure(t1,146,119)}{:else if p<.27}{@render oilMeasure(t2,146,119)}{/if}
  {#if p>=.25 && feed<1}<g transform="translate({111-70*ease(feed,.76,1)} {62-24*ease(feed,.76,1)}) rotate({21*ease(feed,.07,.29)}) scale(.84 .65)" opacity={ease(p,.25,.28)-ease(feed,.79,1)}>{@render plate()}</g>{/if}
  {#if p>=.25}
    {#each roots as s,i (s)}
      {@const fall=ease(feed,.09+.025*i,.32+.025*i)}
      {@const turn=ease(stir,.05+i*.039,.18+i*.039)}
      <g transform="translate({mix(111+.51*s[0],146+s[0]+3*Math.sin(phase),fall)} {mix(60+.51*s[1]+.15*s[0]*ease(feed,.07,.29),120+s[1],fall*fall)-7*Math.sin(turn*Math.PI)}) rotate({(i%3-1)*9+180*Math.sin(turn*Math.PI)}) scale(.89 .88)" opacity={ease(p,.25,.28)}>{@render die(cook*turn)}</g>
    {/each}
  {/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.14)-ease(stir,.85,1)} transform="translate({146+55*Math.sin(phase)} {120+13*Math.cos(phase)-25*(1-ease(stir,0,.14))}) rotate(-14) scale(.8)">{@render spatula()}</g>{/if}
  {#if p>.52}<g transform="translate(3 5) scale(.77)" opacity={ease(p,.52,.60)}>{@render timer('5 min',cook)}</g>{/if}
{/snippet}
{#snippet seasonAndAddHerbs()}
  {@const feed=part(p,.38,.72)}
  {@const tilt=ease(feed,.04,.22)}
  {@const leave=ease(feed,.80,1)}
  {@const stir=part(p,.68,.98)}
  {@const a=stir*4*Math.PI}
  {@render pan(.54)}
  <g transform="translate({3*Math.sin(a)} {Math.sin(a)})">{@render cubes(0)}</g>
  <g transform="translate(-13 23)">{@render seasoning(part(p,.01,.20),false,132)}{@render seasoning(part(p,.20,.38),true,174)}</g>
  {#if p>=.37 && feed<1}<g transform="translate({166+62*leave} {57-35*leave}) rotate({-17*tilt}) scale(.75 .63)" opacity={ease(p,.37,.395)-leave}>{@render plate()}</g>{/if}
  {#if p>=.37}
    {#each herbSites as s,i (s)}
      {@const fall=ease(feed,.12+i*.055,.36+i*.055)}
      <g transform="translate({mix(166+.54*s[0],146+s[0]+4*Math.sin(a),fall)} {mix(57+.55*s[1]-.12*s[0]*tilt,120+s[1]+2*Math.sin(a),fall*fall)}) rotate({s[2]+9*Math.sin(a)})" opacity={ease(p,.37,.395)}>{@render herb(i)}</g>
    {/each}
  {/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.13)-ease(stir,.86,1)}><WoodenSpoon x={146+53*Math.sin(a)} y={120+10*Math.cos(a)-22*(1-ease(stir,0,.13))} angle={28-17*Math.sin(a)}/></g>{/if}
{/snippet}
{#snippet addWater()}
  {@const t=part(p,.025,.97)}
  {@const fill=ease(t,.23,.81)}
  {@render pan(.40)}{@render water(fill)}{@render cubes(fill)}{@render herbs()}
  <g opacity={1-ease(p,.92,.995)}>{@render cupPour(t,166,64,154,118,'#acced0',.85,.94)}</g>
{/snippet}
{#snippet simmer()}
  {@const lower=ease(p,.025,.28)}
  {@const soften=ease(p,.28,.94)}
  {@const level=1-.86*soften}
  {@render pan(.33)}{@render water(level)}{@render cubes(level,soften)}{@render herbs(soften)}
  {@render bubbles(p,146,120,81,22,.58*lower*(1-.5*soften))}
  <g transform="translate(127 99) scale(.66)">{@render vapour(p,.68*lower)}</g>
  <g transform="translate(19 -3)">{@render cover(1-lower,.13+.7*soften)}</g>
  <g transform="translate(-1 2) scale(.84)">{@render timer('25–30 min',soften)}</g>
{/snippet}
{#snippet drain()}
  {@const uncovered=ease(p,.02,.20)}
  {@const carry=ease(p,.20,.43)-ease(p,.80,.98)}
  {@const tilt=ease(p,.40,.55)-ease(p,.77,.89)}
  {@const drained=ease(p,.53,.78)}
  {@const scale=1-.24*carry}
  {@const pivotX=48+44*carry}
  {@const pivotY=120-12*carry}
  {@const remaining=.14*(1-drained)}
  {@render burner(146,164,0)}
  <g opacity={carry} transform="translate(76 148) scale(.76 .69)">{@render bowl()}<ellipse rx={45*Math.sqrt(drained)} ry={9*Math.sqrt(drained)} fill="#d3d4b8" stroke="none"/></g>
  <g transform="translate({pivotX} {pivotY}) rotate({-19*tilt}) scale({scale}) translate(-48 -120)">
    {@render pan(-1,.50)}
    <g transform="translate({-(98-94*Math.sqrt(remaining))*tilt} 0)">{@render water(remaining)}</g>
    <g transform="translate({-12*tilt} 0)">{@render cubes(remaining,1)}{@render herbs(1)}</g>
    {#if uncovered<1}<g transform="translate(19 -3)">{@render cover(uncovered,.72*(1-uncovered))}</g>{/if}
    {#if carry>0}<g transform="translate(66 {122-29*(1-carry)}) rotate(-11) scale(.8)" opacity={carry}>{@render slotted()}</g>{/if}
  </g>
  {@render stream(pivotX,pivotY+3,76,148,'#cbd2b9',3.3,ease(p,.50,.57)-ease(p,.73,.80))}
{/snippet}
{#snippet removeHerbs()}
  {@const clock=8*part(p,.025,.94)}
  {@const k=Math.min(7,Math.floor(clock))}
  {@const f=clock-k}
  {@const carry=ease(f,.22,.73)}
  {@const deposit=ease(f,.73,.85)}
  {@const reset=ease(f,.85,1)}
  {@const source=herbSites[k]}
  {@const next=herbSites[Math.min(7,k+1)]}
  {@const dest=herbDest[k]}
  {@const sx=mix(112+.72*source[0],dest[0],carry)}
  {@const sy=mix(118+.72*source[1],dest[1]-5,carry)-30*Math.sin(carry*Math.PI)}
  <g transform="translate(112 118) scale(.72) translate(-146 -120)">{@render pan(0,.51)}{@render cubes(0,1)}</g>
  <g transform="translate(242 133) scale(.62 .59)">{@render bowl()}</g><g transform="translate(265 70) scale(.42 .52)">{@render plate()}</g>
  {#each herbSites as s,i (s)}
    {@const past=i<k}
    <g transform="translate({past?herbDest[i][0]:i===k?sx:112+.72*s[0]} {past?herbDest[i][1]:i===k?sy+5*deposit:118+.72*s[1]}) rotate({s[2]}) scale(.78)">{@render herb(i,1)}</g>
  {/each}
  {#if p<.99}<g transform="translate({mix(sx,112+.72*next[0],reset)} {mix(sy-15*(1-ease(f,.02,.20)),118+.72*next[1]-15,reset)}) rotate(-8) scale(.66)" opacity={1-ease(p,.94,.99)}>{@render tongs(1-ease(f,.08,.23)+ease(f,.73,.87))}</g>{/if}
{/snippet}
{#snippet mashed(group:number,gloss:number,dx=0,dy=0)}
  {@const pos=pressSites[group]}
  <g transform="translate({146+pos[0]+dx} {120+pos[1]+dy}) rotate({(group%3-1)*8}) scale({group===5?.78:1.04} .81)">{@render crushed(gloss)}</g>
{/snippet}
{#snippet mashRoot()}
  {@const clock=6*part(p,.025,.95)}
  {@const k=Math.min(5,Math.floor(clock))}
  {@const f=clock-k}
  {@const pos=pressSites[k]}
  {@const next=pressSites[Math.min(5,k+1)]}
  {@const press=ease(f,.07,.46)-ease(f,.58,.82)}
  {@render pan(0,.37)}
  {#each roots as s,i (s)}
    {@const crush=ease(clock,groups[i]+.37,groups[i]+.54)}
    {#if crush<1}<g transform="translate({146+mix(s[0],pressSites[groups[i]][0],crush*.34)} {120+s[1]}) scale({.89+.10*crush} {.88*(1-.64*crush)})" opacity={1-crush}>{@render die(1,1)}</g>{/if}
  {/each}
  {#each pressSites as s,j (s)}
    {@const crush=ease(clock,j+.37,j+.54)}
    {#if crush>0}<g opacity={crush}>{@render mashed(j,0)}</g>{/if}
  {/each}
  {#if p<.995}<g transform="translate({146+mix(pos[0],next[0],ease(f,.82,1))} {120+mix(pos[1],next[1],ease(f,.82,1))-34+34*press}) rotate(-4) scale(1.05)" opacity={1-ease(p,.95,.995)}>{@render masher()}</g>{/if}
{/snippet}
{#snippet finishMash()}
  {@const pour=part(p,.01,.27)}
  {@const stir=part(p,.24,.68)}
  {@const a=4*Math.PI*stir}
  {@render pan(0,.30)}
  {#each pressSites as s,i (s)}{@render mashed(i,ease(stir,i*.065,.56+i*.065),Math.sin(a+i*.4)*4*Math.sin(stir*Math.PI),Math.sin(a)*2)}{/each}
  <path d="M148 119q8 -3 13 0q5 3 13 .6" fill="none" stroke="#dac16c" stroke-width="3.4" opacity={ease(pour,.17,.63)*(1-ease(stir,.02,.53))}/>
  {#if pour<1}<g transform="translate(-9 -1)">{@render oilBottle(.31*pour)}</g>{/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.12)-ease(stir,.88,1)}><WoodenSpoon x={146+50*Math.sin(a)} y={118+12*Math.cos(a)-24*(1-ease(stir,0,.12))} angle={29-18*Math.sin(a)}/></g>{/if}
  <g transform="translate(-14 22)">{@render seasoning(part(p,.64,.80),false,135)}{@render seasoning(part(p,.80,.975),true,177)}</g>
{/snippet}

{#if step===21}{@render fry()}{:else if step===22}{@render seasonAndAddHerbs()}{:else if step===23}{@render addWater()}{:else if step===24}{@render simmer()}{:else if step===25}{@render drain()}{:else if step===26}{@render removeHerbs()}{:else if step===27}{@render mashRoot()}{:else if step===28}{@render finishMash()}{/if}
