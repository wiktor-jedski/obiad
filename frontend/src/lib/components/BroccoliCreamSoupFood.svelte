<svelte:options namespace="svg" />

<script module lang="ts">
  import { floret } from "./TofuStirFryFood.svelte";

  export { crown, smoothSurface, stalkPiece };
  export const broth = "#cfb569";
  export const puree = "#9bb756";
  const specks = Array.from({ length: 21 }, (_, i) => {
    const r = Math.sqrt((i + 0.4) / 21),
      a = i * 2.4;
    return {
      x: 54 * r * Math.cos(a),
      y: 11.6 * r * Math.sin(a),
      r: 0.65 + (i % 3) * 0.16,
    };
  });
</script>

{#snippet crown(cooked = 1)}
  <g transform="rotate({6 * cooked}) scale(1 {1 - 0.12 * cooked})"
    >{@render floret()}</g
  >
{/snippet}

{#snippet stalkPiece()}
  <path
    d="M-6 -4 L1 -7 6 -4 5 4 -1 6 -6 3Z"
    fill="#c4d796"
    stroke="#869c68"
    stroke-width="1.3"
  />
  <path
    d="M-5 -3 L0 0 5 -3 M0 0 L-1 5"
    fill="none"
    stroke="#e1e6af"
    stroke-width="1.4"
  />
{/snippet}

<!-- Local coordinates match the inside of SoupVessel at its rim. -->
{#snippet smoothSurface(seasoned: number)}
  <ellipse rx="60" ry="14.9" fill={puree} stroke="#899f4d" stroke-width=".9" />
  <path
    d="M-45 0 Q-38 -6 -20 -6 M26 7 Q36 6 40 4"
    fill="none"
    stroke="#c6d880"
    stroke-width="2"
  />
  {#each specks as s, i (s.x)}
    <circle
      cx={s.x}
      cy={s.y}
      r={s.r}
      fill={i % 3 === 0 ? "#697d3d" : "#7f9647"}
      stroke="none"
    />
    {#if seasoned > (i + 0.6) / specks.length}<circle
        cx={-s.x}
        cy={-s.y + 0.4}
        r={s.r * 0.94}
        fill={i % 4 ? "#4b4934" : "#e0e7ac"}
        stroke="none"
      />{/if}
  {/each}
{/snippet}
