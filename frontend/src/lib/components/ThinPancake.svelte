<svelte:options namespace="svg" />

<script module lang="ts">
  // Irregular blisters, small pores and toasted islands follow the surface through a turn or fold.
  const pores = Array.from({ length: 37 }, (_, i) => {
    const r = Math.sqrt((i + 0.4) / 37),
      a = i * 2.4;
    return {
      x: 81 * r * Math.cos(a),
      y: 23 * r * Math.sin(a),
      r: 0.7 + (i % 4) * 0.28,
    };
  });
</script>

<script lang="ts">
  let {
    brown = 0.75,
    turmeric = false,
    half = "whole",
    crisp = 0,
  }: {
    brown?: number;
    turmeric?: boolean;
    half?: "whole" | "back" | "front";
    crisp?: number;
  } = $props();
  const id = $props.id();
  const rim = $derived(
    `M-87 ${1 - 4 * crisp} Q-90 -6 -76 -11 C-67 -18 -46 -24 -31 -24 Q-10 -30 11 -26 C33 -27 54 -21 66 -16 Q81 -13 86 -5 Q93 ${2 - 4 * crisp} 81 9 C71 19 51 24 32 24 Q10 29 -12 26 C-36 28 -54 21 -70 17 Q-83 13 -87 ${1 - 4 * crisp}Z`,
  );
</script>

{#if half !== "whole"}
  <clipPath {id}
    ><rect
      x="-93"
      y={half === "back" ? -42 : 0}
      width="186"
      height="42"
    /></clipPath
  >
{/if}
<g
  clip-path={half === "whole" ? undefined : `url(#${id})`}
  stroke-linejoin="round"
  stroke-linecap="round"
>
  <path
    d={rim}
    transform="translate(0 1.6)"
    fill={turmeric ? "#ae732e" : "#bd8853"}
    stroke="#805a36"
    stroke-width="1.3"
  />
  <path
    d={rim}
    fill={turmeric
      ? `hsl(${49 - 7 * brown} 87% ${67 - 9 * brown}%)`
      : `hsl(${44 - 6 * brown} 66% ${79 - 7 * brown}%)`}
    stroke={turmeric ? "#b68938" : "#bd975d"}
    stroke-width="1.4"
  />
  <g
    fill="none"
    stroke={turmeric ? "#ffeb91" : "#fff1be"}
    stroke-width="1.5"
    opacity={0.75 - 0.25 * brown}
  >
    <path
      d="M-79 -4 Q-65 -17 -41 -19 M-16 -23 q12 -2 22 -1 M79 3 q-2 6 -12 10"
    />
  </g>
  <g opacity={brown} fill={turmeric ? "#bd772b" : "#bd864f"} stroke="none">
    <path
      d="M-61 -3 q4 -4 9 -3 l5 2 -3 2 -6 -1 -4 2z M-35 12 q5 -2 9 0 t9 0 l-4 3 -8 -1 -5 1z M23 -11 q2 -4 7 -3 l4 2 -4 1 -3 -.5z M40 9 q3 -3 10 -3 l4 1 -2 2 -5 -.2 -4 1.6z M-8 -8 q4 -4 8 -2 l3 2 -5 1z"
    />
    <path
      d="M-71 7 q9 10 29 13 M12 24 q16 -1 25 -3 M49 -18 q12 3 19 7"
      fill="none"
      stroke="#ae8144"
      stroke-width="1.4"
    />
  </g>
  {#each pores as p (p)}<ellipse
      cx={p.x}
      cy={p.y}
      rx={p.r * 1.5}
      ry={p.r * 0.61}
      fill={turmeric ? "#ad702f" : "#aa7b47"}
      opacity={0.14 + 0.6 * brown}
      stroke="none"
    />{/each}
  {#if crisp > 0}
    <path
      d="M-87 {1 - 4 * crisp} q5 4 14 4 l-7 -1z M70 9 q9 -4 16 -9 l-3 6 -10 6z"
      fill="#d59232"
      stroke="#9f672b"
      stroke-width="1.1"
      opacity={crisp}
    />
  {/if}
</g>
