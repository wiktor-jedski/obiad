<svelte:options namespace="svg" />

<script module lang="ts">
  import { cube } from "./ChickenCouscousFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import PadThaiBite from "./PadThaiBite.svelte";

  export type Kind = "chicken" | "shallot" | "nut" | "green";
  export type Site = ReturnType<typeof sites>[number];
  export const meat = sites(12),
    shallots = sites(18),
    nuts = sites(19),
    greens = sites(12);
  export const ingredients: { kind: Kind; pieces: Site[] }[] = [
    { kind: "shallot", pieces: shallots },
    { kind: "chicken", pieces: meat },
    { kind: "nut", pieces: nuts },
    { kind: "green", pieces: greens },
  ];
  export { morsel };

  // Rotate within the shallow ellipse of the wok. The last chicken cube is at the near rim.
  export function resting(s: Site, kind: Kind, stir: number) {
    const offset =
      kind === "green"
        ? 1.1
        : kind === "shallot"
          ? 2.4
          : kind === "nut"
            ? -1.2
            : 0;
    const a = offset + stir;
    return {
      x: 73 * (s.x * Math.cos(a) - s.y * Math.sin(a)),
      y: 17 * (s.x * Math.sin(a) + s.y * Math.cos(a)) - 2,
    };
  }
</script>

{#snippet morsel(
  kind: Kind,
  i: number,
  cooked: number,
  starch: number,
  soy: number,
)}
  {#if kind === "chicken"}
    {@render cube(cooked, 0.74 * soy)}
    {#if starch > 0 && cooked < 1}
      <g opacity={starch * (1 - cooked)} stroke="none">
        <path
          d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z"
          fill="#fff2d6"
          opacity=".55"
        />
        <path
          d="M-7 -4 l3 -2 1 1 -2 1Z M0 -5 l2 -1 1 1 -2 1Z M4 0 l3 -1 -1 1.7Z M-5 4 l2 -1 1 1 -2 1Z"
          fill="#fff8e6"
        />
      </g>
    {/if}
  {:else if kind === "nut"}
    <g transform="scale(1.34 1.1)"><PadThaiBite kind="peanut" /></g>
  {:else if kind === "green"}
    <g stroke={i % 4 === 0 ? "#889956" : "#406b43"} stroke-width="1.2">
      <path
        d="M-8 -2 Q-6 -4 -4 -3 L7 -3 Q9 -2 8 1 L7 3 -6 3 Q-9 2 -8 -2Z"
        fill={i % 4 === 0 ? "#c1d69b" : i % 4 === 1 ? "#8eb467" : "#61954f"}
      />
      <ellipse cx="-6.2" rx="2.2" ry="3" fill="#c9df9e" /><ellipse
        cx="-6.3"
        rx="1"
        ry="1.55"
        fill="#618454"
        stroke="none"
      />
      <path d="M-2 -1 L5 -1.2" stroke="#c5d994" stroke-width=".9" />
    </g>
  {:else}
    <path
      d="M-14 3 Q-12 -1 -6 -3 Q1 -6 12 -3 Q7 -3 2 -1 Q-6 2 -14 3Z"
      fill={`hsl(${324 + 62 * cooked} ${34 + 10 * cooked}% ${83 - 12 * cooked - 9 * soy}%)`}
      stroke={cooked > 0.55 ? "#a78162" : "#b38792"}
      stroke-width="1.15"
    />
    <path
      d="M-10 1 q8 -4 15 -4"
      stroke="#f3d9b8"
      stroke-width=".85"
      fill="none"
    />
  {/if}
{/snippet}
