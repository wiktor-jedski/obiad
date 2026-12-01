<svelte:options namespace="svg" />
<script lang="ts">
  import ChilliPrep from './MassamanBeefCurryPrep.svelte';
  import BeefPrep from './BeefStroganoffPrep.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import Fry from './ThaiBeefStirFryWok.svelte';
  import { burner, wok } from './KitchenWok.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const wisps = [-32, 4, 33];
  const oilDoses = [0, .24];
</script>

{#snippet smoke(t: number, strength: number)}
  <g fill="none" opacity={strength}>
    {#each wisps as offset, i (offset)}
      {@const wave = Math.sin(t * 11 + i * 1.7)}
      {@const start = 117 - (i % 2) * 5}
      <path d="M{144 + offset} {start} c{8 * wave} -10 {-12 + 5 * wave} -13 -3 -24 s{14 + 5 * wave} -15 {7 + 4 * wave} -27 q-6 -9 3 -17"
        stroke="#c6c7bc" stroke-width={2.6 - i * .35} pathLength="1" stroke-dasharray="{strength} 1.1" opacity={.48 + .08 * wave}/>
    {/each}
  </g>
{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <ChilliPrep step={16} {progress}/>
  {:else if step === 2}
    <g transform="translate(0 6)"><BeefPrep step={4} {progress}/></g>
  {:else if step === 3}
    {@render burner(ease(progress, .035, .29))}
    <g transform="translate(144 121)">{@render wok(0)}</g>
    {@render smoke(progress, ease(progress, .33, .9))}
  {:else if step === 4}
    {@const first = part(progress, oilDoses[0], .24)}
    {@const second = part(progress, oilDoses[1], .48)}
    {@const amount = (ease(first, .25, .71) + ease(second, .25, .71)) / 2}
    {@const swirl = part(progress, .49, .94)}
    {@const roll = Math.sin(swirl * Math.PI)}
    {@const sway = Math.sin(swirl * 2 * Math.PI)}
    {@const coat = ease(swirl, 0, .98)}
    {@render burner(1)}
    <g transform="translate({144 + 4 * sway} {121 - 9 * roll}) rotate({9 * sway})">
      {@render wok(coat)}
      {#if amount > 0 && coat < 1}
        <ellipse cx={7 - 45 * sway} cy={-7 * roll} rx={30 * Math.sqrt(amount)} ry={6 * Math.sqrt(amount)}
          fill="#b59b56" stroke="#8b7949" stroke-width="1.2" opacity={1 - coat}/>
      {/if}
    </g>
    {#each oilDoses as start (start)}
      {#if progress >= start && progress < start + .24}
        {@render measure(part(progress, start, start + .24), 155, 86, 151, 121, '#d6ae50', .85)}
      {/if}
    {/each}
    {@render smoke(1 + progress, 1 - part(progress, 0, .22))}
  {:else if step >= 5 && step <= 8}
    <Fry {step} {progress}/>
  {/if}
</g>
