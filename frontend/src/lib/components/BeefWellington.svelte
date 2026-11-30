<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from "./BeefWellingtonPrep.svelte";
  import { board, bowl, ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { flour, plate } from "./PierogiFood.svelte";
  import { roller } from "./PierogiDough.svelte";
  import { fridge } from "./BreadOmeletteLeftovers.svelte";
  import { brushHead } from "./StuffedPeppers.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  import { timer } from "./PadThai.svelte";
  import { thermometer, steam } from "./ChickenCouscousTools.svelte";
  import { yolk } from "./CarbonaraEggs.svelte";
  import {
    hamRoll,
    filmWrap,
    pastrySheet,
    parcel,
    cutFace,
    scores,
  } from "./BeefWellingtonFood.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import KitchenOven from "./KitchenOven.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const edges = [
    [-98, 31],
    [-90, -36],
    [85, -37],
    [97, 31],
    [-98, 31],
  ];
  const distances = edges
    .slice(1)
    .map(([x, y], i) => Math.hypot(x - edges[i][0], y - edges[i][1]));
  const length = distances.reduce((a, b) => a + b, 0);
  function edgeAt(t: number) {
    let at = t * length;
    for (let i = 0; i < distances.length; i++) {
      if (at <= distances[i] || i === distances.length - 1) {
        const f = at / distances[i];
        return [
          mix(edges[i][0], edges[i + 1][0], f),
          mix(edges[i][1], edges[i + 1][1], f),
        ];
      }
      at -= distances[i];
    }
    return edges[0];
  }
  const cuts = [-78, -38, 0, 38, 78];
</script>

{#snippet glazeBowl(
  x: number,
  y: number,
  scale: number,
  beaten: number,
  level = 1,
)}
  <g transform="translate({x} {y}) scale({scale})"
    >{@render bowl()}
    {#if beaten > 0}<ellipse
        rx={57 * (0.35 + 0.65 * beaten) * level}
        ry={10.4 * level}
        fill="#ecb546"
        stroke="#b48238"
        stroke-width="1.3"
      />
      <path
        d="M-24 0 q10 -5 19 -3 m10 5 11 -1"
        fill="none"
        stroke="#ffdf8a"
        stroke-width="2"
        opacity={beaten * level}
      />{/if}
    {@render yolk(-19, -1, 1.8 * (1 - beaten))}{@render yolk(
      17,
      0,
      1.8 * (1 - beaten),
    )}
  </g>
{/snippet}
{#snippet rolling()}
  {@const dust = ease(p, 0.02, 0.22)}{@const flat = ease(
    p,
    0.18,
    0.88,
  )}{@render board()}
  <g opacity={dust}>{@render flour()}</g>
  <g
    transform="translate(160 118) scale({0.37 + 0.63 * flat} {0.48 +
      0.52 * flat})"
  >
    {#if flat < 1}<g
        transform="translate(0 {8 * (1 - flat)})"
        opacity={1 - flat}
        ><path d="M-96 -37 l183 -1 8 68 -196 3Z" fill="#dfc199" /><path
          d="M-103 29 h202 v11 h-202Z"
          fill="#d3ae7e"
          stroke="#ae8b63"
        /><path d="M-99 33 h196 m-192 4 h190" stroke="#f1d8ac" fill="none" /></g
      >{/if}
    {@render pastrySheet()}
  </g>
  {#if p < 1}<g
      transform="translate(159 {98 +
        18 * Math.sin(part(p, 0.14, 0.87) * Math.PI * 5) -
        40 * ease(p, 0.87, 1)}) rotate(-4) scale(.93)"
      opacity={ease(p, 0.06, 0.22) - ease(p, 0.9, 1)}>{@render roller()}</g
    >{/if}
  {#if flat > 0.67}<g
      transform="translate(43 169)"
      opacity={ease(flat, 0.67, 1)}
      ><path
        d="M-11 -1 l4 -5 14 -1 6 4 -3 6 -13 1 -8 -2Z"
        fill="#cba95c"
        stroke="#8f7447"
        stroke-width="1.2"
      /><ellipse
        cy="-1"
        rx="8"
        ry="3.3"
        fill="#d3d0b4"
        stroke="#aa9668"
        stroke-width=".9"
      /><text
        x="19"
        y="4"
        font-size="12"
        font-weight="600"
        fill="#f2e7ca"
        stroke="none">£1</text
      ></g
    >{/if}
{/snippet}
{#snippet unwrap()}
  {@const peel = ease(p, 0.035, 0.61)}{@const centre = ease(p, 0.61, 0.96)}
  {@render board()}{@render flour()}<g transform="translate(160 118)"
    >{@render pastrySheet()}</g
  >
  <g
    transform="translate({132 + 28 * centre} {60 +
      58 * centre -
      11 * Math.sin(centre * Math.PI)}) rotate({-5 * (1 - centre)})"
  >
    {@render hamRoll()}
    {#if peel < 1}
      <clipPath id={`${id}-unfilm`}
        ><rect
          x={mix(-102, 105, peel)}
          y="-29"
          width="206"
          height="59"
        /></clipPath
      >
      <g clip-path={`url(#${id}-unfilm)`}>{@render filmWrap(1)}</g>
      {#if peel > 0}<path
          d="M{mix(-94, 94, peel)} -16 q{-8 - 13 * peel} -7 {-13 -
            23 * peel} -22 l{-17 - 18 * peel} -7 6 -7 31 8 q16 4 20 24Z"
          fill="#d6e8e9"
          fill-opacity=".7"
          stroke="#acc6c7"
          stroke-width="1.4"
        />{/if}
    {/if}
  </g>
  {#if peel === 1 && centre < 0.87}<g
      transform="translate({220 + 118 * centre} {32 - 10 * centre})"
      opacity={1 - centre}
      ><path
        d="M-21 -4 l9 -5 9 2 4 -4 17 7 -6 1 4 6 -17 -2 -5 4 -14 -5Z"
        fill="#d6e8e9"
        stroke="#aac6c7"
        stroke-width="1.3"
      /></g
    >{/if}
{/snippet}
{#snippet edgesWash()}
  {@const beaten = ease(p, 0.06, 0.37)}{@const load = ease(
    p,
    0.36,
    0.53,
  )}{@const wet = ease(p, 0.52, 0.94)}{@const tip = edgeAt(wet)}
  {@render board()}{@render flour()}
  <g transform="translate(160 118)"
    >{@render pastrySheet(wet)}{@render hamRoll()}</g
  >
  {@render glazeBowl(55, 64, 0.55, beaten)}
  {#if p < 0.44}<g
      transform="translate({55 + 9 * Math.sin(beaten * 9 * Math.PI)} {62 -
        24 * ease(p, 0.34, 0.44)}) rotate({16 +
        18 * Math.sin(beaten * 6 * Math.PI)}) scale(.64)"
      opacity={1 - ease(p, 0.36, 0.44)}><BalloonWhisk /></g
    >{/if}
  {#if p > 0.34 && p < 1}<g
      transform="translate({mix(55, 160 + tip[0], load)} {mix(
        62,
        115 + tip[1],
        load,
      ) -
        20 * Math.sin(load * Math.PI) -
        30 * ease(p, 0.94, 1)}) rotate(19) scale(.72)"
      opacity={ease(p, 0.34, 0.39) - ease(p, 0.95, 1)}>{@render brushHead()}</g
    >{/if}
{/snippet}
{#snippet folding()}
  {@const ends = ease(p, 0.03, 0.24)}{@const back = ease(
    p,
    0.25,
    0.46,
  )}{@const front = ease(p, 0.42, 0.64)}{@const trimmed = ease(
    p,
    0.65,
    0.79,
  )}{@const turn = ease(p, 0.8, 0.97)}
  {@render board()}
  <g transform="translate(0 {94 * (1 - turn)})" opacity={turn}
    >{@render tray()}</g
  >
  <g
    transform="translate(160 {118 -
      9 * turn -
      11 * Math.sin(turn * Math.PI)}) scale(1 {1 -
      0.23 * Math.sin(turn * Math.PI)})"
  >
    {#if front < 1}
      <clipPath id={`${id}-sheetFold`}
        ><rect
          x={-106 + 34 * ends}
          y={-45 + 39 * back}
          width={211 - 66 * ends}
          height={85 - 39 * back - 31 * front}
        /></clipPath
      >
      <g clip-path={`url(#${id}-sheetFold)`}>{@render pastrySheet(1)}</g>
      {@render hamRoll()}
      {#each [-1, 1] as s (s)}{#if ends > 0}<g transform="scale({s} 1)"
            ><path
              d="M69 -27 Q{72 + 13 * (1 - ends)} -15 72 16 L68 29 Q{65 -
                16 * ends} 21 {69 - 17 * ends} 9 L{65 - 14 * ends} -15Z"
              fill="#ead1a8"
              stroke="#b69872"
            /></g
          >{/if}{/each}
      {#if back > 0}<path
          d="M-69 -20 Q-65 -30 -48 -30 L46 -30 Q64 -29 69 -17 L68 {mix(
            -19,
            2,
            back,
          )} Q43 {mix(-25, -4, back)} 7 {mix(-23, 4, back)} Q-34 {mix(
            -26,
            12,
            back,
          )} -70 {mix(-17, 5, back)}Z"
          fill="#ecd4ad"
          stroke="#b79b77"
        />{/if}
    {/if}
    {#if front > 0}
      <clipPath id={`${id}-frontFold`}
        ><rect
          x="-79"
          y={mix(26, -32, front)}
          width="158"
          height="65"
        /></clipPath
      >
      <g clip-path={`url(#${id}-frontFold)`}>{@render parcel(0, 0, 0, id)}</g>
    {/if}
    {#if front > 0.4 && turn < 1}
      <path
        d="M-64 {mix(18, -12, front) + 31 * turn} Q-22 {mix(21, -6, front) +
          31 * turn} 62 {mix(17, -13, front) + 31 * turn}"
        fill="none"
        stroke="#b99a73"
        stroke-width="1.7"
        opacity={1 - turn}
      />
      {#if trimmed < 1}<clipPath id={`${id}-excess`}
          ><rect
            x={mix(-58, 61, trimmed)}
            y="-21"
            width="124"
            height="29"
          /></clipPath
        ><g clip-path={`url(#${id}-excess)`}
          ><path
            d="M-58 -11 Q-19 -5 60 -12 L58 -17 Q-20 -9 -58 -16Z"
            fill="#f4dfbb"
            stroke="#bb9d76"
            stroke-width="1.2"
          /></g
        >{/if}
      {#if trimmed > 0}<g
          transform="translate({17 * turn} {34 * trimmed + 51 * turn})"
          opacity={1 - turn}
          ><clipPath id={`${id}-offcut`}
            ><rect
              x="-60"
              y="-21"
              width={122 * trimmed}
              height="29"
            /></clipPath
          ><g clip-path={`url(#${id}-offcut)`}
            ><path
              d="M-58 -11 Q-19 -5 60 -12 L58 -17 Q-20 -9 -58 -16Z"
              fill="#f4dfbb"
              stroke="#bb9d76"
              stroke-width="1.1"
            /></g
          ></g
        >{/if}
    {/if}
    {#if p > 0.6 && p < 0.82}<g
        opacity={ease(p, 0.6, 0.65) - ease(p, 0.79, 0.82)}
        ><ChefKnife
          transform={`translate(${mix(-58, 61, trimmed)} ${-11 - 18 * (1 - ease(p, 0.61, 0.65))}) rotate(29) scale(.64) translate(48 22)`}
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet firstGlaze()}
  {@const brush = ease(p, 0.045, 0.58)}{@const move = ease(p, 0.61, 0.87)}
  <g opacity={ease(p, 0.54, 0.67)}>{@render fridge()}</g>
  <g
    transform="translate({mix(160, 218, move)} {mix(
      109,
      120,
      move,
    )}) scale({mix(1, 0.39, move)})"
  >
    <g transform="translate(-160 -109)">{@render tray()}</g>{@render parcel(
      brush,
      0,
      0,
      id,
    )}
  </g>
  {#if p < 0.65}<g
      transform="translate({mix(90, 227, brush)} {100 +
        9 * Math.sin(brush * 6 * Math.PI) -
        33 * ease(p, 0.56, 0.65)}) rotate(17) scale(.81)"
      opacity={1 - ease(p, 0.58, 0.65)}>{@render brushHead()}</g
    >{/if}
  {@render glazeBowl(
    mix(53, 250, move),
    mix(56, 128, move),
    mix(0.43, 0.17, move),
    1,
    0.8,
  )}
  {#if p > 0.68}<g opacity={ease(p, 0.68, 0.78)}
      >{@render timer("≈15 min", part(p, 0.82, 1))}</g
    >{/if}
{/snippet}
{#snippet scoring()}
  {@const t = part(p, 0.036, 0.944) * scores.length}{@const i = Math.min(
    scores.length - 1,
    Math.floor(t),
  )}{@const f = t - i}
  {@const draw = ease(f, 0.24, 0.63)}{@const x = mix(
    scores[i],
    scores[Math.min(i + 1, scores.length - 1)],
    ease(f, 0.77, 1),
  )}
  {@const y = -23 + Math.max(0, Math.abs(scores[i]) - 43) * 0.35}
  {@render tray()}
  <g transform="translate(160 109)"
    >{@render parcel(1, i + draw, 0, id)}
    {#if p < 1}<g opacity={1 - ease(p, 0.94, 1)}
        ><ChefKnife
          transform={`translate(${x - 4 + 10 * draw} ${y + 19 * draw - 12 * (1 - ease(f, 0.03, 0.24)) - 15 * ease(f, 0.65, 0.8)}) rotate(42) scale(.76) translate(48 22)`}
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet reglaze()}
  {@const dip = ease(p, 0.035, 0.23)}{@const paint = ease(
    p,
    0.23,
    0.8,
  )}{@const away = ease(p, 0.82, 0.98)}
  {@render tray()}<g transform="translate(160 109)"
    >{@render parcel(1, 10, 0, id)}
    <clipPath id={`${id}-shine`}
      ><rect x="-76" y="-29" width={153 * paint} height="55" /></clipPath
    >
    <g
      clip-path={`url(#${id}-shine)`}
      fill="none"
      stroke="#f9d880"
      stroke-width="2.5"
      ><path
        d="M-64 -10 q7 -7 13 -9 m8 -3 7 0 m7 2 8 -.5 m14 -1 9 1 m10 0 7 0 m9 2 9 2 m8 3 6 3 M-38 11 q26 4 48 0 m13 -1 16 -2"
      /></g
    >
  </g>
  <g opacity={1 - away}
    >{@render glazeBowl(53 - 62 * away, 62 - 9 * away, 0.44, 1, 0.48)}</g
  >
  {#if away < 1}<g
      transform="translate({mix(53, 90, dip) + 137 * paint + 30 * away} {mix(
        62,
        95,
        dip,
      ) +
        9 * Math.sin(paint * 7 * Math.PI) -
        27 * away}) rotate(19) scale(.79)"
      opacity={1 - away}>{@render brushHead()}</g
    >{/if}
{/snippet}
{#snippet bake()}
  {@const second = step === 20}{@const inside = second
    ? 1 - ease(p, 0.64, 0.83)
    : ease(p, 0.04, 0.3)}{@const door = second
    ? ease(p, 0.48, 0.62)
    : 1 - ease(p, 0.29, 0.45)}
  {@const baked = second
    ? mix(0.38, 1, ease(p, 0.065, 0.63))
    : 0.38 * ease(p, 0.43, 0.98)}
  <KitchenOven
    heat={second ? 0.81 : 1}
    {door}
    setting={second && p > 0.07 ? "180°C" : "200°C"}
    timing={second && p > 0.07 ? "≈15 min" : "20 min"}
  >
    <g
      transform="translate({mix(151, 160, inside)} {mix(
        148,
        117,
        inside,
      )}) scale({mix(0.94, 0.63, inside)} {mix(
        0.85,
        0.51,
        inside,
      )}) translate(-160 -118)"
    >
      {@render tray()}<g transform="translate(160 107)"
        >{@render parcel(1, 10, baked, id)}</g
      >
    </g>
  </KitchenOven>
  {#if second}<g transform="translate(-17 8)"
      >{@render thermometer(part(p, 0.36, 1), "63°C")}</g
    >{/if}
{/snippet}
{#snippet rest()}
  {@const off = ease(p, 0.04, 0.38)}{@render board()}
  {#if off < 1}<g
      transform="translate({-21 - 150 * off} {26 + 18 * off})"
      opacity={1 - ease(off, 0.55, 1)}>{@render tray()}</g
    >{/if}
  <g
    transform="translate({149 + 11 * off} {135 -
      16 * off -
      15 * Math.sin(off * Math.PI)})">{@render parcel(1, 10, 1, id)}</g
  >
  <g opacity={1 - ease(p, 0.37, 0.98)}>{@render steam(170, 89, p)}</g>
  {@render timer("10–15 min", part(p, 0.35, 0.97))}
{/snippet}
{#snippet sliceAndServe()}
  {@const t = part(p, 0.04, 0.65) * 3}{@const i = Math.min(
    2,
    Math.floor(t),
  )}{@const f = t - i}{@const cutsDone = Math.min(3, Math.floor(t + 0.45))}
  {@const serve = ease(p, 0.69, 0.97)}
  <g transform="translate({-140 * serve} 0)" opacity={1 - serve}
    >{@render board()}</g
  >
  <g
    transform="translate({160 + 156 * (1 - serve)} 138) scale(1.86 1.53)"
    opacity={serve}>{@render plate()}</g
  >
  {#each cuts.slice(0, -1) as left, j (left)}
    {@const right = cuts[j + 1]}{@const loose = j < cutsDone || cutsDone === 3}
    {@const gap = j === 3 ? ease(t, 2.55, 2.94) : ease(t, j + 0.55, j + 0.95)}
    {@const slide =
      j === 3
        ? 6 * gap
        : -(cutsDone - j > 0 ? (cutsDone - j - 1 + gap) * 6 : 0)}
    <g
      transform="translate({160 + slide + (j - 1.5) * 7 * serve} {119 +
        3 * gap +
        (7 + (j % 2) * 2) * serve}) rotate({-3 * serve} {(left + right) / 2} 0)"
    >
      <clipPath id={`${id}-slice${j}`}
        ><rect x={left} y="-35" width={right - left} height="66" /></clipPath
      >
      <g clip-path={`url(#${id}-slice${j})`}
        >{@render parcel(1, 10, 1, `${id}-piece${j}`)}</g
      >
      {#if j > 0 && cutsDone >= j}
        <g
          transform="translate({left + 3} 0) scale({0.23 +
            0.46 * ease(t, j - 0.45, j - 0.03) +
            0.18 * serve} {j === 3 ? 0.92 : 0.99})">{@render cutFace()}</g
        >
      {:else if j === 0 && loose}
        <g
          transform="translate({right - 3} 0) scale({0.15 +
            0.61 * gap +
            0.11 * serve} .96)">{@render cutFace()}</g
        >
      {/if}
    </g>
  {/each}
  {#if p < 0.7}{@const down =
      ease(f, 0.05, 0.55) - ease(f, 0.63, 0.88)}{@const x = mix(
      cuts[i + 1],
      cuts[Math.min(i + 2, 3)],
      ease(f, 0.84, 1),
    )}
    <g opacity={1 - ease(p, 0.65, 0.7)}
      ><ChefKnife
        transform={`translate(${160 + x + 10 * (1 - down)} ${89 + 53 * down}) rotate(-90) scale(.88) translate(48 22)`}
      /></g
    >
  {/if}
{/snippet}

<g
  stroke="#42382e"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 10}<Prep {step} progress={p} />
  {:else if step === 11}{@render rolling()}
  {:else if step === 12}{@render unwrap()}
  {:else if step === 13}{@render edgesWash()}
  {:else if step === 14}{@render folding()}
  {:else if step === 15}{@render firstGlaze()}
  {:else if step === 16}<KitchenOven
      heat={ease(p, 0.05, 0.94)}
      setting="200°C"
      fanSetting="180°C"
    />
  {:else if step === 17}{@render scoring()}
  {:else if step === 18}{@render reglaze()}
  {:else if step === 19 || step === 20}{@render bake()}
  {:else if step === 21}{@render rest()}
  {:else if step === 22}{@render sliceAndServe()}
  {/if}
</g>
