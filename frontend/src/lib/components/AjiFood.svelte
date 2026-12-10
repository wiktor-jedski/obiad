<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast from "./ChickenBreast.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import { burner } from "./RisottoTools.svelte";
  import { sites } from "./MejadraKitchen.svelte";

  export {
    pot,
    bubbles,
    meat,
    bone,
    chile,
    cleanedChile,
    chickenStrip,
    aromatic,
    pecan,
    eggFace,
    eggQuarter,
    olive,
    jug,
  };
  const bubbleSites = sites(14);
</script>

<!-- Pot rim is centered at (160,116). -->
{#snippet pot(fill: string, heat = true)}
  {#if heat}<g transform="translate(160 178) scale(1.13 .8)"
      >{@render burner(true)}</g
    >{/if}
  <g transform="translate(160 116) scale(1.34 1.09) translate(-160 -112)"
    ><SoupVessel {fill} /></g
  >
{/snippet}

{#snippet bubbles(t: number, strength = 1)}
  <g fill="none" stroke="#fff2cf" stroke-width="1.6">
    {#each bubbleSites as site (site.i)}
      {@const wave = (t * 3.5 + site.i * 0.37) % 1}
      <ellipse
        cx={160 + 76 * site.x}
        cy={117 + 13 * site.y - 2 * wave}
        rx={1 + 4 * wave}
        ry={0.8 + 1.7 * wave}
        opacity={strength * (1 - wave)}
      />
    {/each}
  </g>
{/snippet}

{#snippet meat(cooked: number)}
  <g transform="scale(.73) translate(-153 -122)">
    {#if cooked < 1}<ChickenBreast />{/if}
    {#if cooked > 0}<g opacity={cooked}><ChickenBreast cooked /></g>{/if}
  </g>
{/snippet}

{#snippet bone()}
  <path
    d="M-24 0q-5 -3 -7 0q-3 4 1 7q-2 4 1 6q4 2 7 -3L19 0q5 3 8 0q2 -2 0 -5q2 -3 -1 -5q-5 -3 -9 4Z"
    fill="#f1e5c4"
    stroke="#9f886c"
    stroke-width="1.6"
  />
{/snippet}

{#snippet chile()}
  <path
    d="M-43 -4q1 -16 19 -15q14 1 32 11q18 9 40 4q-9 13 -27 13q-19 2 -36 -2q-22 -4 -28 -11Z"
    fill="#ed962d"
    stroke="#a65424"
  />
  <path
    d="M-34 -11q8 -8 19 -3q13 4 27 9"
    fill="none"
    stroke="#ffd56e"
    stroke-width="3"
  />
  <path
    d="M-42 -12q-6 -4 -7 -12l-4 1q-1 8 9 17l-2 5l8 -3l3 -4l5 -3l-8 -3Z"
    fill="#758348"
    stroke="#4b6337"
  />
{/snippet}

{#snippet cleanedChile()}
  <path
    d="M-43 -4q4 -15 20 -13q15 1 33 11q18 10 39 2q-14 16 -34 15q-20 1 -40 -4q-13 -2 -18 -11Z"
    fill="#f2a335"
    stroke="#a65c29"
  />
  <path
    d="M-36 -6q5 -8 15 -7q14 2 32 11q14 6 29 2q-18 10 -37 6q-31 -5 -39 -12Z"
    fill="#ffd472"
    stroke="#d58b39"
    stroke-width="1.4"
  />
{/snippet}

{#snippet chickenStrip(coated = false)}
  <path
    d="M-15 2l6 -5l8 -1l9 -4l-3 3l11 -2l-7 6l-12 3l-7 4l2 -3l-10 3Z"
    fill={coated ? "#edc56b" : "#f0d7b4"}
    stroke={coated ? "#b88437" : "#aa8466"}
    stroke-width="1.2"
  />
  <path
    d="M-10 3l11 -5l8 -2"
    fill="none"
    stroke={coated ? "#fff0aa" : "#fff1d5"}
    stroke-width="1.1"
  />
{/snippet}

{#snippet aromatic(kind: number, brown = 0)}
  {#if kind === 0}
    <path
      d="m-4 -2l4 -2l5 2l-1 5l-6 1Z"
      fill="#f1e5b7"
      stroke="#ad9965"
      stroke-width=".95"
    />
    <path
      d="m-4 -2l4 -2l5 2l-1 5l-6 1Z"
      fill="#d5a154"
      stroke="none"
      opacity={brown}
    />
    <path d="m-2 -2l3 1l2 -1" fill="none" stroke="#fff0c4" stroke-width=".85" />
  {:else if kind === 1}
    <path
      d="M-4 -2l5 -1l3 2l-2 4l-5 -1Z"
      fill="#ef9a2c"
      stroke="#ad6429"
      stroke-width="1"
    />
  {:else}
    <path
      d="m-2.7 -.6l2 -2l3 1l-.5 3l-3 .5Z"
      fill="#eee1ab"
      stroke="#ab905a"
      stroke-width=".85"
    />
  {/if}
{/snippet}

{#snippet pecan()}
  <path
    d="M-6 0q-1 -3 2 -4l3 1l3 -2q5 0 4 4l-2 4l-6 1Z"
    fill="#a25d36"
    stroke="#704125"
    stroke-width="1.2"
  />
  <path
    d="M-4 1l3 -2l1 2l3 -3"
    fill="none"
    stroke="#deab71"
    stroke-width="1.2"
  />
{/snippet}

{#snippet eggFace(yolk: boolean)}
  <path
    d="M0 -29C10 -29 23 -10 23 5C23 20 12 27 0 27C-14 27 -23 18 -23 4C-23 -10 -11 -29 0 -29Z"
    fill="#fbf5dc"
    stroke="#ab9f82"
    stroke-width="1.6"
  />
  {#if yolk}<path
      d="M-14 4q0 -13 13 -15q13 -1 16 13q1 14 -11 17q-16 3 -18 -15Z"
      fill="#edb93e"
      stroke="#d29b33"
      stroke-width="1.2"
    />{:else}<path
      d="M-16 -6q3 -11 11 -16"
      stroke="#fffdf5"
      stroke-width="3.4"
      fill="none"
    />{/if}
{/snippet}

{#snippet eggQuarter()}
  <path
    d="M0 -24q12 4 16 24q3 19 -14 24q-9 -6 -11 -16q-2 -14 9 -32Z"
    fill="#fff6df"
    stroke="#ada182"
    stroke-width="1.4"
  />
  <path
    d="M-4 5q0 -11 5 -14q8 5 10 15q1 10 -7 14q-7 -5 -8 -15Z"
    fill="#efbf4a"
    stroke="#d3a137"
    stroke-width="1"
  />
{/snippet}

{#snippet olive()}
  <ellipse
    rx="7.8"
    ry="10"
    fill="#3e3440"
    stroke="#2c2530"
    stroke-width="1.5"
  />
  <ellipse
    cx="1"
    cy="-4.9"
    rx="3.5"
    ry="2.1"
    fill="#251e26"
    stroke="#74606c"
    stroke-width="1"
  />
  <path d="M-4 1q-1 3 1 5" fill="none" stroke="#827180" stroke-width="1.5" />
{/snippet}

<!-- Upright blender jar, detachable from its motor; lip at (-40,-45). -->
{#snippet jug(level: number, blended: number, spin: number)}
  <path
    d="M27 -32q27 -9 24 11l-4 23q-2 11 -20 11l1 -9q9 0 10 -7l4 -20q1 -4 -11 -1Z"
    fill="#aac4c2"
    stroke="#546b6e"
  />
  <path
    d="M-40 -45l69 1l-6 78q-17 8 -43 1l-9 -67Z"
    fill="#c4dada"
    stroke="#647d7f"
  />
  {#if level > 0}
    {@const y = 31 - 54 * level}
    {@const left = -19 - 8 * level}
    <path
      d="M{left} {y}q19 5 45 0L20 31q-17 6 -37 2Z"
      fill="#d8b67e"
      stroke="none"
    />
    <ellipse
      cx={left + 22}
      cy={y}
      rx="22"
      ry="4"
      fill="#e9cf9c"
      stroke="#c29e67"
      stroke-width="1"
    />
    {#if blended < 1}
      {#each [-12, 3, 12, -6, 5] as x, i (x)}
        <g
          transform="translate({x + 4 * Math.sin(spin * 2 + i)} {y +
            (5 + i * 6) * level}) rotate({spin * 8 + i * 23}) scale({level *
            (1 - blended)})"
        >
          <path
            d="m-7 -3l5 -2l8 1l1 5l-3 3l-9 -2Z"
            fill="#f6dfb1"
            stroke="#ae814b"
            stroke-width="1.4"
          />
        </g>
      {/each}
    {/if}
    {#if spin > 0}<path
        d="M-14 {y + 3}q21 8 28 1m-21 7q10 3 18 -1"
        fill="none"
        stroke="#f7e5bf"
        stroke-width="1.8"
        opacity={0.5 + 0.4 * Math.sin(spin)}
      />{/if}
  {/if}
  <path
    d="M-25 -29l5 31M16 -21h6m-7 9h6m-6 9h5m-6 9h6"
    fill="none"
    stroke="#f0f3e7"
    stroke-width="1.7"
  />
  <path d="M-21 34q20 6 44 -1v6q-21 7 -44 1Z" fill="#616c6b" />
{/snippet}
