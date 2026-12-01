<svelte:options namespace="svg" />

<script lang="ts">
  import PancakeBatter, { batterBowl, beat, cupPour } from './PancakeBatter.svelte';
  import CrepePrep from './MeatCroquettesCrepes.svelte';
  import BuckwheatPancakes from './GlutenFreeBuckwheatPancakes.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const batter = 'hsl(46 60% 75%)';
  const clumps = [
    [-31, 2, 4], [-17, -4, 3], [3, 5, 3.8], [16, -3, 3.3], [35, 1, 2.8]
  ];
  const bubbles = [[-41, 1, 2.1], [-25, -5, 2.8], [-12, 4, 1.8], [9, -3, 2.2], [28, 4, 3], [43, -1, 1.7]];
</script>

{#snippet dry(time: number)}
  <g transform="translate(158 128) scale({1 / 1.13}) translate(-146 -120)">
    <PancakeBatter mode="dry" progress={time} />
  </g>
{/snippet}

{#snippet pan(x: number, y: number, size: number, pour: number, heat = .7)}
  {@const poured = ease(pour, .55, .74)}
  {@const spread = ease(pour, .67, .98)}
  {@const tilt = 8 * Math.sin(spread * 2 * Math.PI)}
  <g transform="translate({x} {y}) scale({size}) translate(-146 -120)">
    {@render burner(146, 170, heat)}
    <g transform="rotate({tilt} 146 120)">
      <Skillet />
      <ellipse cx="146" cy="120" rx="93" ry="29" fill="#d2bb7d" opacity=".19" stroke="none" />
      <path d="M75 132 q22 7 47 7 m33 -37 q27 -1 46 5" fill="none" stroke="#dac891" stroke-width="1.7" opacity=".64" />
      {#if poured > 0}
        <g transform="translate({146 + tilt} 120) scale({Math.sqrt(poured) * (.34 + .66 * spread)} {Math.sqrt(poured) * (.38 + .62 * spread)})">
          <ThinPancake brown={0} />
          <ellipse rx="66" ry="18" fill="#f2e3b9" stroke="none" />
        </g>
      {/if}
    </g>
  </g>
{/snippet}

{#snippet scoop(t: number, bx: number, by: number, px: number, py: number, last: boolean, bowlOpacity: number)}
  {@const filled = ease(t, .09, .19)}
  {@const carry = ease(t, .19, .47)}
  {@const tip = ease(t, .44, .54) - ease(t, .73, .81)}
  {@const empty = ease(t, .51, .70)}
  {@const retreat = ease(t, .76, .86)}
  {@const lipY = py - 48}
  <g transform="translate({bx} {by}) scale(.57)" opacity={bowlOpacity}>
    {#if last}
      {@render bowl()}
      {#if filled < 1}
        <g transform="translate(0 2) scale({Math.sqrt(1 - filled)})">
          <ellipse rx="53" ry="10" fill={batter} stroke="#aa8e5c" stroke-width="1" />
          <path d="M-39 1 q8 -4 18 -5" fill="none" stroke="#fff0c7" stroke-width="1.7" />
        </g>
      {/if}
    {:else}
      {@render batterBowl(batter, 1 - .2 * filled)}
    {/if}
  </g>
  {#if t > 0 && retreat < 1}
    <g transform="translate({mix(bx - 10, px, carry) + 10 * retreat} {mix(by - 6, lipY, carry) - 13 * Math.sin(Math.PI * carry) - 12 * retreat}) rotate({-42 * tip}) scale(.77) translate(24 1)" opacity={ease(t, 0, .08) * (1 - retreat)}>
      <KitchenLadle full={filled * (1 - empty)} liquid={batter} />
    </g>
  {/if}
  {@const head = part(t, .51, .55)}
  {@const tail = part(t, .70, .74)}
  {#if head > tail}
    <path d="M{px} {lipY} q-3 15 0 48" pathLength="1" stroke-dasharray="{head - tail} 2" stroke-dashoffset={-tail} fill="none" stroke={batter} stroke-width="4" />
  {/if}
{/snippet}

{#snippet transfer(px: number, py: number, size: number, move: number, tool: number, layer: number)}
  {@const x = mix(px, 233 + 3 * layer, move)}
  {@const y = mix(py, 145 - 5 * layer, move) - 21 * Math.sin(Math.PI * move)}
  {#if tool > 0}
    <g transform="translate({x + 17 + 27 * (1 - tool)} {y + 5}) rotate(-9) scale(.66)" opacity={tool}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) scale({mix(size, .7, move)} {-mix(size, .5, move)})"><ThinPancake brown={.75} /></g>
{/snippet}

<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <defs>
      <linearGradient id="{id}-exit" x2="0" y2="1">
        <stop offset="0" stop-color="black" /><stop offset=".14" stop-color="white" />
      </linearGradient>
      <mask id="{id}-tools" maskUnits="userSpaceOnUse" x="0" y="0" width="320" height="200">
        <rect width="320" height="200" fill="url(#{id}-exit)" stroke="none" />
      </mask>
    </defs>
    <g mask="url(#{id}-tools)">{@render dry(progress)}</g>
  {:else if step === 2}
    {@const pour = part(progress, .08, .95)}
    {@const soaked = ease(pour, .26, .79)}
    {@const smooth = ease(pour, .38, .92)}
    <g transform="translate(158 128)">
      {@render bowl()}
      {#if soaked > 0}
        <g transform="translate({-29 * (1 - soaked)} 0) scale({Math.sqrt(soaked)})">
          <ellipse rx="64" ry="13" fill={`hsl(46 ${28 + 14 * smooth}% ${93 - 11 * smooth}%)`} stroke="#aa8e5c" stroke-width="1" />
          <path d="M-48 1 q8 -5 19 -6 M26 6 q9 -.5 14 -3" fill="none" stroke="#fff0c7" stroke-width="1.7" opacity=".7" />
        </g>
      {/if}
      {#if soaked < 1}
        <g transform="translate({13 * soaked} 0) scale({2.1 * (1 - soaked)} {2.1 * (1 - soaked)})" stroke-width="1.2">
          <path d="M-24 2 Q-19 -3 -12 -4 L-6 -9 Q0 -13 8 -8 L17 -4 Q24 -3 25 2 Q15 6 0 6 Q-21 6 -24 2Z" fill="#e5c27b" stroke="#b6a384" />
          <path d="M-12 -2 l5 -2 m7 -2 l4 1 M8 1 l3 .3" fill="none" stroke="#ac976e" stroke-width="1" />
        </g>
      {/if}
    </g>
    {#if soaked > 0 && smooth < 1}
      <g transform="translate(158 128)" fill="#e6c982" stroke="#c6a86a" stroke-width=".7">
        {#each clumps as [x, y, radius], i (x)}
          {@const angle = smooth * 8 + i * .16}
          {@const size = ease(soaked, i * .11, .26 + i * .11) * (1 - smooth)}
          <path d="M-1 .2 Q-1.1 -.25 -.6 -.4 Q-.25 -1 .18 -.62 Q.62 -.65 1 0 Q.75 .62 -.3 .5Z"
            transform="translate({x * Math.cos(angle) - 4 * y * Math.sin(angle)} {y * Math.cos(angle) + .18 * x * Math.sin(angle)}) scale({radius * size})" />
        {/each}
        <path d="M-41 -1 Q-26 -9 3 -6 M36 2 Q24 9 -3 8" fill="none" stroke="#c0a266" stroke-width="1.3" opacity={Math.sin(Math.PI * smooth)} />
      </g>
    {/if}
    {@render cupPour(pour, 134, 126, '#fffaeb', 1, 65)}
    {@render beat(160, 126, progress)}
  {:else if step === 3}
    <CrepePrep step={21} {progress} />
  {:else if step === 4}
    {@const rest = ease(progress, .06, .94)}
    <g transform="translate(158 128)">
      {@render batterBowl('hsl(46 60% 75%)')}
      {#each bubbles as [x, y, radius], i (x)}
        {@const popped = ease(rest, .05 + i * .13, .18 + i * .13)}
        {#if popped < 1}
          <ellipse cx={x} cy={y} rx={radius * (1 + popped * .5)} ry={radius * .55}
            fill="#f7e9bc" stroke="#c8ae77" stroke-width=".9" opacity={1 - popped} />
        {/if}
      {/each}
    </g>
    <g transform="translate(24 23) scale(1.12)">{@render timer('10 min', rest)}</g>
  {:else if step === 5}
    <BuckwheatPancakes step={5} {progress} />
  {:else if step === 6}
    {@const frame = ease(progress, 0, .12) - ease(progress, .83, 1)}
    {@const t = part(progress, .12, .95)}
    {@const px = mix(146, 188, frame)}
    {@const py = mix(120, 124, frame)}
    {@render pan(px, py, mix(1, .77, frame), t)}
    {@render scoop(t, 53, 128, px, py, false, ease(progress, .09, .16) - ease(progress, .77, .83))}
  {:else if step === 7}
    <BuckwheatPancakes step={8} {progress} />
  {:else if step === 8}
    {@const frame = ease(progress, 0, .12)}
    {@const px = mix(146, 81, frame)}
    {@const py = mix(120, 124, frame)}
    {@const size = mix(1, .66, frame)}
    {@const t = part(progress, .24, .57)}
    {#if progress >= .57 && progress < .84}
      <g transform="translate({px} {py}) scale({size}) translate(-146 -120)">
        <BuckwheatPancakes step={8} progress={part(progress, .57, .84)} />
      </g>
    {:else}
      {@render pan(px, py, size, progress < .57 ? t : 0, .7 * (1 - ease(progress, .87, .95)))}
    {/if}
    <g transform="translate(235 147) scale(.86)" opacity={frame}>{@render plate()}</g>
    {@render scoop(t, 223, 63, px, py, true, frame)}
    {@render transfer(px, py, size, ease(progress, .12, .265), ease(progress, .07, .12) - ease(progress, .265, .30), 0)}
    {#if progress >= .84}
      {@render transfer(px, py, size, ease(progress, .875, .965), ease(progress, .84, .875) - ease(progress, .965, 1), 1)}
    {/if}
  {/if}
</g>
