<svelte:options namespace="svg" />

<script module lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  import { chop } from "./PorkChopsInMustardCreamSauceFood.svelte";
  import { chunk } from "./BrunLapskausNorwegianBeefVegetableStewFood.svelte";
  import { coin } from "./BeefStewFood.svelte";
  import { ring } from "./FishInGreekStyleFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie, mix } from "./ZucchiniKitchen.svelte";
  import { steam } from "./ChickenCouscousTools.svelte";
  export {
    bone,
    pork,
    belly,
    sausage,
    slice,
    leaf,
    veg,
    pea,
    pot,
    simmer,
    peaSurface,
    vegSurface,
    peppered,
    cube,
    flecks,
  };
  export type Meat = "chop" | "belly" | "sausage";
  export const peas = sites(45),
    vegetables = sites(29),
    spices = sites(28),
    meats = sites(18);
  export const stock = "#a7ac6e",
    puree = "#8c9b57";
  const bubbles = sites(13);
</script>

{#snippet bone()}
  <path
    d="M-36 -6 Q-37 -10 -32 -14 Q-29 -17 -25 -18 Q-12 -26 0 -24 L16 -22 Q25 -24 32 -23 Q41 -22 40 -16 Q41 -12 36 -12 L31 -16 Q25 -18 17 -16 Q9 -15 0 -18 Q-12 -22 -23 -15 Q-29 -11 -31 -7 Q-31 -2 -36 -6Z"
    fill="#ecdcc0"
    stroke="#9f8971"
    stroke-width="1.5"
  />
  <path
    d="M-31 -12 Q-20 -24 -2 -21 L12 -19 M31 -20 q4 -1 6 2"
    fill="none"
    stroke="#fff2d6"
    stroke-width="2"
  />
{/snippet}
{#snippet pork(cooked = 1, boneIn = true)}
  {@render chop(1, 0.54 * cooked)}{#if boneIn}{@render bone()}{/if}
{/snippet}
{#snippet belly(cooked = 1)}
  <path
    d="M-45 -8 Q-30 -15 -10 -12 Q9 -8 31 -15 L44 -10 L43 10 Q22 17 4 14 Q-18 10 -36 16 L-46 12Z"
    fill={cooked ? "#c7957b" : "#d18a7c"}
    stroke="#855d4d"
    stroke-width="1.7"
  />
  <path
    d="M-45 -8 L-36 -4 Q-14 -10 4 -6 Q22 -2 44 -10 L43 -3 Q22 5 4 1 Q-16 -3 -36 3 L-45 0Z M-44 5 L-36 8 Q-18 1 4 6 Q23 10 43 2 L43 6 Q24 14 3 10 Q-17 5 -36 13 L-44 10Z"
    fill="#f1d8b8"
    stroke="#bd9b7e"
    stroke-width=".8"
  />
  <path
    d="M-45 -9 Q-32 -17 -10 -15 Q11 -10 31 -18 L44 -11 Q23 -3 5 -6 Q-15 -11 -36 -4Z"
    fill={cooked ? "#bf8e67" : "#e0b29a"}
    stroke="#9b7156"
    stroke-width="1.4"
  />
{/snippet}
{#snippet sausage()}
  <path
    d="M-59 8 l-6 2 3 -6 -3 -2 6 -1 M58 4 l5 4 .5 -6 3 -2 -9 -1"
    fill="#bc785b"
    stroke="#874b38"
    stroke-width="1.3"
  />
  <path
    d="M-60 2 Q-32 -27 13 -23 Q38 -22 57 -9 Q65 -2 58 6 Q52 11 45 6 Q26 -6 3 -5 Q-29 -5 -46 13 Q-54 21 -60 14 Q-64 9 -60 2Z"
    fill="#a9583c"
    stroke="#743e2f"
    stroke-width="1.9"
  />
  <path
    d="M-52 3 Q-33 -15 -9 -17 M-1 -18 Q19 -20 36 -12"
    fill="none"
    stroke="#d58b65"
    stroke-width="3.2"
  />
  <path
    d="m-43 -2 2 4 m3 -9 2 3 m58 -7 -1 4 m26 1 -2 4"
    fill="none"
    stroke="#924c35"
    stroke-width="1.25"
  />
{/snippet}
{#snippet slice(kind: Meat, i: number)}
  {#if kind === "sausage"}
    <path
      d="M-10 -2 Q-10 -7 -3 -9 Q6 -11 10 -4 L11 0 Q11 7 3 9 Q-6 10 -10 4Z"
      fill="#9c543c"
      stroke="#733f2e"
      stroke-width="1.35"
    />
    <ellipse
      rx="10"
      ry="7.6"
      cy="-1.6"
      fill="#d68b71"
      stroke="#a26149"
      stroke-width="1.15"
    />
    <path
      d="m-6 -3 2 -1 m6 2 2 .3 m-5 3 1 -1 m-4 0 1 .5"
      stroke="#f1c8a9"
      stroke-width="1.6"
    />
  {:else if kind === "belly"}
    <path
      d="M-4 -14 l7 1 2 5 -1 20 -7 2 -2 -4Z"
      fill="#c69578"
      stroke="#91694f"
      stroke-width="1.15"
    />
    <path
      d="m-3 -10 4 1 -1 11 .8 10 -3 .4 -.8 -11Z"
      fill="#f1dcc0"
      stroke="none"
    />
    <path d="m-4 -13 7 -.4 2 3 -7 1Z" fill="#b78261" stroke="none" />
  {:else}
    <path
      d="M-4 -14 Q0 -19 4 -15 Q2 -7 5 -1 Q7 7 3 16 L-2 17 Q0 8 -3 1 Q-6 -7 -4 -14Z"
      fill="#ddba99"
      stroke="#a77d60"
      stroke-width="1.25"
    />
    <path d="M-1 -12 q-2 6 .3 10 t2 13" stroke="#f1d4b8" stroke-width="1.5" />
  {/if}
{/snippet}
{#snippet leaf(i: number)}
  <path
    d="M-5 3 l1 -4 -3 -1 3 -2 -.4 -3 4 1 2 -3 1 4 4 -.6 -1.6 3 2 1 -4 2Z"
    fill={i % 2 ? "#68934c" : "#508244"}
    stroke="#42643b"
    stroke-width=".9"
  />
  <path d="m-4 3 5 -5" stroke="#a4bc79" stroke-width=".8" />
{/snippet}
{#snippet veg(i: number)}
  {#if i % 6 === 0}
    <path
      d="M-10 -3 l4 -4 q6 5 12 0 l3 5 q-9 12 -19 2Z"
      fill="#a9bf7c"
      stroke="#788b53"
      stroke-width="1.3"
    /><path
      d="M-8 -3 q6 8 15 0"
      fill="none"
      stroke="#d9dfaa"
      stroke-width="2.3"
    />
  {:else if i % 6 === 1}{@render coin()}
  {:else if i % 6 === 2}{@render chunk("potato", i)}
  {:else if i % 6 === 3}<g transform="scale(1.55)">{@render onionDie()}</g>
  {:else if i % 6 === 4}{@render ring()}
  {:else}{@render chunk("celeriac", i)}{/if}
{/snippet}
{#snippet pea(i: number)}
  <path
    d="M-3.6 .8 Q-3.6 -2.7 -.8 -3 Q2.3 -3.2 3.5 -.5 Q4 1.5 2 2.7 Q-.4 3.9 -2.6 2.5Z"
    fill={["#9ba954", "#bdbe65", "#a6b260", "#a7a851"][i % 4]}
    stroke="#788449"
    stroke-width=".8"
  /><path
    d="M-2 -.7 q1 -1.6 3 -.9"
    stroke="#dde09a"
    stroke-width=".9"
    fill="none"
  />
{/snippet}
{#snippet cube()}
  <path
    d="M-8 -5 l8 -3 8 3 -.4 10 -8 4 -7.6 -4Z"
    fill="#ab9660"
    stroke="#776342"
    stroke-width="1.15"
  /><path
    d="M-8 -5 l8 -3 8 3 -8 3Z"
    fill="#d8c283"
    stroke="#9c864f"
    stroke-width="1"
  /><path
    d="M0 -2 v11 m3 -8 1 -.5 m-9 1 1 1"
    stroke="#8f7950"
    stroke-width="1.1"
  />
{/snippet}
{#snippet pot(heat: number, color: string)}
  {#if heat >= 0}{@render burner(160, 172, heat)}{/if}<SoupVessel
    fill={color}
  />
{/snippet}
{#snippet flecks(strength: number)}
  <g opacity={strength} stroke="none"
    >{#each peas as s (s.i)}<ellipse
        cx={160 + 55 * s.x}
        cy={112 + 12 * s.y}
        rx={1.6 + (s.i % 3) * 0.35}
        ry=".82"
        fill={s.i % 3 ? "#aab36d" : "#78884e"}
      />{/each}</g
  >
{/snippet}
{#snippet peaSurface(soft: number, swirl = 0)}
  <g opacity={1 - 0.58 * soft}
    >{#each peas as s (s.i)}<g
        transform="translate({160 +
          53 * (s.x * Math.cos(swirl) - s.y * Math.sin(swirl))} {112 +
          12 *
            (s.y * Math.cos(swirl) +
              s.x * Math.sin(swirl))}) rotate({s.angle}) scale({0.94 -
          0.36 * soft} {0.7 - 0.23 * soft})">{@render pea(s.i)}</g
      >{/each}</g
  >
{/snippet}
{#snippet vegSurface(soft: number, blend = 0, angle = 0)}
  {#if blend < 1}{#each vegetables as s (s.i)}<g
        transform="translate({160 +
          52 *
            (1 - 0.65 * blend) *
            (s.x * Math.cos(angle) - s.y * Math.sin(angle))} {112 +
          11 *
            (1 - 0.65 * blend) *
            (s.y * Math.cos(angle) + s.x * Math.sin(angle))}) rotate({s.angle *
          0.72 +
          22 * blend}) scale({(0.42 - 0.07 * soft) * (1 - blend)} {(0.39 -
          0.08 * soft) *
          (1 - blend)})">{@render veg(s.i)}</g
      >{/each}{/if}
{/snippet}
{#snippet peppered(amount: number)}
  {#each spices as s (s.i)}{#if amount > (s.i + 0.25) / spices.length}<ellipse
        cx={160 + 46 * s.x}
        cy={112 + 10 * s.y}
        rx="1.25"
        ry=".87"
        fill={s.i % 2 ? "#4c5136" : "#e3dda8"}
        stroke="none"
      />{/if}{/each}
{/snippet}
{#snippet simmer(t: number, intensity: number)}
  {#if intensity > 0}
    {#each bubbles as s (s.i)}
      {@const f = (t * 4 + s.i * 0.392) % 1}
      {#if s.i < 2 + 11 * intensity}<ellipse
          cx={160 + 52 * s.x}
          cy={112 + 11 * s.y - 1.8 * f}
          rx={(1 + 2.7 * f) * mix(0.65, 1, intensity)}
          ry={(0.7 + 1.6 * f) * mix(0.65, 1, intensity)}
          fill="none"
          stroke="#f5ebc7"
          stroke-width="1.4"
          opacity={Math.sin(Math.PI * f) * 0.9}
        />{/if}
    {/each}
    <g opacity={0.32 + 0.52 * intensity}>{@render steam(155, 89, t)}</g>
  {/if}
{/snippet}
