<svelte:options namespace="svg" />

<script module lang="ts">
  import {
    drumstick,
    defs,
  } from "./BakedChickenDrumsticksWithPotatoesFood.svelte";
  import { thigh } from "./PolloEnSalsaFood.svelte";
  import { pepperRibbon } from "./PaprikaCreamPorkStewFood.svelte";
  import { bay, paste, pot } from "./OssobucoFood.svelte";
  import { thyme } from "./DuckBreastWithCherrySauceFood.svelte";
  import { longGrain } from "./CurryRiceWithChickenFood.svelte";
  import { olive } from "./AjiFood.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";
  export {
    defs,
    joint,
    piece,
    foundations,
    wedge,
    arranged,
    riceLayer,
    cookingLiquid,
  };
  export type Kind =
    | "onion"
    | "pepper"
    | "chorizo"
    | "garlic"
    | "tomato"
    | "rice"
    | "paste"
    | "paprika"
    | "bay"
    | "thyme";
  const groups: { kind: Kind; count: number; step: number }[] = [
    { kind: "onion", count: 17, step: 8 },
    { kind: "pepper", count: 14, step: 9 },
    { kind: "chorizo", count: 11, step: 10 },
    { kind: "tomato", count: 8, step: 10 },
    { kind: "garlic", count: 12, step: 10 },
    { kind: "rice", count: 113, step: 11 },
    { kind: "paste", count: 1, step: 12 },
    { kind: "paprika", count: 14, step: 12 },
    { kind: "bay", count: 4, step: 12 },
    { kind: "thyme", count: 15, step: 12 },
  ];
  export const ingredients = groups.flatMap((group, k) =>
    sites(group.count).map((s) => ({
      ...s,
      kind: group.kind,
      step: group.step,
      key: k + "-" + s.i,
      u: s.x * Math.cos(k * 1.6) - s.y * Math.sin(k * 1.6),
      v: s.x * Math.sin(k * 1.6) + s.y * Math.cos(k * 1.6),
      delay: (s.i % 7) * 0.023,
    })),
  );
  export const rice = ingredients.filter((s) => s.kind === "rice");
  const exposedRice = rice.filter((_, i) => i % 6 === 0);
  export const tops = [
    { x: 112, y: 91, a: -18 },
    { x: 168, y: 86, a: 7 },
    { x: 203, y: 97, a: 12 },
    { x: 145, y: 103, a: -9 },
  ];
  export const citrus = [
    [89, 94, -35],
    [135, 82, -12],
    [201, 80, 22],
    [227, 99, 30],
    [175, 108, 10],
    [118, 104, -4],
    [176, 95, -64],
    [151, 77, 5],
  ];
  export const olives = [
    [102, 84],
    [129, 95],
    [148, 89],
    [180, 80],
    [214, 87],
    [218, 106],
    [188, 105],
    [160, 110],
    [132, 109],
    [97, 100],
    [184, 92],
    [233, 93],
  ];
</script>

{#snippet joint(id: string, i: number, brown: number, flip = 0, roast = 0)}
  {#if i % 2 === 0}<g transform="scale(.60)"
      >{@render drumstick(id, 0, brown, flip > 0.5)}</g
    >
  {:else}<g transform="scale(1.05)">{@render thigh(brown, roast, flip)}</g>{/if}
{/snippet}

{#snippet piece(kind: Kind, i: number, soft = 0, coat = 0, cooked = 0)}
  {#if kind === "onion"}
    <path
      d="M-11 0 Q-8 9 2 7 Q10 6 13 -1 Q8 3 2 4 Q-6 6 -11 0Z"
      fill={`hsl(${315 + 16 * soft} ${38 - 14 * soft}% ${55 + 14 * soft}%)`}
      stroke="#935672"
      stroke-width=".9"
    />
    <path
      d="M-8 2 Q1 11 11 1"
      fill="none"
      stroke="#eed5d9"
      stroke-width="1.2"
    />
  {:else if kind === "pepper"}<g transform="scale(.67 {0.72 - 0.13 * soft})"
      >{@render pepperRibbon(i)}</g
    >
  {:else if kind === "chorizo"}
    <ellipse
      rx="8.5"
      ry="6.4"
      fill="#9c3d2c"
      stroke="#693a29"
      stroke-width="1.2"
    /><ellipse
      cy="-1.6"
      rx="8.2"
      ry="6"
      fill="#cb6142"
      stroke="#904230"
      stroke-width="1"
    />
    <path
      d="m-4 -3 2 -1 m3 4 2 -1 m-5 2 1 .5 m4 -6 1 .5"
      stroke="#f1c896"
      stroke-width="1.8"
    />
  {:else if kind === "garlic"}<path
      d="M-7 0 Q-6 -4 -1 -4 Q5 -5 7 -1 Q7 3 0 4 Q-6 4 -7 0Z"
      fill="#f7e7bd"
      stroke="#b59d75"
      stroke-width=".95"
    /><path
      d="M-3 0 q2 -2 5 -1"
      stroke="#d5c098"
      fill="none"
      stroke-width=".85"
    />
  {:else if kind === "tomato"}
    <path
      d="M-9 2 Q-10 -2 -5 -5 Q-2 -8 2 -5 Q7 -7 9 -3 Q9 2 4 4 Q1 7 -2 4 Q-6 7 -9 2Z"
      fill="#953b2b"
      stroke="#673828"
      stroke-width="1.2"
    /><path
      d="m-6 1 4 -4 1 3 4 -3 2 1"
      stroke="#d27949"
      stroke-width="1.1"
      fill="none"
    />
  {:else if kind === "rice"}{@render longGrain(i, cooked, coat)}
  {:else if kind === "bay"}<g transform="scale(.78)">{@render bay()}</g>
  {:else if kind === "thyme"}<g transform="scale(.62)">{@render thyme()}</g>
  {:else if kind === "paste"}<g transform="scale(.62)">{@render paste()}</g>
  {:else}<path
      d="M-2 0 l1 -2 3 .6 1 2 -3 .6Z"
      fill="#b14c2b"
      stroke="none"
    />{/if}
{/snippet}

{#snippet wedge()}
  <path
    d="M-16 -5 Q-4 -6 16 -4 Q13 5 4 8 Q-9 10 -16 -5Z"
    fill="#e6b338"
    stroke="#a77f27"
    stroke-width="1.3"
  />
  <path
    d="M-14 -4 Q-2 -7 15 -4 Q7 5 -2 5 Q-10 5 -14 -4Z"
    fill="#fae388"
    stroke="#fff1b1"
    stroke-width="1.4"
  />
  <path
    d="m0 -4 -8 5 m8 -5 -3 8 m3 -8 6 6 m-6 -6 10 3"
    fill="none"
    stroke="#fff2bd"
    stroke-width="1.2"
  />
{/snippet}

{#snippet foundations(oil: number, fond = 0)}
  {@render pot("#836344")}
  {#if oil > 0}<g transform="translate(160 93) scale({Math.sqrt(oil)})"
      ><ellipse rx="92" ry="22.6" fill="#d5a74a" stroke="none" /><path
        d="M-78 -3 q11 -7 33 -10 m55 27 q26 2 51 -6"
        stroke="#f3d37e"
        stroke-width="2.4"
        fill="none"
      /></g
    >{/if}
  {#if fond > 0}<g opacity={fond} fill="#9a6337" stroke="none"
      >{#each [[100, 85], [130, 99], [176, 80], [197, 103], [207, 90], [157, 91], [115, 93], [155, 107]] as [x, y] (x)}<path
          d="M{x} {y} q3 -3 8 -2 l-1 2 -6 1Z"
        />{/each}</g
    >{/if}
{/snippet}

{#snippet cookingLiquid(fill: number, baked: number)}
  {#if fill > 0}<g
      transform="translate({mix(145, 160, fill)} 93) scale({Math.sqrt(fill)})"
      opacity={fill * (0.85 - 0.72 * baked)}
      ><ellipse
        rx="92"
        ry="22"
        fill="#bd773e"
        stroke="#b77942"
        stroke-width=".75"
      /><path
        d="M-82 0 q13 -6 23 -6 m80 18 q20 0 29 -4 m-52 -24 q10 -1 16 0"
        fill="none"
        stroke="#e9b875"
        stroke-width="1.5"
      /></g
    >{/if}
{/snippet}

{#snippet riceLayer(baked: number, liquid: number, submerged: number)}
  {@render foundations(1, 1)}
  <ellipse
    cx="160"
    cy="93"
    rx="92"
    ry="22"
    fill={baked > 0.5 ? "#cd9856" : "#c99852"}
    stroke="none"
  />
  {#each ingredients as s (s.key)}
    {#if s.kind !== "paste" && s.kind !== "paprika"}
      <g
        transform="translate({160 + 84 * s.u} {93 +
          (18 + 2 * baked) * s.v}) rotate({s.angle}) scale({s.kind === 'rice'
          ? 1
          : 0.86})">{@render piece(s.kind, s.i, 1, 0.65, baked)}</g
      >
    {/if}
  {/each}
  {@render cookingLiquid(liquid, baked)}
  {#if submerged < 1 && liquid > 0}<g opacity={liquid * (1 - submerged)}>
      {#each exposedRice as s (s.key)}<g
          transform="translate({139 + 17 * s.u} {95 +
            5 * s.v -
            3 * (1 - submerged)}) rotate({s.angle})"
          >{@render longGrain(s.i, 0, 0.4)}</g
        >{/each}
    </g>{/if}
{/snippet}

{#snippet arranged(id: string, baked: number)}
  {@render riceLayer(baked, 1, 1)}
  {#each citrus as c (c)}<g
      transform="translate({c[0]} {c[1]}) rotate({c[2]}) scale(.59)"
      >{@render wedge()}</g
    >{/each}
  {#each olives as o, i (o)}<g
      transform="translate({o[0]} {o[1]}) rotate({i * 37}) scale(.52)"
      >{@render olive()}</g
    >{/each}
  {#each tops as j, i (j)}<g
      transform="translate({j.x} {j.y}) rotate({j.a}) scale(.78)"
      >{@render joint(id, i, 1, 1, baked)}</g
    >{/each}
{/snippet}
