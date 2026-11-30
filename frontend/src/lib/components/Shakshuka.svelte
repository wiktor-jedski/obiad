<svelte:options namespace="svg" />

<script lang="ts">
  import ShakshukaPrep from "./ShakshukaPrep.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { chunk } from "./RatatouilleFood.svelte";
  import { pistoOil } from "./PistoPan.svelte";
  import { ease, part, mix, spoon } from "./ZucchiniKitchen.svelte";
  import { minutes, sites } from "./MejadraKitchen.svelte";
  import { oilBottle, steam, cover } from "./ChickenCouscousTools.svelte";
  import { counterBase, panToCounter } from "./CarbonaraFood.svelte";
  import { feeder, transfer, garnish } from "./PotatoSaladFood.svelte";
  import { crumb } from "./FavaFood.svelte";
  import { eggContents, shells } from "./CrackedEgg.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const wells = [
    [110, 107],
    [181, 107],
    [112, 131],
    [181, 131],
  ];
  // Displace chunks and cheese onto the nearest rim as the spoon hollows it out.
  function layer(count: number, rx: number, ry: number, rotation: number) {
    return sites(count)
      .map((s) => {
        const x =
          146 + rx * (s.x * Math.cos(rotation) - s.y * Math.sin(rotation));
        const y =
          119 + ry * (s.x * Math.sin(rotation) + s.y * Math.cos(rotation));
        let well = -1,
          dx = 0,
          dy = 0;
        for (const [j, [cx, cy]] of wells.entries()) {
          const u = (x - cx) / 25,
            v = (y - cy) / 10.7,
            r = Math.hypot(u, v);
          if (r >= 1) continue;
          well = j;
          dx = (u / Math.max(0.01, r)) * (1 - r) * 25;
          dy = (v / Math.max(0.01, r)) * (1 - r) * 10.7;
          break;
        }
        return { ...s, x, y, well, dx, dy };
      })
      .sort((a, b) => a.y - b.y);
  }
  const vegetables = layer(26, 79, 22, 0.55),
    garlic = layer(11, 83, 23, 1.3),
    tomatoes = layer(31, 83, 25, 2.1),
    feta = layer(24, 78, 22, 1.73);
  const parsley = sites(18),
    seasonings = ["#cf562c", "#9e392a", "#fff3dc", "#433830"],
    grains = sites(10);
  const oil = $derived(step === 12 ? ease(p, 0.12, 0.58) : 1);
  const raw = $derived(step === 13 ? part(p, 0, 0.49) : 1);
  const soft = $derived(step === 13 ? ease(p, 0.47, 0.95) : +(step > 13));
  const garlicIn = $derived(step === 14 ? part(p, 0, 0.48) : 1);
  const tomatoIn = $derived(step === 15 ? part(p, 0, 0.49) : 1);
  const thick = $derived(step === 16 ? ease(p, 0.07, 0.95) : +(step > 16));
  const fetaIn = $derived(step === 17 ? p : 1);
  const hollow = $derived(step === 18 ? p : step > 18 ? 1 : 0);
  const cooked = $derived(step === 20 ? ease(p, 0.29, 0.95) : +(step > 20));
  const serve = $derived(step === 21 ? ease(p, 0.77, 0.99) : 0);
  const stir = $derived(
    step === 13 || step === 14
      ? part(p, 0.44, 0.98)
      : step === 15
        ? part(p, 0.68, 0.99)
        : step === 16
          ? p
          : 0,
  );
  const turn = $derived(Math.sin(stir * Math.PI * 4));
  const spoonDown = $derived(ease(stir, 0, 0.12) - ease(stir, 0.85, 1));
  function press(index: number, t: number) {
    return index < 0 ? 0 : ease(t * 4 - index, 0.2, 0.77);
  }
</script>

{#snippet spice(t: number, n: number)}
  {@const color = seasonings[n]}
  {@const x = 99 + n * 30}
  {@const tip = ease(t, 0.08, 0.28)}
  {@const leave = ease(t, 0.68, 0.91)}
  {#if t > 0 && leave < 1}<g
      transform="translate({x + 45 * leave} {64 - 50 * leave}) rotate({-21 -
        83 * tip}) scale(.59)"
      opacity={ease(t, 0, 0.09) * (1 - leave)}
    >
      {@render spoon()}
      <ellipse
        rx={10 * (1 - ease(t, 0.26, 0.56))}
        ry={5 * (1 - ease(t, 0.26, 0.56))}
        fill={color}
        stroke="none"
      />
    </g>{/if}
  {#each grains as s (s.i)}
    {@const at = 0.24 + s.i * 0.022}
    {@const fall = part(t, at, at + 0.28)}
    {#if fall > 0 && 1 - thick > 0}<ellipse
        cx={x + 10 * s.x * fall + 4 * turn}
        cy={mix(65, 118 + 7 * s.y, fall * fall)}
        rx={1.2 + (n === 0 ? 0.8 : 0)}
        ry="1.1"
        fill={color}
        stroke="none"
        opacity={(1 - thick) * (1 - 0.55 * ease(t, 0.7, 1))}
      />{/if}
  {/each}
{/snippet}
{#snippet sauce()}
  {@const amount = step === 15 ? ease(p, 0.13, 0.53) : 1}
  <g
    transform="translate(146 119) scale({amount * (1 - 0.055 * thick)} {amount *
      (1 - 0.11 * thick)})"
  >
    <path
      d="M-92 -2 C-91 -14 -64 -24 -34 -27 Q-13 -32 11 -29 Q40 -30 62 -22 C81 -20 97 -6 92 3 Q86 18 55 24 Q27 32 0 29 Q-36 32 -63 23 Q-95 16 -92 -2Z"
      fill={`hsl(${16 - 6 * thick} 62% ${58 - 17 * thick}%)`}
      stroke="#9f4b39"
      stroke-width="1.7"
    />
    <path
      d="M-83 -7 Q-64 -22 -42 -22 M32 26 q26 -3 39 -12"
      fill="none"
      stroke="#f3a268"
      stroke-width={2.2 - 1.1 * thick}
    />
    {#if thick > 0}<g
        opacity={thick}
        fill="none"
        stroke="#8f3d2c"
        stroke-width="2"
        ><path
          d="M-76 6 q7 5 15 3 M-9 19 q8 4 18 0 M62 -8 q8 0 12 4 M-11 -18 q8 -4 18 -2"
        /></g
      >{/if}
  </g>
{/snippet}
{#snippet hollowSpoon()}
  {@const t = p * 4}
  {@const i = Math.min(3, Math.floor(t))}
  {@const f = t - i}
  {@const [x, y] = wells[i]}
  {@const [prevX, prevY] = i ? wells[i - 1] : [x - 42, y - 46]}
  {@const approach = ease(f, 0, 0.2)}
  {@const sweep = part(f, 0.21, 0.76) * Math.PI * 2}
  {@const lift = ease(f, 0.77, 1)}
  {#if p < 1}<WoodenSpoon
      x={mix(prevX, x, approach) + 8 * Math.sin(sweep)}
      y={mix(prevY - 18, y, approach) +
        2 * (1 - Math.cos(sweep)) -
        18 * lift -
        (i === 3 ? 33 * lift : 0)}
      angle={36 + 10 * Math.sin(sweep)}
    />{/if}
{/snippet}
{#snippet egg(x: number, y: number, t: number, i: number)}
  {@const drop = ease(t, 0.32, 0.72)}
  {@const spread = ease(t, 0.56, 0.83)}
  {#if t >= 0.32}<g
      class="egg"
      style:--white={`hsl(${47 + 7 * cooked} ${48 - 15 * cooked}% ${75 + 20 * cooked}%)`}
      style:--opacity={0.55 + 0.45 * cooked}
      transform="translate({x} {mix(59, y, drop)}) rotate({(i % 2 ? 7 : -9) *
        spread}) scale({mix(0.32, 1.01, spread)} {mix(1.13, 0.91, spread)})"
      >{@render eggContents()}</g
    >{/if}
{/snippet}

<g
  stroke="#42382e"
  stroke-width="1.9"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 11}
    <ShakshukaPrep {step} progress={p} />
  {:else}
    {@render counterBase(
      serve,
      step === 12
        ? 0.79 * ease(p, 0.05, 0.79)
        : step === 21
          ? 0.79 * (1 - ease(p, 0, 0.18))
          : 0.79,
    )}
    <g transform={panToCounter(serve)}
      ><g transform="translate({146 * serve} {-9 * Math.sin(serve * Math.PI)})">
        <Skillet />
        {@render pistoOil(oil)}
        {#if step >= 15}{@render sauce()}{/if}
        {#if step >= 13}
          {#if step === 13 && raw < 1}{@render feeder(raw)}{/if}
          {#each vegetables as s (s.i)}
            {@const w = press(s.well, hollow)}
            <g
              transform={transfer(
                raw,
                s.i,
                vegetables.length,
                s.x + s.dx * w + turn * (s.y - 119) * 0.82,
                s.y + s.dy * w - turn * (s.x - 146) * 0.063,
                s.angle,
                1 - 0.34 * thick,
              )}
              opacity={1 - 0.58 * thick}
            >
              <g opacity={1 - (s.i % 2 === 0 ? 0.28 * soft : 0)}
                >{@render chunk(s.i % 2 === 0 ? "onion" : "pepper", 1, soft)}</g
              >
            </g>
          {/each}
        {/if}
        {#if step >= 14}
          {#if step === 14 && garlicIn < 1}{@render feeder(garlicIn)}{/if}
          {#each garlic as s (s.i)}{@const w = press(s.well, hollow)}
            <g
              transform={transfer(
                garlicIn,
                s.i,
                garlic.length,
                s.x + s.dx * w + turn * (s.y - 119) * 0.71,
                s.y + s.dy * w - turn * (s.x - 146) * 0.06,
                s.angle,
                0.59 - 0.22 * thick,
              )}
              opacity={1 - 0.58 * thick}>{@render chunk("garlic")}</g
            >
          {/each}
        {/if}
        {#if step >= 15}
          {#if step === 15 && tomatoIn < 1}{@render feeder(tomatoIn)}{/if}
          {#each tomatoes as s (s.i)}{@const w = press(s.well, hollow)}
            <g
              transform={transfer(
                tomatoIn,
                s.i,
                tomatoes.length,
                s.x + s.dx * w + turn * (s.y - 119) * 0.87,
                s.y + s.dy * w - turn * (s.x - 146) * 0.07,
                s.angle,
                1.01 - 0.32 * thick,
              )}
              opacity={1 - 0.46 * thick}>{@render chunk("tomato")}</g
            >
          {/each}
          {#if step === 15 || step === 16}{#each seasonings as color, n (color)}{@render spice(
                step === 15 ? part(p, 0.36 + n * 0.096, 0.56 + n * 0.096) : 1,
                n,
              )}{/each}{/if}
        {/if}
        {#if stir > 0 && stir < 1}
          <WoodenSpoon
            x={146 + 53 * Math.sin(stir * Math.PI * 4) + 19 * (1 - spoonDown)}
            y={116 - 7 * Math.cos(stir * Math.PI * 4) - 54 * (1 - spoonDown)}
            angle={26 + 10 * turn}
          />
        {/if}
        {#if step === 13 || step === 14 || step === 16}
          {#if stir > 0.03}<g opacity={ease(stir, 0.03, 0.18)}
              >{@render minutes(
                step === 13 ? 5 : step === 14 ? 1 : 10,
                264,
                48,
              )}</g
            >{/if}
        {/if}
        {#if step === 16}
          {#each [-48, -18, 24, 61] as x, i (x)}
            {@const bubble = (p * 3 + i * 0.29) % 1}
            {#if bubble < 0.76}<ellipse
                cx={146 + x}
                cy={118 + (i % 2 ? 13 : -12)}
                rx={1 + 4 * bubble}
                ry={1 + 1.5 * bubble}
                fill="#ec9363"
                stroke="#b45739"
                stroke-width="1"
              />{/if}
          {/each}
        {/if}
        {#if step >= 17}
          {#if step === 17 && fetaIn < 1}{@render feeder(fetaIn)}{/if}
          {#each feta as s (s.i)}{@const w = press(s.well, hollow)}
            <g
              transform={transfer(
                fetaIn,
                s.i,
                feta.length,
                s.x + s.dx * w,
                s.y + s.dy * w,
                s.angle,
                0.85,
              )}>{@render crumb(s.i)}</g
            >
          {/each}
        {/if}
        {#if step >= 18}
          {#each wells as [x, y], i (x + ":" + y)}{@const depth = press(
              i,
              hollow,
            )}
            {#if depth > 0}<g transform="translate({x} {y}) scale({depth})">
                <path
                  d="M-25 -1 C-23 -8 -9 -12 2 -10 Q18 -12 24 -5 Q30 0 19 6 Q7 13 -7 10 Q-25 9 -25 -1Z"
                  fill="#d66747"
                  stroke="#ab4430"
                  stroke-width="1.4"
                />
                <path
                  d="M-21 -1 Q-17 -9 -1 -9 Q14 -10 21 -4 Q25 2 11 6 Q-9 12 -20 5Z"
                  fill="#963d30"
                  stroke="#863b30"
                  stroke-width="1.1"
                />
                <path
                  d="M-17 2 Q-13 6 -4 5 M6 6 l6 -2"
                  fill="none"
                  stroke="#c56846"
                  stroke-width="1.8"
                />
              </g>{/if}
          {/each}
          {#if step === 18}{@render hollowSpoon()}{/if}
        {/if}
        {#if step >= 19}
          {#each wells as [x, y], i (x + ":" + y)}
            {@const t = step === 19 ? part(p * 4 - i) : 1}
            {@render egg(x, y, t, i)}
            {#if step === 19 && p * 4 >= i && p * 4 < i + 1}
              <g
                transform="translate({x - 179} {-37 *
                  (i === 0 ? 0 : 1 - ease(t, 0, 0.14))})">{@render shells(t)}</g
              >
            {/if}
          {/each}
        {/if}
        {#if step === 20}
          {@render cover(1 - ease(p, 0.02, 0.28), cooked * 0.72)}
          {#if p > 0.3}<g opacity={ease(p, 0.3, 0.49)}
              >{@render minutes(6, 261, 53)}</g
            >{/if}
        {:else if step === 21}
          {@const scatter = part(p, 0.29, 0.78)}
          {@render cover(ease(p, 0.02, 0.26), 0.7 * (1 - ease(p, 0.02, 0.26)))}
          {#if p >= 0.26 && scatter < 1}<g opacity={ease(p, 0.26, 0.32)}
              >{@render feeder(scatter)}</g
            >{/if}
          {#each parsley as s (s.i)}{#if p >= 0.26}<g
                transform={transfer(
                  scatter,
                  s.i,
                  parsley.length,
                  146 + 79 * s.x,
                  118 + 23 * s.y,
                  s.angle,
                  0.53,
                )}
                opacity={ease(p, 0.26, 0.32)}>{@render garnish(1)}</g
              >{/if}{/each}
        {/if}
        {#if step === 16 || step === 21}<g
            opacity={step === 16 ? 0.48 : 0.45 * ease(p, 0.07, 0.29)}
            >{@render steam(141, 88, p)}</g
          >{/if}
      </g></g
    >
  {/if}
</g>

<style>
  .egg > :global(path:first-child) {
    fill: var(--white);
    fill-opacity: var(--opacity);
  }
</style>
