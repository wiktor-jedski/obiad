<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import BoxGrater from "./BoxGrater.svelte";
  import OnionPrep, { peeledOnion } from "./OnionPrep.svelte";
  import { board, bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { tomato, whole, shower } from "./RatatouilleFood.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import PaellaCatch from "./PaellaCatch.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [0, 1, 2, 3],
    cols = [0, 1, 2, 3, 4, 5];
  const garlicX = [86, 100, 115, 130, 162, 177, 192, 207];
  const mantle =
    "M-48 -15 Q-39 -25 -15 -22 L30 -21 Q43 -17 40 -7 L36 19 Q13 27 -12 23 Q-36 17 -49 1Z";
  function down(phase: number) {
    return ease(phase, 0.04, 0.5) - ease(phase, 0.53, 0.85);
  }
  function gap(n: number, time: number) {
    return 4 * Math.min(n, Math.floor(time) + ease(time % 1, 0.5, 0.88));
  }
</script>

{#snippet knife(x: number, y: number, angle: number, scale: number)}
  <ChefKnife
    transform={"translate(" +
      x +
      " " +
      y +
      ") rotate(" +
      angle +
      ") scale(" +
      scale +
      ")"}
  />
{/snippet}
{#snippet cap()}
  <path
    d="M-23 0 C-25 -14 -16 -22 -4 -21 Q1 -18 6 -21 Q23 -23 25 -2 L24 0Z"
    fill="#d4543d"
    stroke="#844630"
  />
  <path
    d="M-18 -9 q4 -9 13 -9"
    fill="none"
    stroke="#f2a17a"
    stroke-width="2.5"
  /><ellipse cy="0" rx="24" ry="3.5" fill="#e89869" stroke="#a65439" />
{/snippet}

{#if step === 1}
  {#if p < 0.25}<OnionPrep action="peel" progress={part(p, 0, 0.25)} />
  {:else}
    {@render board()}
    {@const cut = part(p, 0.25, 1) * 3}
    {@const n = Math.min(2, Math.floor(cut))}
    {@const phase = cut - n}
    {@const split = ease(cut, 0.5, 0.82)}
    {#each [0, 1] as col (col)}
      {@const side = col * 2 - 1}
      {@const cross = ease(cut, 1.5 + col, 1.83 + col)}
      {#each [0, 1] as row (row)}
        <clipPath id="{id}-q{col}{row}"
          ><rect
            x={col === 0 ? 94 : 147}
            y={row === 0 ? 70 : 115}
            width={col === 0 ? 53 : 50}
            height={row === 0 ? 45 : 40}
          /></clipPath
        >
        <g
          transform="translate({side * 10 * split} {(row * 2 - 1) * 9 * cross})"
          ><g clip-path="url(#{id}-q{col}{row})">{@render peeledOnion()}</g>
          {#if split > 0}<path
              d={row === 0 ? "M147 83 V114" : "M147 115 v30"}
              fill="none"
              stroke="#bca776"
              stroke-width="1.7"
              opacity={split}
            />{/if}
          {#if cross > 0}<path
              d={col === 0 ? "M111 115 h36" : "M147 115 h35"}
              fill="none"
              stroke="#bca776"
              stroke-width="1.7"
              opacity={cross}
            />{/if}
        </g>
      {/each}
    {/each}
    {#if cut < 2.95}{@render knife(
        n === 0 ? 148 : n === 1 ? 116 : 176,
        104 + 16 * down(phase),
        n === 0 ? -79 : -6,
        0.76,
      )}{/if}
  {/if}
  {#each [0, 1, 2, 3, 4] as i (i)}<g
      transform="translate({65 + (i % 3) * 13} {148 +
        Math.floor(i / 3) * 9}) scale(.28) rotate({i * 21})"
      >{@render whole("garlic")}</g
    >{/each}
{:else if step === 5}
  {@const split = ease(p, 0.115, 0.22)}
  <g transform="translate(-2 32) scale(.48 .70)">{@render board()}</g>
  <g transform="translate(202 153) scale(.91 .66)">{@render bowl()}</g>
  <g transform="translate(50 9) scale(.86)"><BoxGrater /></g>
  {#if p < 0.115}
    <g transform="translate(77 118) scale(.88)">{@render tomato(0)}</g>
  {:else}
    {#each [0, 1] as i (i)}
      {@const t = part(p, 0.24 + i * 0.34, 0.58 + i * 0.34)}
      {@const enter = ease(t, 0, 0.16)}
      {@const grate = part(t, 0.16, 0.82)}
      {@const scrape = (1 - Math.cos(6 * Math.PI * grate)) / 2}
      {@const leave = ease(t, 0.83, 1)}
      {@const x = mix(
        mix(77 + (i * 2 - 1) * 17 * split, 199 - 15 * scrape, enter),
        48 + i * 26,
        leave,
      )}
      {@const y =
        mix(
          mix(118 + (i * 2 - 1) * 9 * split, 75 + 43 * scrape, enter),
          138,
          leave,
        ) -
        21 * Math.sin(Math.PI * enter)}
      <g
        transform="translate({x} {y}) rotate({(i ? 180 : 0) * (1 - enter) +
          18 * enter * (1 - leave)})"
      >
        {#if grate < 1}
          <clipPath id="{id}-cap{i}"
            ><rect
              x="-28"
              y="-24"
              width="56"
              height={27 - 24 * grate}
            /></clipPath
          >
          <g transform="translate(0 {22 * grate})"
            ><g clip-path="url(#{id}-cap{i})">{@render cap()}</g></g
          >
        {:else}<path
            d="M-19 1 Q-9 -6 -2 -2 Q7 -7 18 -1 Q10 2 0 2Z"
            fill="#c94f35"
            stroke="#93422d"
          />{/if}
      </g>
    {/each}
  {/if}
  {#if p < 0.23}{@render knife(
      78,
      100 + 21 * down(part(p, 0.01, 0.22)),
      -76,
      0.64,
    )}{/if}
  {@const pulp = (part(p, 0.294, 0.52) + part(p, 0.634, 0.86)) / 2}
  {#if pulp > 0}
    <ellipse
      cx="201"
      cy="154"
      rx={49 * Math.sqrt(pulp)}
      ry={7.8 * Math.sqrt(pulp)}
      fill="#d66d4e"
      stroke="#9f5139"
    />
    {#each [0, 1, 2, 3, 4, 5, 6, 7, 8] as i (i)}{#if pulp > i / 10}<path
          d="M{200 + Math.cos(i * 2.4) * i * 4.3} {154 +
            Math.sin(i * 2.4) * 4} l3 1"
          stroke="#efb681"
          stroke-width="1.8"
        />{/if}{/each}
    {#if (p > 0.3 && p < 0.515) || (p > 0.64 && p < 0.86)}<path
        d="M189 139 l-2 4 m4 -1 -2 5"
        fill="none"
        stroke="#e1815c"
        stroke-width="2.8"
      />{/if}
  {/if}
{:else if step === 6}
  {@render board()}
  {@const cuts = part(p, 0.04, 0.93) * 8}
  {@const n = Math.min(7, Math.floor(cuts))}
  {@const phase = cuts - n}
  {@const done = n + Number(phase >= 0.5)}
  {#each [0, 1] as c (c)}
    {@const local = Math.min(4, Math.max(0, done - 4 * c))}
    {#if local < 4}
      {@const edge = local ? garlicX[c * 4 + local - 1] : 60}
      <clipPath id="{id}-garlic{c}"
        ><rect x={edge} y="78" width={235 - edge} height="71" /></clipPath
      >
      <g clip-path="url(#{id}-garlic{c})"
        ><g transform="translate({103 + c * 76} 123) rotate(-60) scale(1.05)"
          >{@render whole("garlic")}</g
        ></g
      >
    {/if}
  {/each}
  {#each garlicX as x, i (x)}{#if done > i}
      {@const drift = ease(cuts, i + 0.5, i + 0.9)}
      {#each [0, 1, 2, 3, 4, 5, 6] as j (j)}
        <path
          d="M-3 -1 l2 -2 4 1 -1 4 -4 0Z"
          transform="translate({x - 4 + ((j % 3) - 1) * 5 - 4 * drift} {111 +
            Math.floor(j / 3) * 8 +
            6 * drift +
            (i % 3) * 2}) rotate({j * 43})"
          fill="#f2e7bc"
          stroke="#bca777"
          stroke-width="1"
        />
      {/each}
    {/if}{/each}
  {#if p < 0.95}{@render knife(
      mix(garlicX[n], garlicX[Math.min(7, n + 1)], ease(phase, 0.84, 1)),
      103 + 24 * down(phase),
      -68,
      0.78,
    )}{/if}
{:else if step === 7}
  {@render board()}
  <g transform="translate(257 75) scale(.52 .52)"
    >{@render bowl()}
    {#each [-27, 0, 24] as x, i (x)}<g
        transform="translate({x} -3) rotate({i * 58}) scale(.88)"
        ><PaellaCatch kind="shrimp" /></g
      >{/each}</g
  >
  {@const across = part(p, 0.02, 0.32) * 3}
  {@const along = part(p, 0.35, 0.74) * 5}
  {@const scoop = ease(p, 0.78, 0.96)}
  {#if p > 0.66}<g
      transform="translate({116 -
        152 * (1 - ease(p, 0.66, 0.8))} 161) scale(.8 .61)">{@render bowl()}</g
    >{/if}
  <g transform="translate(139 120) scale(1.22)">
    <clipPath id="{id}-mantle"><path d={mantle} /></clipPath>
    {#each rows as row (row)}{#each cols as col (col)}
        {@const dx = mix(gap(col, along), -18 - 0.3 * (-42 + 16 * col), scoop)}
        {@const dy =
          mix(
            gap(row, across),
            32 - 0.79 * (-17 + 12 * row) + 2 * Math.sin(col * 2),
            scoop,
          ) -
          15 * Math.sin(Math.PI * scoop)}
        <g transform="translate({dx} {dy})"
          ><g clip-path="url(#{id}-mantle)">
            <clipPath id="{id}-tile-{row}-{col}"
              ><rect
                x={-50 + 16 * col}
                y={-23 + 12 * row}
                width="16"
                height={row === 3 ? 15 : 12}
              /></clipPath
            >
            <g clip-path="url(#{id}-tile-{row}-{col})"
              ><path
                d={mantle}
                fill="#ecded9"
                stroke="#a08087"
                stroke-width="2.5"
              />
              <path
                d="M-45 0 Q-1 -6 35 0 M-26 12 Q4 5 33 8"
                fill="none"
                stroke="#d5b9b4"
                stroke-width="1.7"
              />
              {#if row > 0 && across >= row - 0.5}<path
                  d="M-50 {-23 + 12 * row}h96"
                  stroke="#a88b88"
                />{/if}
              {#if col > 0 && along >= col - 0.5}<path
                  d="M{-50 + 16 * col} -23v48"
                  stroke="#a88b88"
                />{/if}
            </g>
          </g></g
        >
      {/each}{/each}
    {#if p < 0.32}
      {@const n = Math.min(2, Math.floor(across))}{@render knife(
        -1,
        -30 + 16 * n + 19 * down(across - n),
        2,
        0.93,
      )}
    {:else if p < 0.75}
      {@const n = Math.min(4, Math.floor(along))}{@render knife(
        -34 + 20 * n,
        -13 + 17 * down(along - n),
        -80,
        0.87,
      )}
    {:else if p < 0.96}
      {@render knife(
        3 - 19 * scoop,
        7 + 29 * scoop - 15 * Math.sin(Math.PI * scoop),
        7,
        0.78,
      )}
    {/if}
  </g>
{:else if step === 8}
  {@const wash = ease(p, 0.03, 0.13) - ease(p, 0.75, 0.88)}
  {@const remove = ease(p, 0.26, 0.48)}
  {@const pull = ease(p, 0.5, 0.7)}
  {@const drain = ease(p, 0.76, 0.96)}
  <g transform="translate(149 129) scale(1.10 .83)">{@render bowl()}</g>
  <g transform="translate(266 131) scale(.42 .68)">{@render bowl()}</g>
  {@render shower(127, 52, 59, wash)}
  {#each [0, 1, 2, 3, 4] as i (i)}<g
      transform="translate({103 + (i % 3) * 32} {127 +
        Math.floor(i / 3) * 8}) rotate({-17 + i * 14}) scale(.66)"
      ><PaellaCatch kind="mussel" /></g
    >{/each}
  {#each [0, 1] as i (i)}
    <g
      transform="translate({mix(148 + i * 18, 256 + i * 16, remove)} {mix(
        120 + i * 7,
        130 + i * 3,
        remove,
      ) -
        34 * Math.sin(Math.PI * remove)}) scale(.68)"
      ><PaellaCatch
        kind="mussel"
        cracked={i === 0}
        open={i === 1 ? 0.7 : 0}
      /></g
    >
  {/each}
  <g transform="translate({128 + 20 * drain} {102 + 19 * drain}) rotate(-16)"
    ><PaellaCatch kind="mussel" beard={1 - pull} /></g
  >
  {#if pull > 0 && drain < 1}<path
      d="M{116 - pull * 20} {114 + pull * 9} q-8 9 -15 5 m11 -7 -8 12"
      stroke="#716343"
      fill="none"
      stroke-width="2"
    />{/if}
  {#if p < 0.5}<g
      transform="translate({129 +
        9 * Math.sin(part(p, 0.02, 0.31) * Math.PI * 6)} {90 -
        29 * remove}) rotate(-20)"
      opacity={1 - remove}
      ><path d="M-9 -5 L32 -16 Q38 -14 34 -9 L8 0Z" fill="#b17d50" /><path
        d="M-17 -2 Q-13 -6 4 -5 L8 1 -13 7Z"
        fill="#c9955e"
      /><path
        d="M-12 6 l1 5 m3 -6 2 6 m3 -7 2 5 m3 -7 2 6"
        stroke="#d9c79e"
        stroke-width="3.5"
      /></g
    >
  {:else if p < 0.76}<g
      transform="translate({115 - pull * 20} {114 +
        pull * 9}) rotate(146) scale(.57)">{@render tongs(0.06)}</g
    >{/if}
{/if}
