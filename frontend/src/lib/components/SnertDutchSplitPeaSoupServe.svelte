<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { plate,steam } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { pot,puree,flecks,peppered,slice,leaf,meats,type Meat } from './SnertDutchSplitPeaSoupFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const bowls=[{x:244,y:87,s:.75},{x:210,y:148,s:.87}];
  const kinds:Meat[]=['chop','belly','sausage'];
  const time=$derived(2*part(p,.016,.546));
  const k=$derived(Math.min(1,Math.floor(time))), t=$derived(time-k);
  const pour=$derived(ease(t,.646,.83));
  const rings=[{from:43,j:0,x:-13,y:-2},{from:56,j:0,x:6,y:3},{from:70,j:1,x:-9,y:-.5}];
  const sprinkles=[[-18,4],[-8,-5],[2,4],[12,-3],[20,3]];
</script>

{#snippet meatSurface(size=1)}
  {#each meats as s (s.i)}<g transform="translate({50*s.x} {10*s.y}) rotate({s.angle+(s.i%3===2?0:64)}) scale({.45*size} {.42*size})">{@render slice(kinds[s.i%3],s.i)}</g>{/each}
{/snippet}
{#snippet soupPortion(level:number,tag:string)}
  {#if level>0}
    <clipPath id="{id}-{tag}"><ellipse rx="63.5" ry="14.2"/></clipPath>
    <g clip-path="url(#{id}-{tag})"><g transform="translate(0 {28*(1-level)})">
      <ellipse rx="63.2" ry="14.3" fill={puree} stroke="none"/>
      <g transform="translate(-160 -112)">{@render flecks(1)}{@render peppered(1)}</g>
      {@render meatSurface(.88)}
    </g></g>
  {/if}
{/snippet}
{#snippet ladleSoup()}
  {@const b=bowls[k]}
  {@const dip=ease(t,.012,.144)}
  {@const lift=ease(t,.209,.384)}
  {@const cross=ease(t,.345,.635)}
  {@const back=ease(t,.855,.997)}
  {@const x=mix(mix(96-16*dip,b.x-10,cross),96,back)}
  {@const y=mix(mix(68+33*dip+k*4-41*lift,b.y-32,cross),68,back)}
  {@const tilt=47*(ease(t,.629,.765)-ease(t,.828,.93))}
  {@const flow=ease(t,.645,.704)-ease(t,.80,.85)}
  {@const wet=ease(t,.144,.209)*(1-pour)}
  {@const lipX=x+12.8*Math.cos(tilt*Math.PI/180)}
  {@const lipY=y+12.8*Math.sin(tilt*Math.PI/180)}
  {@const landing=b.y+14*b.s*(1-pour)}
  {#if flow>0}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+5} {b.x+2} {landing}" fill="none" stroke={puree} stroke-width={5.7*flow}/><ellipse cx={b.x+2} cy={landing} rx={5.8*flow} ry={1.5*flow} fill="none" stroke="#c6cf8a" stroke-width="1.3"/>{/if}
  <g transform="translate({x} {y}) rotate({tilt}) translate(11 1)" opacity={k===1?1-back:1}><KitchenLadle full={wet} liquid={puree}/></g>
{/snippet}
{#snippet garnish(j:number)}
  {@const b=bowls[j]}
  {@const q=part(p,.547+j*.106,.653+j*.106)}
  {@const h=part(p,.762+j*.107,.869+j*.107)}
  {@const pick=ease(q,.03,.20)}
  {@const carry=ease(q,.207,.766)}
  {@const away=ease(q,.81,.986)}
  {@const sx=j?70:50}
  {@const by=mix(164,b.y-2,carry)-48*Math.sin(Math.PI*carry)}
  {#if q>0 && q<1}<g transform="translate({mix(sx,b.x-6,carry)+12*away} {by+4-20*(1-pick+away)}) rotate({-17*away}) scale(.65)" opacity={ease(q,0,.12)-away}>{@render slotted()}</g>{/if}
  {#each rings as r (r.from)}{#if r.j===j}<g transform="translate({mix(r.from,b.x+r.x*b.s,carry)} {mix(163+(r.from%2),b.y+r.y*b.s,carry)-48*Math.sin(Math.PI*carry)}) rotate({-20+35*carry}) scale({mix(.62,.85*b.s,carry)} {mix(.53,.73*b.s,carry)})">{@render slice('sausage',r.from)}</g>{/if}{/each}
  {@const collect=ease(h,.03,.18)}
  {@const cross=ease(h,.18,.72)}
  {@const scatter=ease(h,.724,.857)}
  {@const leave=ease(h,.86,.992)}
  {@const x=mix(119,b.x+1,cross)}
  {@const y=mix(166,b.y-19,cross)-35*Math.sin(Math.PI*cross)}
  {#if h>0 && h<1}<g transform="translate({x+13*leave} {y+3-18*(1-collect+leave)}) rotate({-26*scatter}) scale(.68)" opacity={ease(h,0,.105)-leave}>{@render spoon()}</g>{/if}
  {#each sprinkles as site,i (site)}
    {@const dx=mix((i-2)*2+(j-.5)*8,site[0]*b.s,scatter)}
    <g transform="translate({x+dx} {y+mix(1-i%2*4,19+site[1]*b.s,scatter)}) rotate({i*49+j*18}) scale({.36+.07*cross})">{@render leaf(i+j)}</g>
  {/each}
{/snippet}

<g transform="translate(78 101) scale(.79) translate(-160 -112)">
  {@render pot(-1,'#886f57')}
  <g transform="translate(160 112) scale(.966 1.04)">{@render soupPortion(1-.17*(k+ease(t,.14,.21)),'pot')}</g>
</g>
{#each bowls as b,j (b.x)}
  <g transform="translate({b.x} {b.y}) scale({b.s})">{@render bowl()}{@render soupPortion(j<k?1:j===k?pour:0,'bowl'+j)}
    <g transform="translate(3 -17)">{@render steam(p+j*.27,.42)}</g>
  </g>
{/each}
<g transform="translate(55 165) scale(.43 .54)">{@render plate()}</g>
<g transform="translate(119 167) scale(.33 .42)">{@render bowl()}</g>
{#each bowls as b,j (b.x)}{@render garnish(j)}{/each}
{#if time<2}{@render ladleSoup()}{/if}
