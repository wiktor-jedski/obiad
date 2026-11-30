<svelte:options namespace="svg" />

<script lang="ts">
  import { bite, ease, spoon, type Bite } from "./StuffedPepperFood.svelte";

  let { step, progress }: { step: number; progress: number } = $props();

  // Fixed landing sites keep each addition in the pan during subsequent steps.
  const onions = [
    [-60, 3],
    [-47, -9],
    [-38, 10],
    [-24, -2],
    [-10, -12],
    [6, 6],
    [19, -4],
    [32, 12],
    [48, -9],
    [65, 2],
    [-9, 14],
    [41, 1],
  ];
  const garlic = [
    [-57, -4],
    [-40, 4],
    [-15, 8],
    [-3, -6],
    [11, 14],
    [22, -12],
    [35, 4],
    [56, 8],
  ];
  const kinds: Bite[] = ["quinoa", "bean", "tomato", "corn", "quinoa"];
  const filling = Array.from({ length: 39 }, (_, i) => {
    const a = i * 2.399963,
      r = Math.sqrt((i + 0.5) / 39);
    return {
      x: 75 * r * Math.cos(a),
      y: 19 * r * Math.sin(a),
      kind: kinds[i % kinds.length],
    };
  });
  const spiceColors = ["#a67d44", "#ae5036", "#e37242", "#fff0cd", "#423c37"];
  const shreds = [
    [-52, -8],
    [-31, 4],
    [-18, -11],
    [-6, 10],
    [8, -6],
    [23, 5],
    [41, -6],
    [55, 9],
    [5, 16],
  ];
  const off = $derived(
    step < 14 ? 0 : step > 14 ? 1 : ease(progress, 0.1, 0.88),
  );
  const oil = $derived(step === 8 ? ease(progress, 0.22, 0.7) : 1);
  const steam = $derived(
    step < 9
      ? 0
      : step === 9
        ? 0.5 * ease(progress, 0.45, 0.95)
        : step < 13
          ? 0.5
          : step === 13
            ? 0.5 + 0.3 * ease(progress)
            : 0.8,
  );
  const turn = $derived(
    step === 9 || step === 10 || step === 11 || step === 12 || step === 15
      ? Math.sin(2 * Math.PI * ease(progress, 0.57, 1))
      : 0,
  );

  function drop(stage: number, i: number, n: number) {
    if (step !== stage) return step > stage ? 1 : 0;
    const delay = 0.12 + (i / n) * 0.19;
    return ease(progress, delay, delay + 0.31);
  }
  function pathTo(x: number, y: number, t: number, i: number) {
    const startX = -55 + ((i % 7) - 3) * 4,
      startY = -64 + ((i % 4) - 1.5) * 2;
    return `translate(${startX + (x - startX) * t + turn * (y / 2 + 3)} ${startY + (y - startY) * t - 7 * Math.sin(Math.PI * t) + (turn * x) / 22}) rotate(${((i % 5) - 2) * 17 * t})`;
  }
</script>

{#snippet burner()}
  <g
    transform="translate({137 + 100 * off} {153 - 6 * off}) scale({1 -
      0.28 * off})"
  >
    <ellipse rx="61" ry="14" fill="#7b7770" stroke="#3e4243" />
    <ellipse cy="-4" rx="50" ry="11" fill="#4b5051" stroke="#a6a395" />
    {#each [-34, -17, 0, 17, 34] as x (x)}
      <path
        transform="translate({x} 0)"
        d="M-5 0 Q-7 -5 -2 -10 L0 -15 Q8 -7 5 -2 Q2 2 -5 0Z"
        fill="#f4a05c"
        stroke="#cd7449"
        stroke-width="1.1"
      />
    {/each}
    <path d="M-52 -5 l9 -5 M41 -10 l9 4" stroke="#9aa2a1" stroke-width="4" />
  </g>
{/snippet}

{#snippet prepBowl()}
  <g
    transform="translate(-56 -62) rotate({27 * ease(progress, 0.09, 0.35)})"
    opacity={1 - ease(progress, 0.58, 0.73)}
  >
    <path
      d="M-32 -2 L-27 8 Q-18 26 9 19 Q25 16 31 0Z"
      fill="#8cb1b0"
      stroke="#47666d"
    />
    <ellipse rx="32" ry="8.5" fill="#dce5d2" stroke="#799899" />
    <path d="M-23 8 Q-17 15 -8 16" stroke="#c8d9cd" fill="none" />
  </g>
{/snippet}

{#snippet steamLines(intensity: number)}
  <g fill="none" stroke="#c9d6d0" stroke-width="2.4" opacity={intensity * 0.72}>
    {#each [-49, 1, 47] as x, i (x)}
      <path
        transform="translate({x + 3 * Math.sin(progress * 6 + i)} {-24 -
          4 * Math.sin(progress * 5 + i)})"
        d="M0 0 C-8 -8 7 -12 1 -21"
      />
    {/each}
  </g>
{/snippet}

{@render burner()}
<g
  transform="translate({137 - 39 * off} {119 -
    5 * off -
    13 * Math.sin(Math.PI * off)}) scale({1 - 0.27 * off})"
>
  <path d="M74 -6 L112 -24 L118 -16 L83 4Z" fill="#a7aeb1" stroke="#465352" />
  <path
    d="M103 -24 L145 -46 Q152 -49 156 -43 Q159 -37 153 -33 L114 -12 Q108 -10 103 -24Z"
    fill="#a77551"
    stroke="#664a38"
  />
  <path d="M113 -20 l31 -16" fill="none" stroke="#dbab78" />
  <path
    d="M-87 -1 Q-85 19 -65 28 Q0 54 65 28 Q84 17 88 -2Z"
    fill="#556369"
    stroke="#333e41"
  />
  <path d="M-70 17 q20 12 39 13" fill="none" stroke="#9aabaa" />
  <ellipse rx="88" ry="27" fill="#b4bdba" stroke="#4d5657" />
  <ellipse rx="83" ry="22" fill="#485150" stroke="#808c8b" />
  {#if oil > 0}
    <path
      transform="scale({oil} {0.5 + 0.5 * oil})"
      d="M-65 1 Q-55 -8 -32 -8 Q-10 -14 7 -8 Q31 -10 54 -6 Q76 -1 60 6 Q46 12 22 9 Q-5 13 -27 10 Q-68 12 -65 1Z"
      fill="#a39050"
      stroke="#c4ae68"
      stroke-width="1.4"
    />
  {/if}
  {#if step === 8}
    {@const pouring = ease(progress, 0.11, 0.26) - ease(progress, 0.61, 0.74)}
    <g
      transform="translate(-9 {-56 -
        12 * ease(progress, 0.72, 0.97)}) rotate({-33 * pouring})"
      opacity={1 - ease(progress, 0.76, 0.98)}
    >
      {@render spoon()}
      <ellipse
        rx={11 * (1 - oil)}
        ry={5 * (1 - oil)}
        fill="#d9b85c"
        stroke="none"
      />
    </g>
    {#if pouring > 0}
      <path
        d="M-20 -48 Q-24 -29 -20 {-48 + 48 * ease(progress, 0.15, 0.27)}"
        fill="none"
        stroke="#efd477"
        stroke-width={3.8 * pouring}
      />
    {/if}
  {/if}
  {#if step >= 11}
    {@const base = step === 11 ? ease(progress, 0.29, 0.64) : 1}
    <ellipse
      rx={78 * base}
      ry={20 * base}
      fill="#bd8757"
      stroke="#956b47"
      stroke-width={base}
    />
  {/if}
  {#if step === 9 || step === 10 || step === 11 || step === 15}{@render prepBowl()}{/if}
  {#if step >= 9}
    {#each onions as [x, y], i (x)}
      {@const t = drop(9, i, onions.length)}
      <g transform={pathTo(x, y, t, i)}>
        <g opacity={step === 9 ? 1 - 0.28 * ease(progress, 0.65, 0.95) : 0.72}
          >{@render bite("onion")}</g
        >
      </g>
    {/each}
  {/if}
  {#if step >= 10}
    {#each garlic as [x, y], i (x)}
      <g transform={pathTo(x, y, drop(10, i, garlic.length), i)}
        >{@render bite("garlic")}</g
      >
    {/each}
  {/if}
  {#if step >= 11}
    {#each filling as grain, i (grain)}
      <g transform={pathTo(grain.x, grain.y, drop(11, i, filling.length), i)}
        >{@render bite(grain.kind)}</g
      >
    {/each}
  {/if}
  {#if step >= 12}
    {#if step === 12}
      <g
        transform="translate(-55 -61) rotate({-25 * ease(progress, 0.1, 0.37)})"
        opacity={1 - ease(progress, 0.52, 0.72)}>{@render spoon()}</g
      >
    {/if}
    {#each filling as site, i (site)}
      {@const t = drop(12, i, filling.length)}
      <g
        transform={pathTo(site.x + 3, site.y - 2, t, i)}
        fill={spiceColors[i % spiceColors.length]}
        stroke="none"
      >
        <circle cx="-2" cy="1" r="1.2" /><circle r="1.4" /><circle
          cx="3"
          cy="-1"
          r="1"
        />
      </g>
    {/each}
  {/if}
  {#if step === 15}
    {#each shreds as [x, y], i (x + ":" + y)}
      <g transform={pathTo(x, y, drop(15, i, shreds.length), i)}
        >{@render bite("cheese")}</g
      >
    {/each}
  {/if}
  {#if step !== 8 && step !== 13 && step !== 14 && progress > 0.6}
    {@const stir = ease(progress, 0.6, 1)}
    <g
      transform="translate({-31 + 64 * Math.sin(Math.PI * stir)} {4 +
        8 * Math.sin(2 * Math.PI * stir) -
        18 * ease(stir, 0.88, 1)}) rotate({11 * turn})"
      opacity={ease(progress, 0.6, 0.68) - ease(progress, 0.93, 1)}
    >
      {@render spoon()}
    </g>
  {/if}
  {@render steamLines(steam)}
</g>
{#if step === 9 || step === 10 || step === 13}
  <g
    transform="translate(252 34)"
    fill="#efe6c9"
    stroke="none"
    font-family="system-ui,sans-serif"
    text-anchor="middle"
  >
    <circle cy="1" r="12" fill="#41484b" stroke="#d5c59f" stroke-width="1.8" />
    <path
      d="M0 -8 V1 L6 4"
      fill="none"
      stroke="#f7de9a"
      stroke-width="2"
      transform="rotate({160 * progress} 0 1)"
    />
    <text y="30" font-size="12"
      >{step === 9 ? "3–4 min" : step === 10 ? "1 min" : "5–7 min"}</text
    >
  </g>
{/if}
