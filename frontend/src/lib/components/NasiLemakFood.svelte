<svelte:options namespace="svg" />

<script module lang="ts">
  import PadThaiBite from "./PadThaiBite.svelte";
  import { strip, sites } from "./MejadraKitchen.svelte";
  import { shallotFace } from "./ChickenParmentierFood.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";
  export { fish, nut, gingerDisc, allium, oil, relish, ricePlate };
  import { riceMound } from "./LambBiryaniFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  export const fishSites = sites(12),
    nutSites = sites(30),
    aromaticSites = sites(33);
  const flecks = sites(24);
</script>

<!-- Ikan bilis are small, dried whole anchovies, not pink oil-packed fillets. -->
{#snippet fish(crisp: number, sauced = 0)}
  <g stroke-width=".95">
    <path
      d="M-11 0 Q-8 -4 -6 -3 Q-1 -5 5 -1 Q10 2 14 0 L17 -3 L16 1 L18 3 L13 2 Q7 4 2 2 Q-4 .2 -7 2 Q-10 3 -11 0Z"
      fill={`hsl(${mix(41, 32, crisp)} ${24 + 37 * crisp}% ${64 - 19 * crisp - 7 * sauced}%)`}
      stroke="#756043"
    />
    <path
      d="M-6 0 Q-2 -2 4 .3 T13 1.2"
      fill="none"
      stroke={sauced ? "#dca571" : crisp ? "#edb75d" : "#f2e7bf"}
      stroke-width="1.25"
    />
    <path
      d="M-6 -2.6 Q-5 -.4 -6 1.5 M-1 -2.7 l1.6 1 m1.5 -.6 1.4 1"
      fill="none"
      stroke="#96794e"
      stroke-width=".7"
    />
    <circle cx="-8.5" cy="-.7" r=".95" fill="#473d32" stroke="none" />
  </g>
{/snippet}
{#snippet nut(brown: number)}
  <g transform="scale(1.48 1.20)"
    ><PadThaiBite kind="peanut" />
    <path
      d="M-3.8 0 Q-3.2 -3.2 1 -2.8 Q4.7 -2.1 3.9 1 Q2.6 3.8 -1.5 2.8 Q-4.1 2.5 -3.8 0Z"
      fill="#a06034"
      stroke="none"
      opacity={0.55 * brown}
    />
    <path
      d="M-2.3 1 Q.1 -.8 2 -1"
      fill="none"
      stroke="#e9bc83"
      stroke-width="1"
      opacity={brown}
    />
  </g>
{/snippet}
{#snippet gingerDisc()}
  <path
    d="M-5 3 Q-7 -4 -3 -12 Q0 -17 4 -12 Q8 -5 7 3 Q7 10 2 13 Q-3 15 -5 9Z"
    fill="#edcb86"
    stroke="#a48650"
    stroke-width=".9"
  />
  <path
    d="M-2 7q-2 -7 1 -15m3 13q2 -5 1 -9"
    fill="none"
    stroke="#f9e3aa"
    stroke-width="1.15"
  />
{/snippet}
{#snippet allium(i: number, soft: number)}
  {#if i % 3 === 0}{@render strip(i, 0.22 * soft)}
  {:else if i % 3 === 1}<path
      d="M-6 1Q-7 -2 -1 -4Q4 -6 6 -4Q8 -.7 3 2Q-4 5 -6 1Z"
      fill={soft ? "#edcb89" : "#fff0c8"}
      stroke="#b59d75"
      stroke-width=".9"
    />
  {:else}<g transform="scale(.60 .64)">{@render shallotFace(soft)}</g>{/if}
{/snippet}
{#snippet oil(amount: number, used = false)}
  {#if amount > 0}<g transform="translate(146 120) scale({Math.sqrt(amount)})"
      ><ellipse
        rx="91"
        ry="28"
        fill={used ? "#b99447" : "#d9b850"}
        opacity=".83"
        stroke="#a98e45"
        stroke-width="1.15"
      />
      <path
        d="M-80 -3q12 -10 39 -14m69 38q21 -2 35 -7"
        fill="none"
        stroke="#f0d892"
        stroke-width="2.3"
      />
    </g>{/if}
{/snippet}
{#snippet relish(thick: number)}
  <path
    d="M-42 1 Q-45 -4 -33 -7 Q-27 -12 -15 -10 Q-6 -14 7 -11 Q20 -13 26 -9 Q37 -9 40 -4 Q48 0 40 4 Q32 9 23 8 Q14 13 3 10 Q-9 13 -19 9 Q-32 10 -36 6 Q-46 6 -42 1Z"
    fill={`hsl(${16 - 4 * thick} 64% ${42 - 8 * thick}%)`}
    stroke="#853b28"
    stroke-width=".95"
  />
  {#each flecks as f (f.i)}<path
      d="m-1.6 .8q2.4 -1.8 4 -1"
      transform="translate({f.x * 35} {f.y * 8}) rotate({f.angle})"
      fill="none"
      stroke={f.i % 3 ? "#d56b39" : "#e3a35b"}
      stroke-width="1.15"
    />{/each}
{/snippet}
{#snippet ricePlate()}
  <g transform="translate(161 132) scale(1.42 1.60)">{@render plate()}</g>
  <g transform="translate(158 121)">{@render riceMound(65, 23, 1)}</g>
  <g transform="translate(158 111)">{@render riceMound(51, 19, 1)}</g>
{/snippet}
