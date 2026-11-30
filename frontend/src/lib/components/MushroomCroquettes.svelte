<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from "./MushroomCroquettePrep.svelte";
  import Crepes from "./MushroomCroquetteCrepes.svelte";
  import Wrap from "./CabbageCroquetteWrap.svelte";
  import ThinPancake from "./ThinPancake.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Skillet from "./Skillet.svelte";
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { eggContents } from "./CrackedEgg.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { burner, fat } from "./CarbonaraFood.svelte";
  import { roll, filling, crumbLayer } from "./MushroomCroquetteFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const crumbSites = sites(59);
</script>

{#snippet skin()}<g transform="scale(.94 1.77)"><ThinPancake brown={0.75} /></g
  >{/snippet}
{#snippet parcel()}{@render roll()}{/snippet}
{#snippet coatingDishes(beaten: number, crumbAmount: number)}
  {#each [84, 236] as x, i (x)}<g transform="translate({x} 135) scale(.83 1.06)"
      >{@render plate()}
      {#if i === 0}
        <ellipse
          rx="65"
          ry="14"
          fill={`hsl(44 ${40 + 39 * beaten}% ${77 - 13 * beaten}%)`}
          stroke="#b69b54"
          stroke-width="1.3"
        />
        {#if beaten < 1}<g opacity={1 - beaten}
            >{#each [-21, 15] as dx (dx)}<g
                transform="translate({dx} 0) scale(.96 .71)"
                >{@render eggContents()}</g
              >{/each}</g
          >{/if}
      {:else if crumbAmount > 0}
        <g transform="scale({Math.sqrt(crumbAmount)})"
          ><path
            d="M-63 2 Q-61 -6 -37 -9 Q-11 -16 7 -12 Q36 -14 59 -3 Q70 4 41 10 Q5 19 -43 10Z"
            fill="#d5b17d"
            stroke="#b89660"
            stroke-width="1"
          />
          {#each crumbSites as c (c.i)}<path
              d="M-2 -.8 l2.6 -.7 1.6 1.5 -2.9 .8Z"
              transform="translate({56 * c.x} {10 * c.y}) rotate({c.angle * 2})"
              fill={c.i % 2 ? "#ebd4a3" : "#ac8253"}
              stroke="none"
            />{/each}</g
        >
      {/if}
    </g>{/each}
{/snippet}
<g
  stroke="#493d32"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 9}
    <Prep {step} progress={p} />
  {:else if step <= 14}
    <Crepes {step} progress={p} />
  {:else if step <= 17}
    <Wrap stage={step - 14} progress={p} {skin} {filling} {parcel} />
  {:else if step === 18}
    {@const beaten = ease(p, 0.08, 0.54)}{@const crumbs = ease(p, 0.62, 0.91)}
    {@render coatingDishes(beaten, crumbs)}
    {#if p < 0.58}<g
        transform="translate({83 + 24 * Math.sin(beaten * 15)} {133 +
          4 * Math.cos(beaten * 15) -
          54 * ease(p, 0.48, 0.58)}) rotate({22 + 12 * Math.sin(beaten * 15)})"
        opacity={1 - ease(p, 0.48, 0.58)}><BalloonWhisk /></g
      >{/if}
    {#if p > 0.45 && p < 0.99}
      {@const enter = ease(p, 0.45, 0.6)}{@const exit = ease(p, 0.88, 0.99)}
      <g
        transform="translate({191 + 82 * (1 - enter) + 71 * exit} {76 -
          42 * exit}) rotate({23 * ease(p, 0.58, 0.68)}) scale(.57)"
        >{@render bowl()}
        <g transform="scale({1 - crumbs})"
          ><ellipse
            rx="58"
            ry="13"
            fill="#d8b27d"
            stroke="none"
          />{@render crumbLayer(1)}</g
        >
      </g>
      {#each crumbSites as c (c.i)}{@const fall = part(
          p,
          0.61 + 0.003 * c.i,
          0.73 + 0.003 * c.i,
        )}{#if fall > 0 && fall < 1}<ellipse
            cx={mix(225 + c.x * 2, 234 + c.x * 23, fall)}
            cy={mix(91, 131 + c.y * 5, fall * fall)}
            rx="1.6"
            ry="1.2"
            fill="#dfc18d"
            stroke="none"
          />{/if}{/each}
    {/if}
  {:else if step === 19 || step === 20}
    {@const egg = step === 19}{@const toTray = ease(
      p,
      0.05,
      0.35,
    )}{@const turn = ease(p, 0.3, 0.76)}{@const lift = ease(p, 0.73, 0.96)}
    {@const x = egg
      ? mix(48, 84, toTray) + 10 * Math.sin(turn * Math.PI)
      : mix(84, 236, toTray) + 10 * Math.sin(turn * Math.PI)}
    {@const y =
      mix(87, 133, toTray) - 18 * Math.sin(toTray * Math.PI) - 46 * lift}
    {@render coatingDishes(1, 1)}
    <g
      transform="translate({x} {y}) rotate({-8 *
        Math.sin(turn * Math.PI)}) scale(.85 {0.79 *
        (1 - 0.18 * Math.sin(turn * Math.PI * 2))})"
    >
      {@render roll(egg ? turn : 1, egg ? 0 : turn, 0, turn * 2 * Math.PI)}
    </g>
    {#if toTray > 0.8 && lift < 0.7}<g
        transform="translate({x} 139)"
        opacity={0.75 * (1 - lift)}
      >
        {#if egg}<path
            d="M-39 0 Q-31 6 -21 5 M20 5 Q35 5 41 0"
            fill="none"
            stroke="#e9b64d"
            stroke-width="3"
          />
        {:else}{#each [-31, -21, -14, 19, 29, 33] as dx (dx)}<path
              d="M{dx} 3 l3 -2 2 3 -3 2Z"
              fill="#ddbd87"
              stroke="#bb955c"
              stroke-width=".7"
            />{/each}{/if}</g
      >{/if}
    <g
      transform="translate({x + 17} {y - 4}) rotate({-10 +
        13 * Math.sin(turn * Math.PI * 2)}) scale(.74)">{@render tongs(0)}</g
    >
    {#if egg && lift > 0.1 && lift < 1}<path
        d="M{x - 13} {y + 11} q1 8 0 12"
        stroke="#d7a540"
        fill="none"
        stroke-width="1.6"
      /><ellipse
        cx={x - 13}
        cy={y + 12 + lift * 22}
        rx="1.7"
        ry="2.3"
        fill="#edc763"
        stroke="none"
      />{/if}
  {:else if step === 21}
    {@const enter = ease(p, 0.03, 0.24)}{@const fried = ease(
      p,
      0.23,
      0.95,
    )}{@const first = ease(p, 0.34, 0.47)}{@const second = ease(p, 0.64, 0.78)}
    {@render burner(146, 170, 1)}<Skillet />{@render fat(1, 0.72)}
    {#each [-1, 1] as side, i (side)}
      {@const down = i === 0 ? 1 : enter}{@const turn =
        (first + second) * Math.PI}
      {@const x = mix(225, 146 + side * 35, down)}{@const y =
        mix(66, 120 + side * 8, down) -
        7 * Math.sin(first * Math.PI) -
        7 * Math.sin(second * Math.PI)}
      <g
        transform="translate({x} {y}) rotate({-17 +
          6 * Math.sin(turn)}) scale(.82 {0.72 - 0.13 * Math.sin(turn)})"
        >{@render roll(1, 1, fried, turn)}</g
      >
      {#each [-28, -17, 2, 21, 30] as dx (dx)}{@const pulse =
          (p * 6 + (dx + 31) * 0.17) % 1}<ellipse
          cx={x + dx}
          cy={y + 8 - (dx + 8) * 0.21}
          rx={1.4 + pulse}
          ry={0.8 + 0.6 * pulse}
          opacity={down * (1 - pulse) * 0.82}
          stroke="#f2da8c"
          fill="none"
          stroke-width="1.1"
        />{/each}
      {#if i === 1 && p < 0.87}<g
          transform="translate({x + 10} {y -
            4 -
            46 * ease(p, 0.79, 0.87)}) scale(.71)"
          opacity={1 - ease(p, 0.79, 0.87)}>{@render tongs(0)}</g
        >{/if}
    {/each}
  {/if}
</g>
