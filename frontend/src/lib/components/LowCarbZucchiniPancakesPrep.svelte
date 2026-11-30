<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, ease, mix, part, ribbons, shred, spoon, zucchini } from './ZucchiniKitchen.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [95, 122, 149];
  const cutEdges = [9, 86];
  const grains = ribbons.slice(0, 18);
  const cuts = $derived(6 * part(t, 0, .63));
  const stroke = $derived(Math.min(5, Math.floor(cuts)));
  const phase = $derived(cuts - stroke);
  const count = $derived(stroke + Number(phase >= .5));
</script>

{#snippet scale()}
  <path d="M-60 -14 L49 -14 Q56 -14 59 -8 L69 31 Q70 38 62 40 H-62 Q-70 40 -68 32Z" fill="#8fa6a5" />
  <path d="M-60 -17 H51 Q56 -17 58 -12 L68 27 Q70 33 61 34 H-61 Q-69 34 -67 26Z" fill="#c2d0c8" />
  <path d="M-55 -59 H51 L61 10 Q62 15 56 16 H-56 Q-62 16 -61 11Z" fill="#82999c" />
  <path d="M-55 -62 H51 L61 6 Q62 11 56 12 H-56 Q-62 12 -61 7Z" fill="#d5ded8" />
  <rect x="-28" y="15" width="56" height="17" rx="2" fill="#43524c" />
  <circle cx="45" cy="24" r="3" fill="#868d85" stroke-width="1" />
  <text x="0" y="28" fill="#f3f8df" stroke="none" font-size="14" text-anchor="middle" font-weight="bold" font-family="monospace">{t < .88 ? '0 g' : t > .93 ? '500 g' : '···'}</text>
{/snippet}

{#if step === 2}
  {@const move = ease(t, .63, .93)}
  {@const dx = -306 * move}
  <defs>
    <clipPath id="{id}-stem"><rect x="-10" y="-15" width="19" height="30" /></clipPath>
    <clipPath id="{id}-tip"><rect x="86" y="-15" width="14" height="30" /></clipPath>
  </defs>
  <g transform="translate({dx} 0)">
    {@render board()}
    {#each rows as y, i (y)}
      {#each cutEdges as edge, side (edge)}
        {#if count > 2*i + side}
          {@const away = ease(cuts - 2*i - side, .5, .82)}
          <g transform="translate({109 + (side ? 13 : -13)*away} {y + 3*away})" clip-path="url(#{id}-{side ? 'tip' : 'stem'})">{@render zucchini()}</g>
        {/if}
      {/each}
    {/each}
  </g>
  {#if move > 0}
    <g transform="translate({mix(407,160,move)} 138) scale(1.14)">{@render scale()}</g>
  {/if}
  {#each rows as y, i (y)}
    {@const left = count > i*2 ? 9 : -10}
    {@const right = count > i*2 + 1 ? 86 : 100}
    <clipPath id="{id}-body-{i}"><rect x={left} y="-15" width={right-left} height="30" /></clipPath>
    <g transform="translate({mix(109, 112 + 3*(i%2), move)} {mix(y, 83 + i*27, move) - 25*Math.sin(Math.PI*move)})">
      <g clip-path="url(#{id}-body-{i})">{@render zucchini()}</g>
      {#if left === 9}<ellipse cx="9" rx="2" ry="6.5" fill="#d6e8a3" stroke-width="1.2" />{/if}
      {#if right === 86}<path d="M86 -9 V9" fill="none" stroke="#bdcf88" stroke-width="2" />{/if}
    </g>
  {/each}
  {#if t < .75}
    {@const next = Math.min(stroke + 1, 5)}
    {@const advance = ease(phase, .78, 1)}
    {@const down = ease(phase, .08, .50) - ease(phase, .57, .78)}
    {@const x = 109 + mix(cutEdges[stroke%2], cutEdges[next%2], advance)}
    {@const y = mix(rows[Math.floor(stroke/2)], rows[Math.floor(next/2)], advance)}
    <g transform="translate({x + dx} {y - 16 + 28*down - 25*move})" opacity={1-ease(t,.63,.75)}>
      <ChefKnife transform="rotate(-104) scale(.55) translate(48 22)" />
    </g>
  {/if}
{:else if step === 4}
  {@const settle = ease(t, 0, .19)}
  {@const cx = mix(190, 128, settle)}
  {@const cy = mix(149, 114, settle)}
  {@const size = mix(.85, 1, settle)}
  {@const sweep = part(t, .51, .90)}
  {@const lap = sweep * 4 * Math.PI}
  {@const lift = Math.sin(Math.PI*sweep)}
  <g transform="translate({cx} {cy}) scale({size})">
    {@render bowl()}
    {#each ribbons as r, i (r)}
      {@const scoop = lift * Math.max(0, Math.cos(lap - r.x*.038))}
      <g transform="translate({r.x + 7*Math.sin(lap + i*.12)*lift} {r.y - 14*scoop}) rotate({r.angle + 26*scoop})">{@render shred(i)}</g>
    {/each}
  </g>
  {@const tip = ease(t, .20, .31)}
  {@const leave = ease(t, .40, .52)}
  {#if leave < 1}
    <g transform="translate({mix(91, 126, settle) - 20*leave} {mix(40, 65, settle) - 28*leave}) rotate({-64*tip}) scale(.79)" opacity={1-leave}>
      {@render spoon()}
      <path d="M-13 0 Q-10 -9 0 -9 Q7 -11 12 -5 Q6 1 -12 3Z" fill="#fff9e4" stroke="#b6b495" stroke-width="1" opacity={1-ease(t,.23,.38)} />
    </g>
  {/if}
  {#each grains as r, i (r)}
    {@const f = part(t, .23 + i*.007, .34 + i*.007)}
    {#if f > 0}
      <rect x={mix(125, 129 + r.x*.75, f)} y={mix(68, 113 + r.y, f*f)} width="2.6" height="2.6" rx=".6" fill="#fff9e4" stroke="#a8a184" stroke-width=".6" opacity={1 - ease(t, .53+i*.009, .76+i*.009)} />
    {/if}
  {/each}
  {#if t > .49 && t < .99}
    {@const contact = ease(t,.49,.59) - ease(t,.87,.99)}
    <g transform="translate({cx + 28*Math.sin(lap)} {cy - 33 + 34*contact - 6*Math.sin(lap)**2}) rotate({-8 + 14*Math.sin(lap)})" opacity={Math.min(1,contact*4)}>{@render spoon()}</g>
  {/if}
{/if}
