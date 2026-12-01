<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slice, leaf, type Slice } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges={onion:[-25,-16,-7,2,11,18,26],garlic:[-14,-6,1,8,22],chilli:[-42,-31,-24,-17,-10,-3,4,11,18,24,32]};
  const stalkRows=[98,122,146], herbEdges=[82,99,113,127,141,154,168,181,199];
  const keeps=[[166,91,11],[179,117,-28],[166,141,22],[188,137,8]];
</script>

{#snippet knife(x:number,y:number,scale=.51)}<ChefKnife transform="translate({x} {y}) rotate(-104) scale({scale}) translate(48 22)"/>{/snippet}
{#snippet bulb()}
  <path d="M-24 3Q-25 -9 -12 -15Q-7 -18 -3 -20L-2 -25 1 -21 5 -24 6 -19Q13 -15 20 -10Q30 2 20 14Q13 23 0 22Q-20 23 -24 3Z" fill="#a75479" stroke="#713854" stroke-width="1.7"/>
  <path d="M-5 -16Q-24 3 -12 14M-.5 -16Q-9 4 -4 17M6 -16Q16 -3 13 13" stroke="#d492ab" fill="none" stroke-width="1.6"/>
{/snippet}
{#snippet original(kind:Slice)}
  {#if kind==='onion'}
    <path d="M-24 7Q-23 -7 -12 -13Q-4 -18 1 -18Q13 -16 20 -6Q24 1 24 7Q6 13 -24 7Z" fill="#eac5d3" stroke="#995275" stroke-width="1.8"/>
    <path d="M-20 6Q-15 -11 1 -15Q17 -10 20 6 M-14 6Q-10 -7 1 -11Q11 -5 14 6 M-6 7Q-4 -3 1 -5Q7 -.5 7 6" stroke="#ba7b99" fill="none" stroke-width="1.4"/>
  {:else if kind==='garlic'}<g transform="rotate(70) scale(.74)">{@render garlic()}</g>
  {:else}<g transform="scale(.66)">{@render chilli(false)}</g>{/if}
{/snippet}

{#snippet cutting(kind:Slice,key:string,t:number)}
  {@const limits=edges[kind]}
  {@const count=limits.length-2}
  {@const ticks=count*part(t,.015,.95)}
  {@const n=Math.min(count-1,Math.floor(ticks))}
  {@const f=ticks-n}
  {@const done=Math.min(count,Math.floor(ticks+.41))}
  <defs><g id="{id}-{key}">{@render original(kind)}</g></defs>
  {#if done<count}
    <clipPath id="{id}-{key}-rest"><rect x={limits[done]} y="-32" width={limits[count+1]-limits[done]} height="63"/></clipPath>
    <use href="#{id}-{key}" clip-path="url(#{id}-{key}-rest)"/>
  {/if}
  {#each limits.slice(1) as right,j (right)}
    {#if j<done || done===count}
      {@const left=limits[j]}
      {@const mid=(left+right)/2}
      {@const move=ease(ticks,Math.min(j,count-1)+.59,Math.min(j,count-1)+.95)}
      {@const target=kind==='onion'?-37+13*j:kind==='garlic'?-21+14*j:-62+10*j}
      {@const chilliEnd=kind==='chilli'&&(j===0||j===count)}
      {@const factor=kind==='onion'?.73+.25*Math.sin((j+.5)*Math.PI/(count+1)):kind==='chilli'?.5+.37*Math.sin((j+.6)*Math.PI/(count+2)):.78}
      <clipPath id="{id}-{key}-{j}"><rect x={left} y="-32" width={right-left} height="63"/></clipPath>
      <g transform="translate({(target-mid)*move} {(3+(j%2)*2)*move})">
        {#if move<1 || chilliEnd}<use href="#{id}-{key}" clip-path="url(#{id}-{key}-{j})" opacity={chilliEnd?1:1-move}/>{/if}
        {#if move>0 && !chilliEnd}<g opacity={move} transform="translate({mid} 0) rotate({kind==='onion'?-76:kind==='garlic'?-43:-60}) scale({factor} {factor*(.65+.35*move)})">{@render slice(kind,0)}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if t>0 && t<1}
    {@const cut=part(f,.08,.59)-ease(f,.64,.83)}
    <g opacity={ease(t,0,.015)-ease(t,.95,1)}>{@render knife(mix(limits[n+1],limits[Math.min(n+2,count)],ease(f,.82,1)),-27+41*cut)}</g>
  {/if}
{/snippet}

{#snippet aromatics()}
  {@const split=ease(p,.08,.15)}
  {@render board()}
  {#each [-1,1] as side (side)}
    {@const dest=side===-1?104:145}
    <g transform="translate(100 {mix(124,dest,split)})">
      {#if split<1}<clipPath id="{id}-bulb{side}"><rect x={side===-1?-28:0} y="-29" width="28" height="57"/></clipPath>
        <g transform="translate({side*9*Math.sin(Math.PI*split)} 0)" opacity={1-split} clip-path="url(#{id}-bulb{side})">{@render bulb()}</g>{/if}
      {#if split>0}<g opacity={split}>{@render cutting('onion',`onion${side}`,side===-1?part(p,.15,.34):part(p,.34,.53))}</g>{/if}
    </g>
  {/each}
  {#if p<.15}<g opacity={1-ease(p,.105,.15)}>{@render knife(100,82+67*ease(p,.005,.08)-30*ease(p,.096,.15),.62)}</g>{/if}
  <g transform="translate(187 96)">{@render cutting('garlic','cloveA',part(p,.53,.626))}</g>
  <g transform="translate(187 121)">{@render cutting('garlic','cloveB',part(p,.626,.727))}</g>
  <g transform="translate(214 149)">{@render cutting('chilli','pod',part(p,.727,.98))}</g>
{/snippet}

{#snippet coriander()}
  {@const picked=keeps.length*part(p,.015,.36)}
  {@const time=(herbEdges.length-2)*part(p,.38,.96)}
  {@const n=Math.min(herbEdges.length-3,Math.floor(time))}
  {@const f=time-n}
  {@render board()}
  <g transform="translate(250 103) scale(.88)">{@render bowl()}</g>
  {#each stalkRows as y,r (y)}
    <defs><g id="{id}-sprig{r}">
      <path d="M{85+2*r} {y+1}Q117 {y+4-r} 151 {y}Q167 {y-2} 186 {y+1}" fill="none" stroke="#749957" stroke-width="2.6"/>
      <g transform="translate(136 {y}) scale(.79 .51)">{@render sprig()}</g><g transform="translate(168 {y-1}) scale(.91 .54)">{@render sprig()}</g>
    </g></defs>
    {#each herbEdges.slice(1) as right,j (right)}
      {@const left=herbEdges[j]}
      {@const hit=Math.min(j,herbEdges.length-3)+.09+.54*(y+6-77)/79}
      {@const move=ease(time,hit,hit+.20)}
      <clipPath id="{id}-chop{r}-{j}"><rect x={left} y={y-14} width={right-left} height="26"/></clipPath>
      <g transform="translate({(j-6)*4.3*move} {((j+r)%3-1)*2*move}) rotate({((j+r)%2?6:-5)*move} {(left+right)/2} {y})"><use href="#{id}-sprig{r}" clip-path="url(#{id}-chop{r}-{j})"/></g>
    {/each}
  {/each}
  {#each keeps as v,i (v)}
    {@const f=part(picked-i)}
    {@const carry=ease(f,.16,.79)}
    {@const x=mix(v[0],237+(i%3)*11,carry)}
    {@const y=mix(v[1],102+Math.floor(i/2)*3,carry)-24*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({v[2]+10*carry}) scale(.69)">{@render leaf()}</g>
    {#if picked>=i && f<1}<g transform="translate({x} {y-22*(1-ease(f,0,.16)+ease(f,.8,1))}) scale(.54)" opacity={1-ease(f,.83,1)}>{@render tongs(1-ease(f,0,.16)+ease(f,.79,.90))}</g>{/if}
  {/each}
  {#if p>=.365 && p<.99}<g opacity={ease(p,.365,.38)-ease(p,.96,.99)}>{@render knife(mix(herbEdges[n+1],herbEdges[Math.min(herbEdges.length-2,n+2)],ease(f,.82,1)),77+79*(part(f,.09,.63)-ease(f,.66,.82)),.60)}</g>{/if}
{/snippet}

{#if step===1}{@render aromatics()}{:else if step===2}{@render coriander()}{/if}
