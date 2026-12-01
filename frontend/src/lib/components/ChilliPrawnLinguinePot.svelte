<svelte:options namespace="svg" />
<script lang="ts">
  import SpaghettiAllaPuttanescaPasta from './SpaghettiAllaPuttanescaPasta.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { minutes } from './MejadraKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { pasta, trimmedPea, vegSites } from './ChilliPrawnLinguineFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const lip={x:129,y:63,r:71,s:.63};
</script>

{#snippet finalMinute()}
  {@const t=part(p,.035,.68)}
  {@const leave=ease(t,.83,1)}
  <g transform="translate(160 115) scale(1.34 1.15) translate(-160 -112)">
    {@render burner(160,168,.89)}<SoupVessel fill="#a1c6c6"/>
    <g transform="translate(160 112) scale(.85)">{@render pasta(false)}</g>
    <g transform="translate(160 112)">{@render ripples(p,.96)}</g>
    <g transform="translate(187 97)">{@render steam(p,.82)}</g>
  </g>
  {#if leave<1}<g transform="translate({-84*leave} {-48*leave})" opacity={1-leave}><g transform={tipped(t,lip)}>{@render bowl()}</g></g>{/if}
  {#each vegSites as v,i (v)}
    {@const at=transfer(t,lip,v[0]*.85,v[1],160+1.139*v[0],115+.978*v[1],i)}
    <g transform="translate({at.x} {at.y}) rotate({v[2]+at.turn}) scale({mix(.30,.376,at.fall)} {mix(.28,.303,at.fall)})">{@render trimmedPea()}</g>
  {/each}
  {#if p>.58}<g opacity={ease(p,.58,.73)}>{@render minutes(1,63,52)}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const tilt=ease(p,.025,.25)-ease(p,.70,.85)}
  {@const out=ease(p,.73,.96)}
  {@const rad=42*tilt*Math.PI/180}
  {@const px=85-38*out}
  {@const py=62-31*out}
  {@const lx=px+49*Math.cos(rad)}
  {@const ly=py+49*Math.sin(rad)}
  {@const slide=ease(p,.14,.31)}
  {@const drop=ease(p,.30,.62)}
  {@const empty=ease(p,.23,.63)}
  {@render basin()}
  {#each [-33,-17,0,16,31] as dx,i (dx)}
    {@render stream(`M${184+dx} ${145-Math.abs(dx)*.14}q1 10 ${dx*.10} 24`,.25+i*.012,.82-i*.018,p,'#8bbcc2',2.4)}
  {/each}
  <g transform="translate(184 112)">{@render colander()}</g>
  {#if out<1}<g transform="translate({px} {py}) rotate({42*tilt}) scale(.76) translate(-160 -112)" opacity={1-out}>
    <SoupVessel fill="#93796b"/>
    <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15"/></clipPath>
    <rect x={99+123*empty} y="96" width="124" height="32" fill="#b4ced0" stroke="none" clip-path="url(#{id}-water)"/>
  </g>{/if}
  {@render stream(`M${lx} ${ly} Q${lx+16} ${ly+6} 172 112`,.19,.67,p,'#a5cbce',6.5)}
  <g transform="translate({mix(px+40*slide*Math.cos(rad),184,drop)} {mix(py+40*slide*Math.sin(rad),109,drop*drop)}) rotate({42*tilt*(1-drop)}) scale({mix(.69,.94,drop)} {mix(.69,.99,drop)+.75*Math.sin(Math.PI*drop)})">
    {@render pasta(true)}
  </g>
{/snippet}

{#if step===8}
  <SpaghettiAllaPuttanescaPasta step={10} progress={part(p,.1,.97)}/>
  {@render season(part(p,.01,.16),132,114)}
{:else if step===9}{@render finalMinute()}
{:else if step===13}{@render drain()}{/if}
