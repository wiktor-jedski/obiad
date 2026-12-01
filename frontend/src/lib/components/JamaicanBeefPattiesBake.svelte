<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { closed, eggBowl, places, tin } from './JamaicanBeefPattiesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const gold=$derived(step===26?ease(p,.34,.73):step===27?1:0);
</script>
<defs>
  <g id="{id}-dry">{@render closed()}</g>
  <g id="{id}-washed">{@render closed(1,9,1,gold)}</g>
</defs>

{#snippet loaded()}
  {@render tin(true)}
  {#each places as s (s.i)}<use href="#{id}-washed" transform="translate({s.x} {s.y}) scale(.28 .39)"/>{/each}
{/snippet}

{#if step===23}
  {@const t=part(p,.035,.23)+9*part(p,.23,.97)}
  {@render tin(true)}
  {#each places as s (s.i)}
    {@const f=part(t,s.i,s.i+1)}
    {@const fly=ease(f,.04,.74)}
    {@const leave=ease(f,.73,1)}
    {@const x=mix(91,s.x,fly)}
    {@const y=mix(172,s.y,fly)-20*Math.sin(fly*Math.PI)}
    {#if s.i===0 || t>=s.i}
      <g opacity={s.i===0?1:ease(f,0,.12)}>
        {#if f<1}<g transform="translate({x+29*leave} {y-2-26*leave}) scale({mix(.78,.45,fly)})" opacity={1-leave}>{@render spatula()}</g>{/if}
        <use href="#{id}-dry" transform="translate({x} {y}) scale({mix(.70,.28,fly)} {mix(.79,.39,fly)})"/>
      </g>
    {/if}
  {/each}
{:else if step===25}
  {@const time=part(p,.025,.97)*2}
  {@const row=Math.min(1,Math.floor(time))}
  {@const f=time-row}
  {@const to=ease(f,.14,.32)}
  {@const back=ease(f,.84,.99)}
  {@const sweep=part(f,.32,.82)}
  {@const brushX=58+200*sweep}
  {@const x=mix(mix(58,brushX,to),58,back)}
  {@const y=mix(mix(56,places[row*5].y-8,to)-9*Math.sin(to*Math.PI),56,back)-9*Math.sin(back*Math.PI)}
  {@render tin(true)}
  <g transform="translate(57 57) scale(.43)">{@render eggBowl(1)}</g>
  {#each places as s (s.i)}
    {@const coverage=Math.floor(s.i/5)<row?1:Math.floor(s.i/5)>row?0:part(brushX,s.x-18,s.x+18)}
    <g transform="translate({s.x} {s.y}) scale(.28 .39)">
      <use href="#{id}-dry"/>
      {#if coverage>0}<clipPath id="{id}-brushed-{s.i}"><rect x="-67" y="-49" width={135*coverage} height="65"/></clipPath><use href="#{id}-washed" clip-path="url(#{id}-brushed-{s.i})"/>{/if}
    </g>
  {/each}
  {#if p<.99}<g transform="translate({x} {y-3-7*(1-ease(f,0,.10))}) rotate({-17+22*sweep}) scale(.66)" opacity={1-ease(p,.94,.99)}>{@render brushHead()}</g>{/if}
{:else if step===26}
  {@const load=ease(p,.03,.225)}
  {@const shut=ease(p,.225,.34)}
  {@const open=ease(p,.72,.81)}
  {@const out=ease(p,.81,.97)}
  {@const inRack=load-out}
  {@const size=mix(.96,.72,inRack)}
  {@const height=mix(.74,.37,inRack)}
  {@const y=mix(162,112,inRack)}
  <KitchenOven setting="175°C" timing="~30 min" door={1-shut+open} heat={1}>
    <g transform="translate(160 {y}) scale({size} {height}) translate(-160 -112)">{@render loaded()}</g>
  </KitchenOven>
  {#if out>0}<g opacity={out*.68}>{@render steam(150,y-18,p)}</g>{/if}
{:else if step===27}
  {@const load=part(p,.01,.17)+9*part(p,.17,.48)}
  {@const frame=ease(p,.51,.68)}
  {@const rackX=mix(172,77,frame)}
  {@const rackY=mix(123,80,frame)}
  {@const size=mix(.99,.60,frame)}
  {#if frame<1}<g transform="translate(84 58) scale(.64 .55) translate(-160 -112)" opacity={1-frame}>{@render tin(true)}</g>{/if}
  <g transform="translate({rackX} {rackY}) scale({size})" stroke="#6d7978" stroke-width="2.3" fill="none">
    <path d="M-111 2 L-86 -27 H83 L110 3 L91 30 H-88Z M-102 -8 H99 M-95 -18 H92 M-99 15 H101 M-78 -23 l-18 25 m38 -26 -24 42 m47 -42 -20 45 m43 -44 -14 46 m40 -46 -10 46 m36 -46 -2 47 m27 -46 7 45 m17 -45 15 33"/>
    <path d="M-88 30 v6 m178 -7 v6 M-100 -8 v5 m194 -17 v5"/>
  </g>
  {#if frame>0}<g transform="translate(194 150) scale(1.48 1.24)" opacity={frame}>{@render plate()}</g>{/if}
  {#each places as s (s.i)}
    {@const fly=ease(load,s.i,s.i+1)}
    {@const lift=s.i>=8?ease(p,.68+(s.i-8)*.16,.83+(s.i-8)*.15):0}
    {@const rx=rackX+(s.x-160)*size}
    {@const ry=rackY+(s.y-107)*size}
    {@const x=mix(mix(84+.64*(s.x-160),rx,fly),s.i===8?176:214,lift)}
    {@const y=mix(mix(58+.55*(s.y-112),ry,fly)-12*Math.sin(fly*Math.PI),s.i===8?143:157,lift)-15*Math.sin(lift*Math.PI)}
    {#if fly>0 && fly<1}<g transform="translate({x} {y-1}) scale(.46)" opacity={ease(fly,0,.08)-ease(fly,.90,1)}>{@render spatula()}</g>{/if}
    {#if lift>0 && lift<1}<g transform="translate({x} {y-1}) scale(.61)" opacity={ease(lift,0,.09)-ease(lift,.89,1)}>{@render spatula()}</g>{/if}
    <use href="#{id}-washed" transform="translate({x} {y}) rotate({(s.i===8?-12:6)*lift}) scale({mix(mix(.64*.28,.28*size,fly),.77,lift)} {mix(mix(.55*.39,.39*size,fly),.79,lift)})"/>
  {/each}
  <g opacity={.70*(1-ease(load,1,10))}>{@render steam(84,42,p)}</g>
  <g opacity={.65*ease(load,0,2)*(1-ease(p,.43,.70))}>{@render steam(rackX,rackY-16,p)}</g>
  {#if p>.80}<g opacity={.23*ease(p,.80,.97)}>{@render steam(197,119,p)}</g>{/if}
{/if}
