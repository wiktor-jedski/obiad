<svelte:options namespace="svg" />
<script lang="ts">
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { platter, spread, bone, flesh, skin, fat, fibers, shred } from './VenetianDuckRaguFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const stations=spread.map(([x,y,a])=>({x:124+x*.92,y:127+y*1.05,a}));
  const bands=[-21,-4,5,21];
  const scraps=spread.map((_,i)=>({x:241+(i%2)*18,y:69+Math.floor(i/2)*5,a:(i%2?17:-14)}));
  function point(i:number,x:number,y:number){const s=stations[i],ang=s.a*Math.PI/180;return {x:s.x+x*Math.cos(ang)-y*Math.sin(ang),y:s.y+x*Math.sin(ang)+y*Math.cos(ang)};}
  let time=$derived(4*part(p,.035,.965));
</script>

{#snippet plateAndScraps()}
  <g transform="translate(124 128)">{@render platter(1.59,2.24)}</g>
  <g transform="translate(250 71) scale(.67 .72)">{@render bowl()}</g>
{/snippet}
{#snippet wrap()}{@render fat()}{@render skin(1,1,1)}{/snippet}
{@render plateAndScraps()}
{#if step===14}
  {#each stations as s,i (s)}
    {@const f=time-i}
    {@const peel=ease(f,.16,.50)}
    {@const go=ease(f,.51,.82)}
    {@const edge=mix(-34,28,peel)}
    {@const corner=point(i,edge,0)}
    {@const tx=mix(corner.x,scraps[i].x,go)}
    {@const ty=mix(corner.y-12*peel,scraps[i].y,go)-26*Math.sin(Math.PI*go)}
    <g transform="translate({s.x} {s.y}) rotate({s.a}) scale(1 .82)">
      {@render bone()}{@render flesh()}
      {#if peel<1}<clipPath id="{id}-attached{i}"><rect x={edge} y="-24" width="75" height="50"/></clipPath><g clip-path="url(#{id}-attached{i})">{@render wrap()}</g>{/if}
    </g>
    {#if peel>0}
      <g transform="translate({tx} {ty}) rotate({mix(s.a,scraps[i].a,go)}) scale({mix(1-.72*peel,.40,go)} {mix(.82-.23*peel,.32,go)}) translate({mix(-edge,11,go)} 0)">
        <clipPath id="{id}-flap{i}"><rect x="-38" y="-24" width={38+edge} height="50"/></clipPath><g clip-path="url(#{id}-flap{i})">{@render wrap()}</g>
      </g>
    {/if}
    {#if f>0 && f<1}
      {@const approach=ease(f,0,.15)-ease(f,.83,.98)}
      <g transform="translate({tx} {ty-16*(1-approach)}) rotate({-14+12*go}) scale(.70)" opacity={ease(f,0,.08)-ease(f,.88,1)}>{@render tongs(1-approach)}</g>
    {/if}
  {/each}
{:else if step===15}
  {#each scraps as q (q)}<g transform="translate({q.x} {q.y}) rotate({q.a}) scale(.40 .32) translate(11 0)">{@render wrap()}</g>{/each}
  {#each stations as s,i (s)}
    {@const f=time-i}
    {@const clock=3*part(f,.095,.65)}
    {@const k=Math.min(2,Math.floor(clock))}
    {@const beat=clock-k}
    {@const remove=ease(f,.72,.92)}
    {@const bx=mix(s.x,scraps[i].x,remove)}
    {@const by=mix(s.y,scraps[i].y,remove)-24*Math.sin(remove*Math.PI)}
    {@const ba=mix(s.a,scraps[i].a+6,remove)}
    <g transform="translate({bx} {by}) rotate({ba}) scale({1-.31*remove} {.82-.29*remove})">{@render bone()}</g>
    <g transform="translate({s.x} {s.y}) rotate({s.a}) scale(1 .82)">
      {#each bands.slice(1) as end,j (end)}
        {@const split=ease(clock-j,.27,.8)}
        {@const tear=ease(split,.14,.95)}
        {@const row=(end+bands[j])/2}
        <clipPath id="{id}-muscle{i}-{j}"><rect x="-38" y={bands[j]} width="82" height={end-bands[j]}/></clipPath>
        {#if tear<1}<g transform="translate({-12*split} {(j-1)*3*split})" opacity={1-tear}><g clip-path="url(#{id}-muscle{i}-{j})">{@render flesh()}</g></g>{/if}
        {#if tear>0}<g opacity={tear}>{#each fibers.slice(0,5) as h (h.i)}<g transform="translate({-12+h.x*23-5*split} {row*.85+h.y*4+(j-1)*3*split}) rotate({h.angle*.46}) scale({.72+.1*(h.i%3)})">{@render shred(h.i+j)}</g>{/each}</g>{/if}
      {/each}
    </g>
    {#if f>0 && f<.98}
      {@const held=ease(f,.01,.095)-ease(f,.65,.74)}
      {@const steady=point(i,9,-2)}
      {@const tug=ease(beat,.27,.8)}
      {@const reset=ease(beat,.81,1)}
      {@const row=mix((bands[k]+bands[k+1])/2,(bands[Math.min(k+1,2)]+bands[Math.min(k+2,3)])/2,reset)}
      {@const moving=point(i,mix(-7-20*tug,-7,reset),row*.82)}
      {@const grip=ease(f,.64,.72)}
      {@const hookX=bx+24*Math.cos(ba*Math.PI/180)*(1-.31*remove)}
      {@const hookY=by+24*Math.sin(ba*Math.PI/180)*(1-.31*remove)}
      <g transform="translate({steady.x} {steady.y-18*(1-held)}) rotate(-52) scale(.82)" opacity={held}>{@render fork()}</g>
      <g transform="translate({mix(moving.x,hookX,grip)} {mix(moving.y,hookY,grip)-16*(1-ease(f,0,.09))-7*reset*(1-grip)-14*ease(f,.92,1)}) rotate(14) scale(.82)" opacity={ease(f,0,.07)-ease(f,.91,.98)}>{@render fork()}</g>
    {/if}
  {/each}
{/if}
