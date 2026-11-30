<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { pierog, steam, bubbles, plate } from "./PierogiFood.svelte";
  import { burner } from "./RisottoPot.svelte";
  import SoupVessel from "./SoupVessel.svelte";
  import WoodenSpoon from "./WoodenSpoon.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const water = "#a1c8c8";
  const batch = [
    { x: 136, y: 110, a: -14 },
    { x: 178, y: 107, a: 12 },
    { x: 159, y: 120, a: 3 },
  ];
  const plated = [
    [-24, -1, -13],
    [21, -3, 15],
    [0, 9, 0],
  ];
</script>

{#snippet slotted()}
  <path d="M6 -5 L56 -59 Q60 -64 64 -60 Q68 -57 63 -52 L13 1Z" fill="#9cacae" />
  <ellipse rx="22" ry="10" transform="rotate(-10)" fill="#d5ded8" />
  <g stroke="#819495" fill="none" stroke-width="2.3"
    ><path d="M-14 -1 l4 -3 m0 8 12 -9 m-2 10 11 -8" /></g
  >
{/snippet}

{#snippet cooked(size: number, angle: number)}
  <g transform="rotate({angle}) scale({size})">{@render pierog()}</g>
{/snippet}

{#snippet pot(pace: number, heat: number)}
  <g transform="translate(160 172) scale(.87 {heat > 0.67 ? 0.95 : 0.63})"
    >{@render burner(true)}</g
  >
  <SoupVessel fill={water} />{@render bubbles(pace, heat)}
  <g transform="translate(161 96)">{@render steam(pace, heat * 0.72)}</g>
{/snippet}

{#if step === 18}
  {@const tilt = ease(p, 0, 0.19)}{@const leave = ease(p, 0.53, 0.73)}
  <g
    transform="translate({93 - leave * 143} {64 - leave * 22}) rotate({5 +
      tilt * 24}) scale(.41) translate(-160 -125)">{@render board()}</g
  >
  {@render pot(p, 1)}
  {@const swirl = part(p, 0.59, 0.97) * Math.PI * 2}
  {#each batch as item, i (item)}
    {@const slide = ease(p, 0.1 + i * 0.092, 0.25 + i * 0.092)}{@const fall =
      ease(p, 0.25 + i * 0.092, 0.38 + i * 0.092)}
    {@const theta = ((5 + tilt * 24) * Math.PI) / 180}{@const local = mix(
      [-33, 0, 29][i],
      48,
      slide,
    )}
    {@const fromX = 93 + local * Math.cos(theta)}{@const fromY =
      61 + local * Math.sin(theta)}
    {@const x =
      mix(fromX, item.x, fall) +
      6 * Math.sin(swirl + i) * Math.sin(swirl / 2)}{@const y = mix(
      fromY,
      item.y,
      fall,
    )}
    <g transform="translate({x} {y})" opacity={1 - 0.77 * ease(fall, 0.7, 1)}
      >{@render cooked(0.45, item.a * fall + theta * 26 * (1 - fall))}</g
    >
    {#if fall > 0.74}<ellipse
        cx={x}
        cy={item.y + 1}
        rx={18 * part(fall, 0.74, 1)}
        ry={4 * part(fall, 0.74, 1)}
        fill="none"
        stroke="#e2f0e2"
        stroke-width="1.5"
        opacity={1 - ease(p, 0.47 + i * 0.092, 0.6 + i * 0.092)}
      />{/if}
  {/each}
  {@const dip = ease(p, 0.55, 0.67) - ease(p, 0.91, 1)}
  {#if dip > 0}<g opacity={Math.min(1, dip * 3)}
      ><WoodenSpoon
        x={158 + 29 * Math.sin(swirl)}
        y={81 + 33 * dip + 4 * Math.cos(swirl)}
        angle={19 + Math.sin(swirl) * 15}
      /></g
    >{/if}
{:else if step === 19}
  {@render pot(p, 0.58)}
  {#each batch as item, i (item)}{@const rise = ease(
      p,
      0.04 + i * 0.07,
      0.3 + i * 0.07,
    )}
    <g
      transform="translate({item.x} {item.y +
        2 -
        8 * rise +
        Math.sin(p * 15 + i) * rise})"
      opacity={0.23 + 0.77 * rise}
      >{@render cooked(0.45 + 0.047 * rise, item.a)}</g
    >
    <path
      d="M{item.x - 14} {item.y + 1} q12 3 25 -1"
      fill="none"
      stroke="#d5e7db"
      stroke-width="1.4"
      opacity={rise}
    />
  {/each}
  <!-- The timing starts only after surfacing, not when the dumplings go in. -->
  {@const after = part(p, 0.44, 0.98)}
  <g transform="translate(254 76)" opacity={ease(p, 0.4, 0.48)}>
    <rect x="-5" y="-26" width="10" height="8" rx="2" fill="#8ea29d" /><circle
      r="20"
      fill="#f2ead5"
      stroke="#758783"
    />
    <circle r="15.5" fill="none" stroke="#ced6c8" stroke-width="2" /><circle
      r="15.5"
      transform="rotate(-90)"
      fill="none"
      stroke="#bb8856"
      stroke-width="2.5"
      pathLength="1"
      stroke-dasharray="{after} 2"
    />
    <path
      d="M0 0 V-12"
      transform="rotate({after * 360})"
      stroke="#685544"
    /><circle r="1.8" fill="#685544" />
    <text
      x="0"
      y="34"
      text-anchor="middle"
      font-size="11"
      fill="#554a3b"
      stroke="none">2 min</text
    >
  </g>
{:else if step === 20}
  <!-- Move the station aside to make room for the plate; keep each dumpling tied to the spoon until it slides off. -->
  {@const shift = ease(p, 0, 0.15)}{@const potX =
    160 - 72 * shift}{@const potY = 112 + 5 * shift}{@const scale =
    1 - 0.19 * shift}
  {@const run = part(p, 0.15, 0.98) * 3}{@const n = Math.min(
    2,
    Math.floor(run),
  )}{@const f = run - n}
  {@const item = batch[n]}{@const over = ease(f, 0.44, 0.72)}{@const back =
    ease(f, 0.83, 1)}{@const dip = ease(f, 0.025, 0.19) - ease(f, 0.19, 0.39)}
  {@const srcX = potX + (item.x - 160) * scale}{@const srcY =
    potY + (item.y - 112 - 6) * scale}
  {@const targetX = 230 + plated[n][0]}{@const targetY = 139 + plated[n][1]}
  {@const next = batch[Math.min(2, n + 1)]}
  {@const x = mix(
    mix(srcX, targetX, over),
    potX + (next.x - 160) * scale,
    back,
  )}
  {@const y = mix(
    mix(srcY - 20 + 24 * dip, targetY - 2, over) -
      Math.sin(over * Math.PI) * 18,
    potY + (next.y - 112 - 6) * scale - 20,
    back,
  )}
  <g transform="translate({potX} {potY}) scale({scale}) translate(-160 -112)"
    >{@render pot(p, 0.38)}</g
  >
  <g transform="translate({230 + 107 * (1 - shift)} 141)">{@render plate()}</g>
  {#each batch as b, i (b)}
    {#if i > n || (i === n && f < 0.19)}<g
        transform="translate({potX + (b.x - 160) * scale} {potY +
          (b.y - 112 - 6) * scale})">{@render cooked(0.49 * scale, b.a)}</g
      >{/if}
    {#if i < n || (i === n && f >= 0.81)}<g
        transform="translate({230 + plated[i][0]} {139 + plated[i][1]})"
        >{@render cooked(0.61, plated[i][2])}</g
      >{/if}
  {/each}
  {#if p >= 0.12}<g
      transform="translate({x} {y}) rotate({-24 * ease(f, 0.72, 0.81) +
        24 * back}) scale(.82)"
      opacity={ease(p, 0.12, 0.17) - ease(p, 0.96, 1)}>{@render slotted()}</g
    >{/if}
  {#if f >= 0.19 && f < 0.81}
    {@const off = ease(f, 0.72, 0.81)}
    <g transform="translate({x} {mix(y - 3, targetY, off)})"
      >{@render cooked(
        mix(0.49 * scale, 0.61, over),
        mix(item.a, plated[n][2], over),
      )}</g
    >
    {#if f < 0.53}{#each [-6, 3, 8] as dx (dx)}<path
          d="M{x + dx} {y + 5 + ((f * 61 + dx + 12) % 12)} v3"
          stroke="#82b8c2"
          stroke-width="1.8"
          opacity={ease(f, 0.19, 0.27) - ease(f, 0.45, 0.53)}
        />{/each}{/if}
  {/if}
{:else}
  <!-- Keep the pierogi plain. All three condiments remain separate choices. -->
  {@const serve = ease(p, 0.04, 0.9)}
  {#each [81, 160, 239] as x, i (x)}
    <g
      transform="translate({x} {75 - 12 * (1 - serve)}) scale(.43)"
      opacity={ease(p, 0.02, 0.36)}
    >
      {@render bowl()}
      {#if i === 0}
        <ellipse rx="56" ry="11" fill="#b78c55" stroke="none" />
        {#each [-39, -20, 0, 16, 34] as dx, j (dx)}<path
            d="M{dx - 4} {-4 + (j % 2) * 4} q8 -8 16 1 q-6 7 -14 5Z"
            fill="#c79b61"
            stroke="#987447"
            stroke-width="2"
          />{/each}
      {:else if i === 1}<path
          d="M-44 1 Q-42 -7 -28 -6 Q-25 -14 -12 -10 Q-6 -19 6 -16 Q20 -13 26 -6 Q43 -7 45 2 Q40 10 -1 9 Q-32 10 -44 1Z"
          fill="#fff6df"
          stroke="#d0c6a9"
        /><path d="M-18 -3 q10 -7 20 -4" stroke="#ddd2b8" fill="none" />
      {:else}<ellipse rx="56" ry="11" fill="#f8f2de" stroke="#d7cebb" /><path
          d="M-21 -2 q8 -5 26 -2 q8 3 -2 5"
          fill="none"
          stroke="#ded5bf"
        />{/if}
    </g>
  {/each}
  <g
    transform="translate({mix(230, 160, serve)} {mix(
      141,
      140,
      serve,
    )}) scale({1 + 0.34 * serve})"
  >
    {@render plate()}
    {#each plated as [x, y, a] (x)}<g transform="translate({x} {y - 2})"
        >{@render cooked(0.61, a)}</g
      >{/each}
  </g>
{/if}
