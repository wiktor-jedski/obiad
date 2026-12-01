<svelte:options namespace="svg" />

<script lang="ts">
  import PancakeBatter, { batterBowl } from './PancakeBatter.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import FainaOven from './FainaOven.svelte';
  import FainaSlices from './FainaSlices.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const grains = Array.from({length: 18}, (_, i) => ({
    start: .1 + .029 * i, x: (29 * i % 33) - 16, y: (7 * i % 9) - 4,
  }));
</script>

<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const wet = part(p, .28, 1)}
    <PancakeBatter mode="water" progress={wet} />
    {#each [false, true] as pepper (pepper)}
      {@const u = part(p, pepper ? .105 : 0, pepper ? .29 : .185)}
      {@const x = pepper ? 123 : 98}
      {#if u > 0 && u < 1}
        <g transform="translate(0 {-37 * (1 - ease(u, 0, .13) + ease(u, .76, 1))})" opacity={ease(u, 0, .13) - ease(u, .76, 1)}>
          {@render shaker(x, pepper, u)}
        </g>
      {/if}
      {#each grains as grain, i (grain)}
        {@const drop = part(u, grain.start, grain.start + .22)}
        {@const stirred = ease(wet, .3, .9)}
        {#if drop > 0}
          <circle cx={x + 3 * Math.sin(i) * (1-drop) + (24+grain.x) * drop + (pepper ? 1 : -1) * stirred * (i % 6) * 2.8}
            cy={mix(63, 117 + grain.y, drop * drop)} r={pepper ? .93 : 1.1} stroke="none"
            fill={pepper ? '#4c3a2a' : '#fff8df'} opacity={1-stirred*(pepper ? .54 : 1)} />
        {/if}
      {/each}
    {/each}
  {:else if step === 2}
    {@const settle = ease(p, .05, .91)}
    {@const inset = ease(p, .08, .37)}
    <g transform="translate({146-45*inset} 120) scale(1.13)">
      {@render batterBowl('#e8ca85')}
      {#each grains as grain, i (grain)}
        <circle cx={(1+grain.x+(i%6)*2.8)/1.13} cy={(-3+grain.y)/1.13} r=".77" fill="#8c7657" stroke="none" />
        {#if i % 3 === 0}<ellipse cx={grain.x*2.35} cy={grain.y} rx={2.2*(1-settle)} ry={1.2*(1-settle)} fill="#faf0bd" stroke="#c5ac76" stroke-width={.55*(1-settle)} />{/if}
      {/each}
    </g>
    <g transform="translate(9 1)">{@render timer('≥ 4 h', settle)}</g>
    <!-- Independent overnight option, shown alongside the counter rather than after it. -->
    <g opacity={inset} transform="translate(102 29) scale(.71)">
      {@render fridge()}
      <g transform="translate(217 116) scale(.48)">{@render batterBowl('#e8ca85')}</g>
      <path d="M222 24 A12 12 0 1 0 237 39 Q219 41 222 24Z" fill="#fbe9a0" stroke="#8c805c" />
      <path d="M246 23 v6 m-3 -3 h6" fill="none" stroke="#8f8767" />
    </g>
  {:else if step === 3}
    <KitchenOven heat={ease(p,.06,.87)} setting="220 °C / 430 °F" />
  {:else if step >= 4 && step <= 6}
    <FainaOven {step} progress={p} />
  {:else if step === 7 || step === 8}
    <FainaSlices {step} progress={p} />
  {/if}
</g>
