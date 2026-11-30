<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, bowl } from './KitchenWok.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { veg, vegetable, dish } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  function pose(cx:number,cy:number,s:number,angle:number,x:number,y:number) {
    const a=angle*Math.PI/180;
    return [cx+s*(x*Math.cos(a)-y*Math.sin(a)),cy+s*(x*Math.sin(a)+y*Math.cos(a))];
  }
  function sector(x:number,y:number) { return Math.floor((Math.atan2(y,x)+Math.PI*2+Math.PI/6)%(Math.PI*2)/(Math.PI/3)); }
</script>

{#snippet pan(fry:boolean)}
  {@const fill=part(p,fry?.26:.03,fry?.57:.44)}
  {@const swing=ease(fill,.01,.37)-ease(fill,.77,1)}
  {@const left=ease(fill,.77,1)}
  {@const bx=75-87*left}
  {@const by=50-37*left}
  {@const tilt=36*swing}
  {@const stirring=part(p,.56,.957)}
  {@const phase=stirring*4*Math.PI}
  {@const soft=fry?ease(p,.54,.93):1}
  {@const t=part(p,.45,.95)*2}
  {@const toss=fry?0:Math.sin(Math.PI*(t%1))**2}
  {@const pa=fry?0:-9*toss}
  {@const cx=146-10*toss}
  {@const cy=120-10*toss}
  {@const oil=fry?ease(p,.045,.19):1}
  {@render burner(fry?.40:.24)}
  <g transform="translate({cx} {cy}) rotate({pa}) translate(-146 -120)">
    <Skillet />
    <ellipse cx={mix(159,146,oil)} cy="120" rx={90*Math.sqrt(oil)} ry={27*Math.sqrt(oil)} fill="#bd9d54" fill-opacity=".78" stroke="none" />
    <path d="M65 124 q8 8 18 9 M195 102 q13 3 19 8" stroke="#ebce82" stroke-width="2" fill="none" opacity={oil} />
  </g>
  {#if left<1}<g transform="translate({bx} {by}) rotate({tilt}) scale(1.05)" opacity={1-left}>{@render bowl()}</g>{/if}
  {#each veg as v (`${v.fruit}:${v.i}`)}
    {#if !fry || !v.fruit}
      {@const pouring=fry || v.fruit}
      {@const start=.06+.35*(1-v.x)/2}
      {@const slide=pouring?ease(fill,start,start+.18):1}
      {@const drop=pouring?ease(fill,start+.15,start+.43):1}
      {@const src=pose(bx,by,1.05,tilt,mix(18*v.x,26,slide),mix(3*v.y-4,0,slide))}
      {@const angle=(fry?.46*Math.sin(phase):.18*toss)}
      {@const ax=v.x*Math.cos(angle)-v.y*Math.sin(angle)}
      {@const ay=v.y*Math.cos(angle)+v.x*Math.sin(angle)}
      {@const dst=pose(cx,cy,1,pa,81*ax+9*toss,23*ay-(v.fruit?30:20)*toss)}
      <g transform="translate({mix(src[0],dst[0],drop)} {mix(src[1],dst[1],drop*drop)}) rotate({mix(tilt+v.angle*.4,v.angle*.64+21*Math.sin(angle)+(v.i%2?34:-32)*toss,drop)}) scale({mix(.78,1,drop)})">
        {@render vegetable(v.fruit,v.i,soft,ease(t,0,.84))}
      </g>
    {/if}
  {/each}
  {#if fry}
    {@render oilBottle(p)}
    {#if p>=.53}
      {@const contact=ease(p,.53,.60)-ease(p,.92,.986)}
      <g opacity={Math.min(1,contact*3)}><WoodenSpoon x={146+48*Math.sin(phase)} y={117-12*Math.cos(phase)-21*(1-contact)} angle={27+19*Math.sin(phase)} /></g>
    {/if}
  {/if}
{/snippet}

{#snippet spread()}
  {@const prep=ease(p,.017,.23)}
  {@const pour=part(p,.24,.63)}
  {@const exit=ease(p,.62,.75)}
  {@const cx=mix(146,72,prep)}
  {@const cy=mix(120,58,prep)}
  {@const size=mix(1,.62,prep)}
  {@const angle=27*prep}
  {@const dishX=160}
  {@const dishY=121}
  {@const sweep=part(p,.65,.95)*6}
  <g transform="translate({dishX} {dishY})" opacity={prep}>{@render dish()}
    <ellipse rx={104*Math.sqrt(ease(p,.33,.74))} ry={33*Math.sqrt(ease(p,.33,.74))} fill="#c7b479" stroke="none" />
  </g>
  <g transform="translate({cx} {cy}) rotate({angle}) scale({size}) translate(-146 -120)" opacity={1-exit}>
    <Skillet />
    <ellipse cx="146" cy="120" rx="90" ry="27" fill="#bd9d54" fill-opacity={.78*(1-pour)} stroke="none" />
  </g>
  {#each veg as v (`${v.fruit}:${v.i}`)}
    {@const trigger=.03+.38*(1-v.x)/2}
    {@const slide=ease(pour,trigger,trigger+.25)}
    {@const fall=ease(pour,trigger+.24,trigger+.52)}
    {@const src=pose(cx,cy,size,angle,mix(81*v.x,94,slide),mix(23*v.y,2*v.y,slide))}
    {@const distribute=ease(sweep-sector(v.x,v.y),.08,.64)}
    {@const dstX=dishX+v.x*mix(39,94,distribute)}
    {@const dstY=dishY+v.y*mix(15,28,distribute)}
    <g transform="translate({mix(src[0],dstX,fall)} {mix(src[1],dstY,fall*fall)}) rotate({v.angle*.64+angle*(1-fall)}) scale({mix(size,1,fall)})">
      {@render vegetable(v.fruit,v.i,1,1)}
    </g>
  {/each}
  {#if p>.62 && p<.99}
    {@const n=Math.min(5,Math.floor(sweep))}
    {@const f=sweep-n}
    {@const ray=n*Math.PI/3}
    {@const push=ease(f,.04,.65)-ease(f,.72,1)}
    {@const up=ease(f,.65,.72)-ease(f,.91,1)}
    <g opacity={ease(p,.62,.65)-ease(p,.95,.99)}><WoodenSpoon x={160+push*79*Math.cos(ray)} y={121+push*23*Math.sin(ray)-12*up} angle={23+push*16*Math.cos(ray)} /></g>
  {/if}
{/snippet}

{#if step===3 || step===6}{@render pan(step===3)}{:else if step===7}{@render spread()}{/if}
