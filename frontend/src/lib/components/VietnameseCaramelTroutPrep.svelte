<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { root } from './NuttyChickenCurryFood.svelte';
  import { defs, half, slice } from './VietnameseCaramelTroutFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[
    {ginger:false,x:141,y:102,s:1,b:[-64,-44,-34,-24,-14,-4,6,16,26,36,49],start:.025,end:.47},
    {ginger:true,x:136,y:141,s:1.26,b:[-32,-24,-17,-10,-3,4,11,18,25,32],start:.51,end:.955}
  ];
  const heads=[92,215];
  const chilliY=(x:number)=>x<0?mix(-7,4,part(x,-48,0)):mix(4,0,part(x,12,46));
</script>

<g transform="translate(0 15)">
{@render board()}
{#if step===1}
  {#each rows as row (row.y)}
    {@const b=row.b}
    {@const count=b.length-2}
    {@const clock=count*part(p,row.start,row.end)}
    <defs><g id="{id}-whole{row.y}">{#if row.ginger}{@render root()}{:else}{@render chilli(false)}{/if}</g></defs>
    <g transform="translate({row.x} {row.y}) scale({row.s})">
      {#each b.slice(0,-1) as left,j (left)}
        {@const right=b[j+1]}
        {@const hit=Math.min(count-1,count-j)}
        {@const release=ease(clock,hit+.52,hit+.87)}
        {@const cap=!row.ginger&&j===0}
        {@const center=(left+right)/2}
        {@const cy=row.ginger?(j===0?-3:j===3?-1.5:0):chilliY(center)}
        {@const spread=b.slice(1,j+1).reduce((sum,_,k)=>sum+ease(clock,count-1-k+.52,count-1-k+.91),0)}
        {@const dx=5.1*spread-(cap?9*release:0)}
        {@const dy=cap?-4*release:release*((j%3)-1)*1.9}
        <clipPath id="{id}-band{row.y}-{j}"><rect x={left} y="-24" width={right-left} height="43"/></clipPath>
        <g transform="translate({dx} {dy})">
          {#if cap || release<1}<use href="#{id}-whole{row.y}" clip-path="url(#{id}-band{row.y}-{j})" opacity={cap?1:1-release}/>{/if}
          {#if !cap && release>0}
            {@const size=row.ginger?(j===0||j===count?.76:1.04):mix(1,.53,part(center,-27,46))}
            <g class:ginger={row.ginger} opacity={release} transform="translate({center} {cy}) rotate({(row.ginger?69:-56)+(j%3-1)*7}) scale({size} {size*1.14})">{@render slice(row.ginger)}</g>
          {/if}
        </g>
      {/each}
    </g>
    {#if p>=row.start-.017 && p<row.end+.02}
      {@const n=Math.min(count-1,Math.floor(clock))}
      {@const f=clock-n}
      {@const cutX=b[count-n]}
      {@const x=mix(cutX,b[Math.max(1,count-n-1)],ease(f,.78,1))}
      {@const y=row.ginger?row.y:row.y+chilliY(x)}
      {@const down=ease(f,.04,.52)-ease(f,.61,.8)}
      <g opacity={ease(p,row.start-.017,row.start)-ease(p,row.end,row.end+.02)}>
        <ChefKnife transform="translate({row.x+x*row.s} {y-23+40*down}) rotate(-104) scale(.61) translate(48 22)"/>
      </g>
    {/if}
  {/each}
{:else if step===2}
  {@const t=2*part(p,.035,.94)}
  {@render defs(id)}
  {#each heads as x,i (x)}
    {@const open=ease(t,i+.58,i+.88)}
    {#each [-1,1] as side (side)}
      <g transform="translate({x+side*13*open} 135) rotate({side*7*open})">{@render half(id,side,open,0)}</g>
    {/each}
  {/each}
  {#if p<.975}
    {@const n=Math.min(1,Math.floor(t))}
    {@const f=t-n}
    {@const pass=ease(f,.07,.58)-ease(f,.69,.92)}
    {@const advance=ease(f,.68,1)}
    <g opacity={1-ease(p,.94,.975)}><ChefKnife transform="translate({mix(heads[n],heads[Math.min(n+1,1)],advance)} {74+80*pass}) rotate(-104) scale(.64) translate(48 22)"/></g>
  {/if}
{/if}
</g>

<style>
  .ginger :global(path:first-child) {
    fill: #f2d69a;
    stroke: #91683c;
    stroke-width: 1.65;
  }
</style>
