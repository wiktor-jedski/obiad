<svelte:options namespace="svg" />

<script module lang="ts">
  export { celeryFace };
</script>

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const heads = [
    { x: 107, purple: false },
    { x: 210, purple: true },
  ];
  const startX = 250,
    endX = 70;
  const wedge =
    "M-34 -22Q-27 -25 -19 -23Q-6 -26 5 -19Q19 -17 25 -6Q37 2 38 20Q38 23 34 24L-34 24Z";
  const bands = [-26, -20, -15, -10, -5, 0, 5, 10, 15, 20, 26];
  const strips = bands.slice(0, -1);
  const ribs = [139, 158];
  const slices = Array.from({ length: 15 }, (_, i) => -57 + i * 7.6);
  const strokes = $derived((strips.length - 1) * part(p, 0.035, 0.505));
  const chops = $derived((slices.length - 1) * part(p, 0.54, 0.96));
</script>

{#snippet cabbage(red: boolean)}
  <path
    d={wedge}
    fill={red ? "#884369" : "#a7be7e"}
    stroke={red ? "#653653" : "#758957"}
    stroke-width="1.7"
  />
  <path
    d="M-32 -19Q-20 -24 -11 -19Q5 -21 15 -11Q32 -5 34 16L-30 20Z"
    fill={red ? "#c16f95" : "#e6e9c2"}
    stroke={red ? "#aa5c83" : "#c3d499"}
    stroke-width="1.15"
  />
  <g fill="none" stroke={red ? "#f0cadd" : "#b0c587"} stroke-width="1.65">
    <path
      d="M-29 17Q-24 13 -25 6Q-30 0 -25 -9Q-25 -14 -29 -17M-27 17Q-15 13 -17 6Q-23 -.4 -15 -7Q-12 -13 -18 -18M-23 17Q-9 10 -11 4Q-17 -2 -5 -8Q0 -13 -7 -16M-17 17Q-1 12 -3 5Q-4 0 4 -3Q11 -7 7 -12M-8 17Q4 14 8 8Q6 4 15 1Q21 -1 19 -6M3 16Q12 15 17 10Q18 7 24 6Q30 5 27 1M16 16Q24 16 31 11"
    />
    <path
      d="M-28 1q-3 -4 -2 -9m13 13q6 -3 5 -8m9 6q7 -1 10 -6m12 13 4 -6"
      stroke-width=".95"
    />
  </g>
  <path
    d="M-34 22Q-24 18 -18 13L-23 19Q-13 19 -6 15Q-9 21 -20 23Z"
    fill={red ? "#f2d8e6" : "#fff4d7"}
    stroke="none"
  />
  <path
    d="M-31 22Q1 20 34 19"
    stroke={red ? "#b97596" : "#d0dfac"}
    stroke-width="1.3"
  />
{/snippet}
{#snippet stalk()}
  <path
    d="M-55 -4Q-53 -6 -46 -4Q-13 -2 23 -4Q45 -5 50 -7Q56 -7 55 -2L55 5Q54 9 44 7Q18 3 -18 5L-52 6Q-57 6 -55 -4Z"
    fill="#adc679"
    stroke="#738d55"
    stroke-width="1.5"
  />
  <path
    d="M-51 -2q36 2 83 -2l17 -2m-101 9q26 -.4 47 -.6t50 -.5"
    fill="none"
    stroke="#e1e9ab"
    stroke-width="1.55"
  />
  <path d="M-50 .5Q0 2 47 -1.5" stroke="#8dab62" stroke-width="1.15" />
{/snippet}
{#snippet celeryFace()}
  <path
    d="M-5 -3Q-6 -5 -4 -5Q-2 0 .4 .4Q3 0 4 -5Q6 -6 6 -4Q6 2 2 4Q-2 6 -5 1Z"
    fill="#cddd99"
    stroke="#8aa466"
    stroke-width=".9"
  />
  <path
    d="m-3 -.5 .8 1.6m5 -.9 1 -1.9"
    fill="none"
    stroke="#f2f1ca"
    stroke-width=".85"
  />
{/snippet}

<g transform="translate(0 -57) scale(1 1.35)">{@render board()}</g>
<defs>
  {#each heads as h, k (h.x)}<g id="{id}-head{k}">{@render cabbage(h.purple)}</g
    >{/each}
  <g id="{id}-stalk">{@render stalk()}</g>
</defs>
{#each heads as h, k (h.x)}
  {@const hit = 0.08 + (0.59 * (startX - (h.x - 34))) / (startX - endX)}
  {@const cuts = Math.min(strips.length - 1, Math.floor(strokes + 1 - hit))}
  <g transform="translate({h.x} 96)">
    {#if cuts < strips.length - 1}
      <clipPath id="{id}-rest{k}"
        ><rect
          x="-38"
          y={bands[cuts]}
          width="82"
          height={27 - bands[cuts]}
        /></clipPath
      >
      <use href="#{id}-head{k}" clip-path="url(#{id}-rest{k})" />
    {/if}
    {#each strips as top, j (top)}
      {#if j < cuts || cuts === strips.length - 1}
        {@const at = Math.min(j, strips.length - 2) + hit}
        {@const free = ease(strokes, at, at + 0.24)}
        {@const dy =
          j === strips.length - 1 ? 3.4 : -(strips.length - 1 - j) * 2.1}
        <clipPath id="{id}-strip{k}-{j}"
          ><rect
            x="-38"
            y={top}
            width="82"
            height={bands[j + 1] - top}
          /></clipPath
        >
        <g
          transform="translate({(((j * 7) % 17) - 8) * free} {dy *
            free}) rotate({(((j * 5) % 11) - 5) * free} -5 {top + 2.5})"
        >
          <use href="#{id}-head{k}" clip-path="url(#{id}-strip{k}-{j})" />
        </g>
      {/if}
    {/each}
  </g>
{/each}
{#each ribs as y, r (y)}
  {@const hit = 0.1 + (0.51 * (173 - (y - 7))) / 55}
  {@const cuts = Math.min(slices.length - 1, Math.floor(chops + 1 - hit))}
  <g transform="translate(172 {y})">
    {#if cuts < slices.length - 1}
      <clipPath id="{id}-rib{r}"
        ><rect
          x={slices[cuts]}
          y="-12"
          width={60 - slices[cuts]}
          height="25"
        /></clipPath
      >
      <use href="#{id}-stalk" clip-path="url(#{id}-rib{r})" />
    {/if}
    {#each slices as left, j (left)}
      {#if j < cuts || cuts === slices.length - 1}
        {@const at = Math.min(j, slices.length - 2) + hit}
        {@const free = ease(chops, at, at + 0.24)}
        {@const dx =
          (j === slices.length - 1 ? 2.8 : (j - slices.length + 1) * 2.6) *
          free}
        <clipPath id="{id}-rib{r}-{j}"
          ><rect x={left} y="-12" width="7.6" height="25" /></clipPath
        >
        <g transform="translate({dx} {((j % 3) - 1) * 1.3 * free})">
          {#if free < 1}<use
              href="#{id}-stalk"
              clip-path="url(#{id}-rib{r}-{j})"
              opacity={1 - free}
            />{/if}
          {#if free > 0}<g
              transform="translate({left + 3.8} {-0.7}) rotate({-72 +
                51 * free}) scale(.83 {1 + (0.16 * j) / slices.length})"
              opacity={free}>{@render celeryFace()}</g
            >{/if}
        </g>
      {/if}
    {/each}
  </g>
{/each}
{#if p < 0.53}
  {@const n = Math.min(strips.length - 2, Math.floor(strokes))}
  {@const f = strokes - n}
  {@const back = ease(f, 0.69, 1)}
  {@const x = mix(startX, endX, part(f, 0.08, 0.67) - back)}
  {@const y =
    96 + mix(bands[n + 1], bands[Math.min(strips.length - 1, n + 2)], back)}
  <g opacity={1 - ease(p, 0.505, 0.53)}
    ><ChefKnife
      transform="translate({x} {y -
        12 * (1 - ease(f, 0, 0.08)) -
        16 *
          Math.sin(
            Math.PI * back,
          )}) rotate(14) scale(-.48 .48) translate(48 22)"
    /></g
  >
{:else if p < 0.993}
  {@const n = Math.min(slices.length - 2, Math.floor(chops))}
  {@const f = chops - n}
  {@const x =
    172 +
    mix(
      slices[n + 1],
      slices[Math.min(slices.length - 1, n + 2)],
      ease(f, 0.81, 1),
    )}
  {@const y = 173 - 55 * (part(f, 0.1, 0.61) - ease(f, 0.66, 0.85))}
  <g opacity={ease(p, 0.53, 0.54) - ease(p, 0.96, 0.993)}
    ><ChefKnife
      transform="translate({x} {y}) rotate(-89) scale(.59) translate(48 22)"
    /></g
  >
{/if}
