<svelte:options namespace="svg" />

<script lang="ts">
  import TofuStirFryPrep from "./TofuStirFryPrep.svelte";
  import { bite } from "./TofuStirFryFood.svelte";
  import { bowl, burner, wok } from "./KitchenWok.svelte";
  import { timer } from "./PadThai.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { measuringCup } from "./CarbonaraFood.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  // Stable sites keep the broccoli, aromatics, leafy quarters and tofu in the wok on later steps.
  const groups = [
    {
      step: 7,
      kind: "broccoli",
      scale: 0.77,
      points: [
        [-56, -2, -23],
        [-27, -10, 17],
        [4, -9, 24],
        [39, -6, 9],
        [60, 3, 44],
        [-11, 7, -19],
      ],
    },
    {
      step: 8,
      kind: "garlic",
      scale: 0.93,
      points: [
        [-43, 7, 5],
        [-5, 1, -29],
        [28, 8, 36],
        [53, -1, -21],
      ],
    },
    {
      step: 8,
      kind: "chilli",
      scale: 0.95,
      points: [
        [-55, 4, 0],
        [12, -12, 20],
        [-17, 10, -16],
        [32, 3, 40],
      ],
    },
    {
      step: 9,
      kind: "pak",
      scale: 0.96,
      points: [
        [-38, -6, 5],
        [6, -8, -16],
        [42, 2, 9],
        [-19, 6, 36],
      ],
    },
    {
      step: 9,
      kind: "bean",
      scale: 0.82,
      points: [
        [-54, 1, 7],
        [-34, 10, 21],
        [59, -4, -27],
        [24, -10, -15],
        [8, 7, -3],
        [45, 7, 24],
      ],
    },
    {
      step: 9,
      kind: "onion",
      scale: 0.9,
      points: [
        [-60, 4, 13],
        [-12, -11, -30],
        [23, 7, 9],
        [39, -8, -7],
      ],
    },
    {
      step: 9,
      kind: "tofu",
      scale: 0.92,
      points: [
        [-48, -5, -9],
        [-18, -9, 12],
        [13, 1, -10],
        [49, 4, 7],
        [-27, 9, -14],
      ],
    },
    {
      step: 10,
      kind: "cashew",
      scale: 0.68,
      points: [
        [-46, 3, -22],
        [-13, -8, 39],
        [37, -5, 18],
        [3, 8, 42],
        [57, 4, -43],
      ],
    },
  ];
  const pieces = groups
    .flatMap((g) =>
      g.points.map(([x, y, a], i) => ({
        kind: g.kind,
        x,
        y,
        a,
        scale: g.scale,
        stage: g.step,
        i,
      })),
    )
    .sort((a, b) => a.y - b.y);
  const p = $derived(progress);
  // The fat gets hot, then the food is folded only after that step's additions have landed.
  const turn = $derived(
    step === 6
      ? 0
      : part(p, step === 10 ? 0.59 : step === 9 ? 0.57 : 0.42, 0.95),
  );
  const sweep = $derived(Math.sin(turn * 4 * Math.PI));
  const scoop = $derived(Math.sin(turn * 2 * Math.PI));
  const gloss = $derived(step === 10 ? ease(p, 0.16, 0.8) : 0);
  const tilt = $derived(
    step === 9 ? -4.5 * scoop : step === 7 ? -1.6 * scoop : 0,
  );

  function falling(stage: number, index: number, kind: string) {
    if (stage < step) return 1;
    if (stage > step) return 0;
    const group =
      kind === "pak"
        ? 0.035
        : kind === "bean"
          ? 0.075
          : kind === "tofu"
            ? 0.135
            : kind === "chilli"
              ? 0.047
              : 0;
    const begin =
      (stage === 10 ? 0.41 : 0.055) +
      index * (stage === 9 ? 0.037 : 0.043) +
      group;
    return ease(p, begin, begin + (stage === 10 ? 0.13 : 0.16));
  }
</script>

{#snippet sauce(t: number, x: number, y: number, color: string, heavy: boolean)}
  {@const tilt = ease(t, 0.06, 0.24) - ease(t, 0.76, 0.95)}
  {@const f = part(t, 0.2, 0.3) - part(t, 0.71, 0.79)}
  {@const angle = (30 * tilt * Math.PI) / 180}
  {@const lip = x - 26 * Math.cos(angle)}
  {@const top = y + 26 * Math.sin(angle)}
  {#if f > 0}<path
      d="M{lip} {top} Q{lip - 5} {top + 11} {lip - 9} {mix(top, 118, f)}"
      fill="none"
      stroke={color}
      stroke-width={heavy ? 5 : 2.7}
    />{/if}
  <g
    transform="translate({x + 26 * ease(t, 0.82, 1)} {y -
      20 * ease(t, 0.82, 1)}) rotate({-30 * tilt}) scale(.87)"
    opacity={1 - ease(t, 0.81, 0.98)}
  >
    {@render bowl(color, 1 - ease(t, 0.21, 0.76))}
  </g>
{/snippet}

{#snippet optionalWater()}
  <!-- The front-left floret catches before the few drops loosen it. -->
  {@const show = ease(p, 0.48, 0.56) - ease(p, 0.71, 0.79)}
  {#if show > 0}
    {@const tip = ease(p, 0.56, 0.63) - ease(p, 0.69, 0.74)}
    <g
      transform="translate({73 - 18 * (1 - show)} {73 -
        10 * (1 - show)}) rotate({-55 * tip}) scale(.54)"
      opacity={show}>{@render measuringCup(0.38 - 0.22 * tip)}</g
    >
    {#each [0, 1, 2] as i (i)}
      {@const fall = part(p, 0.61 + i * 0.019, 0.665 + i * 0.019)}
      {#if fall > 0 && fall < 1}<path
          d="M{58 + 27 * fall} {62 + 56 * fall * fall} q-4 6 0 7 q4 -2 0 -7Z"
          fill="#b4d2cc"
          stroke="#799c9d"
          stroke-width="1"
        />{/if}
    {/each}
  {/if}
{/snippet}

{#if step <= 5}
  <TofuStirFryPrep {step} {progress} />
{:else}
  <g
    stroke="#352e29"
    stroke-width="2.3"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    {@render burner(step === 6 ? ease(p, 0.08, 0.8) : 1)}
    <g
      transform="translate({144 + tilt * 0.3} {121 -
        Math.abs(tilt) * 0.64}) rotate({tilt})"
    >
      {@render wok(step === 6 ? ease(p, 0.11, 0.62) : 1)}
      {#if step === 7}
        <path
          d="M-63 2 q4 2 11 0"
          fill="none"
          stroke="#785936"
          stroke-width="3"
          opacity={ease(p, 0.35, 0.52) - ease(p, 0.64, 0.76)}
        />
      {/if}
      {#if step === 10}
        <g
          opacity={ease(p, 0.14, 0.49) * (1 - 0.65 * gloss)}
          fill="#92562f"
          stroke="none"
          ><ellipse cx="-10" cy="1" rx={11 + gloss * 34} ry="5" /><ellipse
            cx="36"
            cy="-2"
            rx={7 + gloss * 13}
            ry="3"
          /></g
        >
      {/if}
      {#if step > 6}
        {@const clear = step === 10 ? ease(p, 0.57, 0.72) : ease(p, 0.43, 0.63)}
        {@const visible = step === 10 ? ease(p, 0.33, 0.41) : 1}
        <g
          transform="translate({55 + 35 * clear} {-65 -
            23 * clear}) rotate({-26 *
            ease(
              p,
              step === 10 ? 0.42 : 0.06,
              step === 10 ? 0.59 : 0.32,
            )}) scale({step === 9 ? 1.32 : 1})"
          opacity={visible * (1 - clear)}>{@render bowl()}</g
        >
      {/if}
      {#each pieces as b (b.kind + b.i)}
        {#if b.stage <= step && (step !== 10 || b.kind !== "cashew" || p > 0.33)}
          {@const fall = falling(b.stage, b.i, b.kind)}
          {@const sticky =
            step === 7 && b.i === 0 && b.kind === "broccoli"
              ? 1 - (ease(p, 0.38, 0.45) - ease(p, 0.65, 0.76))
              : 1}
          {@const slide = sweep * (5 + 0.1 * b.x) * sticky}
          {@const bounce = (step === 9 ? 8 : 3) * Math.max(0, -scoop) * fall}
          {@const x = mix(55 + ((b.x + 11) % 28), b.x, fall) + slide}
          {@const y =
            mix(-64 - (b.i % 3) * 3, b.y, fall * fall) -
            6 * Math.sin(fall * Math.PI) -
            bounce}
          <g
            transform="translate({x} {y}) rotate({mix(3, b.a, fall) +
              sweep * 8 * sticky}) scale({b.scale * (1 - 0.28 * (1 - fall))})"
            opacity={step === 10 && b.kind === "cashew"
              ? ease(p, 0.33, 0.41)
              : 1}
          >
            {@render bite(b.kind, gloss)}
            {#if gloss > 0 && ["broccoli", "pak", "tofu"].includes(b.kind)}
              <path
                d="M-6 -4 Q-2 -1 3 -3 l3 1"
                stroke="#92562f"
                fill="none"
                opacity={gloss * 0.72}
                stroke-width="2.1"
              />
              <path
                d="M-3 -3 l3 .7"
                stroke="#f7d798"
                fill="none"
                opacity={gloss * 0.8}
                stroke-width="1.1"
              />
            {/if}
          </g>
        {/if}
      {/each}
    </g>
    {#if step === 6}
      {@render oilBottle(p * 0.45)}
      <g
        opacity={ease(p, 0.55, 0.95)}
        stroke="#f6dea0"
        stroke-width="1.5"
        fill="none"
        ><path d="M97 120 q7 -4 13 -3 M165 118 l12 -1 M133 127 q7 2 15 0" /></g
      >
    {:else}
      {#if step === 7}{@render optionalWater()}{/if}
      {#if step === 10}
        {#if p < 0.31}{@render sauce(
            part(p, 0, 0.3),
            159,
            51,
            "#825033",
            true,
          )}{/if}
        {#if p < 0.49}{@render sauce(
            part(p, 0.19, 0.48),
            213,
            54,
            "#65432e",
            false,
          )}{/if}
      {/if}
      {@const active = ease(turn, 0, 0.13) - ease(turn, 0.85, 1)}
      {#if active > 0}
        <g opacity={active}
          ><WoodenSpoon
            x={144 + 39 * sweep}
            y={mix(91, 124, active) + 4 * Math.cos(turn * 4 * Math.PI)}
            angle={33 + sweep * 9}
          /></g
        >
      {/if}
      <g opacity={step === 7 ? ease(p, 0.3, 0.85) * 0.65 : 0.7}
        >{@render steam(141, 88, p)}</g
      >
      {#if step === 7 || step === 8 || step === 9}{@render timer(
          step === 7 ? "5 min" : step === 8 ? "1 min" : "2–3 min",
          part(p, 0.35, 0.95),
        )}{/if}
    {/if}
  </g>
{/if}
