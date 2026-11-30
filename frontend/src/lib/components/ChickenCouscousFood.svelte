<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";

  // Each ingredient keeps its resting site through frying, soaking and fluffing.
  function sites(count: number, rx: number, ry: number, offset: number) {
    return Array.from({ length: count }, (_, i) => {
      const a = i * 2.39996 + offset;
      const r = Math.sqrt((i + 0.5) / count);
      return {
        i,
        x: 146 + rx * r * Math.cos(a),
        y: 120 + ry * r * Math.sin(a),
        angle: ((i * 43) % 70) - 35,
      };
    });
  }
  export const onions = sites(14, 81, 22, 0.7);
  export const chicken = sites(15, 75, 23, 1.4);
  // Leave the largest piece at the near edge for the thermometer probe.
  chicken[0] = { i: 0, x: 171, y: 136, angle: -6 };
  export const peas = sites(34, 84, 23, -1.5);
  export const apricots = sites(10, 81, 23, 2.7);
  export const grains = sites(70, 82, 22, 1.8);
  export const herbs = sites(26, 78, 20, 0.4);
  export const shreds = sites(26, 32, 7, 0.2);
  export type Site = (typeof chicken)[number];
  export { onion, cube, pea, apricot, couscous, sprig, chopped, paste };
</script>

{#snippet onion(soft: number, golden: number, coated: number)}
  <g transform="scale(1 {1 - 0.24 * soft})" fill="none" stroke-linecap="round">
    <path
      d="M-12 -4 Q-4 9 10 2 M-9 -5 Q-3 5 7 0"
      stroke="#9f8869"
      stroke-width="3.6"
    />
    <path
      d="M-12 -4 Q-4 9 10 2 M-9 -5 Q-3 5 7 0"
      stroke={coated > 0
        ? `rgb(${mix(220, 192, coated)} ${mix(161, 90, coated)} ${mix(82, 53, coated)})`
        : `rgb(${mix(247, 220, golden)} ${mix(234, 161, golden)} ${mix(200, 82, golden)})`}
      stroke-width="2.3"
    />
  </g>
{/snippet}

{#snippet cube(cooked: number, coated: number)}
  <g stroke="#975d50" stroke-width="1.2" stroke-linejoin="round">
    <path
      d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z"
      fill={`rgb(${mix(mix(221, 211, cooked), 174, coated)} ${mix(mix(137, 155, cooked), 77, coated)} ${mix(mix(135, 99, cooked), 49, coated)})`}
    />
    <path
      d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 L3 0 Q1 1 -2 0Z"
      fill={`rgb(${mix(mix(250, 248, cooked), 226, coated)} ${mix(mix(183, 203, cooked), 125, coated)} ${mix(mix(175, 144, cooked), 70, coated)})`}
    />
    <path
      d="M2 2 l-1 4 M-6 -4 l4 -1"
      stroke={coated > 0.5 ? "#eaac71" : "#f8d4af"}
      stroke-width="1.15"
    />
    <path
      d="M5 -4 l2 -1 M-7 2 l3 2"
      opacity={cooked}
      stroke="#aa6543"
      stroke-width="2"
    />
  </g>
{/snippet}

{#snippet pea()}
  <path
    d="M-4.9 .8 Q-6 -2.6 -2.3 -4.4 Q.3 -5.3 2.1 -3.2 L4.9 -2.5 L4 -1 Q5.3 2 2.4 4 Q-1.6 6 -4.9 .8Z"
    fill="#e6c083"
    stroke="#986c47"
    stroke-width="1"
  />
  <path
    d="M-2.7 -1.7 q1.7 -1.6 3.2 -.3"
    stroke="#ffdfa4"
    stroke-width="1.3"
    fill="none"
  />
{/snippet}

{#snippet apricot()}
  <path
    d="M-8 -2 Q-6 -7 0 -7 Q7 -7 9 -3 Q12 1 7 5 Q3 8 -4 6 Q-10 5 -8 -2Z"
    fill="#df8338"
    stroke="#945632"
    stroke-width="1.3"
  />
  <path
    d="M-5 -2 Q-4 -5 1 -5 M1 -3 q4 2 .3 6 M5 1 l1 -2"
    fill="none"
    stroke="#ab622d"
    stroke-width="1.15"
  />
  <path d="M-6 .1 q0 3 3 4" fill="none" stroke="#f9af56" stroke-width="1.1" />
{/snippet}

{#snippet couscous(separation: number)}
  <g stroke-width=".45" stroke="#b58a46">
    <path
      d="M{-4 -
        2.6 *
          separation} .2 a1.6 1.4 0 1 0 3.2 0 a1.6 1.4 0 1 0 -3.2 0 M-.8 {-2.2 -
        2 * separation} a1.5 1.3 0 1 0 3 0 a1.5 1.3 0 1 0 -3 0 M{1.5 +
        2.6 * separation} {1.8 +
        1.1 * separation} a1.6 1.3 0 1 0 3.2 0 a1.6 1.3 0 1 0 -3.2 0"
      fill="#f5d894"
    />
    <circle
      cx={-0.6 - separation}
      cy={2.6 + 1.8 * separation}
      r="1.3"
      fill="#e1b96d"
    />
  </g>
{/snippet}

{#snippet sprig()}
  <g stroke="#395e3c" stroke-width="1.35" fill="#659752">
    <path
      d="M-30 2 Q-11 -.2 16 -1 M-9 0 q5 -2 10 -10 M-18 1 q8 3 12 10"
      fill="none"
      stroke-width="2.5"
    />
    <path
      d="M4 -2 Q3 -9 8 -7 Q7 -13 12 -10 Q13 -16 17 -10 Q22 -11 21 -6 Q27 -7 24 -2 Q31 -1 26 3 Q25 7 18 4 Q17 10 13 5 Q8 8 7 2Z M-1 -8 Q-8 -9 -6 -13 Q-10 -18 -3 -17 Q-4 -22 1 -20 Q6 -23 7 -17 Q12 -17 9 -13 Q5 -8 -1 -8Z M-6 7 Q-9 3 -12 7 Q-18 4 -16 11 Q-19 15 -13 15 Q-11 20 -7 16 Q-1 19 0 14 Q5 11 0 9Z"
    />
    <path
      d="M6 0 L18 -2 M-3 -9 l5 -7 M-9 9 l-3 4"
      fill="none"
      stroke="#86b469"
    />
  </g>
{/snippet}

{#snippet chopped()}
  <path
    d="M-4 -1 l3 -2 4 2 -2 3 -4 -.2Z M2 4 l3 -1 1 2 -3 1Z"
    fill="#609849"
    stroke="#3a703b"
    stroke-width=".8"
  />
{/snippet}

{#snippet paste()}
  <path
    d="M-11 1 Q-12 -3 -7 -3 Q-7 -7 -1 -5 Q3 -8 6 -4 Q12 -4 11 .8 Q8 5 0 5 Q-7 5 -11 1Z"
    fill="#b0402b"
    stroke="#782d21"
    stroke-width="1.2"
  />
  <path
    d="M-6 -.4 q3 -3 7 -2"
    fill="none"
    stroke="#e46d40"
    stroke-width="1.4"
  />
{/snippet}
