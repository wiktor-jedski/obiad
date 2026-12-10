<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, wok } from "./KitchenWok.svelte";
  import { spoon, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { steam, oilBottle } from "./ChickenCouscousTools.svelte";
  let { action, progress: p }: { action: "heat" | "oil"; progress: number } =
    $props();
</script>

<g
  stroke="#39352d"
  stroke-width="2"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if action === "heat"}
    {@const arrival = ease(p, 0.25, 0.41) - ease(p, 0.61, 0.79)}
    {@const tip = ease(p, 0.39, 0.5) - ease(p, 0.59, 0.7)}
    {@const fall = part(p, 0.505, 0.61)}
    {@const hiss = part(p, 0.61, 0.83)}
    {@render burner(ease(p, 0.025, 0.32))}
    <g transform="translate(144 121)">{@render wok(0)}</g>
    {#if arrival > 0}
      <g
        transform="translate({155 + 24 * (1 - arrival)} {63 -
          19 * (1 - arrival)}) rotate({-41 * tip}) scale(.83) translate(12 -3)"
        opacity={arrival}
      >
        {@render spoon()}
        <ellipse
          rx={8 * (1 - ease(p, 0.47, 0.505))}
          ry={3 * (1 - ease(p, 0.47, 0.505))}
          transform="rotate(-20)"
          fill="#8ac0d3"
          stroke="none"
        />
      </g>
    {/if}
    {#if fall > 0 && fall < 1}<path
        d="M0 -5 Q5 1 3 3 Q0 6 -2.6 3.2 Q-4 .5 0 -5Z"
        transform="translate(155 {mix(64, 120, fall * fall)})"
        fill="#a2ccda"
        stroke="#5d8e9f"
        stroke-width="1"
      />{/if}
    {#if fall === 1 && hiss < 1}
      <ellipse
        cx="155"
        cy="121"
        rx={6 * (1 - hiss)}
        ry={2.2 * (1 - hiss)}
        fill="#d5e8e4"
        stroke="none"
      />
      {#each [-1, 1] as dir (dir)}<ellipse
          cx={155 + dir * (2 + 10 * hiss)}
          cy={121 - 7 * Math.sin(Math.PI * hiss)}
          rx={2 * (1 - hiss)}
          ry={1.4 * (1 - hiss)}
          fill="#b7d8df"
          stroke="none"
        />{/each}
    {/if}
    {#if p >= 0.61 && p < 0.95}<g
        transform="translate(155 {119 - 17 * hiss}) scale(.56)"
        opacity={ease(p, 0.61, 0.65) - ease(p, 0.76, 0.95)}
        >{@render steam(0, 0, p)}</g
      >{/if}
    <g
      fill="none"
      stroke="#c6b6a1"
      stroke-width="1.7"
      opacity={0.5 * ease(p, 0.14, 0.4)}
      ><path
        d="M106 99 q{-3 +
          2 * Math.sin(p * 15)} -4 0 -9 t1 -7 M185 97 q4 -4 1 -8 t1 -7"
      /></g
    >
  {:else}
    {@const bottle = 0.63 * p}
    {@const amount = ease(bottle, 0.045, 0.19)}
    {@const turn = part(p, 0.37, 0.92)}
    {@const sway = Math.sin(turn * 2 * Math.PI)}
    {@const roll = Math.sin(turn * Math.PI)}
    {@const coat = ease(turn, 0.01, 0.95)}
    {@render burner(1)}
    <g
      transform="translate({144 + 4 * sway} {121 - 9 * roll}) rotate({9 *
        sway})"
    >
      {@render wok(coat)}
      {#if amount > 0 && coat < 1}
        <g
          transform="translate({15 - 49 * sway - 15 * coat} {1 - 7 * roll})"
          opacity={1 - coat}
        >
          <ellipse
            rx={(7 + 24 * amount) * amount}
            ry={(2 + 4 * amount) * amount}
            fill="#b59b56"
            stroke="#8b7949"
            stroke-width="1.2"
          />
          <path
            d="M-16 0 q8 -3 16 -2"
            fill="none"
            stroke="#f9e3a1"
            stroke-width="1.6"
            opacity={amount}
          />
        </g>
      {/if}
    </g>
    {@render oilBottle(bottle)}
  {/if}
</g>
