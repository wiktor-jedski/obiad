<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import SalmonFillet from "./SalmonFillet.svelte";
  import Skillet from "./Skillet.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import {
    board,
    bowl,
    spoon,
    ease,
    mix,
    part,
  } from "./ZucchiniKitchen.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { plate, probe } from "./BreadOmeletteFood.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const halves = [0, 1];
  const seeds = Array.from({ length: 24 }, (_, i) => ({
    i,
    dx: ((i * 17) % 47) - 23,
    dy: ((i * 5) % 9) - 5,
    a: i * 61,
  }));
  const startX = [105, 177],
    startY = [113, 130];
</script>

<defs>
  <clipPath id="{id}-0"
    ><rect x="-38" y="-24" width="30" height="36" /></clipPath
  >
  <clipPath id="{id}-1"><rect x="-8" y="-24" width="46" height="36" /></clipPath
  >
</defs>
{#snippet fish(
  i: number,
  glaze: number,
  cooked = false,
  skin = false,
  seared = Number(cooked),
)}
  <g transform="translate({i ? -13 : 21} 0)"
    ><g clip-path="url(#{id}-{i})">
      <SalmonFillet {cooked} />
      {#if seared > 0}<path
          d="M-31 -.5 Q-11 5.2 4 5.2 Q21 6 31 2.5"
          stroke="#efc49b"
          stroke-width="2.1"
          fill="none"
          opacity={seared}
        />{/if}
      <path
        d="M-34 -8 Q-31 -20 -17 -19 Q-3 -19 11 -13 L32 -5 Q35 -2 31 -1 Q0 5 -26 -3Z"
        fill={skin ? "#6c5345" : "#913e19"}
        stroke="none"
        opacity={skin ? 0.96 : 0.63 * glaze}
      />
      {#if skin}<path
          d="M-29 -12 q4 3 6 0 m4 4 q4 3 7 0 m6 2 6 0 m3 4 5 -1 M-15 -14 q3 4 6 1"
          stroke="#b69b79"
          fill="none"
          stroke-width="1.3"
        />{/if}
      <path
        d="M-28 -13 Q-24 -17 -19 -16 M-13 -13 q4 -2 7 0 M2 -9 q4 -1 8 1 M17 -6 l6 2"
        stroke="#ffdfa2"
        stroke-width="1.35"
        fill="none"
        opacity={glaze}
      />
      <path
        d="M-8 -17 v18"
        stroke={cooked ? "#e7b689" : "#e47e64"}
        stroke-width="1.2"
      />
    </g></g
  >
{/snippet}
{#snippet sauceBowl(amount: number)}
  {@render bowl()}<ellipse
    rx={62 * Math.sqrt(amount)}
    ry={12 * amount}
    cy="1"
    fill="#894a29"
    stroke="#62402c"
    stroke-width="1.1"
  /><path
    d="M-43 0 q10 -5 22 -5"
    fill="none"
    stroke="#cd9054"
    opacity={amount}
    stroke-width="1.7"
  />
{/snippet}
{#snippet cup(amount: number)}
  <path
    d="M13 -3 q17 -3 14 7 q-1 6 -16 7"
    fill="none"
    stroke="#789396"
    stroke-width="4"
  /><path d="M-17 -5 l3 19 q13 7 28 0 l3 -19Z" fill="#a2c6c1" /><ellipse
    cy="-4"
    rx="17"
    ry="5"
    fill="#e2e8d6"
  /><ellipse
    cy="-4"
    rx={14 * amount}
    ry={3.4 * amount}
    fill="#824724"
    stroke="none"
  />
{/snippet}
{#snippet pan(oil: number)}
  <g transform="translate(146 170) scale(1.13 .8)">{@render burner(oil > 0)}</g
  ><Skillet />
  {#if oil > 0}<ellipse
      cx="146"
      cy="121"
      rx={86 * Math.sqrt(oil)}
      ry={27 * Math.sqrt(oil)}
      fill="#88805a"
      stroke="none"
    /><path
      d="M80 120 q7 -9 29 -12 M173 142 q19 -3 26 -6"
      stroke="#ccbb7e"
      opacity={oil}
      fill="none"
      stroke-width="2"
    />{/if}
{/snippet}
<g
  stroke="#493c33"
  stroke-width="2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1}
    {@const press = ease(p, 0.16, 0.51) - ease(p, 0.57, 0.83)}{@const split =
      ease(p, 0.51, 0.84)}
    {@render board()}
    <g transform="translate(161 132) scale(2.35 1.65)">
      {#if p < 0.51}<SalmonFillet />{:else}
        {#each halves as i (i)}<g
            transform="translate({(i ? 7 : -7) * split} 0)"
            clip-path="url(#{id}-{i})"><SalmonFillet /></g
          >{/each}
      {/if}
    </g>
    {#if p < 0.96}<ChefKnife
        transform={`translate(${143 + 15 * ease(p, 0.76, 0.96)} ${128 - 39 * (1 - press) - 38 * ease(p, 0.76, 0.96)}) rotate(-98) scale(.91)`}
      />{/if}
  {:else if step === 2}
    {@const whisk = ease(p, 0.06, 0.47)}{@const decant =
      ease(p, 0.51, 0.67) - ease(p, 0.81, 0.97)}{@const reserved = ease(
      p,
      0.65,
      0.82,
    )}
    <g transform="translate(238 134)">{@render cup(reserved)}</g>
    <g
      transform="translate({mix(126, 176, decant)} {mix(
        118,
        81,
        decant,
      )}) rotate({25 * decant})"
    >
      {@render sauceBowl(1 - 0.42 * reserved)}
      {#if whisk < 1}<g opacity={1 - whisk} stroke="none"
          ><ellipse cx="10" cy="-1" rx="20" ry="5.3" fill="#ca8b39" /><ellipse
            cx="-23"
            cy="2"
            rx="11"
            ry="3"
            fill="#c5ac7d"
          /></g
        >{/if}
    </g>
    {#if p < 0.52}<g
        transform="translate({127 + 20 * Math.sin(whisk * 5 * Math.PI)} {117 +
          3 * Math.sin(whisk * 10 * Math.PI) -
          42 * ease(p, 0.43, 0.52)}) rotate(19) scale(.9)"
        opacity={1 - ease(p, 0.46, 0.52)}><BalloonWhisk /></g
      >{/if}
    {#if p > 0.645 && p < 0.827}<path
        d="M{mix(126, 176, decant) + 64 * decant} {mix(118, 81, decant) +
          29 * decant} Q240 119 237 130"
        fill="none"
        stroke="#98602e"
        stroke-width={5 * (ease(p, 0.645, 0.68) - ease(p, 0.795, 0.827))}
      />{/if}
  {:else if step === 3}
    {@const chill = ease(p, 0.69, 0.97)}{@const cover = ease(p, 0.56, 0.67)}
    {#if chill > 0}<g
        transform="translate({229 - 81 * chill} 15)"
        opacity={chill}
        ><rect
          x="-65"
          y="0"
          width="135"
          height="130"
          rx="8"
          fill="#b5cdce"
        /><rect
          x="-56"
          y="8"
          width="117"
          height="111"
          rx="4"
          fill="#e4eeea"
        /><path d="M-53 96 H59" stroke="#709195" stroke-width="4" /><path
          d="M-48 38 h103"
          stroke="#b4c9c7"
        /></g
      >{/if}
    <g
      transform="translate({mix(128, 150, chill)} {mix(
        122,
        81,
        chill,
      )}) scale({mix(1, 0.57, chill)})"
    >
      {@render sauceBowl(0.7)}
      {#each halves as i (i)}
        {@const t = ease(p, 0.015 + i * 0.105, 0.25 + i * 0.105)}{@const turn =
          ease(p, 0.31 + i * 0.053, 0.47 + i * 0.053)}
        <g
          transform="translate({mix(i ? 76 : -62, i ? 23 : -22, t)} {mix(
            -59 + i * 8,
            i ? 6 : 1,
            t,
          ) -
            13 * Math.sin(turn * Math.PI)}) scale(.98 {0.8 -
            0.69 * Math.sin(turn * Math.PI)})"
        >
          {#if t < 1 || (turn > 0 && turn < 1)}<g
              transform="translate(0 2) scale(.7)">{@render spatula()}</g
            >{/if}{@render fish(i, turn)}
        </g>
      {/each}
      {#if cover > 0}<g
          opacity={cover}
          transform="translate(0 {-25 * (1 - cover)})"
          ><ellipse rx="71" ry="17" fill="#c9dad2" /><rect
            x="-12"
            y="-11"
            width="24"
            height="7"
            rx="3"
            fill="#829ea1"
          /></g
        >{/if}
    </g><g transform="translate(238 134)">{@render cup(1)}</g>
  {:else if step >= 4 && step <= 6}
    {@const oil = step === 4 ? ease(p, 0.11, 0.41) : 1}
    {@render pan(oil)}
    {#if step === 4}
      {@render oilBottle(p * 0.55)}
      {#each [-1, 1] as s (s)}<g opacity={ease(p, 0.52, 0.9)}
          ><path
            d="M{143 + s * 41} 130 q{8 * s} -3 {15 * s} 0 t{13 * s} 0"
            stroke="#e1cb8e"
            fill="none"
          /></g
        >{/each}
    {:else}
      {@const pour = ease(p, 0.34, 0.47) - ease(p, 0.55, 0.69)}
      {#if step === 5}
        {@const waste = ease(p, 0.68, 0.85)}{@const gone = ease(p, 0.84, 0.97)}
        <g
          transform="translate({62 - 105 * gone} {48 - 6 * waste}) rotate({55 *
            waste}) scale(.53 .42)">{@render sauceBowl(0.7 * (1 - waste))}</g
        >
        {#if waste > 0 && gone < 1}<g
            opacity={Math.min(1, 4 * waste) * (1 - gone)}
            ><path d="M67 71 h31 l-4 23 H72Z" fill="#87938e" /><path
              d="M64 70 h37"
              stroke="#5d6863"
              stroke-width="4"
            />{#if waste < 1}<path
                d="M82 61 v10"
                stroke="#875033"
                stroke-width="3"
              />{/if}</g
          >{/if}
      {/if}
      {#each halves as i (i)}
        {@const load =
          step === 5
            ? ease(p, 0.03 + i * 0.24, 0.34 + i * 0.24)
            : 1}{@const flip =
          step === 6 ? ease(p, 0.035 + i * 0.105, 0.255 + i * 0.105) : 0}
        {@const size = mix(0.69, 1.58, load)}
        {@const seared =
          step === 5 ? ease(p, 0.34 + i * 0.24, 0.71 + i * 0.21) : 1}
        {#if seared > 0}
          <g opacity={seared} fill="none" stroke="#ead19e" stroke-width="1.25">
            {#each [-18, 3, 19] as dx, j (dx)}
              {@const bubble = (p * 5 + j * 0.29) % 1}
              <ellipse
                cx={startX[i] + dx}
                cy={startY[i] + 6 - 2 * bubble}
                rx={1.2 + 1.8 * bubble}
                ry={0.7 + 1.1 * bubble}
                opacity={1 - 0.75 * bubble}
              />
            {/each}
          </g>
        {/if}
        <g
          transform="translate({mix(59 + i * 11, startX[i], load)} {mix(
            48 + i * 2,
            startY[i],
            load,
          ) -
            13 * Math.sin(Math.PI * load) -
            19 * Math.sin(Math.PI * flip)})"
        >
          {#if (load > 0 && load < 1) || (flip > 0 && flip < 1)}<g
              transform="translate(2 2) scale(.88)">{@render spatula()}</g
            >{/if}
          <g
            transform="scale({size} {mix(0.6, 1.13, load) *
              (1 - 0.91 * Math.sin(Math.PI * flip))})"
            >{@render fish(
              i,
              0.73 + 0.27 * flip,
              flip > 0.5,
              flip > 0.5,
              seared,
            )}</g
          >
        </g>
      {/each}
      {#if step === 6}
        {#if p < 0.72}<g
            transform="translate({216 + 85 * ease(p, 0.62, 0.72)} {64 -
              21 * pour}) rotate({-68 * pour})"
            >{@render cup(1 - ease(p, 0.44, 0.58))}</g
          >{/if}
        {#if p > 0.407 && p < 0.59}<path
            d="M202 54 Q194 65 179 112"
            fill="none"
            stroke="#964e24"
            stroke-width={4 * (ease(p, 0.407, 0.46) - ease(p, 0.55, 0.59))}
          />{/if}
        <path
          d="M83 125 q21 14 55 7 M149 140 q25 5 54 -4"
          stroke="#99582e"
          fill="none"
          stroke-width="4"
          opacity={ease(p, 0.44, 0.57)}
        />
        {@const insert = ease(p, 0.65, 0.83)}{#if insert > 0}<g
            transform="translate({mix(127, 101, insert)} {mix(
              71,
              106,
              insert,
            )}) scale(.86)"
            opacity={Math.min(1, insert * 4)}>{@render probe(63, p > 0.83)}</g
          >{/if}
      {/if}
    {/if}
  {:else if step === 7}
    {@const panAway = ease(p, 0.5, 0.75)}
    <g transform="translate({-9 - 180 * panAway} -9) scale(.63)"
      >{@render pan(1)}</g
    >
    <g transform="translate(182 145) scale(1.28 1.25)">{@render plate()}</g>
    {#each halves as i (i)}
      {@const t = ease(p, 0.025 + i * 0.18, 0.32 + i * 0.18)}{@const x =
        154 + i * 60}{@const y = 139 + i * 13}
      <g
        transform="translate({mix(-9 + startX[i] * 0.63, x, t)} {mix(
          -9 + startY[i] * 0.63,
          y,
          t,
        ) -
          24 * Math.sin(t * Math.PI)})"
      >
        {#if t > 0 && t < 1}<g transform="translate(0 2) scale(.85)"
            >{@render spatula()}</g
          >{/if}
        <g
          transform="scale({mix(0.99, 1.6, t)} {mix(0.72, 1.3, t) *
            (1 - 0.7 * Math.sin(t * Math.PI))})"
          >{@render fish(i, 1, true, t < 0.5)}</g
        >
      </g>
    {/each}
    {@const sprinkle = part(p, 0.54, 0.87)}
    {#if sprinkle > 0 && p < 0.94}<g
        transform="translate({147 + 74 * sprinkle} {61 -
          30 * ease(p, 0.85, 0.94)}) rotate({-20 -
          18 * Math.sin(sprinkle * 20)}) scale(.7)"
        opacity={1 - ease(p, 0.87, 0.94)}
        >{@render spoon()}<ellipse
          rx={9 * (1 - sprinkle)}
          ry="3"
          cy="-2"
          fill="#f2d6a5"
        /></g
      >{/if}
    {#each seeds as s (s.i)}{@const i = s.i < 12 ? 0 : 1}{@const a =
        0.54 + s.i * 0.012}{@const f = ease(p, a, a + 0.12)}
      {#if f > 0}<ellipse
          transform="translate({mix(
            147 + 74 * part(a, 0.54, 0.87),
            154 + i * 60 + s.dx * 0.72,
            f,
          )} {mix(62, (i ? 145 : 125) + s.dy, f * f)}) rotate({s.a})"
          rx="2.3"
          ry="1.1"
          fill="#ffebba"
          stroke="#a27c54"
          stroke-width=".65"
        />{/if}
    {/each}
    {#if p > 0.54}{@render steam(177, 113, p)}{/if}
  {/if}
</g>
