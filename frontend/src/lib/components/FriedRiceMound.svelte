<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { mix } from "./ZucchiniKitchen.svelte";

  export { friedMound, bite, grain, morselType };
  const domeGrains = sites(44),
    domeFilling = sites(17);
  type Site = (typeof domeGrains)[number];
  function morselType(i: number) {
    return [
      "chicken",
      "pea",
      "carrot",
      "chilli",
      "pea",
      "scallion",
      "chicken",
      "pea",
      "carrot",
    ][i % 9];
  }
</script>

{#snippet bite(kind: string, cooked: number)}
  {#if kind === "chicken"}
    <path
      d="M-7 0 Q-8 -4 -4 -6 L2 -7 Q7 -7 9 -3 L9 1 Q8 6 2 6 L-4 5Z"
      fill="hsl({mix(8, 34, cooked)} 49% {mix(74, 73, cooked)}%)"
      stroke="hsl({mix(7, 29, cooked)} 34% 45%)"
      stroke-width="1.3"
    />
    <path
      d="M-4 -1 q3 -4 9 -3 M-3 2 l5 -2"
      fill="none"
      stroke={cooked > 0.6 ? "#efcf9d" : "#f3c3b4"}
      stroke-width="1.2"
    />
  {:else if kind === "pea"}
    <circle r="4.8" fill="#78a551" stroke="#49763f" stroke-width="1.15" />
    <path
      d="M-2.7 -.8 q.5 -2 2.4 -2.1"
      fill="none"
      stroke="#b9ce76"
      stroke-width="1.4"
    />
  {:else if kind === "carrot"}
    <path
      d="M-5 -3 l3 -3 7 2 v7 l-4 2 -6 -2Z"
      fill="#e48b36"
      stroke="#ab612f"
      stroke-width="1.15"
    />
    <path d="M-4 -3 l3 -2 5 1 -3 2Z" fill="#f5ac51" stroke="none" />
  {:else}
    <path
      d="M-5 -2 Q-6 -5 -1 -5 L5 -3 Q7 0 4 4 L-3 3Z"
      fill={kind === "chilli" ? "#c3563d" : "#75a265"}
      stroke={kind === "chilli" ? "#944831" : "#527d4d"}
      stroke-width="1.15"
    />
    <ellipse
      cx="-3"
      cy="-.5"
      rx="2.6"
      ry="3.2"
      fill={kind === "chilli" ? "#eaaa73" : "#b6cc94"}
      stroke="none"
    />
  {/if}
{/snippet}

{#snippet grain(s: Site, browned: number)}
  <path
    d="M-3.5 .4 Q-3.9 -1.2 -.3 -2 Q3.8 -2.1 3.8 -.5 Q3.6 1.2 .3 2 Q-2.8 2.4 -3.5 .4Z"
    transform="rotate({s.angle * 1.45})"
    fill="hsl({43 - 10 * browned} {46 + 18 * browned}% {88 -
      20 * browned +
      (s.i % 3) * 2}%)"
    stroke="hsl({41 - 10 * browned} 40% {68 - 15 * browned}%)"
    stroke-width=".65"
  />
{/snippet}

{#snippet friedMound()}
  <path
    d="M-36 3 C-35 -7 -28 -15 -19 -20 Q-4 -28 12 -23 Q32 -18 37 2 Q36 10 5 12 Q-24 13 -36 6Z"
    fill="#d5a160"
    stroke="#9f713e"
    stroke-width="1.7"
  />
  {#each domeGrains as s (s.i)}
    <g transform="translate({31 * s.x} {-5 + 15 * s.y}) scale(.9)"
      >{@render grain(s, 1)}</g
    >
  {/each}
  {#each domeFilling as s (s.i)}
    <g
      transform="translate({30 * s.x} {-5 +
        13.8 * s.y}) rotate({s.angle}) scale(.61)"
      >{@render bite(morselType(s.i), 1)}</g
    >
  {/each}
{/snippet}
