<svelte:options namespace="svg" />

<script module lang="ts">
  export { brushHead };
</script>

<script lang="ts">
  import StuffedPepperPrep from "./StuffedPepperPrep.svelte";
  import StuffedPepperSkillet from "./StuffedPepperSkillet.svelte";
  import {
    bite,
    ease,
    leaf,
    pepperDefs,
    pepperHalf,
    spoon,
  } from "./StuffedPepperFood.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const halves = [
    [-83, -20, -5],
    [-28, -21, 5],
    [28, -21, -2],
    [84, -21, 6],
    [-84, 19, 4],
    [-28, 19, -5],
    [28, 19, 3],
    [84, 19, -6],
  ];
  const ovenScene = $derived(
    step === 1 || step === 6 || step === 18 || step === 19,
  );
  const baking = $derived(step === 6 || step === 18);
  const insert = $derived(
    baking
      ? ease(progress, 0.02, 0.3)
      : step === 19
        ? 1 - ease(progress, 0.22, 0.49)
        : 0,
  );
  const door = $derived(
    step === 1
      ? 1
      : step === 19
        ? 1 - ease(progress, 0, 0.24)
        : ease(progress, 0.28, 0.45),
  );
  const heat = $derived(step === 1 ? ease(progress, 0.12, 0.68) : 1);
  const roasted = $derived(
    step < 6 ? 0 : step === 6 ? ease(progress, 0.49, 0.96) : 1,
  );
  const melted = $derived(
    step < 18 ? 0 : step === 18 ? ease(progress, 0.46, 0.96) : 1,
  );
  const zoom = $derived(1 - 0.29 * insert);
  const trayY = $derived(119 - 5 * insert + (baking ? 13 * (1 - insert) : 0));
  const brush = $derived(ease(progress, 0.08, 0.88));
  const ladling = $derived(progress * halves.length);
  const serving = $derived(Math.min(halves.length - 1, Math.floor(ladling)));
  const scoop = $derived(ladling - serving);

  function onHalf(stage: number, i: number, start: number, end: number) {
    if (step !== stage) return step > stage ? 1 : 0;
    return ease(ladling - i, start, end);
  }
</script>

{#snippet ovenBody()}
  <rect
    x="22"
    y="16"
    width="276"
    height="155"
    rx="10"
    fill="#8d9a9b"
    stroke="#465155"
  />
  <rect
    x="29"
    y="22"
    width="262"
    height="39"
    rx="6"
    fill="#c2c9c3"
    stroke="#829091"
  />
  <rect
    x="43"
    y="29"
    width="177"
    height="25"
    rx="4"
    fill="#344244"
    stroke="#647373"
  />
  <text
    x="53"
    y="46"
    font-size="14"
    font-weight="650"
    fill="#ffdd96"
    stroke="none"
    font-family="system-ui,sans-serif"
  >
    {heat > 0.08 ? "190°C" : "–––"}
  </text>
  <text
    x="124"
    y="46"
    font-size="13"
    fill="#f1d69b"
    stroke="none"
    font-family="system-ui,sans-serif"
    >{step === 1 ? "375°F" : "15–20 min"}</text
  >
  <circle cx="259" cy="41" r="13" fill="#667678" stroke="#435257" />
  <path
    d="M259 31 v6"
    transform="rotate({-100 + 148 * heat} 259 41)"
    stroke="#fff0c7"
    stroke-width="3"
  />
  <rect
    x="30"
    y="63"
    width="260"
    height="97"
    rx="5"
    fill="#50453f"
    stroke="#4c5152"
  />
  <path d="M48 72 H272 L256 84 H65Z" fill="#716054" stroke="#443d37" />
  <path
    d="M62 79 q7 -6 14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0"
    stroke="#f2b07b"
    opacity={heat}
    fill="none"
  />
  <path
    d="M43 142 l17 -12 h200 l17 12Z M43 142 h234 M80 131 l-12 10 m35 -10 -8 10 m35 -10 -4 10 m35 -10 v10 m27 -10 4 10 m27 -10 8 10 m22 -10 13 10"
    fill="none"
    stroke="#bdc0b3"
    stroke-width="1.8"
  />
{/snippet}

{#snippet ovenDoor()}
  {@const top = 185 - 122 * door}
  <path
    d="M30 {top} H290 L283 163 H37Z"
    fill="#b1c6c8"
    fill-opacity={0.32 - 0.19 * door}
    stroke="#a9b6b6"
    stroke-width="4"
  />
  <path
    d="M44 {top + (163 - top) * 0.18} H276 L270 154 H50Z"
    fill="#545c5f"
    fill-opacity=".15"
    stroke="#7c8c8c"
    stroke-width="2"
  />
  <path d="M58 {top + 4} H262" stroke="#4c595b" stroke-width="6" />
  <path d="M59 {top + 2} H261" stroke="#c5d0ca" stroke-width="2" />
{/snippet}

{#snippet dish()}
  <!-- Handles and the flat well belong to the same rectangular casserole dish. -->
  {#each [-1, 1] as side (side)}
    <g transform="scale({side} 1)">
      <path
        d="M109 -15 Q139 -24 145 -10 L146 1 Q139 12 113 11Z"
        fill="#99b3b5"
        stroke="#456367"
      />
      <path
        d="M121 -8 Q134 -12 137 -8 Q142 -2 121 2Z"
        fill="#424b4d"
        stroke="#6f8c92"
      />
    </g>
  {/each}
  <path
    d="M-102 -48 H102 Q111 -48 115 -37 L129 30 Q132 47 118 51 L-116 51 Q-131 50 -129 32 L-115 -36 Q-112 -48 -102 -48Z"
    fill="#7e9fa3"
    stroke="#47696e"
  />
  <path
    d="M-102 -47 H102 Q112 -47 114 -36 L128 28 Q132 43 117 44 H-117 Q-131 44 -128 29 L-114 -36 Q-112 -47 -102 -47Z"
    fill="#e0e4d4"
    stroke="#b8c8bd"
  />
  <path
    d="M-100 -39 H100 Q106 -39 108 -32 L120 26 Q122 36 111 36 H-111 Q-122 36 -120 26 L-108 -32 Q-106 -39 -100 -39Z"
    fill="#c0d0bf"
    stroke="#77938e"
    stroke-width="1.6"
  />
  {#if step >= 2}
    {@const sheen = step === 2 ? brush : 1}
    <g opacity=".61" stroke="#dcc580" stroke-width="3.6" fill="none">
      {#each [-1, 0, 1] as row, i (row)}
        {@const s = ease(sheen * 3 - i, 0, 0.82)}
        <path
          d="M-95 {row * 19} Q-12 {row * 19 - 4} 95 {row * 19 + 1}"
          pathLength="1"
          stroke-dasharray="{s} 2"
          stroke-dashoffset={i % 2 ? s - 1 : 0}
          opacity={s > 0 ? 1 : 0}
        />
      {/each}
    </g>
  {/if}
  {#if step >= 5}
    {#each halves as [x, y, a], i (x + ":" + y)}
      {@const placed = step === 5 ? onHalf(5, i, 0, 1) : 1}
      {#if placed > 0}
        <g
          opacity={ease(placed, 0, 0.18)}
          transform="translate({x - 40 * (1 - placed)} {y -
            46 * (1 - placed)}) rotate({a -
            16 * (1 - placed)}) scale(.48 {0.49 - 0.06 * roasted})"
        >
          {@render pepperHalf(
            id,
            roasted,
            onHalf(16, i, 0.41, 0.68),
            onHalf(17, i, 0.36, 0.87),
            melted,
            onHalf(20, i, 0.4, 0.92),
          )}
        </g>
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet brushHead()}
  <path
    d="M-7 -16 L3 -59 Q4 -66 10 -65 Q16 -64 14 -57 L4 -13Z"
    fill="#bb8b5b"
    stroke="#765139"
  />
  <path d="M-10 -19 L7 -15 L9 -7 L-12 -10Z" fill="#adc0be" stroke="#5d7170" />
  <path
    d="M-12 -11 L9 -7 L9 5 L5 7 L4 3 L1 7 L-2 5 L-5 6 L-10 4 L-13 4Z"
    fill="#dec384"
    stroke="#997848"
  />
  <path
    d="M-8 -8 l0 10 M-3 -7 l0 11 M3 -5 l-1 9"
    fill="none"
    stroke="#b99557"
    stroke-width="1.3"
  />
{/snippet}

{#snippet ladleFilling()}
  {@const x = 160 + halves[serving][0]}
  {@const y = trayY + halves[serving][1]}
  {@const atPepper = ease(scoop, 0.04, 0.42) - ease(scoop, 0.7, 0.99)}
  {@const load = 1 - ease(scoop, 0.41, 0.68)}
  <!-- A spoonful travels from the small skillet into each cavity, then returns empty. -->
  <g transform="translate(157 41) scale(.71)">
    <path
      d="M27 -2 l33 -14 q6 -2 7 3 l-35 17Z"
      fill="#a07c5f"
      stroke="#716456"
    />
    <path
      d="M-40 0 Q-38 17 -14 21 Q26 25 40 1Z"
      fill="#687578"
      stroke="#414d4f"
    />
    <ellipse rx="40" ry="10" fill="#9ea5a0" stroke="#4a5151" />
    <ellipse
      rx={36 - 12 * progress}
      ry={8 - 3 * progress}
      fill="url(#{id}-filling)"
      stroke="none"
    />
  </g>
  <g
    transform="translate({157 + (x - 157) * atPepper} {40 +
      (y - 9 - 40) * atPepper -
      11 * Math.sin(Math.PI * atPepper)}) scale(.64) rotate({-29 *
      ease(scoop, 0.37, 0.64)})"
    opacity={1 - ease(progress, 0.97, 1)}
  >
    {@render spoon()}
    {#if load > 0}
      <ellipse
        cy={-1 + (1 - load) * 9}
        rx={13 * Math.sqrt(load)}
        ry={6 * Math.sqrt(load)}
        fill="url(#{id}-filling)"
        stroke="#946c49"
        stroke-width="1"
      />
    {/if}
  </g>
{/snippet}

{#snippet scatter(green: boolean)}
  {@const i = serving}
  {@const next = Math.min(i + 1, halves.length - 1)}
  {@const move = ease(scoop, 0.75, 1)}
  {@const x = 160 + halves[i][0] + (halves[next][0] - halves[i][0]) * move}
  {@const y = trayY + halves[i][1] + (halves[next][1] - halves[i][1]) * move}
  <g transform="translate({x} {y - 30})" opacity={1 - ease(progress, 0.96, 1)}>
    <g transform="rotate(19)">
      <path
        d="M-15 -3 Q-13 10 0 11 Q12 11 16 -3Z"
        fill="#9dbdb6"
        stroke="#557675"
      />
      <ellipse cy="-3" rx="15.5" ry="5" fill="#e2e7d6" stroke="#73918c" />
      <g transform="translate(1 -3) scale(.7)"
        >{#if green}{@render leaf()}{:else}{@render bite("cheese")}{/if}</g
      >
    </g>
    {#each [-1, 0, 1] as k (k)}
      {@const fall = ease(scoop, 0.16 + (k + 1) * 0.07, 0.47 + (k + 1) * 0.08)}
      {#if fall > 0 && fall < 1}
        <g
          transform="translate({2 + 9 * k * fall} {28 * fall}) rotate({38 *
            k *
            fall}) scale(.56)"
          >{#if green}{@render leaf()}{:else}{@render bite("cheese")}{/if}</g
        >
      {/if}
    {/each}
  </g>
{/snippet}

{@render pepperDefs(id)}
<g
  stroke="#433b33"
  stroke-width="2.1"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 3 || step === 4 || step === 7}
    <StuffedPepperPrep
      action={step === 3 ? "halve" : step === 4 ? "core" : "chop"}
      {progress}
      {id}
    />
  {:else if step >= 8 && step <= 15}
    <StuffedPepperSkillet {step} {progress} />
  {:else}
    {#if ovenScene}
      <g
        transform="translate({step === 19
          ? -325 * ease(progress, 0.31, 0.56)
          : 0} 0)"
      >
        {@render ovenBody()}
        {#if door < 0.02}{@render ovenDoor()}{/if}
      </g>
    {/if}
    {#if step >= 2}
      {#if step === 19 || step === 20}
        <g
          opacity={step === 19 ? ease(progress, 0.32, 0.55) : 1}
          fill="#92705c"
          stroke="#b19575"
        >
          <path
            d="M62 99 l10 -5 24 77 -10 4Z M91 94 l10 -2 21 83 -11 1Z M210 93 l10 2 11 78 -11 3Z M238 95 l10 3 12 71 -10 4Z"
          />
        </g>
      {/if}
      <g transform="translate(160 {trayY}) scale({zoom} {1 - 0.44 * insert})"
        >{@render dish()}</g
      >
    {/if}
    {#if ovenScene && door >= 0.02}
      <g
        transform="translate({step === 19
          ? -325 * ease(progress, 0.31, 0.56)
          : 0} 0)">{@render ovenDoor()}</g
      >
    {/if}
    {#if step === 2}
      {@const row = Math.min(2, Math.floor(brush * 3))}
      {@const pass = brush * 3 - row}
      {@const along = ease(pass, 0, 0.82)}
      {@const brushY =
        trayY + 19 * (row - 1) + (row < 2 ? 19 * ease(pass, 0.82, 1) : 0)}
      <g
        transform="translate({160 +
          (row % 2 ? 1 - along : along) * 190 -
          95} {brushY -
          24 * (1 - ease(progress, 0, 0.08)) -
          26 * ease(progress, 0.89, 1)}) rotate(12)"
      >
        {@render brushHead()}
      </g>
    {:else if step === 16}
      {@render ladleFilling()}
    {:else if step === 17 || step === 20}
      {@render scatter(step === 20)}
    {:else if step === 19 && progress > 0.39}
      {@const cool = ease(progress, 0.5, 1)}
      <g transform="translate(251 41)" opacity={ease(progress, 0.4, 0.56)}>
        <circle r="16" fill="#495556" stroke="#d6c399" />
        <path
          d="M0 -11 V0 l7 4"
          fill="none"
          stroke="#ffe2a1"
          transform="rotate({300 * cool})"
        />
        <text
          x="-27"
          y="5"
          text-anchor="end"
          font-family="system-ui,sans-serif"
          font-size="14"
          fill="#f8e6bf"
          stroke="none">5 min</text
        >
      </g>
      <g fill="none" stroke="#d3e0cd" opacity={0.65 * (1 - cool)}>
        {#each [99, 155, 209] as x (x)}<path
            d="M{x} 79 q-5 -5 0 -10 t0 -9"
          />{/each}
      </g>
    {/if}
  {/if}
</g>
