<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker,{ fittings } from './BlackBeansHotpotCooker.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { definitions, cut, grain, wedge, broth, braise, pieces, inPot, onions, pourStock } from './VenezuelanShreddedBeefFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const loads=[[-38,-5],[-3,-7],[-26,4],[12,3],[-1,1],[30,-5],[39,4],[24,3]];
</script>

{#snippet load()}
  {@const tilt=24*(ease(p,.035,.16)-ease(p,.57,.67))}
  {@const angle=tilt*Math.PI/180}
  {@const leave=ease(p,.58,.705)}
  {@const x=81-80*leave}
  {@const y=53-18*leave}
  {@const pour=part(p,.61,.985)}
  <Cooker>{@render broth(ease(pour,.30,.70))}</Cooker>
  {#if leave<1}<g transform="translate({x} {y}) rotate({tilt}) scale(.61 .65)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each loads as pos,i (pos)}
    {@const at=.08+i*.043}
    {@const slide=ease(p,at,at+.08)}
    {@const fall=part(p,at+.08,at+.195)}
    {@const sx=mix(pos[0],47,slide)}
    {@const sy=mix(pos[1],0,slide)}
    {@const dest=i<4?inPot[i]:onions[i-4]}
    <g transform="translate({mix(x+sx*Math.cos(angle)-sy*Math.sin(angle),dest[0],fall)} {mix(y+sx*Math.sin(angle)+sy*Math.cos(angle),dest[1],fall*fall)}) rotate({mix(tilt,dest[2],fall)}) scale({i<4?.70+.05*fall:.40} {i<4?.44:.29})">
      {#if i<4}{@render cut(id,i,false)}{#each [0,1,2,3,4,5] as j (j)}<g transform="translate({-12+j*4.3} {-3+j%3*3})">{@render grain(j)}</g>{/each}{:else}{@render wedge()}{/if}
    </g>
  {/each}
  {@render pourStock(id+'-load',pour,176,54,170,97,1,0,'4 cups')}
{/snippet}
{#snippet fittingsView(valve:number,pin:number,opacity:number)}
  {#if opacity>0}<g {opacity}>
    <path d="M201 71l29 -20" fill="none" stroke="#879e9c" stroke-width="1.3"/>
    <ellipse cx="257" cy="42" rx="33" ry="25" fill="#e6ece2" stroke="#93a09c"/>
    <g transform="translate(263 46) scale(1.7)">{@render fittings(valve,pin)}</g>
  </g>{/if}
{/snippet}
{#snippet release(t:number)}
  {@const valve=ease(t,.06,.22)}
  {@const pin=1-ease(t,.46,.59)}
  {@const jet=ease(t,.15,.25)-ease(t,.35,.47)}
  {@render fittingsView(valve,pin,ease(t,.015,.10)-ease(t,.60,.69))}
  {#if jet>0}{#each [0,1,2,3] as i (i)}
    {@const f=(part(t,.15,.47)*2+i*.25)%1}
    <path d="M{199+4*Math.sin(f*9+i)} {68-35*f}q{-4+5*Math.cos(f*8+i)} -5 0 -12t0 -10" fill="none" stroke="#9db6b6" stroke-width={1.7+2.7*f} opacity={jet*(1-f)}/>
  {/each}{/if}
{/snippet}
{#snippet cycle(t:number,opening:boolean,minutes:number,alreadyCooked=false)}
  {@const lid=opening?1-ease(t,.75,.98):ease(t,.03,.27)}
  {@const lock=opening?1-ease(t,.63,.74):ease(t,.28,.40)}
  {@const valve=opening?ease(t,.06,.22):1-ease(t,.40,.48)}
  {@const pin=opening?1-ease(t,.46,.59):ease(t,.51,.61)}
  {@const elapsed=part(t,.61,.96)}
  {@const display=opening || elapsed===1?'END':t<.39?'':t<.61?'HIGH':`HI ${Math.ceil(minutes*(1-elapsed))}:00`}
  <Cooker {lid} {lock} {valve} {pin} {display}>{@render braise(id,alreadyCooked || opening || elapsed>0)}</Cooker>
  {#if opening}{@render release(t)}{#if lid<.5}<g opacity={.55*(1-2*lid)}>{@render steam(141,84,t)}</g>{/if}
  {:else if elapsed>0}<g opacity={ease(t,.61,.67)}>{@render clock(57,42,`${minutes} min`,elapsed)}</g>{/if}
{/snippet}
{#snippet check()}
  {@const up=ease(p,.04,.22)}
  {@const tear=ease(p,.76,.93)}
  {@const forkIn=ease(p,.57,.73)}
  {@const x=mix(inPot[2][0],151,up)}
  {@const y=mix(inPot[2][1],75,up)}
  {@const scale=mix(.75,1.66,up)}
  <Cooker display="END">{@render braise(id,true,1,2)}</Cooker>
  <g transform="translate({x+15*(1-up)} {y+5}) rotate(-89) scale(.80)" opacity={ease(p,0,.07)}>{@render spoon()}</g>
  <g transform="translate({x} {y}) rotate({inPot[2][2]*(1-up)}) scale({scale} {mix(.44,1.19,up)})">
    <defs><clipPath id="{id}-top"><path d="M-30 -30H30V0L17 -1 8 1 -2 -1 -12 1 -30 -1Z"/></clipPath><clipPath id="{id}-bottom"><path d="M-30 -1L-12 1 -2 -1 8 1 17 -1 30 0V30H-30Z"/></clipPath></defs>
    <g transform="translate({-2*tear} {-4*tear})" clip-path="url(#{id}-top)">{@render cut(id,2,true)}</g>
    <g transform="translate({6*tear} {5*tear})" clip-path="url(#{id}-bottom)">{@render cut(id,2,true)}</g>
    {#if tear>0}<path d="M-9 {-3*tear}q5 {7*tear} 14 {8*tear}m-3 {-8*tear}q5 {6*tear} 13 {9*tear}" stroke="#b58560" stroke-width="1.2" fill="none"/>{/if}
  </g>
  {#if p>=.16 && p<=.64}
    {@const approach=1-ease(p,.16,.34)+ease(p,.51,.64)}
    <g transform="translate({x+18*approach} {y-2-15*approach}) scale(.88) translate(-171 -134)" opacity={ease(p,.16,.21)-ease(p,.55,.64)}>{@render thermometer(1,p>=.34?'63°C':'– –')}</g>
  {/if}
  {#if forkIn>0}<g opacity={forkIn}>
    <g transform="translate({x-17-4*tear} {y-3-18*(1-forkIn)-5*tear}) rotate(-67) scale(.75)">{@render fork()}</g>
    <g transform="translate({x+9+10*tear} {y+6-18*(1-forkIn)+6*tear}) rotate(19) scale(.78)">{@render fork()}</g>
  </g>{/if}
{/snippet}

{@render definitions(id)}
{#if step===5}{@render load()}
{:else if step===6}{@render cycle(p,false,20)}
{:else if step===8}{@render cycle(p,true,20)}
{:else if step===9}{@render check()}
{:else if step===10}
  {@const opening=p>=.48}
  {@render cycle(opening?part(p,.48,.85):part(p,.14,.48),opening,10,true)}
  {#if p<.14}<g transform="translate(183 {102-32*ease(p,.08,.14)}) scale(.86) translate(-171 -134)" opacity={1-ease(p,.08,.14)}>{@render thermometer(1,'60°C')}</g>
  {:else if p>.85}<g transform="translate(183 102) scale(.86) translate(-171 -134)">{@render thermometer(.68+.32*ease(p,.85,.98),'63°C')}</g>{/if}
{/if}
