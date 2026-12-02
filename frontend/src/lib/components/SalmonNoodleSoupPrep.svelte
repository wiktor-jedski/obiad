<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Coriander from './LaksaKingPrawnNoodlesPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { pot } from './LaksaKingPrawnNoodlesFood.svelte';
  import { definitions, edges, slice, type Cut } from './SalmonNoodleSoupFood.svelte';
  let { step, progress:p }: {step:number;progress:number} = $props();
  const id=$props.id();
  const rows=[0,1];
</script>

{#snippet crosscuts(kind:Cut,x:number,size:number,t:number,showKnife:boolean)}
  {@const fish=kind==='salmon'}
  {@const limits=edges[kind]}
  {@const count=limits.length-2}
  {@const time=count*part(t,.025,.94)}
  {@const n=Math.min(count-1,Math.floor(time))}
  {@const f=time-n}
  {@const stroke=part(f,.055,.65)-ease(f,.66,.85)}
  {#each rows as r (r)}
    {@const y=(fish?113:103)+(fish?42:43)*r}
    {@const contact=.055+.595*(y+size*(fish?7:kind==='corn'?6:8)-75)/93}
    {@const done=n+Number(f>=contact)}
    <g transform="translate({x} {y}) scale({size})">
      {#if done<count}
        <clipPath id="{id}-{kind}-rest{r}"><rect x={limits[done]} y="-24" width={limits[count+1]-limits[done]} height="42"/></clipPath>
        <use href="#{id}-{kind}" clip-path="url(#{id}-{kind}-rest{r})"/>
      {/if}
      {#each limits.slice(1) as right,i (right)}
        {#if i<done || done===count}
          {@const hit=Math.min(i,count-1)+contact}
          {@const free=ease(time,hit,hit+.17)}
          <g transform="translate({(i===count?5.8:-(count-i)*(fish?9:6.8))*free} {(i%2?.65:-.75)*free})">
            {@render slice(id,kind,i,free)}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if showKnife && t<1}
    {@const at=mix(limits[n+1],limits[Math.min(n+2,count)],ease(f,.85,1))}
    <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({x+size*at} {75+93*stroke}) rotate(-104) scale(.52) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}
  <!-- Keep the chopped bunch together on its board, parked clear of the soup pan until serving. -->
  {@const aside=ease(p,.75,.98)}
  <g transform="translate({mix(160,63,aside)} {mix(124,130,aside)}) scale({mix(1,.41,aside)}) translate(-160 -124)"><Coriander step={2} progress={part(p,0,.73)}/></g>
  {#if aside>0}<g transform="translate({mix(399,224,aside)} 104) scale(.62) translate(-160 -110)" opacity={aside}>{@render pot('#88786b')}</g>{/if}
{:else}
  {@render board()}{@render definitions(id)}
  {#if step===1}
    {@render crosscuts('shiitake',114,1.78,part(p,0,.51),p<.51)}
    {@render crosscuts('corn',232,1.57,part(p,.51,1),p>=.51)}
  {:else if step===4}
    {@render crosscuts('salmon',185,1.53,p,true)}
  {/if}
{/if}
