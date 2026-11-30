<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, mix, part } from "./ZucchiniKitchen.svelte";

  // Each strand has a straight (dry) and a curled (cooked) shape with matching control points.
  const strands = Array.from({ length: 17 }, (_, i) => {
    const angle = i * 2.4,
      radius = 0.62 + (0.34 * (i % 5)) / 4;
    const points = Array.from({ length: 10 }, (_, j) => {
      const a = angle + j * 0.87;
      return [
        58 * radius * Math.cos(a) + 6 * Math.sin(i + j),
        12 * radius * Math.sin(a) + (i % 4) * 2 - 4,
      ];
    });
    const dry = points.map((_, j) => [
      (i - 8) * 1.65 + j * 1.5,
      -j * (8.5 + (i % 3) * 0.2),
    ]);
    const cooked = path(points);
    return { points, dry, cooked };
  });
  function path(points: number[][]) {
    const [start, ...rest] = points;
    return `M${start.join(" ")} C${rest.map((p) => p.join(" ")).join(" ")}`;
  }
  function bend(s: (typeof strands)[number], soft: number) {
    if (soft === 1) return s.cooked;
    return path(
      s.dry.map(([x, y], i) => [
        mix(x, s.points[i][0], soft),
        mix(y, s.points[i][1], soft),
      ]),
    );
  }
  const dice = Array.from({ length: 15 }, (_, i) => {
    const r = Math.sqrt((i + 0.6) / 15),
      a = i * 2.4;
    return {
      x: 65 * r * Math.cos(a),
      y: 15 * r * Math.sin(a),
      a: 12 * Math.sin(i * 3),
      n: i,
    };
  }).sort((a, b) => a.y - b.y);
  const grains = Array.from({ length: 28 }, (_, i) => ({
    x: 54 * Math.cos(i * 2.4) * Math.sqrt(i / 28),
    y: 11 * Math.sin(i * 2.4) * Math.sqrt(i / 28),
  }));
  const bubbles = Array.from({ length: 12 }, (_, i) => ({
    x: 49 * Math.cos(i * 2.4) * Math.sqrt((i + 1) / 12),
    y: 10 * Math.sin(i * 2.4) * Math.sqrt((i + 1) / 12),
  }));
  function panToCounter(move: number) {
    return `translate(${146 - 75 * move} 120) scale(${1 - 0.23 * move}) translate(-146 -120)`;
  }
  export {
    spaghetti,
    pancetta,
    meat,
    cookedDish,
    burner,
    measuringCup,
    fork,
    grated,
    ripples,
    fat,
    stream,
    panToCounter,
    counterBase,
    dice,
  };
</script>

{#snippet spaghetti(soft = 1, sauce = 0)}
  <g fill="none" stroke-linecap="round">
    {#each strands as strand, i (strand)}
      {@const d = bend(strand, soft)}
      <path {d} stroke={sauce > 0 ? "#a77132" : "#987b49"} stroke-width="3.6" />
      <path
        {d}
        stroke={`hsl(${45 - 5 * sauce} ${59 + 21 * sauce}% ${77 - 8 * sauce + (i % 3) * 2}%)`}
        stroke-width="2.2"
      />
    {/each}
  </g>
{/snippet}

{#snippet pancetta(brown = 0)}
  <g stroke="#774b40" stroke-width="1.2" stroke-linejoin="round">
    <path
      d="M-7 -4 l6 -4 9 2 -5 5Z"
      fill={`hsl(${9 + brown * 10} 58% ${72 - brown * 12}%)`}
    />
    <path
      d="M-7 -4 l10 3 v8 l-10 -3Z"
      fill={`hsl(${4 + brown * 12} 43% ${64 - brown * 12}%)`}
    />
    <path
      d="M3 -1 l5 -5 v9 l-5 4Z"
      fill={`hsl(${4 + brown * 11} 41% ${56 - brown * 11}%)`}
    />
    <path
      d="M-6 -1 l3 1 3 .3 2 1 M-3 -5 l3 -2 4 1"
      stroke={brown > 0.5 ? "#e7b181" : "#ffddbd"}
      stroke-width="2"
      fill="none"
    />
  </g>
{/snippet}

{#snippet meat(brown: number, folded = 0)}
  {#each dice as piece (piece)}
    <g
      transform="translate({piece.x * (1 - 0.11 * folded)} {piece.y *
        (1 - 0.09 * folded) -
        2 * folded}) rotate({piece.a}) scale({0.83 - 0.12 * folded})"
      >{@render pancetta(brown)}</g
    >
  {/each}
{/snippet}

{#snippet pepper(amount: number, spread: number)}
  {#each grains as g, i (g)}
    {#if amount > i / grains.length}<circle
        cx={g.x * spread}
        cy={g.y * spread - 2}
        r={i % 3 === 0 ? 1.35 : 1}
        fill="#493c33"
        stroke="none"
      />{/if}
  {/each}
{/snippet}

{#snippet cookedDish(sauce: number, seasoning = 0, spread = 1)}
  {@render spaghetti(1, sauce)}
  {@render meat(1, 1)}
  {@render pepper(seasoning, spread)}
{/snippet}

{#snippet fat(amount: number, rendered = 0)}
  {#if amount > 0}
    <g
      transform="translate(146 120) scale({amount *
        (0.81 + 0.19 * rendered)} {0.65 + 0.35 * rendered})"
      stroke-width="1.2"
    >
      <path
        d="M-73 1 C-70 -8 -46 -11 -28 -10 Q-6 -17 13 -12 Q35 -14 49 -6 C78 -4 78 7 54 10 Q22 17 2 12 Q-24 18 -48 10 Q-74 11 -73 1Z"
        fill={rendered > 0.5 ? "#bf9861" : "#bea84e"}
        stroke="#8d743c"
      />
      <path
        d="M-60 1 Q-48 -5 -38 -4 M27 6 Q49 9 56 3"
        fill="none"
        stroke="#f9dea1"
        stroke-width="2"
      />
    </g>
  {/if}
{/snippet}

{#snippet burner(x: number, y: number, heat: number)}
  <g transform="translate({x} {y})" stroke="#3e3634" stroke-width="1.8">
    <path d="M-63 -4 Q0 -15 64 -4 L70 1 V7 Q0 18 -70 7 V1Z" fill="#78767a" />
    <ellipse rx="56" ry="6.5" fill="#48484c" />
    {#if heat > 0}
      {#each [-40, -26, -12, 2, 16, 30, 44] as dx (dx)}
        <g transform="translate({dx} 1) scale(.8 {heat})">
          <path
            d="M-6 0 Q-8 -7 -3 -12 Q0 -16 0 -21 Q8 -13 7 -5 Q6 2 0 2Z"
            fill="#f09251"
            stroke-width="1"
          />
          <path
            d="M-3 0 Q-3 -6 1 -11 Q5 -3 3 0Z"
            fill="#ffe5a0"
            stroke="none"
          />
        </g>
      {/each}
    {/if}
    <path d="M-53 -3v-6h8v6 M44 -3v-6h8v6" fill="#9a9790" />
  </g>
{/snippet}

{#snippet trivet()}
  <g transform="translate(292 174)" stroke="#624736" stroke-width="1.7">
    <path
      d="M-58 -6 l14 -4 98 11 -14 6Z M-62 2 l13 -4 98 11 -14 6Z"
      fill="#bf9569"
    />
    <path d="M-56 -4 l96 11 M-57 3 l92 11" stroke="#dfa977" />
  </g>
{/snippet}

<!-- Camera follows the skillet from the burner at 146 to the trivet at 292. -->
{#snippet counterBase(move: number, heat: number)}
  <g transform={panToCounter(move)}>
    {@render burner(146, 177, heat)}
    {#if move > 0}<g opacity={ease(move, 0, 0.7)}>{@render trivet()}</g>{/if}
  </g>
{/snippet}

{#snippet measuringCup(level: number, liquidColor = "#a5c4ba")}
  <g stroke="#546b6e" stroke-width="2" stroke-linejoin="round">
    <path
      d="M19 -19 Q42 -24 36 -2 Q34 9 20 9 L20 3 Q32 3 32 -10 Q34 -16 22 -13Z"
      fill="#c6d9d4"
    />
    <path
      d="M-27 -25 L-16 -23 H22 L18 21 Q0 25 -17 21 L-20 -17Z"
      fill="#cbdedb"
    />
    {#if level > 0}
      {@const top = 19 - 38 * level}
      <path
        d="M{-15 - level * 2} {top} Q0 {top + 3} {16 +
          level * 3} {top} L16 19 Q0 23 -15 19Z"
        fill={liquidColor}
        stroke="none"
      />
      <path
        d="M{-15 - level * 2} {top} Q0 {top + 3} {16 + level * 3} {top}"
        stroke="#eef1ca"
        fill="none"
      />
    {/if}
    <path
      d="M8 -19h10 M12 -9h6 M8 0h10 M12 9h5"
      stroke="#506968"
      stroke-width="1.6"
    />
    <g
      fill="#384e50"
      stroke="none"
      font-size="9"
      font-family="sans-serif"
      font-weight="bold"
      ><text x="-5" y="-14">1</text><text x="-6" y="4">½</text></g
    >
  </g>
{/snippet}

{#snippet fork()}
  <g transform="rotate(24)" stroke="#536269" stroke-width="1.3">
    <path d="M-2 -15L-3 -65Q0 -70 3 -65L2 -15Z" fill="#c3d0cb" />
    <path
      d="M-7 -18 Q0 -23 7 -18 L8 -1 L6 0 L4 -13 L3 1 L1 1 L0 -13 L-2 2 L-4 1 L-4 -13 L-7 0Z"
      fill="#dde0cf"
    />
  </g>
{/snippet}

{#snippet grated(x: number, y: number, amount: number, light: boolean)}
  <g
    transform="translate({x} {y})"
    fill="none"
    stroke-linecap="round"
    stroke={light ? "#fff3d4" : "#f6d495"}
    stroke-width="2.6"
  >
    {#each grains as g, i (g)}
      {#if amount > i / grains.length}<path
          d="M{g.x * 0.4} {g.y * 0.48 - 3 * (1 - Math.abs(g.x) / 54)} l{3 +
            (i % 4)} {-3 + (i % 3) * 2}"
        />{/if}
    {/each}
  </g>
{/snippet}

{#snippet ripples(p: number, intensity: number)}
  {#each bubbles as b, i (b)}
    {@const cycle = (p * 3 + i * 0.37) % 1}
    <ellipse
      cx={b.x}
      cy={b.y - 2 * cycle}
      rx={1 + 3.1 * cycle}
      ry={0.8 + 1.25 * cycle}
      stroke="#eef4d8"
      stroke-width="1.3"
      fill="none"
      opacity={intensity * (0.28 + 0.7 * Math.sin(cycle * Math.PI))}
    />
  {/each}
{/snippet}

{#snippet stream(
  d: string,
  from: number,
  to: number,
  p: number,
  color: string,
  width: number,
)}
  {@const head = part(p, from, from + 0.055)}
  {@const tail = part(p, to - 0.055, to)}
  {#if head > tail}<path
      {d}
      pathLength="1"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
      fill="none"
      stroke={color}
      stroke-width={width}
    />{/if}
{/snippet}
