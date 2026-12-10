<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";
  import { curd } from "./PierogiFood.svelte";
  import { dough } from "./DoughAndRollingPin.svelte";
  import { tray } from "./FalafelPitaFood.svelte";
  export { doughHalf, cream, filling, tin, ring, cutFace, foil };

  // Matching cubics let a single closed tube bend into four parallel lengths
  // without exchanging it for separate straight sticks on the baking tray.
  const start = [-36, -20];
  const folded = [
    [-36, -5, -36, 10, -36, 23],
    [-36, 40, -12, 40, -12, 23],
    [-12, 13, -12, 2, -12, -6],
    [-12, -22, 12, -22, 12, -6],
    [12, 4, 12, 16, 12, 23],
    [12, 40, 36, 40, 36, 23],
    [36, 11, 36, -8, 36, -20],
    [36, -32, 31, -35, 20, -35],
    [6, -35, -6, -35, -20, -35],
    [-31, -35, -36, -32, -36, -20],
  ];
  const rx = 100,
    ry = 46;
  const lengths = folded.map((c, i) => {
    const a = i ? folded[i - 1].slice(4) : start;
    return (
      Math.hypot(c[0] - a[0], c[1] - a[1]) +
      Math.hypot(c[2] - c[0], c[3] - c[1]) +
      Math.hypot(c[4] - c[2], c[5] - c[3])
    );
  });
  const total = lengths.reduce((n, l) => n + l, 0);
  let angle = Math.PI;
  const oval = folded.map((_, i) => {
    const a = angle;
    angle -= (lengths[i] / total) * 2 * Math.PI;
    const b = angle,
      k = (4 / 3) * Math.tan((b - a) / 4);
    return [
      rx * (Math.cos(a) - k * Math.sin(a)),
      ry * (Math.sin(a) + k * Math.cos(a)),
      rx * (Math.cos(b) + k * Math.sin(b)),
      ry * (Math.sin(b) - k * Math.cos(b)),
      rx * Math.cos(b),
      ry * Math.sin(b),
    ];
  });
  function bendPastryRing(t: number) {
    const coords = folded.map((c, i) => c.map((v, j) => mix(oval[i][j], v, t)));
    const begin = [mix(-rx, start[0], t), mix(0, start[1], t)];
    const d = `M${begin} C${coords.map((c) => c.join(" ")).join(" ")}Z`;
    return { d, coords, begin };
  }
  const flatRing = bendPastryRing(0),
    bentRing = bendPastryRing(1);
  const pleats = folded.flatMap((_, i) =>
    Array.from({ length: i === 6 || i === 0 ? 4 : 3 }, (_, j) => ({
      i,
      f: (j + 0.45) / (i === 6 || i === 0 ? 4 : 3),
    })),
  );
  function crease(g: ReturnType<typeof bendPastryRing>, i: number, f: number) {
    const c = g.coords[i],
      a = i ? g.coords[i - 1].slice(4) : g.begin,
      u = 1 - f;
    const x =
      u * u * u * a[0] +
      3 * u * u * f * c[0] +
      3 * u * f * f * c[2] +
      f * f * f * c[4];
    const y =
      u * u * u * a[1] +
      3 * u * u * f * c[1] +
      3 * u * f * f * c[3] +
      f * f * f * c[5];
    const dx =
      u * u * (c[0] - a[0]) + 2 * u * f * (c[2] - c[0]) + f * f * (c[4] - c[2]);
    const dy =
      u * u * (c[1] - a[1]) + 2 * u * f * (c[3] - c[1]) + f * f * (c[5] - c[3]);
    return `translate(${x} ${y}) rotate(${(Math.atan2(dy, dx) * 180) / Math.PI})`;
  }
</script>

{#snippet doughHalf(id: string, side: number, face = 1)}
  <clipPath {id}
    ><rect x={side === 1 ? 0 : -54} y="-41" width="54" height="70" /></clipPath
  >
  <g clip-path="url(#{id})">{@render dough(0)}</g>
  {#if face > 0}<path
      d="M0 -31 Q{-side * 10 * face} -21 {-side * 9 * face} 4 Q{-side *
        7 *
        face} 13 0 18Z"
      fill="#fae9c9"
      stroke="#c4a780"
      stroke-width="1.1"
    />{/if}
{/snippet}

{#snippet cream()}
  <path
    d="M-23 4 C-28 -1 -20 -6 -15 -7 C-12 -14 -2 -12 3 -16 Q4 -8 12 -9 C17 -10 23 -4 20 0 C31 5 15 11 0 10 Q-14 11 -23 4Z"
    fill="#fff8e6"
    stroke="#b8aa8a"
    stroke-width="1.5"
  />
  <path
    d="M-14 1 q2 -5 11 -6 m-3 9 q15 0 18 -5"
    fill="none"
    stroke="#dccfac"
    stroke-width="1.6"
  />
{/snippet}

{#snippet filling()}
  {@render cream()}
  {#each [[-16, 2], [-7, -6], [2, 3], [12, -3], [17, 4]] as a (a[0])}
    <g transform="translate({a[0]} {a[1]}) scale(.54 .49)">{@render curd()}</g>
  {/each}
{/snippet}

{#snippet tin()}
  <g transform="translate(160 110) scale(1.05 1.65) translate(-157 -110)"
    >{@render tray()}</g
  >
{/snippet}

{#snippet ring(bend: number, bake = 0, oil = 0)}
  {@const g =
    bend === 1 ? bentRing : bend === 0 ? flatRing : bendPastryRing(bend)}
  <g fill="none" stroke-linejoin="round" stroke-linecap="round">
    <path
      d={g.d}
      stroke={`hsl(${36 - 9 * bake} 43% ${61 - 25 * bake}%)`}
      stroke-width={15.5 + 2 * bake}
      transform="translate(0 1.4)"
    />
    <path
      d={g.d}
      stroke={`hsl(${42 - 7 * bake} ${63 + 14 * bake}% ${83 - 24 * bake}%)`}
      stroke-width={13.5 + 2 * bake}
    />
    <path
      d={g.d}
      stroke={`hsl(${45 - 5 * bake} 77% ${90 - 18 * bake}%)`}
      stroke-width="4.6"
      transform="translate(-1.3 -2)"
    />
    {#each pleats as mark, j (mark)}
      <g transform={crease(g, mark.i, mark.f)}>
        <path
          d="M-3 -5 q4 2.5 3.8 7 m1.5 -4 q.7 2 .3 4"
          stroke={`hsl(${37 - 9 * bake} 44% ${67 - 15 * bake}%)`}
          stroke-width="1.15"
        />
        {#if bake > 0}<path
            d={j % 3
              ? "M-4 -1.6 q2 -2 5 -.8 l2 1 -2 1.1 -3 -.25Z"
              : "M-3 -2 q1.5 -2 3.8 -.8 l1 1.7 -3 .4Z"}
            fill={j % 3 ? "#ae6232" : "#99502c"}
            stroke="none"
            opacity={bake * (0.64 + 0.1 * (j % 3))}
          />{/if}
        {#if oil > 0 && j % 2 === 0}<path
            d="M-3 -2.8 q2.4 -1 4.1 -.2"
            stroke="#fff4bc"
            stroke-width="1.8"
            opacity={oil}
          />{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet cutFace(bake: number)}
  <ellipse
    rx={7.3 + bake}
    ry="3.4"
    fill={bake ? "#d39b50" : "#dfc392"}
    stroke={bake ? "#9b682f" : "#a98a60"}
    stroke-width=".9"
  />
  <path
    d="M-5 0 q1 -2.4 4 -1.6 q2 -1.3 5 .4 l.8 1.4 q-4 2 -9.8 .45Z"
    fill="#fff1cc"
    stroke="#cabb94"
    stroke-width=".6"
  />
  <path d="M-4 .2 l2 -1 m3 .9 2 -.6" stroke="#dbca9f" stroke-width=".8" />
{/snippet}

{#snippet foil()}
  <path
    d="M47 54 L260 54 290 160 280 175 40 177 29 167Z"
    fill="#bac6c8"
    stroke="#6e8087"
  />
  <path d="M48 54 L260 54 284 157 33 162Z" fill="#d4dddc" stroke="#9aa8a9" />
  <path
    d="M48 56 l44 26 17 -18 50 17 -23 -25 M110 65 l24 30 -43 -13 -50 53 M134 95 l55 25 -15 -25 36 -15 45 4 M188 120 l43 16 28 -28 25 48 -68 -5"
    fill="#e9eeea"
    stroke="#a5b1b2"
    stroke-width="1.3"
  />
  <path
    d="M36 163 l23 9 23 -6 21 5 m54 -6 19 6 21 -5 m49 -2 18 7 11 -6 M259 59 l1 22 11 9"
    fill="none"
    stroke="#8c9da1"
    stroke-width="1.5"
  />
{/snippet}
