<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from "svelte";
  import SoupPrep from "./SoupPrep.svelte";
  import ChickenCouscousPrep from "./ChickenCouscousPrep.svelte";
  import ChickenTikkaMasalaPrep from "./ChickenTikkaMasalaPrep.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import { burner, measuringCup } from "./CarbonaraFood.svelte";
  import { oilBottle } from "./ChickenCouscousTools.svelte";
  import { chopped, sprig, cube } from "./ChickenCouscousFood.svelte";
  import { plate, steam, bubbles } from "./PierogiFood.svelte";
  import { ease, part, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
  const tau = 2 * Math.PI;
  function scatter(count: number, angle: number) {
    return Array.from({ length: count }, (_, i) => {
      const a = i * 2.39996 + angle;
      const r = Math.sqrt((i + 0.6) / count);
      return { i, u: r * Math.cos(a), v: r * Math.sin(a), twist: 29 * Math.sin(i * 5 + angle) };
    }).sort((a, b) => a.v - b.v);
  }
  type Sites = ReturnType<typeof scatter>;
  const aromatics = scatter(26, 2.5), meat = scatter(10, 0.5), sauceBits = scatter(19, -1.6);
  const flecks = scatter(23, 1.27), spices = scatter(26, -0.5);
  const browned = $derived(step === 6 ? ease(p, 0.42, 0.93) : 1);
  const mixed = $derived(step === 7 ? ease(p, 0.5, 0.88) : Number(step > 7));
  const tomato = $derived(step === 9 ? ease(p, 0.08, 0.41) : Number(step > 9));
  const cream = $derived(step === 10 ? ease(p, 0.5, 0.89) : Number(step > 10));
  const stir = $derived(step === 6 || step === 8 ? ease(p, 0.41, 0.92) : step === 7 ? ease(p, 0.55, 0.95) : step === 10 ? ease(p, 0.53, 0.89) : 0);
  const sauceColor = $derived(`hsl(${mix(12, 20, cream)} 64% ${mix(44, 58, cream)}%)`);
</script>

{#snippet aromatic(i: number)}
  {#if i % 4 === 1}
    <path d="M-4 0 Q-3 -5 1 -4 L5 -2 Q4 1 1 3 L-3 3Z" fill="hsl({42 - 12 * browned} 66% {84 - 32 * browned}%)" stroke="#987146" stroke-width="1" />
  {:else}
    <path d="M-5 -3 L0 -5 L6 -2 L4 3 L-1 5 L-5 2Z" fill="hsl({45 - 15 * browned} 64% {86 - 37 * browned}%)" stroke="#96784b" stroke-width="1" />
    <path d="M-4 -1 L0 1 L4 -1 M0 1 L-1 4" fill="none" stroke="hsl({42 - 10 * browned} 62% {72 - 30 * browned}%)" stroke-width=".9" />
  {/if}
{/snippet}

{#snippet tikka(i: number)}
  <!-- The pieces come from the plate already roasted, with masala and char on the outside. -->
  <g transform="scale({1.17 + (i % 3) * .1} {1.1 + (i % 2) * .17})">
    {@render cube(1, .84)}
    <path d="M-6 -4 q2 -3 5 -2 l-1 2 -3 1Z M2 3 l3 -2 1 1 -2 3Z" fill="#713f2c" stroke="none" />
    {#if i % 3 === 0}<path d="M-6 2 l4 1 -1 3 -5 -3Z" fill="#eed1a1" stroke="none" /><path d="M-6 2.5 l3 2" stroke="#bd9064" stroke-width=".7" />{/if}
  </g>
{/snippet}

{#snippet tomatoOrChile(i: number)}
  {#if i % 3 === 0}
    <path d="M-5 0 Q-4 -4 0 -4 Q5 -4 5 0 Q6 4 0 5 Q-5 5 -5 0Z M-2 0 Q-2 2 0 2 Q3 2 2 -1 Q0 -3 -2 0Z" fill="#649044" fill-rule="evenodd" stroke="#455e33" stroke-width="1" />
  {:else}
    <path d="M-8 -3 Q-5 -7 0 -5 L7 -4 Q10 2 4 4 L-3 5 Q-9 4 -8 -3Z" fill="#cb513b" stroke="#923f30" stroke-width="1.3" />
    <path d="M-5 -3 l4 1 4 -1" stroke="#f18a60" stroke-width="1.6" fill="none" />
    <ellipse cx="1" cy="1" rx="1.35" ry=".8" fill="#f1bc86" stroke="none" />
  {/if}
{/snippet}

{#snippet herb(i: number)}
  <g transform="rotate({i * 21}) scale(.72)">{@render chopped()}</g>
{/snippet}

{#snippet paste(color: string)}
  <path d="M-12 1 Q-14 -3 -9 -5 Q-8 -9 -3 -7 Q3 -10 6 -6 Q11 -8 12 -3 Q17 1 10 5 Q2 9 -9 5Z" fill={color} stroke="#70442c" stroke-width="1.4" />
  <path d="M-8 -2 q3 -4 8 -2 m1 5 q4 1 7 -2" fill="none" stroke="#efb07b" stroke-width="1.3" />
{/snippet}

{#snippet spoonPaste(t: number, x: number, color: string, dissolve: number)}
  {@const drop = ease(t, .35, .68)}
  {@const leave = ease(t, .56, .96)}
  {@const dip = ease(t, .08, .35)}
  {#if leave < 1}
    <g transform="translate({x + 19 * leave} {46 + 18 * dip - 100 * leave}) rotate({-14 + 55 * dip}) scale(.88)">{@render spoon()}</g>
  {/if}
  {#if dissolve < 1}
    <g transform="translate({x - 3 * drop} {mix(43 + 18 * dip, 119, drop)}) rotate({12 * drop}) scale({.9 + .55 * dissolve} {.9 - .48 * dissolve})" opacity={1 - dissolve}>{@render paste(color)}</g>
  {/if}
{/snippet}

{#snippet jug(t: number, x: number, target: number, color: string, size: number)}
  {@const tilt = ease(t, .03, .27) - ease(t, .71, .89)}
  {@const emptied = ease(t, .23, .73)}
  {@const leave = ease(t, .77, 1)}
  {@const head = ease(t, .24, .33)}
  {@const tail = ease(t, .70, .79)}
  {#if head > tail}
    <path d="M{x} 63 Q{x - 5} 81 {target} 120" pathLength="1" stroke-dasharray="{head - tail} 2" stroke-dashoffset={-tail} fill="none" stroke={color} stroke-width={5.5 * size} />
  {/if}
  {#if leave < 1}
    <g transform="translate({x + leave * 95} {63 - leave * 80}) rotate({-8 - 52 * tilt}) scale({size}) translate(27 25)">{@render measuringCup(.7 * (1 - emptied), color)}</g>
  {/if}
{/snippet}

<!-- Draw the loaded prep dish and its contents in the same coordinate system. Each piece
     slides to the right lip before falling, then follows the spoon around the pan. -->
{#snippet batch(sites: Sites, food: Snippet<[number]>, t: number, turning: number, juice = false)}
  {@const x = 119}
  {@const y = 70}
  {@const size = .64}
  {@const tilt = 28 * ease(t, .01, .28)}
  {@const a = tilt * Math.PI / 180}
  {@const leave = ease(t, .78, 1)}
  {#if leave < 1}
    <g transform="translate({x - 112 * leave} {y - 65 * leave}) rotate({tilt}) scale({size}) translate(-64 0)">
      {@render bowl()}
      {#if juice}<ellipse rx={61 * (1 - ease(t, .2, .78))} ry={12 * (1 - ease(t, .2, .78))} fill="#b34733" stroke="none" />{/if}
    </g>
    {#if juice && t > .14 && t < .76}
      {@const flow = ease(t, .14, .22) - ease(t, .67, .76)}
      <path d="M{x} {y} Q131 83 145 {mix(y, 119, ease(t, .14, .23))}" stroke="#c64c36" fill="none" stroke-width={6 * flow} />
    {/if}
  {/if}
  {#each sites as s (s.i)}
    {@const release = .17 + s.i / sites.length * .4}
    {@const slide = ease(t, release - .15, release)}
    {@const fall = part(t, release, release + .2)}
    {@const dx = (s.u * 48 - 64) * size * (1 - slide)}
    {@const dy = (s.v * 8 - 2) * size * (1 - slide)}
    {@const angle = tau * turning}
    {@const u = s.u * Math.cos(angle) - s.v * Math.sin(angle)}
    {@const v = s.v * Math.cos(angle) + s.u * Math.sin(angle)}
    <g transform="translate({mix(x + dx * Math.cos(a) - dy * Math.sin(a), 146 + u * 77, fall)} {mix(y + dx * Math.sin(a) + dy * Math.cos(a), 119 + v * 23, fall * fall) - 5 * Math.sin(Math.PI * fall)}) rotate({s.twist + (1 - fall) * tilt + 20 * Math.sin(angle)}) scale({mix(.78, 1, fall)})">
      {@render food(s.i)}
    </g>
  {/each}
{/snippet}

{#snippet seasoning(t: number, leaves: boolean)}
  {@const x = leaves ? 178 : 119}
  {@const tip = ease(t, .1, .34)}
  {@const away = ease(t, .72, 1)}
  {#if away < 1}
    <g transform="translate({x + 42 * away} {53 - 80 * away}) rotate({-12 + 46 * tip}) scale(.9)">
      {@render spoon()}
      {#if t < .69}<g transform="scale({1 - ease(t, .19, .69)})">
        {#if leaves}{#each [-7, -3, 2, 6] as n (n)}<g transform="translate({n} {-3 + n % 3}) rotate({18 * n})">{@render chopped()}</g>{/each}
        {:else}<path d="M-11 0 Q-9 -5 -4 -6 Q1 -12 7 -6 Q10 -3 11 -1 Q3 4 -11 0Z" fill="#916446" stroke="#765035" stroke-width="1.2" />{/if}
      </g>{/if}
    </g>
  {/if}
  {#each (leaves ? flecks : spices) as s (s.i)}
    {@const start = .20 + s.i * .012}
    {@const drop = ease(t, start, start + .27)}
    {#if drop > 0}
      <g transform="translate({mix(x, 146 + s.u * 76, drop)} {mix(54, 118 + s.v * 22, drop * drop)}) rotate({s.twist})" opacity={leaves ? 1 : 1 - .75 * cream}>
        {#if leaves}{@render herb(s.i)}{:else}<path d="M-1 -1 l2 -.8 1 2 -2 1Z" fill="#805236" stroke="none" />{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet oil(amount: number)}
  {#if amount > 0}
    <g transform="translate(159 120) scale({amount})">
      <path d="M-78 -4 Q-65 -18 -33 -16 Q-6 -23 20 -15 Q57 -17 66 -4 Q79 8 50 14 Q21 23 -12 17 Q-33 20 -55 14 Q-83 9 -78 -4Z" fill="#cfaa54" stroke="#b08f48" stroke-width="1.3" />
      <path d="M-63 -4 q10 -8 27 -8 M16 12 q22 3 35 -5" fill="none" stroke="#f2d889" stroke-width="2" />
    </g>
  {/if}
{/snippet}

{#snippet pan()}
  {@render burner(146, 177, step === 5 ? .94 * ease(p, 0, .28) : step >= 9 ? .45 : .95)}
  <Skillet />
  {@render oil(step === 5 ? ease(p, .13, .57) : 1)}
  {#if mixed > 0}<ellipse cx="146" cy="120" rx={86 * mixed} ry={25 * mixed} fill="#ae6235" stroke="#8d512e" stroke-width="1.2" />{/if}
  {#if step >= 6}{@render batch(aromatics, aromatic, step === 6 ? part(p, 0, .47) : 1, stir)}{/if}
  {#if tomato > 0}
    <ellipse cx="146" cy="120" rx={91 * tomato} ry={29 * tomato} fill={sauceColor} stroke="#994730" stroke-width="1.2" />
  {/if}
  {#if step >= 9}{@render batch(sauceBits, tomatoOrChile, step === 9 ? part(p, 0, .44) : 1, stir, true)}{/if}
  {#if step === 10 && p > .09 && p < .87}
    <path d="M181 120 C166 130 106 133 102 121 C97 110 147 104 169 111 C190 121 141 127 129 118" pathLength="1" stroke-dasharray="{ease(p, .09, .38)} 2" fill="none" stroke="#fff0c8" stroke-width={5.6 - 2 * cream} opacity={1 - ease(p, .46, .87)} />
  {/if}
  {#if step >= 8}{@render batch(meat, tikka, step === 8 ? part(p, 0, .46) : 1, stir)}{/if}
{/snippet}

{#snippet serving()}
  {@const slide = ease(p, .75, .99)}
  <g transform="translate(75 88) rotate(-8) scale(.83 1.05)">
    {@render plate()}
    <path d="M-44 1 Q-48 -8 -33 -14 Q-25 -22 -21 -30 Q-14 -37 -1 -26 C9 -17 34 -20 43 -6 Q48 5 35 9 Q5 20 -27 13 Q-40 12 -44 1Z" fill="#e6c181" stroke="#a47743" stroke-width="1.9" />
    <path d="M-30 -6 q5 -6 11 -3 q4 3 -2 5Z M5 1 q3 -6 12 -3 q1 5 -6 5Z M-15 -19 q3 -4 8 -1 l-3 3Z M25 3 q4 -4 8 -2 l-2 4Z M-20 8 l6 -2 5 2Z" fill="#ad7a46" stroke="none" />
  </g>
  <g transform="translate({9 * slide} {6 * slide})">
    <g transform="translate(170 120)" stroke="#684737" stroke-width="2.3">
      <path d="M-81 -4 Q-103 -19 -110 -8 Q-113 4 -78 13 M81 -4 Q103 -19 110 -8 Q113 4 78 13" fill="none" stroke-width="7" />
      <path d="M-81 -4 Q-103 -19 -110 -8 Q-113 4 -78 13 M81 -4 Q103 -19 110 -8 Q113 4 78 13" fill="none" stroke="#d5ab73" stroke-width="3.5" />
      <path d="M-86 0 Q-77 38 -39 46 Q0 55 39 46 Q79 35 86 0Z" fill="#b8784e" />
      <path d="M-67 16 Q-51 36 -23 39 M26 38 Q48 34 61 24" stroke="#e8b88b" fill="none" />
      <ellipse rx="86" ry="25" fill="#e0c498" />
      <ellipse rx="81" ry="21.5" fill={sauceColor} stroke="#af613c" stroke-width="1.2" />
      {#each sauceBits as s (s.i)}<g transform="translate({s.u * 68} {s.v * 13}) scale(.86)">{@render tomatoOrChile(s.i)}</g>{/each}
      {#each meat as m (m.i)}<g transform="translate({m.u * 66} {m.v * 15 - 3}) rotate({m.twist})">{@render tikka(m.i)}</g>{/each}
      {#each flecks as f (f.i)}<g transform="translate({f.u * 72} {f.v * 16})">{@render herb(f.i)}</g>{/each}
    </g>
  </g>
  {#if p < .74}<g transform="translate({221 + 116 * ease(p, .5, .74)} {52 - 79 * ease(p, .5, .74)}) rotate({-20 * ease(p, .06, .23)}) scale(.45 .61)">{@render plate()}</g>{/if}
  {#each [0, 1, 2] as i (i)}
    {@const drop = ease(p, .15 + i * .1, .43 + i * .1)}
    <g transform="translate({mix(215 + 5 * i, 137 + 30 * i, drop) + 9 * slide} {mix(48 - 3 * i, 120 + 7 * (i % 2), drop * drop) + 6 * slide}) rotate({mix(-12 + 35 * i, 32 * i - 34, drop)}) scale(.42)">{@render sprig()}</g>
  {/each}
{/snippet}

<g stroke="#413931" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}<SoupPrep step={1} progress={p} />
  {:else if step === 2 || step === 3}<ChickenTikkaMasalaPrep {step} progress={p} />
  {:else if step === 4}
    {@const reserve = ease(p, .02, .17)}
    <ChickenCouscousPrep step={2} progress={part(p, .17, 1)} />
    <g transform="translate(71 70) scale(.48 .67)">{@render plate()}</g>
    <g transform="translate({mix(136, 71, reserve)} {mix(116, 68, reserve) - 17 * Math.sin(Math.PI * reserve)}) rotate({-13 * reserve}) scale(.68)">{@render sprig()}</g>
  {:else if step >= 5 && step <= 10}
    {@render pan()}
    {#if step === 5}
      {@render oilBottle(.32 * p)}
      {#if p > .50}<g fill="none" stroke="#f5da92" stroke-width="1.6" opacity={ease(p, .50, .79)}>
        {#each [108, 143, 175] as x, i (x)}<path d="M{x} {122 - 4 * (i % 2)} q{6 + 4 * Math.sin(p * 18 + i)} -2 14 -1" />{/each}
      </g>{/if}
    {:else if step === 7}
      {@render spoonPaste(part(p, 0, .22), 128, "#c98b39", mixed)}
      {#if p > .19}{@render spoonPaste(part(p, .19, .43), 155, "#ac4231", mixed)}{/if}
      {#if p > .37 && p < .64}{@render jug(part(p, .37, .64), 201, 168, "#a5cbce", .71)}{/if}
    {:else if step === 9}
      {#if p > .37}{@render spoonPaste(part(p, .37, .60), 169, "#a63626", ease(p, .62, .83))}{/if}
      {#if p > .55 && p < .79}{@render jug(part(p, .55, .79), 193, 157, "#c49350", .57)}{/if}
    {:else if step === 10}
      {#if p < .4}{@render jug(part(p, 0, .40), 203, 181, "#fff0c8", .78)}{/if}
      {#if p > .23}{@render seasoning(part(p, .23, .52), false)}{/if}
      {#if p > .40}{@render seasoning(part(p, .4, .67), true)}{/if}
    {/if}
    {#if stir > 0 && stir < 1}
      {@const turn = tau * stir}
      <WoodenSpoon x={146 - 55 * Math.cos(turn)} y={122 + 14 * Math.sin(turn)} angle={26 + 18 * Math.sin(turn)} />
    {/if}
    {#if step === 9 || step === 10}
      {@const simmer = step === 9 ? ease(p, .67, .87) : 1 - .7 * Math.sin(Math.PI * p)}
      {@render bubbles(p, simmer)}
      <g transform="translate(152 93)">{@render steam(p, simmer)}</g>
    {/if}
  {:else if step === 11}{@render serving()}{/if}
</g>
