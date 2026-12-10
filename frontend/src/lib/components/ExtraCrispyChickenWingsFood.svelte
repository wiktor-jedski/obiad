<svelte:options namespace="svg" />

<script module lang="ts">
  import { defs as poultryDefs, portion } from "./BrownStewChickenFood.svelte";
  import { towel } from "./RatatouilleFood.svelte";
  import { tongs } from "./TongsAndShaker.svelte";
  import { part } from "./ZucchiniKitchen.svelte";

  export { definitions, wing, paper, grip };
  // The three portions keep their identity from the seasoning bowl to the platter.
  export const wings = [
    {
      a: -12,
      bx: -33,
      by: -3,
      fx: -35,
      fy: -4,
      rx: -48,
      ry: -4,
      px: -35,
      py: 6,
      tx: -22,
      ty: -8,
    },
    {
      a: 10,
      bx: 31,
      by: -4,
      fx: 32,
      fy: -4,
      rx: 46,
      ry: -3,
      px: 34,
      py: 7,
      tx: 22,
      ty: -10,
    },
    {
      a: -3,
      bx: 0,
      by: 6,
      fx: 0,
      fy: 12,
      rx: 1,
      ry: 9,
      px: 1,
      py: 22,
      tx: 1,
      ty: 15,
    },
  ];
  const folds = "M-23 -2 q3 -6 8 -6 m1 12 q5 -2 8 -7 m7 5 q4 2 7 -2 l8 -7";
</script>

{#snippet definitions(id: string)}
  {@render poultryDefs(id)}
  <defs>
    <g id="{id}-wing">{@render portion(id, 0)}</g>
    <mask
      id="{id}-skin"
      maskUnits="userSpaceOnUse"
      x="-28"
      y="-15"
      width="53"
      height="30"
      style="mask-type:alpha"
    >
      <use href="#{id}-wing" />
    </mask>
    <linearGradient id="{id}-flour" x2=".17" y2="1"
      ><stop stop-color="#fff8e6" /><stop
        offset=".50"
        stop-color="#e9ddc4"
      /><stop offset="1" stop-color="#ad9674" /></linearGradient
    >
    <linearGradient id="{id}-first" x2=".21" y2="1"
      ><stop stop-color="#f3d9a1" /><stop
        offset=".52"
        stop-color="#deb47a"
      /><stop offset="1" stop-color="#b78851" /></linearGradient
    >
    <linearGradient id="{id}-crisp" x2=".21" y2="1"
      ><stop stop-color="#ecc373" /><stop
        offset=".42"
        stop-color="#dd9b42"
      /><stop offset=".72" stop-color="#bf782b" /><stop
        offset="1"
        stop-color="#975528"
      /></linearGradient
    >
    <pattern
      id="{id}-pepper"
      patternUnits="userSpaceOnUse"
      width="9"
      height="6"
      patternTransform="rotate(-8)"
      ><path
        d="m1 1 1.4 -.3 .5 1 -1.5 .4Z M6 4l1 -.4 -.1 .9Z"
        fill="#524636"
        stroke="none"
      /></pattern
    >
    <pattern
      id="{id}-grain"
      patternUnits="userSpaceOnUse"
      width="9"
      height="7"
      patternTransform="rotate(-13)"
      ><path
        d="m0 3 2 -1.4 2.2 .7 M6 5.7l1.6 -1.1"
        stroke="#fff0c8"
        stroke-width="1.25"
        fill="none"
      /><path
        d="m2 5 1.1 -.7 m3 -3.2 1.3 .4"
        stroke="#986d48"
        stroke-width="1.2"
      /></pattern
    >
  </defs>
{/snippet}

{#snippet wing(id: string, season = 0, flour = 0, set = 0, light = 0, gold = 0)}
  {#if flour > 0}
    <g
      transform="translate(.4 1) scale(1.045 1.09)"
      mask="url(#{id}-skin)"
      opacity={flour}
    >
      <rect
        x="-28"
        y="-15"
        width="53"
        height="30"
        fill={light > 0.5 ? "#805a35" : "#897251"}
        stroke="none"
      />
    </g>
  {/if}
  <use href="#{id}-wing" />
  {#if season > 0 || flour > 0}
    <g mask="url(#{id}-skin)" stroke="none">
      {#if season > 0}<rect
          x="-28"
          y="-15"
          width="53"
          height="30"
          fill="#d5a036"
          opacity={0.49 * part(season, 0.51, 0.95)}
        /><rect
          x="-28"
          y="-15"
          width="53"
          height="30"
          fill="url(#{id}-pepper)"
          opacity={Math.min(1, season * 3)}
        />{/if}
      {#if flour > 0}
        <rect
          x="-28"
          y="-15"
          width="53"
          height="30"
          fill="url(#{id}-flour)"
          opacity={flour}
        />
        <path
          d="M-24 0q1 -6 7 -8l7 -1 -4 5 -6 2Z M-5 2l6 -4 3 3 -6 2Z"
          fill="#cead7c"
          opacity={flour * set * 0.55}
        />
        {#if light > 0}<rect
            x="-28"
            y="-15"
            width="53"
            height="30"
            fill="url(#{id}-first)"
            opacity={light}
          />{/if}
        {#if gold > 0}<rect
            x="-28"
            y="-15"
            width="53"
            height="30"
            fill="url(#{id}-crisp)"
            opacity={gold}
          />{/if}
        <rect
          x="-28"
          y="-15"
          width="53"
          height="30"
          fill="url(#{id}-grain)"
          opacity={flour * (0.4 + 0.21 * set + 0.25 * gold)}
        />
        <path
          d={folds}
          fill="none"
          stroke={gold > 0.55 ? "#925627" : light > 0.5 ? "#b68c5c" : "#bdab8f"}
          stroke-width="1.35"
          opacity={0.9 * flour}
        />
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet paper(wet = 0)}
  {@render towel(wet)}
  <path
    d="M-36 -14 l3 2 -2 2 m10 -4 3 2 -2 2 m10 -4 3 2 -2 2 m10 -4 3 2 -2 2 m10 -4 3 2 -2 2 M-28 4l3 2 -2 2 m10 -4 3 2 -2 2 m10 -4 3 2 -2 2 m10 -4 3 2 -2 2"
    fill="none"
    stroke="#d5cdb8"
    stroke-width="1"
  />
{/snippet}

{#snippet grip(x: number, y: number, closed: number, size = 0.72)}
  <g
    transform="translate({x + 7} {y - 2 - 12 * (1 - closed)}) scale({size})"
    opacity={Math.min(1, 4 * closed)}>{@render tongs(1 - closed)}</g
  >
{/snippet}
