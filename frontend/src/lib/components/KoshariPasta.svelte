<svelte:options namespace="svg" />
<script lang="ts">
  import MacaroniPiePot from './MacaroniPiePot.svelte';
  import { burner, ripples } from './CarbonaraFood.svelte';
  import { cover, oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { elbow, pasta, pot } from './MacaroniPieFood.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { part, ease } from './ZucchiniKitchen.svelte';
  import { source, sprinkle } from './KoshariFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const load=$derived(part(p,.30,.71));
  const cooked=$derived(ease(p,.58,.96));
</script>

{#if step===11}
  <g transform="translate(64 83) scale(.46) translate(-146 -120)">
    {@render burner(146,177,.32)}<g transform="translate(146 120) scale(1.2 1.03)">{@render pot('#c9b897')}</g>
    <g transform="translate(146 120) scale(.80 .65) translate(-146 -120)">{@render cover(0,.68)}</g>
  </g>
  {@render burner(174,172,.92)}
  <g transform="translate(174 118)">{@render pot('#9cc6c6')}</g>
  {@render source(load,139,65,32)}
  {#each pasta as s (s.i)}
    {@const wobble=cooked*Math.sin(p*26+s.i*.71)}
    <g transform="{feedPose(load,139,65,32,s.x,s.y,s.i/37,174+49*s.x+1.6*wobble,118+10*s.y+wobble)} rotate({s.angle+4*wobble}) scale({.55+.18*cooked})">{@render elbow(cooked)}</g>
  {/each}
  <g transform="translate(174 118)">{@render ripples(p,.96)}</g>
  {@render steam(200,100,p)}
  {#if p<.35}<g transform="translate(48 -1)">{@render oilBottle(part(p,.12,.35)*.31)}</g>{/if}
  {#if p>.012}<g opacity={1-ease(p,.36,.5)}>{@render sprinkle(part(p,.012,.23),164,117,'#fff9e6')}</g>{/if}
  {#if p>.65}
    <!-- Package directions, not an invented number of minutes. -->
    <g transform="translate(267 66) rotate(7)" opacity={ease(p,.65,.76)} stroke-width="1.3">
      <path d="M-16 -23 H14 L20 -18 V24 H-16Z" fill="#d3a657" stroke="#85683e"/><path d="M14 -23V18l6 6M-16 18h30" fill="none" stroke="#8a693b"/>
      <rect x="-12" y="-17" width="21" height="18" rx="3" fill="#f2d89b" stroke="none"/><g transform="translate(-1 -5) scale(.66)">{@render elbow(0)}</g>
      <path d="M-10 6 h16 M-10 10 h14 M-10 14 h9" fill="none" stroke="#805c39"/>
    </g>
  {/if}
{:else if step===12}
  <!-- Use the existing elbow-to-colander action; stop before its recipe returns the elbows to the pot. -->
  <MacaroniPiePot step={4} progress={.445*part(p,0,.96)}/>
{/if}
