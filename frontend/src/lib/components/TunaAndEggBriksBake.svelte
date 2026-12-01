<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { layers, filling, parcel, sheet, berths } from './TunaAndEggBriksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet fillTray()}
  {@const work=8*part(p,.015,.94)}
  {@const zoom=ease(p,.94,1)}
  <g transform="translate({mix(218,158,zoom)} {mix(120,113,zoom)}) scale({mix(.65,1,zoom)} {mix(.79,1,zoom)}) translate(-158 -113)">{@render tray()}</g>
  <g transform="translate({64-194*zoom} 125) scale(.43 .68) translate(-160 -120)">{@render board()}</g>
  {#each berths as b,i (b)}
    {@const f=part(work-i)}
    {@const transfer=ease(f,i===0?.08:.72,.98)}
    {@const seal=i===0?1:ease(f,.48,.72)}
    {@const landingX=mix(218,158,zoom)+(b.x-158)*mix(.65,1,zoom)}
    {@const landingY=mix(120,113,zoom)+(b.y-113)*mix(.79,1,zoom)}
    {#if work>=i}
      <g transform="translate({mix(65,landingX,transfer)} {mix(127,landingY,transfer)-30*Math.sin(Math.PI*transfer)}) scale({mix(.65,.43*mix(.65,1,zoom),transfer)} {mix(.65,.43*mix(.79,1,zoom),transfer)})">
        {#if !i || seal>=1}{@render parcel(1)}
        {:else}
          {#each layers as layer (layer)}
            {@const place=ease(f,layer*.085,layer*.085+.085)}
            {#if place>0}<g transform="translate({-16*(1-place)} {-1.7*layer-22*(1-place)})"><path d="M-53 0 A53 34.5 0 0 1 53 0Z" fill="#f7e9c2" stroke="#bca474" stroke-width="1.5"/></g>{/if}
          {/each}
          {#if f>.29}<g transform="translate(0 {-4-27*(1-ease(f,.29,.45))}) scale(.78)">{@render filling()}</g>{/if}
          {#each layers as layer (layer)}
            {@const place=ease(f,layer*.085,layer*.085+.085)}
            {@const edge=34.5*Math.cos(Math.PI*seal)-13*Math.sin(Math.PI*seal)}
            {#if place>0}<g transform="translate({-16*(1-place)} {-1.7*layer-22*(1-place)})"><path d="M-53 0 C-53 {edge*.56} -30 {edge} 0 {edge} S53 {edge*.56} 53 0 Z" fill="#f4dfac" stroke="#bca474" stroke-width="1.5"/></g>{/if}
          {/each}
          {#if f>.27 && f<.5}<g transform="translate({30*(1-ease(f,.27,.39))+36*ease(f,.43,.50)} {-12-24*(1-ease(f,.27,.4))-22*ease(f,.43,.5)}) scale(.85)" opacity={ease(f,.27,.32)-ease(f,.45,.5)}>{@render spoon()}</g>{/if}
        {/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet glaze()}
  {@const work=8*part(p,.075,.94)}
  {@const i=Math.min(7,Math.floor(work))}
  {@const f=work-i}
  {@const from=berths[Math.max(i-1,0)]}
  {@const b=berths[i]}
  {@const travel=ease(f,0,.32)}
  {@const draw=ease(f,.32,.78)}
  {@const lift=ease(f,.8,1)}
  {@const x=mix(i===0?40:from.x+12,b.x-13,travel)+25*draw}
  {@const y=mix(i===0?61:from.y-24,b.y-7,travel)-12*Math.sin(Math.PI*travel)-5*draw-12*lift}
  {@render tray()}
  {#each berths as place,n (place)}<g transform="translate({place.x} {place.y}) scale(.43)">{@render parcel(1,ease(work-n,.32,.78))}</g>{/each}
  <g transform="translate(40 62) scale(.39)">{@render bowl()}<ellipse rx="56" ry="10" fill="#d5b052" stroke="#af8f44"/></g>
  <g transform="translate({x+46*ease(p,.94,1)} {y-5-8*(1-ease(p,0,.075))-31*ease(p,.94,1)}) rotate({19+14*draw}) scale(.72)" opacity={1-ease(p,.95,1)}>{@render brushHead()}</g>
{/snippet}

{#snippet bake()}
  {@const insert=ease(p,.075,.24)}
  {@const remove=ease(p,.72,.84)}
  {@const inside=insert-remove}
  {@const door=1-ease(p,.25,.36)+ease(p,.60,.71)}
  {@const color=ease(p,.35,.64)}
  {@const sx=mix(1,.67,inside)}
  {@const sy=mix(.75,.35,inside)}
  {@const closeup=ease(p,.79,.90)}
  {@const y=mix(183,125,inside)-40*closeup}
  {@const probeX=160+(berths[6].x-158)*sx}
  {@const probeY=y+(berths[6].y-144-6)*sy}
  <g opacity={1-closeup}>
    <KitchenOven heat={1} setting="200°C" timing="12–15 min" {door}>
      {#if remove===0}<g transform="translate(160 {y}) scale({sx} {sy}) translate(-158 -144)">{@render sheet(1,color)}</g>{/if}
    </KitchenOven>
  </g>
  {#if remove>0}<g transform="translate(160 {y}) scale({sx} {sy}) translate(-158 -144)">{@render sheet(1,color)}</g>{/if}
  {#if p>.83}<g transform="translate({probeX-171} {probeY-134})">{@render thermometer(mix(.68,.92,part(p,.84,.99)),'71°C')}</g>{/if}
{/snippet}

{#if step===13}{@render fillTray()}{:else if step===14}{@render glaze()}{:else if step===15}{@render bake()}{/if}
