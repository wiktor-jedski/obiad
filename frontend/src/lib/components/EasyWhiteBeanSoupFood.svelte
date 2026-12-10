<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { onionDie } from "./ZucchiniKitchen.svelte";
  import { peeledOnion } from "./OnionPrep.svelte";
  import { shell } from "./StuffedPeppersWithMincedMeatAndZucchiniFood.svelte";
  import { pan } from "./BlackBeanMeatStewFeijoadaFood.svelte";
  import { burner } from "./CarbonaraFood.svelte";
  export {
    bean,
    carrotBit,
    onion,
    pepper,
    flesh,
    skin,
    mash,
    pot,
    morsels,
    broth,
    wholeVeg,
    speck,
  };
  export const beans = sites(32),
    vegetables = sites(27),
    herbs = sites(30);
  export const bigVeg = [
    [-40, -1, -21],
    [34, -3, 19],
    [-5, 4, 0],
  ];
  export const soupColor = "#c5874c";
  /** Common outline for the pepper flesh and skin. */
  export const pepperOutline =
    "M-28 0 C-30 -6 -20 -10 -12 -9 Q-5 -12 2 -9 Q13 -12 19 -8 Q28 -7 28 -1 C28 11 25 25 22 33 Q19 44 10 40 Q3 46 -5 40 Q-14 44 -18 38 C-24 34 -25 20 -28 0Z";
  const skinMarks =
    "M-23 2q-1 13 4 25m3 4 2 3M-5 4q-3 15 1 24m14 4q7 -7 6 -19m2 -3 1 -5";
</script>

{#snippet bean(i: number, plump = 1)}
  <g transform="scale({0.73 + 0.27 * plump})">
    <path
      d="M-7 1C-9 -2 -6 -6 -2 -6Q3 -7 7 -3Q9 0 6 3Q4 6 1 4Q-1 1 -3 3Q-6 5 -7 1Z"
      fill={i % 3 === 0 ? "#ead9af" : i % 3 === 1 ? "#fff1ce" : "#f5e5bc"}
      stroke="#a58b60"
      stroke-width="1.15"
    />
    <path
      d="M-4 0Q-2 -2 0 -.5"
      fill="none"
      stroke="#c4aa7f"
      stroke-width="1.2"
    />
  </g>
{/snippet}
{#snippet carrotBit(i: number)}
  <path
    d={i % 2
      ? "M-5 -2L0 -5 5 -3 5 2 1 5 -5 3Z"
      : "M-5 1L-2 -5Q2 -6 5 -3L5 2 1 4Z"}
    fill="#ec9346"
    stroke="#ac6233"
    stroke-width="1.1"
  />
  <path d="M-3 -2l4 1 3 -2" fill="none" stroke="#ffc17a" stroke-width="1.2" />
{/snippet}
{#snippet onion(cooked = 0)}
  <g
    transform="scale({0.67 + 0.055 * cooked} {0.67 -
      0.18 * cooked}) translate(-148 -113)">{@render peeledOnion()}</g
  >
{/snippet}
{#snippet flesh()}
  <path d={pepperOutline} fill="#de784b" stroke="#a04c37" stroke-width="1.7" />
  <path
    d="M-28 -1Q-23 -10 -13 -8Q-4 -11 1 -7Q10 -12 18 -7Q29 -6 28 -1Q19 6 9 2Q1 7 -8 3Q-22 8 -28 -1Z"
    fill="#b95739"
    stroke="#a75238"
    stroke-width="1.3"
  />
  <path
    d="M-21 -1q6 -4 12 -2m8 2q8 -3 14 -2M-18 10q8 6 8 18m10 -19q6 15 0 22m20 -22q-5 5 -4 13"
    fill="none"
    stroke="#f2a375"
    stroke-width="2.4"
  />
{/snippet}
{#snippet skin()}
  <path d={pepperOutline} fill="#bb4b35" stroke="#853c32" stroke-width="1.6" />
  <path
    d="M-27 0Q-24 -7 -12 -7Q-4 -10 1 -6Q13 -10 24 -4Q30 2 19 5Q11 8 1 4Q-8 9 -17 5Q-25 5 -27 0Z"
    fill="#d77545"
    stroke="#983d2c"
    stroke-width="1.2"
  />
  <path
    d="M-21 0q1 -5 10 -4Q-3 -7 0 -3Q8 -7 14 -4Q23 -5 22 -1Q16 3 8 1Q1 5 -7 1Q-15 4 -21 0Z"
    fill="#7d3e2e"
    stroke="none"
  />
  <path d={skinMarks} fill="none" stroke="#943e31" stroke-width="2.1" /><path
    d="M-21 4l2 11 3 3 -1 6M2 9l2 6 -1 8m16 -17 3 -3"
    fill="none"
    stroke="#df8060"
    stroke-width="1.8"
  />
{/snippet}
{#snippet pepper(cooked = 0)}
  <g
    transform="scale({1 + 0.06 * cooked} {1 - 0.23 * cooked}) translate(0 -14)"
  >
    {#if cooked < 1}{@render shell(0)}{/if}
    {#if cooked > 0}<g opacity={cooked}>{@render skin()}</g>{/if}
  </g>
{/snippet}
{#snippet mash()}
  <path
    d="M-30 4Q-37 -2 -27 -5Q-29 -11 -18 -11Q-14 -18 -4 -13Q5 -19 13 -13Q23 -15 24 -8Q37 -6 31 1Q42 8 27 11Q18 17 10 13Q1 19 -9 14Q-22 18 -27 10Q-36 11 -30 4Z"
    fill="#e6c997"
    stroke="#ab8b64"
    stroke-width="1.6"
  />
  <path
    d="M-26 0q2 -5 11 -6m-2 12q2 -6 14 -9m-4 13q6 -7 14 -9m1 8 13 -7m-1 8 7 -4"
    fill="none"
    stroke="#c2a277"
    stroke-width="2"
  />
{/snippet}
{#snippet pot(heat: number, fill = "#887666")}
  {@render burner(151, 177, heat)}{@render pan(151, 105, fill)}
{/snippet}
{#snippet morsels(i: number)}
  {#if i % 3 === 1}{@render onionDie()}{:else}{@render carrotBit(i)}{/if}
{/snippet}
{#snippet speck(i: number, kind: number)}
  {#if kind === 3 || kind === 2}<path
      d="M-1.6 0l1 -1.7 2 .3 .4 1.7 -1.9 1Z"
      fill={kind === 3 ? "#fbf2da" : "#4c4031"}
      stroke={kind === 3 ? "#b8a993" : "#483b2d"}
      stroke-width=".45"
    />
  {:else if kind === 0}<path
      d="M-2.4 .3l.7 -1.9 1.5 .4 1.7 -1.5 .4 2.2 -1.5 1.8 -1.4 -.8Z"
      fill="#738254"
      stroke="#5d6e44"
      stroke-width=".6"
    />
  {:else if kind === 5}<path
      d="M-2 0l1.2 -1.5 2 .4 .5 1.4 -1.4 1Z"
      fill={i % 3 ? "#dca039" : "#ae6230"}
      stroke="none"
    />
  {:else}<path
      d={kind === 1
        ? "M-2 1l4 -2m-2 1 -.6 -1.6"
        : "M-1 2l2 -3.4m-1.3 2 -1.5 -.2"}
      fill="none"
      stroke={kind === 1 ? "#887a49" : "#677045"}
      stroke-width="1.6"
    />{/if}
{/snippet}
{#snippet broth(swirl = 0, seasoned = 1, chopped = 0)}
  <ellipse rx="81" ry="18.8" fill={soupColor} stroke="none" />
  {#each vegetables as v (v.i)}
    {@const a = Math.atan2(v.y, v.x) + swirl}
    {@const r = Math.hypot(v.x, v.y)}
    <g
      transform="translate({74 * r * Math.cos(a)} {15 *
        r *
        Math.sin(a)}) rotate({v.angle + 18 * swirl}) scale(.72)"
      >{@render morsels(v.i)}</g
    >
  {/each}
  {#each beans as b (b.i)}
    {@const a = Math.atan2(b.y, b.x) + swirl + 0.37}
    {@const r = Math.hypot(b.x, b.y)}
    <g
      transform="translate({74 * r * Math.cos(a)} {15 *
        r *
        Math.sin(a)}) rotate({b.angle}) scale(.77 .67)">{@render bean(b.i)}</g
    >
  {/each}
  {#if seasoned > 0}<g opacity={seasoned}
      >{#each herbs as h (h.i)}<g
          transform="translate({74 * h.x} {15 *
            h.y}) rotate({h.angle}) scale(.67)">{@render speck(h.i, h.i % 6)}</g
        >{/each}</g
    >{/if}
  {#if chopped > 0}<g opacity={chopped}>
      {#each herbs as h (h.i)}{#if h.i % 2 === 0}<g
            transform="translate({72 *
              (h.x * Math.cos(swirl) - h.y * Math.sin(swirl))} {14 *
              (h.y * Math.cos(swirl) +
                h.x * Math.sin(swirl))}) rotate({h.angle})"
            ><path
              d="M-4 -1l2 -2.7 5 .3 .7 3.2 -4.4 1.4 -3.8 -.8Z"
              fill="#d76e48"
              stroke="#a8573c"
              stroke-width=".8"
            /></g
          >{/if}{/each}
    </g>{/if}
  <path
    d="M-66 -5q8 -3 12 -3m27 22 12 1m40 -26 10 1m11 17 11 -2"
    fill="none"
    stroke="#ebbf80"
    stroke-width="1.45"
  />
{/snippet}
{#snippet wholeVeg(i: number, cooked: number)}
  {#if i === 2}<g transform="scale(.72)">{@render onion(cooked)}</g>{:else}<g
      transform="scale(.52)">{@render pepper(cooked)}</g
    >{/if}
{/snippet}
