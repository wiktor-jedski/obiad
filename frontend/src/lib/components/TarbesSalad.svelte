<svelte:options namespace="svg" />

<script lang="ts">
  import TarbesSaladPrep from './TarbesSaladPrep.svelte';
  import TarbesSaladLettuce from './TarbesSaladLettuce.svelte';
  import TarbesSaladFinish from './TarbesSaladFinish.svelte';
  import Mejadra from './Mejadra.svelte';
  import Skillet from './Skillet.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { strip, strips } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  let { step, progress }: {step: number; progress: number} = $props();
</script>

{#snippet lemonOnions(t: number)}
  {@const tilt = ease(t,.035,.15)-ease(t,.41,.53)}
  {@const a = .41*tilt}
  {@const lipX = 155}
  {@const lipY = 88}
  <g transform="translate(202 130) scale(1.05 .94)">{@render bowl()}</g>
  <g transform="translate({lipX} {lipY}) rotate({a*180/Math.PI}) scale(-.58 .58) translate(-43 -120)"><Skillet /></g>
  {#each strips as s (s.i)}
    {@const release = .12+.205*s.i/(strips.length-1)}
    {@const slide = ease(t,release-.09,release)}
    {@const drop = part(t,release,release+.142)}
    {@const lx = mix(-59+41*s.x,0,slide)}
    {@const ly = mix(11*s.y,0,slide)}
    {@const x = lipX+lx*Math.cos(a)-ly*Math.sin(a)}
    {@const y = lipY+lx*Math.sin(a)+ly*Math.cos(a)}
    <g transform="translate({mix(x,202+50*s.x,drop)} {mix(y,127+12*s.y,drop*drop)}) rotate({s.angle/2+a*40*(1-drop)}) scale({mix(.49,.69,drop)})">{@render strip(s.i,1)}</g>
  {/each}
  {#if t>.34 && t<.96}
    <g opacity={.8*(ease(t,.34,.47)-ease(t,.70,.96))}>{@render steam(200,111,t)}</g>
  {/if}
  {#if t>.45 && t<.83}{@render lemonSqueeze(part(t,.45,.83),198,72,125,1.08)}{/if}
{/snippet}

<g stroke="#40392e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || (step>=8 && step<=10)}
    <TarbesSaladPrep {step} {progress} />
  {:else if step===2}
    <Mejadra step={11} {progress} />
  {:else if step===3}
    {@render lemonOnions(progress)}
  {:else if step>=4 && step<=7}
    <TarbesSaladLettuce {step} {progress} />
  {:else if step>=11 && step<=13}
    <TarbesSaladFinish {step} {progress} />
  {/if}
</g>
