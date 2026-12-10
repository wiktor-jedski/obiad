<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { kidney } from "./CabbageAndMincedMeatCasseroleFood.svelte";
  import { bite, leaf } from "./StuffedPepperFood.svelte";

  export { peeledGinger, leafDefs, leafPiece, curry, aromatic };
  export const gingerOutline =
    "M-35 -4 Q-34 -12 -24 -11 L-15 -12 Q-17 -21 -11 -25 Q-5 -29 1 -24 Q5 -21 3 -14 L13 -16 Q14 -24 22 -23 Q31 -22 30 -15 Q29 -10 23 -6 Q36 -7 37 2 Q38 10 29 13 L14 13 Q7 18 -4 16 L-12 11 Q-19 15 -26 12 Q-36 10 -35 -4Z";
  const beans = sites(31),
    tomatoes = sites(23),
    pockets = sites(15);
  export const canLip = { tomato: [119, 53], bean: [177, 52] };
</script>

{#snippet peeledGinger()}
  <path d={gingerOutline} fill="#f2d189" stroke="#b08b54" stroke-width="1.7" />
  <path
    d="M-30 -6 q5 -2 9 -1 M-9 -21 q3 -3 6 -1 M9 -10 l7 -3 M22 8 l9 -3 M-9 5 q4 4 9 4"
    fill="none"
    stroke="#fbe4a7"
    stroke-width="2.3"
  />
{/snippet}

{#snippet leafDefs(id: string)}
  <defs>
    <g id="{id}-leaf">{@render leaf()}</g>
    <clipPath id="{id}-half-0"
      ><path d="M-13 -13H1L-.5 -5L2 -3L-.5 -.6L2 1L0 4L1 11H-13Z" /></clipPath
    >
    <clipPath id="{id}-half-1"
      ><path d="M1 -13H14V11H1L0 4L2 1L-.5 -.6L2 -3L-.5 -5Z" /></clipPath
    >
  </defs>
{/snippet}

{#snippet leafPiece(id: string, side: number)}
  <use href="#{id}-leaf" clip-path="url(#{id}-half-{side})" />
{/snippet}

{#snippet aromatic(i: number, coat: number)}
  {#if i % 3 === 0}
    <path
      d="M-3.1 -1.7 L1 -2.4 3.2 -.8 2 2.2 -1.7 2Z"
      fill={`hsl(${45 - 17 * coat} 67% ${86 - 28 * coat}%)`}
      stroke="#ab905c"
      stroke-width=".8"
    />
  {:else if i % 3 === 1}
    <path
      d="M-3.6 -1.3 l3.3 -2 3.9 1.8 -.8 2.5 -4.4 .9Z"
      fill={`hsl(${43 - 19 * coat} 73% ${68 - 20 * coat}%)`}
      stroke="#997741"
      stroke-width=".8"
    />
  {:else}
    <path
      d="M-3 -.5 l5.4 -1.7 .9 2.1 -5.3 2Z"
      fill="#799b51"
      stroke="#526f42"
      stroke-width=".85"
    />
  {/if}
{/snippet}

<!-- Same coordinates and food in both tins' landing sites, through the boil and the final reduction. -->
{#snippet curry(
  tomatoTime: number,
  beanTime: number,
  thick: number,
  boiling: number,
  p: number,
)}
  {@const tomato = ease(tomatoTime, 0.25, 0.81)}
  {@const brine = ease(beanTime, 0.23, 0.81)}
  {@const volume = Math.sqrt(0.72 * tomato + 0.28 * brine)}
  {@const cx = mix(119, 146, tomato)}
  {@const cy = 120 + 3 * thick}
  {#if volume > 0}
    <g
      transform="translate({cx} {cy}) scale({volume *
        (1 - 0.09 * thick)} {volume * (1 - 0.18 * thick)})"
    >
      <path
        d="M-92 0C-93 -15 -45 -29 0 -29C49 -30 91 -17 93 -2C97 14 49 29 0 29C-47 30 -94 17 -92 0Z"
        fill={`hsl(${9 + 6 * brine} ${64 - 5 * brine}% ${44 - 9 * thick}%)`}
        stroke="#a64c32"
        stroke-width="1.5"
      />
      <path
        d="M-83 -3Q-74 -13 -50 -17M64 -14Q79 -10 83 -5M30 19Q55 17 64 13M-40 16Q-30 20 -17 20"
        fill="none"
        stroke="#e9a364"
        stroke-width="1.7"
        opacity={0.83 - 0.51 * thick}
      />
      {#each pockets as s (s.i)}
        <path
          transform="translate({80 * s.x} {22 * s.y}) rotate({s.angle * 0.3})"
          d="M-5 0q1 -3 5 -2l6 1 -1 2q-5 -.7 -10 0Z"
          fill={s.i % 3 ? "#c16a40" : "#da8b51"}
          stroke="none"
          opacity={thick * 0.85}
        />
      {/each}
    </g>
  {/if}
  {#each ["tomato", "bean"] as kind (kind)}
    {@const isBean = kind === "bean"}
    {@const time = isBean ? beanTime : tomatoTime}
    {@const pieces = isBean ? beans : tomatoes}
    {@const lip = isBean ? canLip.bean : canLip.tomato}
    {#each pieces as s (s.i)}
      {@const release = 0.2 + (0.46 * s.i) / (pieces.length - 1)}
      {#if time >= release}
        {@const fall = part(time, release, release + 0.19)}
        {@const spread = ease(time, release + 0.18, release + 0.3)}
        {@const bounce = boiling * Math.sin(p * 43 + s.i * 1.7)}
        {@const x = 146 + (isBean ? s.x : -s.y) * (79 - 8 * thick)}
        {@const y = 120 + (isBean ? s.y : s.x) * (22 - 3 * thick) + 3 * thick}
        <g
          transform="translate({mix(
            lip[0] + s.x * 2,
            mix(lip[0] + s.x * 8, x, spread),
            fall,
          )} {mix(
            lip[1] + 2,
            y + bounce * 1.15,
            fall * fall,
          )}) rotate({s.angle + (1 - fall) * 68 + bounce * 3}) scale({(isBean
            ? 0.98
            : 0.89) *
            (1 - 0.24 * thick * Number(!isBean))} {(isBean ? 0.87 : 0.78) *
            (1 - 0.38 * thick * Number(!isBean))})"
        >
          {#if isBean}{@render kidney()}{:else}{@render bite("tomato")}{/if}
        </g>
      {/if}
    {/each}
  {/each}
{/snippet}
