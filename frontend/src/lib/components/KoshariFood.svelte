<svelte:options namespace="svg" />

<script module lang="ts">
  import { lentil, sites } from "./MejadraKitchen.svelte";
  import { grain } from "./RisottoTools.svelte";
  import { ease, mix, part, spoon } from "./ZucchiniKitchen.svelte";
  import { tipPose } from "./PastaWithMincedMeatAndSpinachFood.svelte";
  import { bowl } from "./ZucchiniKitchen.svelte";
  import { clock } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { shower } from "./RatatouilleFood.svelte";
  export { seed, pile, ring, sprinkle, drips, source, liquid, tap, rangeClock };
  export const lentils = sites(44);
  export const rice = sites(59);
  export const peas = sites(26);
  export const rings = Array.from({ length: 12 }, (_, i) => ({
    i,
    slice: Math.floor(i / 2),
    inner: i % 2 === 1,
    size:
      [0.74, 0.94, 1, 0.97, 0.86, 0.65][Math.floor(i / 2)] * (i % 2 ? 0.61 : 1),
  }));
  const dust = sites(14);
</script>

{#snippet seed(isRice: boolean, i: number, cooked = 0)}
  {#if isRice}{@render grain(0, cooked)}{:else}{@render lentil(
      i,
      0.75,
      cooked,
    )}{/if}
{/snippet}
{#snippet pile(
  isRice: boolean,
  x: number,
  y: number,
  rx: number,
  ry: number,
  cooked = 0,
  size = 1,
)}
  {#each isRice ? rice : lentils as s (s.i)}
    <g
      transform="translate({x + rx * s.x} {y +
        ry * s.y}) rotate({s.angle}) scale({size})"
      >{@render seed(isRice, s.i, cooked)}</g
    >
  {/each}
{/snippet}
<!-- The narrow lower edge gives the freshly cut ring a sidewall. After frying the same ring blisters and browns. -->
{#snippet ring(i: number, flour = 0, brown = 0)}
  {@const curve =
    i % 2
      ? "M-12 0 C-12 -4.8 -4 -7.2 4 -6.4 C13 -6 16 -1.6 12 2.8 C6 7 -6 7.2 -11 3.2Z"
      : "M-14 0 C-13 -6 -3 -7.7 5 -6.2 C14 -5.8 16 -1.1 12 3.1 C7 7.4 -6 7.8 -12 3.3Z"}
  <g fill="none" stroke-linejoin="round">
    <path
      d={curve}
      transform="translate(0 1)"
      stroke="hsl({42 - 18 * brown} {32 + 25 * brown}% {52 - 23 * brown}%)"
      stroke-width="5.2"
    />
    <path
      d={curve}
      stroke="hsl({47 - 19 * brown} {49 + 12 * brown}% {86 +
        6 * flour -
        53 * brown}%)"
      stroke-width={3.5 + 0.55 * flour}
    />
    <path
      d="M-10 -2.4 Q-4.1 -6.3 2 -5.6 M7.7 3.5 l2.2 -1.3"
      stroke="hsl({49 - 16 * brown} 68% {95 - 39 * brown}%)"
      stroke-width="1.25"
    />
    {#if brown > 0}<path
        d={curve}
        stroke="#684024"
        stroke-width="1.6"
        stroke-dasharray="1.4 8 .7 11 2.2 9"
        opacity={brown}
      />{/if}
  </g>
{/snippet}
{#snippet source(t: number, lipX: number, lipY: number, rim: number)}
  {#if t < 1}<g
      transform={tipPose(t, lipX, lipY, rim, 71)}
      opacity={1 - ease(t, 0.81, 1)}>{@render bowl()}</g
    >{/if}
{/snippet}
{#snippet sprinkle(t: number, x: number, y: number, color: string, size = 1)}
  {@const tip = ease(t, 0.06, 0.25) - ease(t, 0.68, 0.85)}
  {@const leave = ease(t, 0.72, 1)}
  {@const spoonY = Math.max(57, y - 55)}
  {#if leave < 1}<g
      transform="translate({x + 28 * leave} {spoonY - 20 * leave}) rotate({-42 *
        tip}) scale(.64)"
      opacity={1 - leave}>{@render spoon()}</g
    >{/if}
  {#each dust as d (d.i)}
    {@const f = part(t, 0.23 + d.i * 0.023, 0.41 + d.i * 0.023)}
    <ellipse
      cx={mix(x + 5 * d.x, x + d.x * 18, f)}
      cy={mix(spoonY + d.y * 2, y + 4 * d.y, f * f)}
      rx={size * (1.1 + 0.2 * (d.i % 3))}
      ry={0.87 * size}
      fill={color}
      stroke={color === "#fff9e6" ? "#bfb59c" : color}
      stroke-width=".45"
    />
  {/each}
{/snippet}
{#snippet drips(x: number, y: number, t: number, flow: number)}
  {#if flow > 0}<g
      fill="none"
      stroke-linecap="round"
      stroke="#80b6c1"
      stroke-width="2.3"
      opacity={flow}
    >
      {#each [-13, -5, 4, 12] as dx, i (dx)}
        {@const f = (t * 4 + i * 0.29) % 1}
        <path
          d="M{x + dx} {y + 19 * f} v{4.5 - 2 * f}"
          opacity={1 - f * 0.65}
        />
      {/each}
    </g>{/if}
{/snippet}
{#snippet liquid(x: number, y: number, rx: number, ry: number, amount: number)}
  {@const wet = Math.min(1, amount * 5)}
  {#if amount > 0}<g
      transform="translate({x} {y}) scale({Math.sqrt(wet)})"
      opacity={0.45 + 0.55 * amount}
    >
      <ellipse
        {rx}
        {ry}
        fill="#9ac8ca"
        fill-opacity=".64"
        stroke="#8ab2b8"
        stroke-width="1.25"
      />
      <path
        d="M{-0.81 * rx} 0 q{0.08 * rx} {-ry * 0.33} {0.26 * rx} {-ry *
          0.38} M{rx * 0.32} {ry * 0.61} q{rx * 0.2} 0 {rx * 0.31} {-ry * 0.26}"
        fill="none"
        stroke="#e1eee3"
        stroke-width="1.6"
      />
    </g>{/if}
{/snippet}

{#snippet tap(x: number, y: number, length: number, flow: number)}
  {@const pipe = `M18 146 V${y + 5} Q18 ${y - 7} 29 ${y - 7} H${x - 37}`}
  <path d={pipe} fill="none" stroke="#657a7d" stroke-width="8" /><path
    d={pipe}
    fill="none"
    stroke="#c2ceca"
    stroke-width="5"
  />
  {@render shower(x, y, length, flow)}
{/snippet}

{#snippet rangeClock(x: number, y: number, label: string, elapsed: number)}
  <g class="time-range">{@render clock(x, y, label, elapsed)}</g>
{/snippet}

<style>
  .time-range :global(rect) {
    width: 82px;
  }
  .time-range :global(text) {
    transform: translateX(12px);
  }
</style>
