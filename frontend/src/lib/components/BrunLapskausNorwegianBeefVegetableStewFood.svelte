<svelte:options namespace="svg" />

<script module lang="ts">
  import { root, die } from "./BeefBourguignonFood.svelte";
  import { potato } from "./PierogiFood.svelte";
  import { carrot, carrotOutline } from "./BeefStewFood.svelte";
  import { ring } from "./FlamicheFood.svelte";
  export type Root = "swede" | "celeriac" | "potato" | "carrot" | "parsleyRoot";
  export { whole, chunk };
  const swedeOutline =
    "M-42 -9 C-41 -25 -21 -34 -3 -32 Q9 -35 24 -29 C43 -23 48 -6 41 9 Q34 24 11 31 L4 38 L0 33 C-21 31 -43 15 -42 -9Z";
  const parsleyRootOutline =
    "M0 2 Q11 -.5 19 -3 Q47 -11 73 -15 Q103 -20 124 -16 Q138 -16 140 -4 Q143 11 132 15 Q114 20 86 13 Q60 7 28 6 Q7 6 0 2Z";
  const faces = {
    swede: ["#ffe39a", "#e6b963", "#b68e49"],
    potato: ["#fae2ad", "#e6c387", "#b29464"],
    carrot: ["#ffbd6a", "#eb8a40", "#b56934"],
    parsleyRoot: ["#fff0c8", "#e5d6a5", "#b8a47a"],
  };
</script>

{#snippet whole(kind: Root, skin: boolean)}
  {#if kind === "celeriac"}{@render root(skin)}
  {:else if kind === "potato"}{@render potato(skin)}
  {:else if kind === "swede"}
    <path
      d={swedeOutline}
      fill={skin ? "#cfaf64" : "#f5d487"}
      stroke={skin ? "#92714b" : "#c3a061"}
      stroke-width="1.7"
    />
    {#if skin}
      <path
        d="M-42 -9 C-41 -25 -21 -34 -3 -32 Q9 -35 24 -29 Q42 -23 44 -6 Q31 -15 20 -7 Q7 -1 -4 -9 Q-14 -15 -25 -8 Q-34 -4 -42 -9Z"
        fill="#99727f"
        stroke="none"
      />
      <ellipse
        cx="0"
        cy="-29"
        rx="8"
        ry="3.5"
        fill="#bdb083"
        stroke="#796d50"
        stroke-width="1.5"
      />
      <path
        d="M-29 -17 q7 -7 18 -7 M-32 4 l4 4 m4 6 4 2 M15 23 l5 -2 m7 -8 3 -3"
        stroke="#c69d74"
        fill="none"
        stroke-width="2"
      />
    {:else}<path
        d="M-34 -9 q4 -12 15 -16 M15 23 q12 -4 17 -13"
        fill="none"
        stroke="#ffe7a7"
        stroke-width="3"
      />{/if}
  {:else if kind === "carrot" && !skin}{@render carrot()}
  {:else}
    <path
      d={kind === "carrot" ? carrotOutline : parsleyRootOutline}
      fill={kind === "carrot" ? "#d78542" : skin ? "#d2bc93" : "#f3e5bf"}
      stroke={kind === "carrot" ? "#9c5e37" : "#a99470"}
      stroke-width="1.65"
    />
    <ellipse
      cx="132"
      rx="6"
      ry="12"
      fill={kind === "carrot" ? "#c8803d" : skin ? "#baa57d" : "#e7d6aa"}
      stroke={kind === "carrot" ? "#985d35" : "#b09a75"}
      stroke-width="1.3"
    />
    <ellipse
      cx="133"
      rx="2.5"
      ry="6"
      fill={skin ? "#958557" : "#d6c494"}
      stroke="none"
    />
    <path
      d="M25 1 q22 -6 44 -9 m9 -2 17 -2"
      fill="none"
      stroke={kind === "carrot" ? "#efab65" : skin ? "#e7d5ae" : "#fff1cf"}
      stroke-width="2"
    />
    {#if skin}<path
        d="m45 -6 2 4 m9 4 3 3 m18 -20 3 7 m12 6 2 5 m11 -22 3 7 m11 7 2 4"
        fill="none"
        stroke={kind === "carrot" ? "#ae6738" : "#af9973"}
        stroke-width="1.7"
      />{/if}
  {/if}
{/snippet}

{#snippet chunk(kind: Root | "leek", n: number, cooked = 0)}
  {#if kind === "leek"}{@render ring(n, cooked)}
  {:else if kind === "celeriac"}{@render die(0, cooked)}
  {:else}
    {@const face = faces[kind]}
    <g stroke={face[2]} stroke-width="1.25" stroke-linejoin="round">
      <path d="M-10 -5 l10 -5 11 4 -.6 11 -10 6 -10 -5Z" fill={face[1]} />
      <path d="M-10 -5 l10 -5 11 4 -10 5Z" fill={face[0]} /><path
        d="M1 -1 .4 10"
        fill="none"
      />
      {#if kind === "carrot" || kind === "parsleyRoot"}<path
          d="m-5 -4 5 -2 4 1"
          stroke={face[1]}
          stroke-width="1.5"
          fill="none"
        />{/if}
    </g>
  {/if}
{/snippet}
