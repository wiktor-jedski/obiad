<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPrep from "./OnionPrep.svelte";
  import SoupPrep from "./SoupPrep.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import Skillet from "./Skillet.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  import BoxGrater from "./BoxGrater.svelte";
  import {
    board,
    bowl,
    spoon,
    mix,
    ease,
    part,
    onionDie,
  } from "./ZucchiniKitchen.svelte";
  import { fat, burner } from "./CarbonaraFood.svelte";
  import { steam, oilBottle } from "./ChickenCouscousTools.svelte";
  import { bubbles } from "./PierogiFood.svelte";
  import { sprig, chopped } from "./ChickenCouscousFood.svelte";
  import { bite } from "./StuffedPepperFood.svelte";
  import { sites, pourWater } from "./MejadraKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { mushroomFace, egg, eggBit } from "./MushroomCroquetteFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onions = sites(19),
    fungi = sites(12),
    shreds = sites(42),
    mixins = sites(42);
  const eggs = [
    [-32, -2, -18],
    [-10, 1, 7],
    [13, -3, 20],
    [35, 1, -9],
  ];
  const eggX = [81, 113, 145, 177],
    cuts = [73, 86, 100, 116, 132, 147, 164, 179, 187, 209, 221, 235, 247];
  const tiles = [
    [-18, -24, -2, -27, 1, -10, -15, -5],
    [-2, -27, 19, -22, 14, -4, 1, -10],
    [-18, -9, 1, -10, 4, 4, -18, 9],
    [1, -10, 20, -7, 19, 8, 4, 4],
    [-18, 9, 4, 4, 1, 27, -19, 23],
    [4, 4, 20, 7, 19, 26, 1, 27],
  ];
</script>

{#snippet preparedEggs(peel: number)}
  {#each eggs as [dx, dy, a], i (dx)}
    {@const f = part(peel, i * 0.13, i * 0.13 + 0.57)}
    <g
      transform="translate({155 + dx * 1.63} {115 +
        dy * 1.9}) rotate({a}) scale(.87)"
    >
      {@render egg(false)}
      {#each tiles as v, j (v)}
        {@const flake = ease(f, j * 0.1, j * 0.1 + 0.39)}
        <clipPath id="{id}-shell-{i}-{j}"
          ><polygon points={v.join(" ")} /></clipPath
        >
        <g
          transform="translate({(j % 2 ? 1 : -1) * 15 * flake} {(26 + j * 2) *
            flake}) rotate({(j % 2 ? 34 : -35) * flake})"
        >
          <g clip-path="url(#{id}-shell-{i}-{j})">{@render egg(true)}</g>
        </g>
      {/each}
    </g>
  {/each}
{/snippet}
{#snippet onionLayer(t: number, soft: number)}
  {#each onions as s (s.i)}
    {@const down = ease(t, 0.06 + s.i * 0.018, 0.27 + s.i * 0.018)}
    <g
      transform="translate({mix(83 + 24 * s.x, 146 + 73 * s.x, down)} {mix(
        62 + 7 * s.y,
        120 + 18 * s.y,
        down * down,
      )}) rotate({s.angle + soft * 27}) scale({0.78 - 0.13 * soft})"
      opacity={1 - 0.24 * soft}>{@render onionDie()}</g
    >
  {/each}
{/snippet}
{#if step === 1}
  <OnionPrep
    action={p < 0.34 ? "peel" : "dice"}
    progress={p < 0.34 ? part(p, 0, 0.34) : part(p, 0.34, 1)}
  />
{:else if step === 2}
  <SoupPrep step={2} progress={p} />
{:else if step === 3 || step === 4}
  {@const onion = step === 3 ? part(p, 0.16, 0.79) : 1}
  {@const soft = step === 3 ? ease(p, 0.36, 0.95) : 1}
  {@const water = step === 4 ? ease(p, 0.2, 0.43) - ease(p, 0.44, 0.74) : 0}
  {@const cool = step === 4 ? ease(p, 0.76, 0.98) : 0}
  {@const browned = step === 4 ? ease(p, 0.46, 0.77) : 0}
  {@const stir = step === 3 ? part(p, 0.43, 0.98) : part(p, 0.22, 0.73)}
  <!-- Pull back as the skillet leaves the hob, keeping the cooling mushrooms in view. -->
  <g
    transform="translate({mix(146, 250, cool)} {mix(
      170,
      154,
      cool,
    )}) scale({mix(1, 0.7, cool)})"
  >
    {@render burner(0, 0, 1 - cool)}
  </g>
  <g
    transform="translate({mix(146, 88, cool)} {mix(120, 116, cool) -
      6 * Math.sin(Math.PI * cool)}) scale({mix(
      1,
      0.72,
      cool,
    )}) translate(-146 -120)"
  >
    <Skillet />{@render fat(step === 3 ? ease(p, 0.03, 0.19) : 1, 0.25)}
    {#if step === 3 && p < 0.32}{@render oilBottle(p)}{/if}
    {#if step === 3 && onion < 0.64}<g
        transform="translate({82 -
          95 * ease(onion, 0.47, 0.64)} 65) rotate({16 * onion}) scale(.48)"
        >{@render plate()}</g
      >{/if}
    {@render onionLayer(onion, soft)}
    {#if step === 4}
      {#if water > 0}<ellipse
          cx="146"
          cy="120"
          rx={82 * Math.sqrt(water)}
          ry={24 * Math.sqrt(water)}
          fill="#a18f73"
          stroke="#c5af89"
          opacity=".88"
        />{/if}
      {#if p < 0.38}<g
          transform="translate({85 - 90 * ease(p, 0.25, 0.38)} 59) rotate({18 *
            ease(p, 0, 0.25)}) scale(.54)">{@render plate()}</g
        >{/if}
      {#each fungi as m (m.i)}
        {@const d = ease(p, 0.02 + 0.014 * m.i, 0.18 + 0.014 * m.i)}
        <g
          transform="translate({mix(85 + m.x * 31, 146 + m.x * 75, d)} {mix(
            53 + m.y * 6,
            117 + m.y * 21,
            d * d,
          )}) rotate({m.angle + 16 * browned}) scale({0.9 -
            0.18 * browned} {0.81 - 0.18 * browned})"
          >{@render mushroomFace(browned)}</g
        >
      {/each}
      {#if p > 0.2 && p < 0.87}<g
          opacity={Math.sin(part(p, 0.2, 0.87) * Math.PI)}
          >{@render steam(141, 95, p)}</g
        >{/if}
    {/if}
    {#if stir > 0 && stir < 1}<g
        opacity={ease(stir, 0, 0.09) - ease(stir, 0.9, 1)}
        ><WoodenSpoon
          x={144 + 48 * Math.sin(stir * 13)}
          y={120 + 9 * Math.cos(stir * 13)}
          angle={23 + 13 * Math.sin(stir * 13)}
        /></g
      >{/if}
  </g>
{:else if step === 5}
  {@render burner(160, 168, 1)}<SoupVessel fill="#99bfc2" />
  {#each eggs as [dx, dy, a], i (dx)}
    {@const down = ease(p, i * 0.07, 0.24 + i * 0.07)}
    <g
      transform="translate({160 + dx} {61 +
        dy +
        51 * down}) rotate({a}) scale(.56)">{@render egg(true)}</g
    >
    {#if down < 1}<g
        transform="translate({160 + dx + 3} {68 + dy + 51 * down}) scale(.49)"
        opacity={1 - ease(down, 0.81, 1)}>{@render spoon()}</g
      >{/if}
  {/each}
  <path
    d="M102 113 q51 19 116 0 q-11 13 -59 14 q-43 -1 -57 -14Z"
    fill="#8ebdc5"
    stroke="none"
    opacity=".47"
  />
  {@render bubbles(p, ease(p, 0.16, 0.75))}<g opacity={ease(p, 0.28, 0.8)}
    >{@render steam(158, 90, p)}</g
  >
{:else if step === 6}
  {@render board()}
  {@const drain = ease(p, 0.3, 0.47)}
  <g
    transform="translate(160 {116 + 82 * drain}) scale(1.05 .82)"
    opacity={1 - drain}
    >{@render bowl()}<ellipse rx="63" ry="13" fill="#a3ced3" stroke="none" /></g
  >
  {@render preparedEggs(part(p, 0.48, 1))}
  {#if p < 0.4}{@render pourWater(part(p, 0, 0.4), 164, 111)}{/if}
{:else if step === 7}
  {@render board()}
  {@const travel = part(p, 0.02, 0.97) * cuts.length}{@const n = Math.min(
    cuts.length - 1,
    Math.floor(travel),
  )}{@const phase = travel - n}
  {@const count = Math.min(
    cuts.length,
    Math.floor(travel + 0.51),
  )}{@const edge = count === 0 ? 50 : cuts[count - 1]}
  <clipPath id="{id}-chop"
    ><rect
      x={edge}
      y="85"
      width={Math.max(0, 254 - edge)}
      height="74"
    /></clipPath
  >
  {#if count < cuts.length}<g clip-path="url(#{id}-chop)">
      {#each eggX as x, i (x)}{#if edge < x + 11}<g
            transform="translate({x} 125) rotate({i % 2 ? -21 : 18}) scale(.72)"
            >{@render egg(false)}</g
          >{/if}{/each}
      <g transform="translate(229 126) rotate(-17) scale(.93)"
        >{@render sprig()}</g
      >
    </g>{/if}
  {#each cuts as x, i (x)}{#if i < count}
      {@const d = ease(travel - i, 0.49, 0.93)}
      {#each [-1, 0, 1] as side (side)}<g
          transform="translate({x + side * 5 - 5 * d} {126 +
            side * 6 +
            (4 + (i % 4)) * d}) rotate({i * 11 + side * 16}) scale(.88)"
          >{#if i < 9}{@render eggBit(
              i + side,
            )}{:else}{@render chopped()}{/if}</g
        >{/each}
    {/if}{/each}
  <g
    transform="translate({mix(
      cuts[n],
      cuts[Math.min(n + 1, cuts.length - 1)],
      ease(phase, 0.78, 1),
    )} {95 +
      31 *
        (ease(phase, 0.04, 0.48) -
          ease(phase, 0.52, 0.8))}) rotate(-49) scale(.67)"
    ><ChefKnife transform="translate(48 22)" /></g
  >
{:else if step === 8}
  {@render board()}<BoxGrater />
  {@const t = part(p, 0.03, 0.89) * 4}{@const i = Math.min(
    3,
    Math.floor(t),
  )}{@const phase = t - i}{@const down =
    ease(phase, 0.05, 0.54) - ease(phase, 0.62, 0.94)}
  {@const used = ((i + ease(phase, 0.06, 0.55)) / 4) * 47}
  <g transform="translate({178 - 10 * down} {66 + 48 * down}) rotate(7)">
    <clipPath id="{id}-block"
      ><rect x={-2 + used} y="-30" width="51" height="46" /></clipPath
    >
    <g transform="translate({-used} 0)"
      ><g clip-path="url(#{id}-block)">
        <path
          d="M0 5 L2 -15 L31 -24 L43 -16 L39 8 L9 14Z"
          fill="#efc469"
        /><path d="M0 5 l9 9 2 -20 -9 -9Z" fill="#f7d489" /><path
          d="M2 -15 l9 9 32 -10 -12 -8Z"
          fill="#ffe3a2"
        />
      </g></g
    >
  </g>
  {#each shreds as s (s.i)}{@const d = part(
      p,
      0.07 + s.i * 0.018,
      0.19 + s.i * 0.018,
    )}{#if d > 0}<g
        transform="translate({mix(168 + s.x * 9, 155 + s.x * 43, d)} {mix(
          116 + s.y * 3,
          155 + s.y * 7,
          d * d,
        )}) rotate({s.angle})">{@render bite("cheese")}</g
      >{/if}{/each}
{:else if step === 9}
  <g transform="translate(160 126)"
    >{@render bowl()}
    {#each onions as s (s.i)}<g
        transform="translate({56 * s.x} {11 * s.y}) scale(.64)"
        >{@render onionDie()}</g
      >{/each}
    {#each fungi as m (m.i)}<g
        transform="translate({54 * m.x} {10 * m.y -
          1}) rotate({m.angle}) scale(.64 .52)">{@render mushroomFace(1)}</g
      >{/each}
  </g>
  {@const first = ease(p, 0.21, 0.38)}{@const second = ease(p, 0.63, 0.79)}
  {#each [-1, 1] as side (side)}{@const out = side < 0 ? first : second}<g
      transform="translate({160 + side * (70 + 110 * out)} {55 -
        42 * out}) rotate({side *
        -19 *
        ease(p, side < 0 ? 0 : 0.4, side < 0 ? 0.16 : 0.53)}) scale(.54)"
      >{@render plate()}</g
    >{/each}
  {#each mixins as m (m.i)}
    {@const cheese = m.i % 3 === 2}{@const start = cheese
      ? 0.45 + (m.i % 14) * 0.008
      : 0.02 + (m.i % 24) * 0.007}{@const fall = ease(p, start, start + 0.18)}
    {@const turn = part(p, 0.72, 0.95) * Math.PI * 2}
    <g
      transform="translate({mix(
        cheese ? 230 + 33 * m.x : 90 + 33 * m.x,
        160 + 55 * m.x + 3 * Math.sin(turn + m.i) * Math.sin(turn / 2),
        fall,
      )} {mix(
        53 + 5 * m.y,
        123 + 11 * m.y,
        fall * fall,
      )}) rotate({m.angle}) scale(.72)"
    >
      {#if cheese}{@render bite(
          "cheese",
        )}{:else if m.i % 3 === 0}{@render eggBit(
          m.i,
        )}{:else}{@render chopped()}{/if}
    </g>
  {/each}
  {#each onions as s (s.i)}{@const f = ease(
      p,
      0.32 + 0.005 * s.i,
      0.43 + 0.005 * s.i,
    )}{#if f > 0}<circle
        cx={155 + s.x * 28}
        cy={mix(51, 124 + s.y * 9, f)}
        r="1.3"
        fill={s.i % 2 ? "#faf0ce" : "#514337"}
        stroke="none"
      />{/if}{/each}
  {#if p > 0.58 && p < 0.99}{@const t = part(p, 0.58, 0.99)}<g
      opacity={ease(t, 0, 0.1) - ease(t, 0.9, 1)}
      ><WoodenSpoon
        x={158 + 43 * Math.sin(t * 12)}
        y={124 + 8 * Math.cos(t * 12)}
        angle={24 + 9 * Math.sin(t * 12)}
      /></g
    >{/if}
{/if}
