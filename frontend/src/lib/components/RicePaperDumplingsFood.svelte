<svelte:options namespace="svg" />

<script module lang="ts">
  import type { Snippet } from "svelte";
  import { bowl, ease } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ring, filling } from "./PorkGyozaFood.svelte";
  import { sesame } from "./SesameCucumberSaladFood.svelte";
  import { mince } from "./CabbageRollFood.svelte";
  import { shreds } from "./CurryRiceWithChickenFood.svelte";
  export {
    ingredient,
    cabbage,
    spoonful,
    sheetDefs,
    sheet,
    foldedSheet,
    dumpling,
    dip,
  };
  export const pile = sites(44);
  const garnish = sites(21);
  const blisters = sites(31);
</script>

{#snippet cabbage(i: number, coarse = false)}
  <g transform="scale({coarse ? 2.45 : 1})"
    ><path
      d={i % 2
        ? "M-4 -1l2 -2 4 .5 2 2 -3.2 2 -4.5 -1Z"
        : "M-4 .2l2 -2.7 4 -.6 1.8 2.4 -2.7 2 -3 .4Z"}
      fill={["#c3d391", "#e3e5b1", "#b2c786", "#d4dda0"][i % 4]}
      stroke="#889d66"
      stroke-width=".65"
    />
    {#if coarse}<path
        d="M-2 .2q2 -2 4 -.8"
        stroke="#f0edc5"
        fill="none"
        stroke-width=".8"
      />{/if}</g
  >
{/snippet}
{#snippet ingredient(kind: number, i: number)}
  {#if kind === 0}{@render cabbage(i)}
  {:else if kind === 1}<g transform="scale(.72)">{@render shreds(i)}</g>
  {:else if kind === 2}<path
      d="M-4 1q2 -3 4 -2l3 -1 -1 2 -4 1Z"
      fill="#e8cb81"
      stroke="#b59b64"
      stroke-width=".65"
    />
  {:else if kind === 3}<path
      d="M-3.8 -.8l2.5 -2.8 4 1 .8 3.4 -3.1 1.5Z"
      fill={i % 2 ? "#9b7958" : "#c3a182"}
      stroke="#76604b"
      stroke-width=".75"
    />
  {:else if kind === 4}<path
      d="m-2.6 -1.5 3.2 -.8 1.8 2.1 -2.8 2 -2.6 -1Z"
      fill="#f5e6bf"
      stroke="#bba780"
      stroke-width=".7"
    />
  {:else if kind === 5}{@render mince(0)}
  {:else}{@render ring(i)}{/if}
{/snippet}
{#snippet spoonful()}
  {@render filling()}
  <path
    d="m-7 -4 4 1.1 2 -1.2m3 6 3.4 -1"
    stroke="#e9a363"
    stroke-width="1.7"
    fill="none"
  />
  <path
    d="m5 -6 3 1 -1 2 -3 -.5Z m-13 6 3 -.9 1 1.6 -3 .7Z"
    fill="#d5d69c"
    stroke="none"
  />
{/snippet}

{#snippet sheetDefs(id: string)}
  <defs>
    <pattern
      id="{id}-weave"
      patternUnits="userSpaceOnUse"
      width="10"
      height="10"
      patternTransform="rotate(32)"
    >
      <path
        d="M0 0h9M0 1v8M2 3h7M3 2v7"
        fill="none"
        stroke="#b9bca1"
        stroke-width=".8"
        opacity=".55"
      />
    </pattern>
    <g id="{id}-skin"
      ><circle
        r="65"
        fill="#faf8e1"
        fill-opacity=".64"
        stroke="#a0aa90"
        stroke-width="1.6"
      /><circle
        r="63.8"
        fill="url(#{id}-weave)"
        stroke="#fffbe9"
        stroke-width="1.3"
      /></g
    >
  </defs>
{/snippet}
{#snippet sheet(id: string)}<use href="#{id}-skin" />{/snippet}

<!-- The four circular segments rotate about their own creases. The side flaps
     carry the already-folded layers, not a second copy of the full circle. -->
{#snippet foldedSheet(id: string, film: string, t: number, load: Snippet)}
  {@const bottom = Math.cos(Math.PI * ease(t, 0.02, 0.28))}
  {@const top = Math.cos(Math.PI * ease(t, 0.29, 0.52))}
  {@const left = Math.cos(Math.PI * ease(t, 0.53, 0.74))}
  {@const right = Math.cos(Math.PI * ease(t, 0.75, 0.98))}
  <defs>
    <clipPath id="{id}-b"
      ><rect x="-67" y="23" width="134" height="44" /></clipPath
    >
    <clipPath id="{id}-t"
      ><rect x="-67" y="-67" width="134" height="44" /></clipPath
    >
    <clipPath id="{id}-waist"
      ><rect x="-67" y="-23" width="134" height="46" /></clipPath
    >
    <clipPath id="{id}-l"
      ><rect x="-67" y="-67" width="44" height="134" /></clipPath
    >
    <clipPath id="{id}-r"
      ><rect x="23" y="-67" width="44" height="134" /></clipPath
    >
    <clipPath id="{id}-mid"
      ><rect x="-23" y="-67" width="46" height="134" /></clipPath
    >
    <g id="{id}-layers">
      <g clip-path="url(#{id}-waist)">{@render sheet(film)}</g>
      {@render load()}
      {#each [23, -23] as axis (axis)}
        {@const factor = axis > 0 ? bottom : top}
        <g
          transform="translate(0 {axis}) scale(1 {factor}) translate(0 {-axis})"
          ><g clip-path="url(#{id}-{axis > 0 ? 'b' : 't'})"
            >{@render sheet(film)}<path
              d="M-60 {axis}h120"
              fill="none"
              stroke="#b2b69a"
              stroke-width={1 - factor}
            /></g
          ></g
        >
      {/each}
    </g>
  </defs>
  <use href="#{id}-layers" clip-path="url(#{id}-mid)" />
  {#each [-23, 23] as axis (axis)}
    {@const factor = axis < 0 ? left : right}
    <g transform="translate({axis} 0) scale({factor} 1) translate({-axis} 0)"
      ><g clip-path="url(#{id}-{axis < 0 ? 'l' : 'r'})"
        ><use href="#{id}-layers" /><path
          d="M{axis} -23v46"
          fill="none"
          stroke="#b5b69d"
          stroke-width={1 - factor}
        /></g
      ></g
    >
  {/each}
{/snippet}

{#snippet dumpling(gold = 0, base = 0, double = false)}
  {@const crust = `hsl(${47 - 13 * gold} ${33 + 38 * gold}% ${85 - 31 * gold}%)`}
  <path
    d="M-23 -17q0 -4 4 -5l36 -1q5 -.5 6 4l1 34q1 7 -5 9l-36 1q-6 -.4 -7 -6Z"
    fill={base > 0.5 ? "#bc792b" : "#c4c6a9"}
    stroke="#878668"
    stroke-width="1.8"
  />
  <path
    d="M-23 -17q0 -5 5 -6l35 -1q6 0 7 6l-.6 31q0 6 -5 8l-35 1q-6 .1 -7 -6Z"
    fill={crust}
    stroke={gold > 0.4 ? "#a16a31" : "#a7a78a"}
    stroke-width="1.5"
  />
  <g opacity={Math.max(0, 0.64 - gold * 0.55)}
    ><g transform="scale(1.09 .95)">{@render spoonful()}</g></g
  >
  <path
    d="M-21 -18q11 13 32 22l10 -20 M-19 18q13 -9 22 -13m-4 -7 18 18"
    fill="none"
    stroke={gold > 0.4 ? "#d4974b" : "#f9f6df"}
    stroke-width="2.1"
  />
  {#if double}<path
      d="M-21 0q16 -12 40 -16M-19 18l38 -12"
      fill="none"
      stroke="#fffbe8"
      stroke-width="2"
    />{/if}
  <g opacity={gold}
    >{#each blisters as s (s.i)}<ellipse
        cx={s.x * 21}
        cy={s.y * 19}
        rx={1.1 + (s.i % 4) * 0.65}
        ry={0.8 + (s.i % 3) * 0.65}
        fill={s.i % 4 ? "#a56129" : "#f3d288"}
        stroke="none"
        transform="rotate({s.angle / 4})"
      />{/each}</g
  >
  <path
    d="M-18 -16l1 -3 12 -.8m10 -.4 5 -.2"
    fill="none"
    stroke="#fff4cb"
    stroke-width="1.7"
  />
{/snippet}
{#snippet dip(level: number, greens: number, seeds: number, stir = 0)}
  {@render bowl()}
  {#if level > 0}<ellipse
      cy={1 - 2 * level}
      rx={62 * Math.sqrt(level)}
      ry={13.7 * Math.sqrt(level)}
      fill="#503327"
      stroke="#825a3b"
      stroke-width="1.4"
    />{/if}
  {#each garnish as s (s.i)}
    {@const r = s.i % 3 === 0 ? greens : seeds}
    {#if r > (s.i + 0.5) / garnish.length}<g
        transform="translate({52 *
          (s.x * Math.cos(stir) - s.y * Math.sin(stir))} {-1 +
          10 * (s.y * Math.cos(stir) + s.x * Math.sin(stir))}) rotate({s.angle +
          stir * 25}) scale(1.25)"
        >{#if s.i % 3 === 0}{@render ring(s.i)}{:else}{@render sesame(
            s.i,
          )}{/if}</g
      >{/if}
  {/each}
{/snippet}
