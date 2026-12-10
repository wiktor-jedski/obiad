<svelte:options namespace="svg" />

<script module lang="ts">
  import type { Snippet } from "svelte";
  import { ease, part, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";
  import { paste } from "./ChickenCouscousFood.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import BoxGrater from "./BoxGrater.svelte";

  export {
    oilBottle,
    thermometer,
    gingerGrater,
    harissa,
    stockpot,
    cover,
    fork,
    harissaDish,
    steam,
  };
  export function circle(
    t: number,
    x: number,
    y: number,
    rx: number,
    ry: number,
  ) {
    const a = 2 * Math.PI * t;
    return { x: x + Math.sin(a) * rx, y: y + (1 - Math.cos(a)) * ry };
  }
  export function forkStroke(p: number) {
    const travel = part(p, 0.19, 0.91) * 3;
    const n = Math.min(2, Math.floor(travel)),
      t = travel - n;
    const start = 98 + n * 40;
    const draw = ease(t, 0.3, 0.71);
    const dx = 18 * draw + (n < 2 ? 22 * ease(t, 0.78, 1) : 0);
    const down = ease(t, 0.025, 0.31) - ease(t, 0.39, 0.75);
    return {
      n,
      t,
      start,
      x: start + dx,
      y: 96 + 29 * down,
      angle: 24 - 17 * draw,
    };
  }
</script>

{#snippet steam(x: number, y: number, t: number)}
  <g
    transform="translate({x} {y})"
    stroke="#e9e9d8"
    fill="none"
    stroke-width="2"
    opacity=".8"
  >
    {#each [-13, 0, 13] as dx, i (dx)}
      <path
        d="M{dx} {-2 - (i % 2) * 4} q{-6 *
          Math.cos(t * 10 + i)} -6 -1 -12 t0 -12"
      />
    {/each}
  </g>
{/snippet}

{#snippet oilBottle(p: number)}
  {@const tilt = ease(p, 0.005, 0.065) - ease(p, 0.19, 0.26)}
  {@const pour = ease(p, 0.045, 0.085) - ease(p, 0.185, 0.217)}
  {@const leave = ease(p, 0.215, 0.3)}
  {#if leave < 1}
    <g transform="translate({167 + 105 * leave} {62 - 52 * leave})">
      <g transform="rotate({96 - 49 * tilt})">
        <path
          d="M-5 0 v-11 l-8 -7 q-3 -1 -3 -7 v-25 q0 -4 5 -4 h22 q5 0 5 5 v25 q0 4 -4 7 l-7 7 V0Z"
          fill="#9aab6b"
        />
        <path
          d="M-13 -44 h26 v19 q-1 6 -6 8 H-6 l-7 -6Z"
          fill="#c3a64a"
          stroke="none"
        />
        <path d="M-5 0 h10 M-10 -30 v-12" stroke="#ece1b6" stroke-width="2.4" />
      </g>
    </g>
    {#if pour > 0}<path
        d="M167 62 Q169 82 159 120"
        fill="none"
        stroke="#e6c46c"
        stroke-width={3.5 * pour}
      />{/if}
  {/if}
{/snippet}

{#snippet thermometer(p: number, readout = "74°C")}
  {@const insert = ease(p, 0.68, 0.84)}
  {#if insert > 0}
    <g
      transform="translate({mix(209, 171, insert)} {mix(86, 134, insert)})"
      opacity={Math.min(1, insert * 4)}
    >
      <path d="M0 0 L28 -37" stroke="#39454b" stroke-width="4.3" />
      <path d="M0 0 L28 -37" stroke="#cfdad8" stroke-width="1.7" />
      <path
        d="M20 -33 L24 -42 v-14 q0 -5 5 -5 h45 q5 0 5 5 v18 q0 5 -5 5 H35 l-6 7Z"
        fill="#cca373"
      />
      <rect
        x="28"
        y="-56"
        width="45"
        height="18"
        rx="3"
        fill="#e6efd3"
        stroke-width="1.2"
      />
      <text
        x="50.5"
        y="-42.5"
        font-family="monospace"
        font-size="13"
        font-weight="bold"
        text-anchor="middle"
        stroke="none"
        fill="#263a32">{p >= 0.85 ? readout : "– –"}</text
      >
    </g>
  {/if}
{/snippet}

{#snippet gingerGrater(p: number, peeled = false)}
  {@const exit = ease(p, 0.84, 0.99)}
  {@const t = part(p, 0.07, 0.82) * 3}
  {@const stroke = t - Math.floor(t)}
  {@const down = ease(stroke, 0.05, 0.54) - ease(stroke, 0.63, 0.95)}
  <g transform="translate({-1 + 40 * exit} {-5 - 144 * exit}) scale(.79)">
    <BoxGrater />
    {#if t < 3}
      <!-- The cut end of the ginger is pressed flat against the perforated face. -->
      <g
        transform="translate({181 + 3 * down} {69 +
          53 * down}) rotate(-14) scale({1 - 0.18 * t})"
      >
        <path
          d="M-6 6 Q-9 0 -7 -8 Q-1 -13 8 -11 L11 -17 Q13 -22 18 -20 Q24 -19 20 -12 L18 -6 Q23 -6 29 -12 Q35 -16 39 -10 Q43 -4 36 0 Q28 6 22 5 Q15 7 11 14 Q7 18 2 14Z"
          fill={peeled ? "#f2d189" : "#c99a63"}
          stroke={peeled ? "#b08b54" : "#775635"}
        />
        <path
          d="M-7 7 Q-11 -.5 -7 -7 Q-3 -9 .2 -5 Q3 -1 -.5 5Z"
          fill="#f0d48e"
          stroke="#967344"
        />
        <path
          d="M9 -8 l4 4 M17 -3 l4 2 M28 -5 l3 2"
          stroke={peeled ? "#fbe4a7" : "#9e784e"}
          fill="none"
        />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet harissa(p: number)}
  {@const enter = ease(p, 0.02, 0.22)}
  {@const tip = ease(p, 0.22, 0.33) - ease(p, 0.41, 0.5)}
  {@const drop = part(p, 0.27, 0.39)}
  {@const orbit = circle(part(p, 0.4, 0.85), 143, 113, 53, 8)}
  {@const out = ease(p, 0.84, 0.98)}
  {@const sx = mix(89, orbit.x, enter) + 68 * out}
  {@const sy = mix(55, orbit.y, enter) - 59 * out}
  {#if out < 1}
    <g
      transform="translate({sx} {sy}) rotate({-32 * tip}) scale(.89)"
      opacity={1 - out}
    >
      {@render spoon()}
      {#if drop === 0}<g transform="translate(-2 -4)">{@render paste()}</g>{/if}
    </g>
  {/if}
  {#if drop > 0 && p < 0.66}<g
      transform="translate({mix(142, 137, drop)} {mix(
        109,
        117,
        drop,
      )}) scale({1 + ease(p, 0.4, 0.64)} {1 - 0.78 * ease(p, 0.4, 0.64)})"
      opacity={1 - ease(p, 0.42, 0.66)}>{@render paste()}</g
    >{/if}
{/snippet}

{#snippet stockpot(p: number, source?: Snippet)}
  {@const tilt = ease(p, 0.005, 0.19) - ease(p, 0.44, 0.6)}
  {@const out = ease(p, 0.47, 0.65)}
  {@const stream = ease(p, 0.13, 0.2) - ease(p, 0.42, 0.49)}
  {#if source}
    {@render source()}
  {:else if out < 1}
    <g
      transform="translate({112 - 115 * out} {63 - 20 * out}) rotate({32 *
        tilt}) scale(.60) translate(-225 -112)"
    >
      <SoupVessel fill="#c89f59" />
    </g>
    {#if stream > 0}<path
        d="M111 62 Q123 71 133 119"
        stroke="#936b39"
        stroke-width={8 * stream}
        fill="none"
      /><path
        d="M111 62 Q123 71 133 119"
        stroke="#e4c078"
        stroke-width={5.5 * stream}
        fill="none"
      />{/if}
    <g opacity={1 - out}>{@render steam(73 - 115 * out, 48 - 16 * tilt, p)}</g>
  {/if}
  {@const orbit = circle(part(p, 0.65, 0.9), 146, 113, 49, 8)}
  {@const enter = ease(p, 0.53, 0.65)}
  {@const exit = ease(p, 0.9, 0.99)}
  {#if enter > 0 && exit < 1}
    <g
      transform="translate({orbit.x + (1 - enter + exit) * 43} {orbit.y -
        (1 - enter + exit) * 38}) scale(.88)"
      opacity={enter - exit}>{@render spoon()}</g
    >
  {/if}
{/snippet}

{#snippet cover(lift: number, fog: number)}
  {#if lift < 1}
    <g
      transform="translate({146 + 28 * lift} {120 - 128 * lift}) rotate({8 *
        lift})"
      opacity={1 - ease(lift, 0.72, 1)}
    >
      <path
        d="M-96 0 Q-89 -23 -64 -34 Q-40 -48 0 -48 Q58 -47 78 -24 Q91 -16 97 0 Q67 32 0 32 Q-69 31 -96 0Z"
        fill="#c2dad8"
        fill-opacity={0.11 + fog * 0.08}
        stroke="#899d9e"
        stroke-width="2"
      />
      <ellipse
        rx="96"
        ry="31"
        fill="none"
        stroke="#485256"
        stroke-width="5.1"
      />
      <ellipse
        rx="96"
        ry="31"
        fill="none"
        stroke="#b8c5c3"
        stroke-width="2.4"
      />
      <path
        d="M-64 -21 Q-50 -35 -26 -38"
        fill="none"
        stroke="#e1e9dd"
        stroke-width="3"
      />
      <path
        d="M-13 -47 q1 -10 8 -11 h10 q8 0 9 10 l-5 3 q-2 -6 -5 -6 h-7 q-3 0 -4 6Z"
        fill="#666663"
      />
      <g fill="#d5ebe4" stroke="#819c9b" stroke-width=".6" opacity={0.88 * fog}>
        {#each [-52, -35, -16, 9, 38, 53, 65] as x, i (x)}<path
            d="M{x} {-16 + (i % 3) * 8} q-4 5 -1 6 q5 1 1 -6Z"
          />{/each}
      </g>
    </g>
  {/if}
{/snippet}

{#snippet fork(p: number)}
  {@const s = forkStroke(p)}
  {@const enter = ease(p, 0.13, 0.2)}
  {@const out = ease(p, 0.9, 0.99)}
  {#if enter > 0 && out < 1}
    <g
      transform="translate({s.x + (1 - enter + out) * 22} {s.y -
        (1 - enter + out) * 42}) rotate({s.angle})"
      opacity={enter - out}
    >
      <path
        d="M-3 -25 L-3 -66 Q-3 -72 0 -73 Q4 -74 4 -67 L3 -26 Q8 -25 9 -20 L9 -15 L6 -15 Q0 -17 -7 -15 L-9 -16 L-8 -22Z"
        fill="#afc4c5"
      />
      <g stroke="#4a575b" stroke-width="3.6" stroke-linecap="round">
        <path d="M-8 -17 L-7 0 M-3 -17 L-2 -.2 M2 -17 L3 -.3 M7 -17 L8 -1" />
      </g>
      <path
        d="M-8 -17 L-7 0 M-3 -17 L-2 -.2 M2 -17 L3 -.3 M7 -17 L8 -1"
        stroke="#e0e6dc"
        stroke-width="1.65"
        fill="none"
      />
    </g>
  {/if}
{/snippet}

{#snippet harissaDish()}
  <g transform="translate(270 161) scale(.43)"
    >{@render bowl()}<ellipse cy="-1.6" rx="54" ry="9" fill="#a8452a" /><g
      transform="translate(-4 -5) scale(2)">{@render paste()}</g
    ></g
  >
{/snippet}
