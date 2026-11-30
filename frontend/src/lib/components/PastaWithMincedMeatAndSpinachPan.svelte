<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { filling, morsel, tipPose, feedPose, type Bite, type Kind } from './PastaWithMincedMeatAndSpinachFood.svelte';

  let { step, progress:p }: {step:number;progress:number}=$props();
  const addedAt:Record<Kind,number>={onion:7,meat:8,garlic:8,spinach:10,pasta:13,cheese:15};
  const tasteBit=filling.find(s=>s.kind==='pasta' && s.i===1)!;
  const add=$derived(step===7 ? part(p,.23,.69) : part(p,.01,.5));
  const enter=$derived(step===7 ? ease(p,.20,.31) : 1);
  const lipX=$derived(135-145*(1-enter));
  const colander=$derived(step===13);
  const rim=$derived(colander ? 48 : 46);
  const hasAddition=$derived(step===7 || step===8 || step===10 || step===13 || step===15);
  const oil=$derived(step===7 ? ease(p,.057,.20) : 1);
  const stir=$derived(step===7 ? part(p,.58,.95) : step===8 || step===10 || step===15 ? part(p,.39,.95) : 0);
  const toss=$derived(step===13 ? part(p,.50,.94) : 0);
  const flip=$derived(Math.sin(toss*4*Math.PI));
  const leap=$derived(Math.max(0,flip));
  const wave=$derived(.72*Math.sin(stir*4*Math.PI)+.82*flip);
  const melt=$derived(step>15 ? 1 : step===15 ? ease(p,.46,.91) : 0);
  const xx=$derived(146+8*flip);
  const yy=$derived(120-9*leap);
  const sample=$derived(step===16 ? ease(p,.25,.44) : 0);
  const tasteLeave=$derived(step===16 ? ease(p,.51,.64) : 0);
  const place=$derived(step===17 ? ease(p,.015,.265) : 0);
  const tilt=$derived(step===17 ? ease(p,.18,.39)-ease(p,.79,.92) : 0);
  const panSize=$derived(1-.40*place);
  const leftX=$derived(mix(43,140,place));
  const leftY=$derived(mix(120,95,place));
  const center=$derived(step===17 ? ease(p,.82,.99) : 0);
  const plateX=$derived(109+51*center);
  const plateSize=$derived(1.23+.24*center);

  function cooked(s:Bite) {
    if(step!==addedAt[s.kind] || s.kind==='pasta') return 1;
    if(s.kind==='onion') return ease(p,.62,.94);
    return ease(p,.40+.09*s.order,.87+.07*s.order);
  }
  function position(s:Bite) {
    const spread=step===8 && s.kind==='meat' ? .61+.39*cooked(s) : 1;
    const x=s.x*Math.cos(wave)-s.y*Math.sin(wave), y=s.y*Math.cos(wave)+s.x*Math.sin(wave);
    return [146+80*x*spread, 118+21*y*spread-3*(1-x*x)-(s.kind==='pasta' ? 3 : 0)-leap*(11+10*(1-s.y))];
  }
  function loc(s:Bite, x:number,y:number) {
    if(step===addedAt[s.kind]) {
      const garlic=s.kind==='garlic', mince=s.kind==='meat';
      return feedPose(add,lipX,62,rim,garlic ? .67+.20*s.x : mince ? -.15+.82*s.x : s.x,garlic ? .4*s.y : s.y,s.order,x,y);
    }
    return `translate(${x} ${y})`;
  }
  function saltStart(s:Bite) {
    return s.i%3===2 ? .54+.19*s.order : .12+.25*s.order;
  }
  function send(s:Bite,x:number,y:number) {
    const rel=.35+.26*(1+s.x)/2, slip=ease(p,rel-.16,rel), flight=part(p,rel,rel+.17);
    const a=tilt*-.42, dx=(x-43)*panSize*(1-slip),dy=(y-120)*panSize*(1-slip);
    return `translate(${mix(leftX+dx*Math.cos(a)-dy*Math.sin(a),plateX+(52*s.x)*plateSize,flight)} ${mix(leftY+dx*Math.sin(a)+dy*Math.cos(a),144-6*center+(12*s.y-5*(1-s.x*s.x))*plateSize,flight*flight)}) rotate(${s.angle+(1-flight)*a*180/Math.PI}) scale(${mix(panSize,.82+.18*center,flight)})`;
  }
</script>

{#snippet spice(j:number)}
  {#if j===2}<path d="m-2 -1 3.8 1.4 m-2.7 .6 1.2 -3.1" stroke="#798051" stroke-width="1.7" />
  {:else}<path d="m-1.6 -.7 2 -.7 1.1 1.9 -2.4 .9Z" fill={j===0?'#fff5dc':'#40362e'} stroke={j===0?'#c3ac89':'#564636'} stroke-width=".45" />{/if}
{/snippet}

{#snippet piece(s:Bite)}
  {@render morsel(s.kind,s.i,cooked(s),s.i%4!==0 ? melt : 0)}
  {#if s.kind==='meat' && (step>9 || (step===9 && p>=saltStart(s)+.17))}{@render spice(s.i%3)}{/if}
{/snippet}

{#snippet oilSurface()}
  {#if oil>0}
    <g transform="translate({159-13*oil} 120) scale({Math.sqrt(oil)})">
      <ellipse rx="87" ry="25" fill="#c6a657" fill-opacity=".29" stroke="#bca767" stroke-width="1" />
      <path d="M-74 -8 q16 -9 38 -10 m45 39 q28 0 46 -7" fill="none" stroke="#d6c77e" stroke-width="1.4" />
    </g>
  {/if}
{/snippet}

{#snippet ingredients()}
  {#each filling as s (s.key)}
    {#if step>=addedAt[s.kind] && (s.kind!=='cheese' || melt<1) && !(sample>0 && s===tasteBit)}
      {@const pos=position(s)}
      {@const scale=s.kind==='pasta' ? .83 : 1}
      <g transform="{loc(s,pos[0],pos[1])} rotate({s.angle+wave*22}) scale({scale})" opacity={s.kind==='cheese' ? 1-melt : 1}>{@render piece(s)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet stirSpoon()}
  {@const reach=ease(stir,0,.10)-ease(stir,.85,1)}
  {#if reach>0}
    {@const sweep=part(stir,.08,.91)*4*Math.PI}
    {@const x=146+50*Math.cos(sweep)+36*(1-reach)}
    {@const y=117+12*Math.sin(sweep)-48*(1-reach)}
    {#if step===15 && melt>0 && melt<1}
      <path d="M{x-21} {y+5} q9 5 18 -6 m-10 5 10 -7" fill="none" stroke="#fff0c8" stroke-width="2" opacity={Math.sin(Math.PI*melt)} />
    {/if}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon {x} {y} angle={30+14*Math.cos(sweep)} /></g>
  {/if}
{/snippet}

{#snippet seasoning()}
  {@const show=ease(p,.025,.10)-ease(p,.51,.61)}
  {#if show>0}<g opacity={show}>{@render shaker(119,false,p)}{@render shaker(177,true,p)}</g>{/if}
  {@const tip=ease(p,.46,.61)}
  {@const leave=ease(p,.79,.94)}
  {#if p>.40 && leave<1}
    <g transform="translate({155+87*leave} {59-67*leave}) rotate({-28*tip}) scale(.72)" opacity={ease(p,.40,.48)}>{@render spoon()}
      <path d="M-10 1 q0 -6 9 -7 q8 -1 9 2 q-5 5 -18 5Z" fill="#87945c" stroke="#697248" opacity={1-ease(p,.54,.75)} />
    </g>
  {/if}
  {#each filling as s (s.key)}
    {#if s.kind==='meat'}
      {@const j=s.i%3}
      {@const fall=part(p,saltStart(s),saltStart(s)+.17)}
      {#if fall>0 && fall<1}
        {@const point=position(s)}
        <g transform="translate({mix(j===2?150:j===0?119:177,point[0],fall)} {mix(j===2?59:64,point[1],fall*fall)}) rotate({s.angle})">{@render spice(j)}</g>
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet tasting()}
  {@const pos=position(tasteBit)}
  {@const reach=ease(p,.035,.23)}
  {@const x=mix(pos[0],185,sample)+13*tasteLeave}
  {@const y=mix(pos[1],75,sample)-3*tasteLeave}
  {#if tasteLeave<1}
    <g opacity={1-tasteLeave}>
      <g transform="translate({x+22*(1-reach)} {y-23*(1-reach)})" opacity={reach}>{@render fork()}</g>
      {#if sample>0}<g transform="translate({x} {y}) rotate({tasteBit.angle}) scale(.83)">{@render piece(tasteBit)}</g>{/if}
    </g>
  {/if}
  {@const shake=part(p,.64,.97)}
  {#if shake>0 && shake<1}<g opacity={ease(shake,0,.14)-ease(shake,.8,1)}>{@render shaker(157,true,shake)}</g>{/if}
  {#if shake>0}
    {#each [-21,-13,-5,2,9,16,24] as dx,i (dx)}
      {@const f=part(shake,.14+.077*i,.42+.077*i)}
      {#if f>0}<g transform="translate({157+dx*f} {mix(64,113+i%3*3,f*f)})">{@render spice(1)}</g>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet cooking()}
  {@render burner(146,177,step===7 ? .16+.55*ease(p,.03,.20) : .59)}
  <g transform="translate({xx} {yy}) rotate({5*flip}) translate(-146 -120)">
    <Skillet />{@render oilSurface()}
    {#if hasAddition && add<1}
      <g transform={tipPose(add,lipX,62,rim,colander ? 60 : 67)}>
        {#if colander}{@render sieve()}
        {:else if step===8}
          <ellipse rx="67" ry="22" fill="#bf8281" /><ellipse rx="58" ry="16.5" fill="#f3dfd3" stroke="#976762" stroke-width="1.6" />
        {:else}{@render plate()}{/if}
      </g>
    {/if}
    {@render ingredients()}
    {#if step===7}{@render oilBottle(p)}{/if}
    {#if step===9}{@render seasoning()}{/if}
    {#if step===16}{@render tasting()}{/if}
    {@render stirSpoon()}
    <g transform="translate(153 91)">{@render steam(p,step===7 ? ease(p,.60,.92)*.50 : .55)}</g>
  </g>
{/snippet}

{#snippet serving()}
  {@const away=ease(p,.795,.975)}
  {#if place<1}<g opacity={1-place}>{@render burner(146,177,.55)}</g>{/if}
  {#if place>0}<g transform="translate({plateX-97*(1-place)} {147-6*center}) scale({plateSize} {plateSize*1.28})" opacity={place}>{@render plate()}</g>{/if}
  {#if away<1}
    <g transform="translate({leftX+8*away} {leftY}) rotate({-tilt*.42*180/Math.PI}) scale({panSize}) translate(-43 -120)" opacity={1-away}>
      <Skillet />{@render oilSurface()}
    </g>
  {/if}
  {#each filling as s (s.key)}
    {#if s.kind!=='cheese' && s!==tasteBit}
      {@const point=position(s)}
      <g transform="{send(s,point[0],point[1])} scale({s.kind==='pasta' ? .83 : 1})">{@render piece(s)}</g>
    {/if}
  {/each}
  <g transform="translate({mix(151,plateX,ease(p,.48,.76))} {mix(93,117-6*center,ease(p,.48,.76))})">{@render steam(p,.72)}</g>
{/snippet}

{#if step===17}{@render serving()}{:else}{@render cooking()}{/if}
