<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { jug } from "./AjiFood.svelte";
  import { kernel } from "./PorotosGranadosChileanBeanStewFood.svelte";
  import { potatoCube } from "./PaprikaCreamPorkStewFood.svelte";
  import { chopped } from "./ChickenCouscousFood.svelte";
  import { ring } from "./PotatoSaladFood.svelte";
  import { bowl, ease, mix } from "./ZucchiniKitchen.svelte";
  import KitchenLadle from "./KitchenLadle.svelte";
  export { morsel, stockCube, chunky, smooth, pitcher, bowlful, ladle };
  export const water = "#acced1",
    broth = "#d8b565",
    puree = "#e7bb55",
    cream = "#fff4db",
    creamy = "#f1d483";
  const ingredient = (
    i: number,
  ): "corn" | "potato" | "scallion" | "garlic" | "cilantro" =>
    i < 31
      ? "corn"
      : i < 40
        ? "potato"
        : i < 45
          ? "scallion"
          : i < 49
            ? "garlic"
            : "cilantro";
  export const pieces = sites(53).map((s) => ({ ...s, kind: ingredient(s.i) }));
  const inJug = pieces.slice(22, 45);
  export type Piece = (typeof pieces)[number];
  const specks = sites(36);
  export const potatoes = sites(16);
</script>

{#snippet morsel(s: Piece)}
  {#if s.kind === "corn"}{@render kernel(s.i)}
  {:else if s.kind === "potato"}<g transform="scale(.41)"
      >{@render potatoCube(1)}</g
    >
  {:else if s.kind === "scallion"}<g transform="scale(.84)"
      >{@render ring(1 + (s.i % 2))}</g
    >
  {:else if s.kind === "garlic"}<path
      d="M-2.6 -.8 l2 -1.6 3.2 .6 .3 2.4 -3.5 .9Z"
      fill="#ffebbf"
      stroke="#b99c6e"
      stroke-width=".8"
    />
  {:else}<g transform="scale(.8)">{@render chopped()}</g>{/if}
{/snippet}

{#snippet stockCube()}
  <path
    d="M-6.8 -4 L-.4 -7.3 7 -4.4 6.7 4.4 .3 7 -6.8 4Z"
    fill="#ac823e"
    stroke="#775635"
    stroke-width="1.1"
  />
  <path
    d="M-6.8 -4 -.4 -7.3 7 -4.4 .3 -.9Z"
    fill="#d3ae5e"
    stroke="#927240"
    stroke-width=".8"
  />
  <path
    d="M.3 -.8 V6 M-4 -1.5 l1.2 .5 m6 2 1 -1 m-5 -5 .9 -.4"
    stroke="#785c36"
    stroke-width=".95"
    fill="none"
  />
{/snippet}

<!-- Pot rim centred at the origin. Level reveals only the bottom of the ellipse when nearly empty. -->
{#snippet chunky(
  id: string,
  level: number,
  tint: number,
  simmer: number,
  t: number,
  solids = true,
  cubes = 0,
)}
  <clipPath id="{id}-broth"><ellipse rx="60" ry="15" /></clipPath>
  {#if level > 0}<g clip-path="url(#{id}-broth)"
      ><g transform="translate(0 {29 * (1 - level)})">
        <ellipse rx="60" ry="15" fill={water} stroke="none" /><ellipse
          rx="60"
          ry="15"
          fill={broth}
          opacity={tint}
          stroke="none"
        />
        {#if solids}
          {#each pieces as s (s.i)}<g
              transform="translate({54 * s.x +
                1.8 * simmer * Math.sin(t * 21 + s.i)} {11.6 * s.y +
                simmer * Math.sin(t * 19 + s.i)}) rotate({s.angle}) scale(.83)"
              >{@render morsel(s)}</g
            >{/each}
          {#each [-13, 26] as x, i (x)}<g
              transform="translate({x} {-4 + 7 * i}) rotate({14 * i -
                6}) scale({cubes})">{@render stockCube()}</g
            >{/each}
          <ellipse rx="60" ry="15" fill={broth} opacity=".17" stroke="none" />
          {#each specks as s (s.i)}<ellipse
              cx={56 * s.x}
              cy={12 * s.y}
              rx=".75"
              ry=".44"
              fill="#64523a"
              opacity=".74"
              stroke="none"
            />{/each}
        {/if}
        <path
          d="M-48 -3 q6 -3 13 -4 m51 17 q13 -.3 23 -4"
          stroke="#fff0c1"
          fill="none"
          stroke-width="1.4"
          opacity=".73"
        />
      </g></g
    >{/if}
{/snippet}

{#snippet smooth(id: string, level: number, milk: number, motion = 0)}
  <clipPath id="{id}-smooth"><ellipse rx="60" ry="15" /></clipPath>
  {#if level > 0}<g clip-path="url(#{id}-smooth)"
      ><g transform="translate(0 {29.8 * (1 - level)})">
        <ellipse rx="60" ry="15" fill={puree} stroke="none" /><ellipse
          rx="60"
          ry="15"
          fill={creamy}
          opacity={milk}
          stroke="none"
        />
        {#each specks as s (s.i)}<ellipse
            cx={57 * s.x + motion * 1.3 * Math.sin(s.i)}
            cy={12 * s.y}
            rx={0.55 + (s.i % 3) * 0.22}
            ry=".52"
            fill={s.i % 4 ? "#b9994d" : "#78854b"}
            stroke="none"
            opacity=".68"
          />{/each}
        <path
          d="M-48 -3 q8 -4 19 -4 m43 17 q16 -1 26 -6 M-23 4 q7 1 11 .5"
          stroke={milk > 0.5 ? "#fff1c1" : "#ffe49c"}
          fill="none"
          stroke-width="1.7"
        />
      </g></g
    >{/if}
{/snippet}

<!-- Reuse the heatproof blender jug shell. Keep its free liquid surface horizontal as the jug tips. -->
{#snippet pitcher(
  id: string,
  level: number,
  blended: number,
  spin: number,
  angle = 0,
  plainWater = false,
)}
  {@const slope = -Math.tan((angle * Math.PI) / 180)}
  {@const h = Math.max(32 - 76 * level, -44 + 39 * slope)}
  {@render jug(0, 0, 0)}
  <clipPath id="{id}-glass"
    ><path d="M-37 -42 L27 -42 L21 31 Q5 37 -17 32 L-27 -31Z" /></clipPath
  >
  {#if level > 0}<g clip-path="url(#{id}-glass)">
      <path
        d="M-42 {h - 42 * slope} L32 {h + 32 * slope} V180 H-42Z"
        fill={plainWater ? water : broth}
        stroke="none"
      />
      {#if !plainWater}<path
          d="M-42 {h - 42 * slope} L32 {h + 32 * slope} V180 H-42Z"
          fill={puree}
          opacity={blended}
          stroke="none"
        />{/if}
      <path
        d="M-41 {h - 41 * slope} L32 {h + 32 * slope}"
        stroke={plainWater ? "#e4f2ee" : "#ffe39b"}
        stroke-width="2.3"
      />
      {#if !plainWater && blended < 1}
        {#each inJug as s (s.i)}
          <g
            transform="translate({s.x * 15 * Math.cos(spin * 0.18) +
              2 * Math.sin(spin + s.i)} {mix(
              31,
              h + 3,
              (s.y + 1) / 2,
            )}) rotate({s.angle + spin * 9}) scale({0.68 *
              (1 - blended) *
              ease(level, 0, 0.13)})">{@render morsel(s)}</g
          >
        {/each}
      {/if}
      {#if spin > 0}<path
          d="M-13 {h + 4} q8 5 25 -.8 m-20 6 q7 3 12 -.3"
          fill="none"
          stroke="#fff1b7"
          stroke-width="1.5"
          opacity={0.5 + 0.32 * Math.sin(spin)}
        />{/if}
    </g>{/if}
  <path
    d="M-22 -15 l3.6 31 M16 -20 h6 m-6 10 h5 m-5 10 h4.8 m-6 10 h5.2"
    fill="none"
    stroke="#eff2dd"
    stroke-width="1.4"
  />
{/snippet}

{#snippet bowlful(id: string, level: number, milk: number)}
  {@render bowl()}<g transform="scale(1.05 .89)"
    >{@render smooth(id, level, milk)}</g
  >
{/snippet}
{#snippet ladle(
  x: number,
  y: number,
  angle: number,
  full: number,
  scale: number,
  color: string,
)}
  <g
    transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(11 1)"
    ><KitchenLadle {full} liquid={color} /></g
  >
{/snippet}
