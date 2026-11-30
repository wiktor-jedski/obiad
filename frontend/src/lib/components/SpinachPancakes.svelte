<svelte:options namespace="svg" />

<script lang="ts">
  import { board, ease, mix } from './ZucchiniKitchen.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import SpinachPrep from './PastaWithMincedMeatAndSpinachPrep.svelte';
  import CrepePrep from './MeatCroquettesCrepes.svelte';
  import Batter from './SpinachPancakesBatter.svelte';
  import Pan from './SpinachPancakesPan.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const leaves = [[-18,0,-29],[4,-1,34],[20,1,-17],[-12,-5,18],[10,-5,-38],[-2,-8,3]];
</script>

{#snippet trimmed()}
  <g clip-path="url(#{id}-leaf)">{@render spinach(0)}</g>
{/snippet}

<g stroke="#413d31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const contact = ease(p,.04,.16)}
    {@const snap = ease(p,.19,.28)}
    {@const pull = ease(p,.26,.40)}
    {@const reach = ease(p,.43,.58)}
    {@const place = ease(p,.61,.85)}
    {@const leave = ease(p,.86,.99)}
    {@const x = mix(113,225,place)}
    {@const y = mix(126,108,place)-29*Math.sin(Math.PI*place)}
    {@const gripX = mix(mix(70,49,pull),116,reach) + (x-113)}
    {@const gripY = mix(134+8*pull,123,reach) + (y-126)}
    <defs><clipPath id="{id}-leaf"><rect x="-14.4" y="-21" width="40" height="40" /></clipPath></defs>
    {@render board()}
    <g transform="translate(227 130)">
      <path d="M-48 -2 Q-49 -7 -41 -8 H36 Q43 -7 45 -2 L50 18 Q51 23 43 23 H-45 Q-53 23 -52 17Z" fill="#89a5a1" />
      <path d="M-36 -14 Q-39 -8 -34 -3 Q-4 9 32 -2 Q38 -4 35 -13Z" fill="#a7b7b1" />
      <ellipse cy="-14" rx="41" ry="10" fill="#d5ded2" />
      {#each leaves as l (l)}<g transform="translate({l[0]} {-14+l[1]}) rotate({l[2]}) scale(1.06 .8)">{@render trimmed()}</g>{/each}
      <rect x="-20" y="6" width="40" height="13" rx="3" fill="#d7dfb4" stroke="#69796b" stroke-width="1.3" />
      <text y="16.3" text-anchor="middle" stroke="none" fill="#374d3c" font-size="10" font-family="monospace">{place===1 ? '100 g' : '···'}</text>
    </g>
    <g transform="translate({113-21*pull} {126+8*pull}) scale(1.65 1.28) rotate({-4*snap})">
      <path d="M-14.3 2.8 Q-25 5 -34.8 7.8 L-35.5 10.1 Q-26 8.7 -14 4.7Z" fill="#97b668" stroke="#6c8b49" stroke-width="1.2" />
    </g>
    <g transform="translate({x} {y}) rotate({-5*snap+22*place}) scale({mix(1.65,1.05,place)} {mix(1.28,.8,place)})">{@render trimmed()}</g>
    {#if leave<1}
      <g transform="translate({gripX-4*(1-contact)+34*leave} {gripY-33*(1-contact)-18*Math.sin(Math.PI*reach)-34*leave}) rotate({-34+27*reach}) scale(.72)" opacity={1-leave}>
        {@render tongs(1-contact+ease(p,.39,.45)-ease(p,.56,.61)+leave)}
      </g>
    {/if}
  {:else if step === 2}
    <SpinachPrep step={3} progress={p} />
  {:else if (step >= 3 && step <= 5) || step === 7}
    <Batter {step} progress={p} />
  {:else if step === 6}
    <CrepePrep step={23} progress={p} />
  {:else if step >= 8 && step <= 11}
    <Pan {step} progress={p} />
  {/if}
</g>
