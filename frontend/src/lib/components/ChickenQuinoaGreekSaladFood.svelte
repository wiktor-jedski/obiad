<svelte:options namespace="svg" />

<script module lang="ts">
  import ChickenBreast from "./ChickenBreast.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  import { softButter } from "./PaprikaCreamPorkStewFood.svelte";
  import { salt } from "./RatatouilleFood.svelte";
  import { part, mix } from "./ZucchiniKitchen.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  export {
    definitions,
    fillet,
    seasonedButter,
    butterSpot,
    juices,
    sprinkle,
    lemonRind,
    zest,
  };
  export const grain = sites(65);
  export const crumbs = Array.from({ length: 44 }, (_, i) => ({
    i,
    x: Math.cos(i * 2.4) * Math.sqrt(i / 44) * 57,
    y: Math.sin(i * 2.4) * Math.sqrt(i / 44) * 10 - 3,
  }));
  export const fillets = [0, 1, 2, 3];
  export const griddleSpots = [
    [110, 99, -13],
    [174, 100, -13],
    [105, 126, -12],
    [176, 127, -11],
  ];
  export const restSpots = [
    [-26, -11, -11],
    [29, -10, -14],
    [-30, 8, -11],
    [27, 10, -10],
  ];
  export const saladSpots = [
    [-32, -13, -23],
    [24, -15, -24],
    [-27, 9, -25],
    [32, 8, -24],
  ];
  const flecks = sites(15);
</script>

{#snippet definitions(id: string)}
  <defs>
    <g id="{id}-grain">{@render bite("quinoa")}</g>
    <g id="{id}-raw"><ChickenBreast /></g>
    <g id="{id}-cooked"><ChickenBreast cooked /></g>
  </defs>
{/snippet}

{#snippet fillet(id: string, brown: number, marks: number, oil = 0, spice = 1)}
  <g transform="scale(.48 .30) translate(-153 -123)">
    {#if brown < 1}<use href="#{id}-raw" />{/if}
    {#if brown > 0}<use href="#{id}-cooked" opacity={brown} />{/if}
    {#if marks > 0}<path
        d="M113 101l8 34m8 -39 10 46m10 -42 12 44m9 -33 9 30m7 -20 6 18"
        fill="none"
        opacity={marks}
        stroke="#70432e"
        stroke-width="5.1"
      />{/if}
    {#if oil > 0}<path
        d="M104 117 q10 -15 25 -17 m21 5 q12 3 19 9 m-37 28 q14 -5 22 -6"
        stroke="#ffe2a6"
        stroke-width="3.5"
        opacity={oil * 0.88}
        fill="none"
      />{/if}
    {#if spice > 0}<g opacity={spice} stroke-width="2.3"
        ><path
          d="m112 116 1 -.5 m18 13 1 .5 m24 -17 1 -.5 m15 20 1 -.5 m19 3 1 -1"
          stroke="#725944"
        /><path
          d="m119 108 1 .5 m20 7 1 -.5 m18 15 1 -.5"
          stroke="#f5ebd6"
        /></g
      >{/if}
  </g>
{/snippet}

{#snippet seasonedButter()}
  {@render softButter(0)}
  {#each flecks as b (b.i)}<path
      d="m-1.6 -.7 2.4 -1 1.2 1.2 -1.6 1.3Z"
      transform="translate({b.x * 17} {b.y * 6 - 1}) rotate({b.angle})"
      fill={b.i % 3 ? "#b7482b" : "#f8eab9"}
      stroke="none"
    />{/each}
{/snippet}

{#snippet butterSpot(amount: number, melt: number)}
  {#if amount > 0}
    <g transform="translate(-3 -2) scale({amount})">
      {#if melt > 0}<g
          transform="scale({0.35 + 0.64 * melt} {0.23 + 0.7 * melt})"
          opacity={0.88 * melt}
        >
          <path
            d="M-23 -1 Q-18 -9 -6 -7 Q4 -8 12 -3 Q21 -1 24 6 Q18 6 11 4 Q3 2 -4 5 Q-16 9 -23 3Z"
            fill="#edc367"
            stroke="#d5a657"
            stroke-width="1"
          />
          <path
            d="M-16 -2 q8 -4 14 -3 m8 5 8 2"
            stroke="#ffeba5"
            fill="none"
            stroke-width="1.7"
          />
          <path
            d="m-11 0 1.6 -1 m8 4 2 .3 m6 -5 2 .6 m5 3 1 -.7"
            stroke="#b1462e"
            stroke-width="1.5"
          />
        </g>{/if}
      {#if melt < 1}<g
          transform="scale({0.47 - 0.22 * melt} {0.62 * (1 - melt)})"
          >{@render seasonedButter()}</g
        >{/if}
    </g>
  {/if}
{/snippet}

{#snippet juices(amount: number)}
  {#if amount > 0}<g transform="scale({Math.sqrt(amount)} {Math.sqrt(amount)})">
      <path
        d="M-53 3Q-50 -7 -28 -9Q-14 -14 10 -10Q38 -13 53 -4Q66 3 51 9Q32 17 12 13Q-10 18 -33 11Q-54 13 -53 3Z"
        fill="#d9a24b"
        stroke="#b78a45"
        stroke-width="1.3"
      />
      <path
        d="M-43 2q8 -5 21 -4m19 11 q15 1 32 -3"
        stroke="#ffdc8a"
        fill="none"
        stroke-width="1.8"
      />
      {#each flecks as b (b.i)}<path
          d="m0 0 1.7 -.5"
          transform="translate({b.x * 45} {b.y * 10}) rotate({b.angle})"
          stroke={b.i % 3 ? "#a95330" : "#f5de93"}
          stroke-width="1.4"
        />{/each}
    </g>{/if}
{/snippet}

{#snippet sprinkle(x: number, y: number, targetY: number, t: number)}
  {#if t > 0 && t < 1}
    {@render salt(x, y, t)}
    {#each flecks as b (b.i)}
      {@const fall = part(t, 0.095 + b.i * 0.038, 0.32 + b.i * 0.038)}
      {#if fall > 0 && fall < 1}<ellipse
          cx={x + b.x * (3 + 24 * fall)}
          cy={mix(y + 3, targetY + b.y * 6, fall * fall)}
          rx="1.25"
          ry="1"
          fill={b.i % 3 ? "#fff5db" : "#695547"}
          stroke="#b5a58e"
          stroke-width=".45"
        />{/if}
    {/each}
  {/if}
{/snippet}

<!-- The exposed pith follows the rind, leaving the cut face intact. -->
{#snippet lemonRind(amount: number)}
  <g opacity={amount}>
    <path
      d="M-28 -4 Q-13 -26 9 -20 Q24 -17 28 -6 L26 -5 L22 -7 Q-7 -16 -26 -5Z"
      fill="#f3e6ba"
      stroke="#bea967"
      stroke-width="1.1"
    />
    <path
      d="M-18 -9 q5 -6 15 -8 m1 2 q6 -3 13 -2"
      stroke="#fff5d5"
      stroke-width="2.2"
      fill="none"
    />
  </g>
{/snippet}
{#snippet zest(i: number)}
  <path
    d="M-3.1 .8 q1.5 -2.7 3 -.9 t3.2 -1"
    fill="none"
    stroke={i % 3 ? "#dca829" : "#efc751"}
    stroke-width="1.65"
  />
{/snippet}
