<svelte:options namespace="svg" />

<script module lang="ts">
  export { tongs };
  /** Salt or pepper shaker moving over x, with its holes at about y=63. */
  export { shaker };
</script>

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import KatsuCutlet from "./KatsuCutlet.svelte";
  import { board, bowl, part, ease, mix } from "./ZucchiniKitchen.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const trayXs = [55, 159, 263];
  const crumbs = Array.from({ length: 47 }, (_, i) => {
    const a = i * 2.39996,
      r = Math.sqrt((i + 0.5) / 47);
    return { i, x: 54 * r * Math.cos(a), y: 10 * r * Math.sin(a), a: i * 31 };
  });
  const flakes = Array.from({ length: 14 }, (_, i) => ({
    i,
    dx: ((i * 17) % 64) - 32,
    dy: ((i * 5) % 21) - 10,
  }));
</script>

{#snippet tongs(open: number)}
  <!-- The scalloped jaws meet the near edge of the food; the hinge stays together. -->
  <g fill="none" stroke-linecap="round">
    <path
      d="M{-5 - open * 7} -1 Q10 -20 38 -52 Q43 -59 47 -54 Q51 -50 44 -42 L{6 +
        open * 8} 1"
      stroke="#435052"
      stroke-width="6.3"
    />
    <path
      d="M{-5 - open * 7} -1 Q10 -20 38 -52 Q43 -59 47 -54 Q51 -50 44 -42 L{6 +
        open * 8} 1"
      stroke="#afbfbd"
      stroke-width="3.4"
    />
  </g>
  {#each [-1, 1] as s (s)}<path
      d="M-4 -1 q3 -4 7 -4 l2 6 -4 5 -4 -1Z"
      transform="translate({s * (6 + open * 7)} 0) rotate(29)"
      fill="#667875"
      stroke-width="1"
    />{/each}
{/snippet}
{#snippet trays(beaten: number, leave: number)}
  {#each trayXs as x, i (x)}<g
      transform="translate({x} {137 + 70 * leave}) scale(.69 .66)"
    >
      {@render bowl()}
      {#if i === 1}
        <ellipse rx="62" ry="13" fill="#dfdbc0" stroke="none" /><ellipse
          cx={-8 + 8 * beaten}
          rx={mix(19, 61, beaten)}
          ry={mix(11, 13, beaten)}
          cy={-3 * (1 - beaten)}
          fill="#edbc5d"
          stroke="#c79743"
          stroke-width="1.1"
        />
        <path
          d="M-16 -7 q8 -5 16 -3"
          stroke="#ffe49a"
          fill="none"
          opacity={1 - beaten}
        />
      {:else if i === 0}
        <path
          d="M-63 2 Q-34 -11 -11 -12 Q13 -18 33 -10 L59 -2 Q51 10 5 13 Q-40 14 -63 2Z"
          fill="#f4ead1"
          stroke="#cbbfa5"
          stroke-width="1.2"
        />
        <path
          d="M-17 -6 q14 -5 22 -2 M14 6 l11 -2"
          fill="none"
          stroke="#dacdb1"
        />
      {:else}
        <ellipse rx="61" ry="13" fill="#d5b17b" stroke="#b48c56" />
        {#each crumbs as c (c.i)}<path
            d="M-2 -1 l3 -.9 2 2 -4 1Z"
            transform="translate({c.x} {c.y}) rotate({c.a})"
            fill={c.i % 2 ? "#f4d9a7" : "#bd935e"}
            stroke="none"
          />{/each}
      {/if}
    </g>{/each}
{/snippet}
{#snippet shaker(x: number, pepper: boolean, t: number)}
  <g
    transform="translate({x + 5 * Math.sin(t * 7 * Math.PI)} {58 +
      3 * Math.sin(t * 9 * Math.PI)}) rotate({-14 +
      8 * Math.sin(t * 6 * Math.PI)})"
  >
    <rect
      x="-9"
      y="-24"
      width="19"
      height="25"
      rx="4"
      fill={pepper ? "#957050" : "#ede7d3"}
    /><path d="M-10 -2 h21 v7 q-10 4 -21 0Z" fill="#9caaa6" /><path
      d="M-5 4 h1 m5 0 h1"
      stroke="#535b57"
      stroke-width="1.4"
    />
  </g>
{/snippet}
{#if step === 12}
  {@const beat = part(p, 0.12, 0.87)}
  {@render trays(ease(beat, 0.06, 0.91), 0)}
  <g
    transform="translate({159 + 11 * Math.sin(beat * 9 * Math.PI)} {136 +
      3 * Math.cos(beat * 14 * Math.PI) -
      25 * ease(p, 0.86, 0.98)}) rotate({16 +
      8 * Math.sin(beat * 9 * Math.PI)}) scale(.83)"
    opacity={1 - ease(p, 0.88, 1)}><BalloonWhisk /></g
  >
{:else if step === 13}
  {@render board()}
  <path
    d="M61 139 l29 -50 148 -7 23 64 -131 10Z"
    fill="#ece7d4"
    stroke="#c8baa0"
  />
  {@const t = part(p, 0.055, 0.82) * 3}{@const k = Math.min(
    2,
    Math.floor(t),
  )}{@const phase = t - k}
  {@const hit = ease(phase, 0.12, 0.48) - ease(phase, 0.52, 0.79)}{@const flat =
    (Math.floor(t) + ease(phase, 0.45, 0.52)) / 3}
  <g
    transform="translate(153 126) scale({0.88 +
      0.23 * Math.min(flat, 1)} {1.02 - 0.25 * Math.min(flat, 1)})"
    ><KatsuCutlet /></g
  >
  <path
    d="M68 137 l24 -55 140 1 22 58 -122 13Z"
    fill="#fff6df"
    fill-opacity=".42"
    stroke="#c6bda8"
  /><path d="M84 131 l20 -39 M223 96 l15 35" fill="none" stroke="#fff8e4" />
  {#if p < 0.94}<g
      transform="translate({125 +
        25 * k +
        (k < 2 ? 25 * ease(phase, 0.8, 1) : 0)} {101 +
        12 * hit -
        43 * (1 - hit) -
        43 * ease(p, 0.82, 0.94)}) rotate(-8)"
      ><path
        d="M-4 -20 L32 -62 q5 -6 11 -1 q3 4 -1 9 L9 -13Z"
        fill="#b0865e"
      /><path
        d="M-21 -23 l29 -5 15 11 -3 17 -31 5 -13 -10Z"
        fill="#9ca8a7"
      /><path d="M-12 -9 L19 -15 L20 0 -11 5Z" fill="#c6ceca" /><path
        d="M-10 4 l4 -3 3 2 4 -3 3 2 4 -3 4 2"
        fill="none"
        stroke="#697573"
        stroke-width="1.5"
      /></g
    >{/if}
  {#if p > 0.83}<g opacity={ease(p, 0.83, 0.94)}
      ><path
        d="M231 121 h7 m-3 0 v9 m-4 0 h7"
        fill="none"
        stroke="#695849"
        stroke-width="1.6"
      /><text x="240" y="132" font-size="11" fill="#5b493b" stroke="none"
        >1 cm</text
      ></g
    >{/if}
{:else if step === 14}
  {@render board()}
  {@const roll = ease(p, 0.36, 0.57)}
  <g
    transform="translate(153 {125 -
      13 * Math.sin(roll * Math.PI)}) scale(1.11 {0.77 *
      (1 - 0.89 * Math.sin(roll * Math.PI))})"
    ><KatsuCutlet
      season={roll > 0.5 ? ease(p, 0.6, 0.87) : ease(p, 0.06, 0.32)}
    /></g
  >
  {#if roll > 0 && roll < 1}<g
      transform="translate(173 {113 -
        10 * Math.sin(roll * Math.PI)}) scale(.81)">{@render tongs(0)}</g
    >{/if}
  {#each [0, 0.54] as start (start)}
    {@const t = part(p, start, start + 0.35)}
    {#if t < 1 && p >= start}<g opacity={1 - ease(t, 0.83, 1)}
        >{@render shaker(121, false, t)}{@render shaker(175, true, t)}</g
      >{/if}
    {#each flakes as f (f.i)}{@const d = part(
        t,
        0.06 + f.i * 0.028,
        0.38 + f.i * 0.033,
      )}{#if d > 0 && d < 1}<circle
          cx={mix(f.i % 2 ? 175 : 121, 151 + f.dx, d)}
          cy={mix(64, 124 + f.dy, d * d)}
          r="1.3"
          fill={f.i % 2 ? "#554335" : "#fff8df"}
          stroke="none"
        />{/if}{/each}
  {/each}
{:else}
  {@const stage = step - 15}{@const cx = trayXs[stage]}
  {@const down = ease(p, 0.06, 0.31)}{@const flip = ease(
    p,
    0.36,
    0.59,
  )}{@const lift = ease(p, 0.65, 0.88)}
  {@const x =
    mix(stage ? cx - 53 : 37, cx, down) +
    lift * (stage === 2 ? 0 : 51) +
    Math.sin(8 * Math.PI * part(p, 0.69, 0.87)) * (stage === 0 ? 2 : 0) * lift}
  {@const y = mix(87, 137, down) - 13 * Math.sin(flip * Math.PI) - 50 * lift}
  {@const coating =
    stage + 0.45 * ease(p, 0.28, 0.35) + 0.55 * ease(p, 0.52, 0.68)}
  {@render trays(1, step === 17 ? ease(p, 0.9, 0.99) : 0)}
  {#if step === 17}<g opacity={ease(p, 0.89, 0.98)}
      ><path
        d="M191 108 l19 -13 86 -2 12 22 -106 4Z"
        fill="#e6ece2"
        stroke="#90aaa5"
      /></g
    >{/if}
  <g
    transform="translate({x} {y +
      (step === 17 ? 15 * ease(p, 0.88, 0.98) : 0)}) scale(.65 {0.52 *
      (1 - 0.92 * Math.sin(flip * Math.PI))})"
    ><KatsuCutlet {coating} season={1} /></g
  >
  {#if step !== 17 || p < 0.98}<g
      transform="translate({x +
        15 +
        20 * (step === 17 ? ease(p, 0.88, 0.98) : 0)} {y -
        5 -
        26 * (step === 17 ? ease(p, 0.88, 0.98) : 0)}) scale(.8)"
      opacity={step === 17 ? 1 - ease(p, 0.88, 0.98) : 1}>{@render tongs(0)}</g
    >{/if}
  {#each flakes as f (f.i)}
    {@const d = part(p, 0.665 + f.i * 0.009, 0.795 + f.i * 0.011)}
    {#if d > 0 && d < 1 && stage !== 2}<ellipse
        cx={cx + (stage ? 12 : 26) * d + f.dx * 0.51}
        cy={mix(117 - f.i * 0.75, 134, d * d)}
        rx={stage === 1 ? 1.5 : 1.9}
        ry={stage === 1 ? 3 : 1.1}
        fill={stage === 1 ? "#e6b458" : "#f3e7cf"}
        stroke="none"
      />{/if}
  {/each}
{/if}
