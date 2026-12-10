<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { garnish } from "./PotatoSaladFood.svelte";
  import { shaker } from "./TongsAndShaker.svelte";
  export { wedge, pod, tip, strip, eggRound, piece, season };
  export const kinds = ["potato", "bean", "bacon", "onion", "parsley"] as const;
  type Kind = (typeof kinds)[number];
  const counts = [12, 12, 16, 19, 24];
  const groups = [
    [-0.51, -0.26],
    [0.43, -0.38],
    [-0.38, 0.5],
    [0.42, 0.37],
    [0.02, -0.26],
  ];
  export const salad = kinds
    .flatMap((kind, n) =>
      sites(counts[n]).map((s) => {
        const a = 1.86 * n;
        return {
          ...s,
          kind,
          key: kind + s.i,
          x: s.x * Math.cos(a) - s.y * Math.sin(a),
          y: s.x * Math.sin(a) + s.y * Math.cos(a),
          groupX: groups[n][0] + s.x * 0.38,
          groupY: groups[n][1] + s.y * 0.43,
        };
      }),
    )
    .sort((a, b) => a.y - b.y);
  export type SaladPiece = (typeof salad)[number];
  const grains = sites(13);
</script>

{#snippet wedge(halved = 1, quartered = 1, coat = 0)}
  <path d="M0 -14 C-12 -15 -22 -10 -22 0 H0Z" fill="#b76a4d" stroke="none" />
  <path
    d="M0 -14 C-12 -15 -22 -10 -22 0"
    fill="none"
    stroke="#714432"
    stroke-width="1.6"
  />
  <ellipse cx="-12" cy="-4" rx="1.6" ry="1" fill="#844930" stroke="none" />
  {#if halved > 0}<path
      d="M0 -14 Q{6 * halved} -12 {7 * halved} 0 H0Z"
      fill="#f3d48f"
      stroke="#9e7546"
      stroke-width="1.15"
    />{/if}
  {#if quartered > 0}<path
      d="M-22 0 H{7 * halved} Q{5 * halved} {8 * quartered} -8 {6 *
        quartered} Q-19 {4 * quartered} -22 0Z"
      fill={coat > 0.5 ? "#efd08a" : "#ffe6a5"}
      stroke="#a5814b"
      stroke-width="1.15"
    />{/if}
{/snippet}

<!-- The flat heel of each trimmed pod meets its stalk at x=-38. -->
{#snippet pod(cooked = 0)}
  <path
    d="M-38 -1.7 Q-36 -4.1 -29 -3 Q-19 -1.8 -13 -3.1 Q-8 -4.3 -2 -3.6 Q7 -3.8 12 -5.7 Q17 -7.3 22 -6.9 Q33 -8.8 44 -16 Q38 -7.7 24 -2.6 Q16 .9 7 1.2 Q.8 3.3 -6 2.4 Q-14 3.7 -23 2.8 Q-30 3.6 -38 2Z"
    fill={`hsl(${96 + 12 * cooked} 43% ${43 - 4 * cooked}%)`}
    stroke="#3f653b"
    stroke-width="1.3"
  />
  <path
    d="M-34 -.7 q12 1.4 20 -.3 t15 -.6 Q18 -3 32 -8.4"
    fill="none"
    stroke="#a4be78"
    stroke-width="1.3"
  />
  <path
    d="M-38 -1.6 Q-36.5 -1 -37.5 2"
    fill="none"
    stroke="#dae1a5"
    stroke-width="1"
  />
{/snippet}
{#snippet tip()}
  <path
    d="M-38 -1.7 Q-42 -3.2 -44 -2 Q-49 -1 -51 -6.6 L-53 -5.3 Q-51 .7 -45 .8 Q-41 0 -38 2Z"
    fill="#7e9354"
    stroke="#566a41"
    stroke-width="1.25"
  />
{/snippet}
{#snippet strip(cook: number)}
  <g transform="scale({1 - 0.1 * cook} 1)">
    <path
      d="M-10 -2.5 l5 -.9 5 1.2 6 -1.5 4 .3 .9 4.7 -6 .8 -6 .9 -5 -1.1 -4 .6Z"
      fill={`hsl(${6 + 8 * cook} 52% ${70 - 28 * cook}%)`}
      stroke="#914f3d"
      stroke-width="1.05"
    />
    <path
      d="M-8 -1.3 l3.6 -.4 4.5 1 5 -1.4 3.4 .3"
      fill="none"
      stroke={cook > 0.63 ? "#ddb078" : "#f9d6c1"}
      stroke-width="1.4"
    />
  </g>
{/snippet}
{#snippet eggRound(n: number)}
  {@const r = [0.68, 0.92, 1, 1, 0.92, 0.72][n]}
  {@const yolk = [0, 0.58, 0.88, 0.94, 0.71, 0][n]}
  <g transform="scale({r})">
    <path
      d="M-16 -1 C-15 -13 7 -16 15 -7 C21 2 11 12 -3 13 C-12 13 -18 7 -16 -1Z"
      fill="#ded7b9"
      stroke="#a8a38c"
      stroke-width="1.15"
    />
    <ellipse
      cx=".3"
      cy="-2.2"
      rx="16.6"
      ry="12.2"
      transform="rotate(-10)"
      fill="#fff9e6"
      stroke="#b6af98"
      stroke-width="1.1"
    />
    {#if yolk}<g transform="scale({yolk})"
        ><ellipse
          cy="-2.5"
          rx="10.8"
          ry="8.5"
          transform="rotate(-10)"
          fill="#f2bf43"
          stroke="#d7a234"
          stroke-width="1.05"
        /><path
          d="M-7 -4 q2 -3 6 -3 m5 7 1 -.8"
          stroke="#ffe08b"
          fill="none"
          stroke-width="1.6"
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet piece(kind: Kind, coat: number)}
  {#if kind === "potato"}<g transform="scale(.78) rotate(34) translate(6 2)"
      >{@render wedge(1, 1, coat)}</g
    >
  {:else if kind === "bean"}<g transform="scale(.47 .78)"
      >{@render pod(1)}{#if coat > 0}<path
          d="M-22 -.5 q8 .4 12 -.8"
          fill="none"
          opacity={coat}
          stroke="#dad79b"
          stroke-width="1.5"
        />{/if}</g
    >
  {:else if kind === "bacon"}{@render strip(0.9)}
  {:else if kind === "onion"}<g transform="scale(.68)">{@render onionDie()}</g>
  {:else}<g transform="scale(.51)">{@render garnish(1)}</g>{/if}
{/snippet}
{#snippet season(t: number, x: number, y: number, pepper = false)}
  {#if t > 0 && t < 1}<g opacity={ease(t, 0, 0.1) - ease(t, 0.78, 1)}
      >{@render shaker(x, pepper, t)}</g
    >{/if}
  {#each grains as g (g.i)}
    {@const at = 0.1 + 0.038 * g.i}
    {@const fall = part(t, at, at + 0.28)}
    {#if fall > 0 && fall < 1}<ellipse
        cx={mix(x + 5 * Math.sin(at * 7 * Math.PI), x + 27 * g.x, fall)}
        cy={mix(65, y + 7 * g.y, fall * fall)}
        rx="1.32"
        ry=".99"
        fill={pepper ? "#504334" : "#fffae5"}
        stroke={pepper ? "#504334" : "#c3ba9a"}
        stroke-width=".45"
      />{/if}
  {/each}
{/snippet}
