<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { potato } from './PierogiFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { beet, beetChunk } from './BeetrootSoupBorschtFood.svelte';
  let {progress}:{progress:number}=$props();
  const id=$props.id();
  const rows=[60,110,160];
  const sides=[-1,1];
  const groups=[{x:100,beet:true},{x:219,beet:false}];
</script>

{#snippet roots(x:number,isBeet:boolean,t:number)}
  {@const tag=`${id}-${isBeet?'b':'p'}`}
  {@const firstTip=mix(85,33,part(t,.031,.128))}
  {@const lowerTip=mix(84,186,part(t,.177,.368))}
  {@const passes=3*part(t,.405,.95)}
  <defs>
    <g id="{tag}-root">{#if isBeet}{@render beet()}{:else}{@render potato(true)}{/if}</g>
    {#each sides as side (side)}{#each sides as half (half)}
      <clipPath id="{tag}-{side}-{half}"><rect x={side<0?-42:0} y={half<0?-40:0} width="42" height="40"/></clipPath>
    {/each}{/each}
  </defs>
  {#each rows as y,row (y)}
    {@const split=row===0?ease(-firstTip,-(y-12),-(y-23)):ease(lowerTip,y+9,y+20)}
    {@const pass=part(passes-row)}
    {@const transverse=mix(-34,34,part(pass,.12,.76))}
    <g transform="translate({x} {y}) scale(.72)">
      {#if !split}<use href="#{tag}-root"/>
      {:else}
        {#each sides as side (side)}
          {@const edge=side<0?-2:(isBeet?21:26)}
          {@const chopped=ease(transverse,edge-4,edge+3)}
          {#each sides as half (half)}
            {@const mid=side*(isBeet?12:16)}
            <g transform="translate({side*(3*split+2*chopped)} {half*4.5*chopped})">
              {#if chopped<1}<use href="#{tag}-root" clip-path="url(#{tag}-{side}-{half})" opacity={1-chopped}/>{/if}
              {#if chopped>0}<g transform="translate({mid} {half*10}) rotate({side*half*7}) scale({isBeet?1.06:1.04} .91)" opacity={chopped}>
                {#if isBeet}{@render beetChunk(row+(side===half?1:0))}{:else}{@render potatoCube()}{/if}
              </g>{/if}
            </g>
          {/each}
        {/each}
      {/if}
    </g>
  {/each}
  {#if t>0 && t<.153}
    <g opacity={ease(t,0,.03)-ease(t,.128,.153)}><ChefKnife transform="translate({x} {firstTip}) rotate(76) scale(.56) translate(48 22)"/></g>
  {:else if t>=.153 && t<.402}
    <g opacity={ease(t,.153,.177)-ease(t,.369,.402)}><ChefKnife transform="translate({x} {lowerTip}) rotate(-104) scale(.56) translate(48 22)"/></g>
  {:else if t>=.405 && t<.95}
    {@const n=Math.min(2,Math.floor(passes))}
    {@const f=passes-n}
    {@const u=part(f,.12,.76)}
    {@const up=1-ease(f,0,.12)+ease(f,.77,1)}
    <g opacity={ease(f,0,.09)-ease(f,.86,1)}><ChefKnife transform="translate({x+mix(-34,34,u)} {rows[n]-16*up}) rotate(16) scale(-.51 .51) translate(48 22)"/></g>
  {/if}
{/snippet}

<g transform="translate(0 -93) scale(1 1.65)">{@render board()}</g>
{#each groups as g,i (g.x)}{@render roots(g.x,g.beet,part(progress,.012+i*.485,.492+i*.485))}{/each}
