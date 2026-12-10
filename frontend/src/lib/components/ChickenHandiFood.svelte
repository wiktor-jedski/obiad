<svelte:options namespace="svg" />

<script module lang="ts">
  import { spoon, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { cube } from "./ChickenCouscousFood.svelte";
  export { gravy, chicken, ring, seasoning, naan };
  export type Spice =
    | "cumin"
    | "coriander"
    | "fenugreek"
    | "turmeric"
    | "chilli"
    | "garam"
    | "salt";
  export const colors = {
    cumin: "#97753e",
    coriander: "#c49854",
    fenugreek: "#849155",
    turmeric: "#e9ae22",
    chilli: "#bd482c",
    garam: "#82532f",
    salt: "#fff4da",
  };
  const specks = sites(24),
    pulp = sites(33);
  // The larger piece at the front stays in the same position for the probe.
  export const meat = [
    [-48, -9, 0.95, 9],
    [-19, -13, 0.86, -9],
    [11, -13, 1.05, 15],
    [45, -10, 0.95, -10],
    [-68, -1, 1, 7],
    [-34, -1, 1.06, 22],
    [-2, -2, 0.92, -17],
    [29, -2, 0.97, 2],
    [68, 1, 0.97, 15],
    [-55, 8, 0.95, -15],
    [-24, 9, 1.02, 6],
    [1, 11, 1.03, -9],
    [28, 10, 1.32, -12],
    [53, 8, 0.9, 10],
  ];
  export function panX(x: number, y: number, spin: number) {
    return 146 + x * Math.cos(spin) - y * 4.4 * Math.sin(spin);
  }
  export function panY(x: number, y: number, spin: number) {
    return 120 + (x / 4.4) * Math.sin(spin) + y * Math.cos(spin);
  }
  export function gravyColor(spice: number, yogurt: number, cream: number) {
    return `hsl(${9 + 7 * spice + 6 * yogurt + 3 * cream} ${62 - 4 * yogurt + 3 * cream}% ${42 - 6 * spice + 14 * yogurt + 8 * cream}%)`;
  }
</script>

{#snippet gravy(
  amount: number,
  spice: number,
  yogurt: number,
  cream: number,
  oil: number,
  spin = 0,
)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)})">
      <ellipse
        rx="86"
        ry="19.4"
        fill={gravyColor(spice, yogurt, cream)}
        stroke="#a45d33"
        stroke-width="1.05"
      />
      {#each pulp as s (s.i)}
        <g
          transform="translate({panX(s.x * 78, s.y * 15, spin) - 146} {panY(
            s.x * 78,
            s.y * 15,
            spin,
          ) - 120}) rotate({s.angle})"
          opacity={0.88 - (0.43 * (yogurt + cream)) / 2}
          stroke="none"
        >
          <path
            d="M-4 -.6 q2 -2.7 5 -1.5 l2 1.4 q-2 2 -7 1Z"
            fill={s.i % 2 ? "#d2783a" : "#aa4930"}
          />
          {#if s.i % 3 === 0}<ellipse
              cx="2"
              cy="1"
              rx="1.5"
              ry=".7"
              fill="#ebbd75"
            />{/if}
        </g>
      {/each}
      <path
        d="M-74 -4 q8 -4 20 -5 M39 13 q15 -2 23 -6 M-23 13 q13 3 22 1"
        fill="none"
        stroke={cream > 0.5 ? "#edb979" : "#de9155"}
        stroke-width="1.6"
      />
      {#if oil > 0}
        <g opacity={oil} fill="#f3b84e" stroke="#c4852d" stroke-width=".75">
          <path
            d="M-83 -1 Q-81 -13 -39 -16 Q-65 -11 -71 -6 Q-77 -1 -83 -1Z M34 -17 Q65 -17 80 -7 Q69 -11 52 -12 Q41 -12 34 -17Z M-76 9 Q-52 16 -33 15 Q-41 20 -60 15 Q-72 13 -76 9Z M36 16 Q63 12 78 5 Q64 16 36 16Z"
          />
          <path
            d="M-77 -5q6 -5 16 -6 M58 -12l9 2 M-63 13l9 2"
            fill="none"
            stroke="#ffe199"
            stroke-width="1.35"
          />
        </g>
      {/if}
    </g>{/if}
{/snippet}

{#snippet chicken(cooked: number, coat: number, dairy: number)}
  {@render cube(cooked, coat)}
  <path
    d="M-8 -4l5 -3 4 -.6 7 3 -5 3 -5 -.3Z"
    fill="#f1b66f"
    stroke="none"
    opacity={dairy * 0.58}
  />
  <path
    d="M-6 2l3 1M4 -4l2 -.5"
    stroke="#9f6334"
    stroke-width="1"
    fill="none"
    opacity={coat}
  />
{/snippet}

{#snippet ring(n: number)}
  <path
    d="M-5 -2Q-4 -5 1 -4.7Q5 -4 5.5 -.2Q6 4 1 4.6Q-5 5 -5 -2ZM-2.8 -.8Q-3 2 0 2.2Q3.5 2 3 0Q3 -2.6 .1 -2.7Q-2.7 -2.6 -2.8 -.8Z"
    fill="#78a549"
    fill-rule="evenodd"
    stroke="#4c6b37"
    stroke-width=".95"
  />
  {#if n % 2 === 0}<ellipse
      rx="1.5"
      ry=".8"
      fill="#e9d99d"
      stroke="none"
    />{/if}
{/snippet}

{#snippet grain(kind: Spice, i: number)}
  {#if kind === "coriander"}
    <circle r="2.35" fill="#c99e5e" stroke="#906937" stroke-width=".85" /><path
      d="M-.8 -1.6q-1 1.3 .1 3.1 M.7 -1.6q1.2 1.5 .4 2.9"
      fill="none"
      stroke="#ab7b41"
      stroke-width=".7"
    />
  {:else if kind === "cumin"}
    <path
      d="M-3.8 1.2q.4 -2.7 6.7 -3q-.6 3.2 -6.7 3Z"
      fill="#96713d"
      stroke="#6f542e"
      stroke-width=".73"
    /><path d="m-2 .4 3.3 -1.1" stroke="#d8ad62" stroke-width=".7" />
  {:else if kind === "fenugreek"}
    <path
      d={i % 2
        ? "M-3.9 1q-1 -3 1.6 -3l1.2 1.3 1.5 -1.8 2.7 1.1 -.8 1.9 -2.4 .3 -1.4 2.2Z"
        : "M-3 1.4q.8 -4 4.1 -3.2L3 -1 .2 2.4Z"}
      fill={i % 3 ? "#7b8950" : "#a0a369"}
      stroke="#58603a"
      stroke-width=".7"
    />
  {:else}<ellipse
      rx={1.4 + 0.42 * (i % 3)}
      ry={0.85 + 0.22 * (i % 2)}
      fill={colors[kind]}
      stroke={kind === "salt" ? "#d8c99e" : colors[kind]}
      stroke-width=".48"
    />{/if}
{/snippet}

<!-- One loaded spoon tips at the source. Its particles land in a small patch,
     then travel out from that patch with the cook's stirring. -->
{#snippet seasoning(
  kind: Spice,
  t: number,
  x: number,
  y: number,
  spread: number,
  spin = 0,
  scatter = false,
)}
  {@const leave = ease(t, 0.78, 1)}
  {@const tilt = ease(t, 0.08, 0.28)}
  {@const sy = y - 50}
  {#if leave < 1}<g
      transform="translate({x + 32 * leave} {sy - 38 * leave}) rotate({-37 *
        tilt}) scale(.72)"
      opacity={1 - leave}
      >{@render spoon()}
      {#if kind === "turmeric" || kind === "chilli" || kind === "garam"}<path
          d="M-12 1q2 -5 7 -6q7 -5 14 -1q1 5 -8 7q-8 3 -13 0Z"
          fill={colors[kind]}
          stroke="none"
          opacity={1 - ease(t, 0.24, 0.7)}
        />{/if}
    </g>{/if}
  {#each specks as s (s.i)}
    {@const release = 0.24 + s.i * 0.0185}
    {@const drop = part(t, release, release + 0.17)}
    {@const angle = spin + x * 0.056}
    {@const targetX = mix(
      x + (scatter ? 59 : 16) * s.x,
      panX(73 * s.x, 16.6 * s.y, angle),
      spread,
    )}
    {@const targetY = mix(
      y + (scatter ? 11 : 3.3) * s.y,
      panY(73 * s.x, 16.6 * s.y, angle),
      spread,
    )}
    <g
      transform="translate({mix(x - 3 * tilt + 5 * s.x, targetX, drop)} {mix(
        sy - 1.6 + s.y * 2.7 - 2 * s.x * tilt,
        targetY,
        drop * drop,
      )}) rotate({s.i * 37 + drop * 34 + spin * 20}) scale({mix(
        0.65,
        0.86,
        drop,
      )})">{@render grain(kind, s.i)}</g
    >
  {/each}
{/snippet}

{#snippet naan()}
  <path
    d="M-48 12Q-53 2 -45 -6Q-41 -13 -25 -16Q-8 -20 11 -16Q28 -14 45 -5Q59 2 52 11Q46 18 27 19Q7 24 -13 21Q-40 24 -48 12Z"
    fill="#c69558"
    stroke="#91693e"
    stroke-width="1.7"
  />
  <path
    d="M-49 9Q-53 -.5 -44 -8Q-38 -16 -22 -18Q-4 -22 13 -17Q37 -13 51 -4Q61 5 48 12Q35 18 22 16Q0 23 -18 18Q-39 21 -49 9Z"
    fill="#efce8d"
    stroke="#b7864e"
    stroke-width="1.5"
  />
  <g fill="#d5a367" stroke="#bd8750" stroke-width=".85"
    ><path
      d="M-36 1q1 -6 8 -6q8 2 5 5q-7 4 -13 1Z M9 -5q2 -5 10 -3q5 3 -1 5q-4 2 -9 -2Z M30 6q6 -5 12 -3q2 3 -3 4q-5 3 -9 -1Z M-14 10q5 -5 10 -3q1 3 -4 4q-4 2 -6 -1Z"
    /></g
  >
  <path
    d="M-33 -1l6 -2m40 -3 4 -.5m15 12 4 -.7m-46 5 3 -1"
    stroke="#985e34"
    stroke-width="2.3"
    fill="none"
  /><path
    d="M-45 8q5 5 10 5m18 -25 6 -2m30 23 5 -1"
    fill="none"
    stroke="#f9e3b2"
    stroke-width="2"
  />
{/snippet}
