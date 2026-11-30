<svelte:options namespace="svg" />

<script module lang="ts">
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";

  export { whole, half, rocket, mint, ring, garnish, feeder, steam };
  export const potatoes = [
    [-31, -3, -12],
    [11, -7, 14],
    [-8, 4, 8],
    [35, 3, -17],
  ];
  // In back-to-front order. These resting places persist from dressing to serving.
  export const halves = [
    [-50, -14, -75],
    [-15, -20, -83],
    [25, -17, 72],
    [55, -10, 83],
    [-61, 0, 86],
    [-25, 3, 68],
    [10, 4, -72],
    [47, 7, -105],
  ];
  export const leaves = [
    [-57, -12, -25],
    [-34, -20, -62],
    [-10, -15, -95],
    [16, -19, -117],
    [46, -12, -155],
    [-61, 1, 7],
    [-28, -2, 42],
    [5, -3, 75],
    [57, 2, 177],
    [-32, 7, 18],
    [32, 9, 147],
  ];
  export const rings = [
    [-43, -17, 13],
    [25, -22, -9],
    [62, -12, 32],
    [-64, -3, -16],
    [-13, -8, 18],
    [1, 7, -10],
    [34, 2, 10],
    [-33, 3, 24],
    [52, 7, -19],
  ];
  export const garnishSites = Array.from({ length: 33 }, (_, i) => {
    const r = Math.sqrt((i + 0.5) / 33),
      a = i * 2.4;
    return {
      i,
      x: 70 * r * Math.cos(a),
      y: -7 + 19 * r * Math.sin(a),
      a: (i * 41) % 180,
    };
  });

  // A bowl rotates about its right lip. Food slides to that exact lip before falling.
  export function dishTilt(t: number) {
    return 36 * ease(t, 0.04, 0.22);
  }
  export function retreat(t: number) {
    return ease(t, 0.84, 1);
  }
  export function transfer(
    t: number,
    i: number,
    count: number,
    x: number,
    y: number,
    angle: number,
    scale: number,
  ) {
    const at = 0.24 + (0.42 * i) / Math.max(1, count - 1);
    const slide = 1 - ease(t, at - 0.14, at);
    const fall = part(t, at, at + 0.18);
    const tilt = (dishTilt(t) * Math.PI) / 180;
    const startX = (-39 + ((i * 17) % 43) - 17) * slide,
      startY = (-3 + ((i * 3) % 7)) * slide;
    const lx = 125 + startX * Math.cos(tilt) - startY * Math.sin(tilt),
      ly = 67 + startX * Math.sin(tilt) + startY * Math.cos(tilt);
    return `translate(${mix(lx, x, fall)} ${mix(ly, y, fall * fall)}) rotate(${mix(angle * 0.35 + dishTilt(t), angle, fall)}) scale(${mix(scale * 0.58, scale, fall)})`;
  }
</script>

{#snippet feeder(t: number)}
  <g
    transform="translate({125 - 174 * retreat(t)} {67 -
      20 * retreat(t)}) rotate({dishTilt(t)}) scale(.54) translate(-71 0)"
    >{@render bowl()}</g
  >
{/snippet}

{#snippet whole()}
  <path
    d="M0 -14 C-10 -15 -19 -10 -21 -2 C-24 8 -14 14 0 14 C13 14 22 9 22 0 C22 -9 12 -14 0 -14Z"
    fill="#b76a4d"
    stroke="#714432"
  />
  <path
    d="M-16 -4 q2 -6 11 -7"
    fill="none"
    stroke="#e9ad83"
    stroke-width="2.3"
  />
  <g fill="#844930" stroke="none"
    ><ellipse cx="-11" cy="4" rx="1.7" ry="1.1" /><ellipse
      cx="10"
      cy="-4"
      rx="1.9"
      ry="1.3"
    /><circle cx="14" cy="4" r="1.1" /></g
  >
{/snippet}

{#snippet half(open: number, coat: number)}
  <path
    d="M0 -14 C-10 -15 -19 -10 -21 -2 C-24 8 -14 14 0 14Z"
    fill="#b76a4d"
    stroke="#714432"
  />
  <path d="M-16 -4 q2 -6 9 -7" fill="none" stroke="#e9ad83" stroke-width="2" />
  <ellipse cx="-11" cy="4" rx="1.7" ry="1.1" fill="#844930" stroke="none" />
  {#if open > 0}
    <g transform="scale({open} 1)">
      <ellipse
        rx="8.5"
        ry="13.8"
        fill="#f7df99"
        stroke="#935f38"
        stroke-width="1.6"
      />
      <path
        d="M-4 -5 q-1 -5 3 -6 M2 8 l1 -2"
        fill="none"
        stroke="#fff1bf"
        stroke-width="1.8"
      />
      <g opacity={coat}>
        <ellipse rx="7.8" ry="13" fill="#d67b35" stroke="none" />
        <path
          d="M-4 -5 q0 -4 3 -6 M2 7 l1 -3"
          fill="none"
          stroke="#f2bd61"
          stroke-width="2"
        />
        <path
          d="M-3 3 l1 -1 M3 -5 l1 1 M0 9 l1 0"
          stroke="#a33e28"
          stroke-width="1.6"
        />
      </g>
    </g>
  {/if}
{/snippet}

{#snippet rocket()}
  <path
    d="M-19 1 Q-26 -4 -21 -8 Q-17 -12 -11 -7 Q-16 -14 -9 -12 L-3 -7 Q-5 -14 1 -11 L8 -5 Q9 -10 14 -6 L20 -1 L24 1 Q23 4 16 6 Q12 9 7 6 L3 4 Q3 10 -3 8 L-9 4 Q-9 11 -15 7Z"
    fill="#49804c"
    stroke="#345f3d"
    stroke-width="1.4"
  />
  <path
    d="M-25 3 Q-4 -2 17 1"
    stroke="#a3b56e"
    fill="none"
    stroke-width="1.8"
  />
{/snippet}

{#snippet mint()}
  <path
    d="M-18 2 Q-15 -4 -14 -6 l3 1 1 -4 3 1 3 -4 3 2 3 -2 4 2 2 -1 3 3 2 -1 6 6 -4 1 -1 3 -3 0 -2 3 -3 -1 -3 3 -3 -2 -3 1 -2 -3 -3 0Z"
    fill="#5b9c68"
    stroke="#315c3f"
    stroke-width="1.4"
  />
  <path
    d="M-19 3 L16 -2 M-6 0 l-2 -5 M-3 0 l0 4 M4 -1 l-1 -5"
    stroke="#aad190"
    fill="none"
    stroke-width="1.2"
  />
{/snippet}

{#snippet ring(i: number)}
  <ellipse
    rx="4.7"
    ry="3"
    fill={i % 3 ? "#80a954" : "#d5d9a0"}
    stroke="#4c7944"
    stroke-width="1.3"
  />
  <ellipse
    rx="2.2"
    ry="1.2"
    fill={i % 3 ? "#415c3c" : "#8c9969"}
    stroke="none"
  />
{/snippet}

{#snippet garnish(i: number)}
  {#if i % 3 === 0}
    <path
      d="M-5 -2 l3 -4 5 1 3 4 -2 4 -6 -1Z"
      fill="#fff4d8"
      stroke="#b5a68e"
      stroke-width="1.3"
    />
    <path d="M-2 -2 l2 -1 M1 2 l2 -1" stroke="#dbccb0" stroke-width="1.2" />
  {:else if i % 3 === 1}
    <path
      d="M-4 -2 l6 -2 2 4 -3 3 -5 -1Z"
      fill="#5d9b66"
      stroke="#345f3d"
      stroke-width="1"
    />
  {:else}
    <path
      d="M-5 1 q0 -4 5 -4 q5 0 6 2 q-2 3 -6 4 q-4 0 -5 -2Z"
      fill="#e6ca8d"
      stroke="#a48558"
      stroke-width="1.2"
    />
  {/if}
{/snippet}

{#snippet steam(t: number, x: number, y: number)}
  <g
    transform="translate({x} {y})"
    stroke="#e5e2ce"
    opacity=".8"
    stroke-width="2.4"
    fill="none"
  >
    {#each [-17, 3, 20] as dx, i (dx)}
      {@const k = (t * 1.6 + i * 0.32) % 1}
      <path
        d="M{dx} {-21 * k} q-5 -5 0 -10 t0 -10"
        opacity={Math.sin(Math.PI * k)}
      />
    {/each}
  </g>
{/snippet}
