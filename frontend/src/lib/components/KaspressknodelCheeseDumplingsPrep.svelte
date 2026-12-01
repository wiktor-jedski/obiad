<svelte:options namespace="svg" />

<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { steam } from './PotatoSaladFood.svelte';
  import { bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cheese, ribbon, shreds } from './KaspressknodelCheeseDumplingsFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const potatoes = [[-92,-2, -15],[-44,-4,20],[-68,5,3]];
  const queue = [[45,96],[90,88],[67,124],[61,160]];
</script>

{#snippet boil()}
  {@const heat = ease(p,.015,.19) - ease(p,.35,.47)}
  {@const carry = ease(p,.33,.51)}
  {@const tilt = ease(p,.47,.62)}
  {@const empty = ease(p,.54,.745)}
  {@const exit = ease(p,.77,.89)}
  {@const size = mix(1,.72,carry)}
  {@const x = mix(225,166,carry)-174*exit}
  {@const lipY = 87}
  {@const y = mix(112,lipY,carry)-70*exit}
  {@const a = tilt*.81}
  {@const stream = ease(p,.53,.58) - ease(p,.725,.785)}
  <g transform="translate({-240*carry} 0)">{@render burner(160,172,heat)}</g>
  <g transform="translate({204+238*(1-carry)} 126) scale(.93)">{@render sieve()}</g>
  {#if stream>0}<path d="M166 {lipY} Q177 {lipY+6} 189 123" fill="none" stroke="#80b6c4" stroke-width={8*stream}/><path d="M167 {lipY+1} Q177 {lipY+8} 187 121" fill="none" stroke="#cce8e7" stroke-width={2.2*stream}/>{/if}
  {#if exit<1}
    <g transform="translate({x} {y}) rotate({a*180/Math.PI}) scale({size}) translate(-225 -112)">
      <SoupVessel fill="#837967" />
      {#if empty<1}<ellipse cx={160+48*empty} cy="112" rx={61*(1-empty)} ry={15.5*(1-empty)} fill="#90bdca" stroke="none"/>{/if}
    </g>
  {/if}
  {#each potatoes as v,i (v)}
    {@const at=.55+i*.061}
    {@const slide=1-ease(p,at-.075,at)}
    {@const fall=part(p,at,at+.096)}
    {@const sx=x+size*(v[0]*Math.cos(a)-v[1]*Math.sin(a))*slide}
    {@const sy=y+size*(v[0]*Math.sin(a)+v[1]*Math.cos(a))*slide}
    <g transform="translate({mix(sx,[181,223,202][i],fall)} {mix(sy,[124,123,128][i],fall*fall)}) rotate({v[2]+tilt*24+fall*30}) scale({.48*size+.15*fall})">{@render potato(true)}</g>
  {/each}
  {#if carry<1}
    <g opacity={1-carry}>
      <path d="M103 112 Q132 127 164 123 T218 109 Q206 130 158 128 Q119 126 103 116Z" fill="#8ac0cb" opacity=".55" stroke="none"/>
      {#each [112,147,200,170,134,182,154] as bx,i (bx)}
        {@const f=(p*7+i*.23)%1}
        <ellipse cx={bx+2*Math.sin(f*6)} cy={111+i%3*3-5*f} rx={1.6+2.6*f} ry={1+.85*f} fill="none" stroke="#eff9ec" stroke-width="1.3" opacity={heat*(1-f)}/>
      {/each}
      <g opacity={heat}>{@render steam(p,161,96)}</g>
    </g>
  {/if}
  {#each [0,1,2,3] as i (i)}
    {@const f=(p*6+i*.24)%1}
    <path d="M0 -3 q4 5 1 6 q-4 0 -1 -6Z" transform="translate({183+i*11} {157+24*f})" fill="#9cc7d1" stroke="none" opacity={(ease(p,.555,.65)-ease(p,.78,.9))*(1-f)}/>
  {/each}
  <g opacity={ease(p,.6,.75)-ease(p,.82,.97)}>{@render steam(p,207,110)}</g>
{/snippet}

{#snippet grate()}
  {@const clock=4*part(p,.02,.95)}
  {@const away=ease(p,.94,1)}
  <g transform="translate({28*away} {-16*away})" opacity={1-away}><BoxGrater /></g>
  {#each queue as start,i (start)}
    {@const local=part(clock-i)}
    {@const reach=ease(local,0,.22)}
    {@const cycles=2*part(local,.22,.96)}
    {@const n=Math.min(1,Math.floor(cycles))}
    {@const f=cycles-n}
    {@const down=ease(f,0,.69)}
    {@const stroke=down-ease(f,.69,1)}
    {@const used=(n+down)/2}
    {@const half=i===3?32:36}
    {@const right=half*(1-2*used)}
    {@const size=i===3?.79:.65}
    {#if used<1}
      <clipPath id="{id}-grate-{i}"><rect x={-half-1} y="-30" width={right+half+1} height="60"/></clipPath>
      <g transform="translate({mix(start[0],176-14*stroke-size*right,reach)} {mix(start[1],64+54*stroke,reach)-12*Math.sin(reach*Math.PI)}) scale({size})">
        <g clip-path="url(#{id}-grate-{i})">{#if i===3}{@render cheese()}{:else}{@render potato(true)}{/if}</g>
      </g>
    {/if}
  {/each}
  <g transform="translate(175 149) scale(1.05 .82)">{@render bowl()}</g>
  {#each shreds as s (s.i)}
    {@const source=s.i<30?Math.floor(s.i/10):3}
    {@const within=s.i<30?(s.i%10)/10:(s.i-30)/22}
    {@const cycle=within*2}
    {@const at=source+.22+.37*(Math.floor(cycle)+.10+.56*(cycle%1))}
    {@const fall=part(clock,at,at+.185)}
    {#if fall>0}<g transform="translate({mix(162+s.i%5,175+s.x*57,fall)} {mix(106+24*(cycle%1),145+s.y*10-5*(1-s.x*s.x),fall*fall)}) rotate({mix(75,s.angle,fall)})">{@render ribbon(s.i)}</g>{/if}
  {/each}
{/snippet}

{#if step===1}{@render boil()}{:else if step===4}{@render grate()}{/if}
