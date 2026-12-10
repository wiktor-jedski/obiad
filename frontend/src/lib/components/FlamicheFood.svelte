<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from "./MejadraKitchen.svelte";
  import { ease, mix, spoon } from "./ZucchiniKitchen.svelte";
  export {
    tin,
    shell,
    tinFront,
    tart,
    paper,
    weights,
    bakingBean,
    ring,
    leekBed,
    powderSpoon,
    custard,
    filling,
  };
  export const piercings = [
    [-46, -9],
    [-15, -13],
    [18, -12],
    [49, -7],
    [61, 2],
    [28, 2],
    [-7, 1],
    [-45, 3],
    [-30, 14],
    [6, 14],
    [41, 12],
  ];
  export const greens = sites(38);
  export const beans = sites(69);
  const specks = sites(32);
  const peaks = 30;
  const circle = Array.from({ length: peaks * 6 + 1 }, (_, i) => {
    const a = (2 * Math.PI * i) / (peaks * 6);
    const r = 1 - 0.017 * (1 - Math.cos(peaks * a));
    return [r * Math.cos(a), r * Math.sin(a)];
  });
  function outline(rx: number, ry: number, y = 0) {
    return (
      "M" +
      circle
        .map(([u, v]) => `${(rx * u).toFixed(2)},${(ry * v + y).toFixed(2)}`)
        .join("L") +
      "Z"
    );
  }
  function side(
    rx: number,
    ry: number,
    inset: number,
    y: number,
    bottom: number,
  ) {
    const front = circle.slice(0, peaks * 3 + 1);
    return (
      "M" +
      front
        .map(([u, v]) => `${(rx * u).toFixed(2)},${(y + ry * v).toFixed(2)}`)
        .join("L") +
      "L" +
      front
        .reverse()
        .map(
          ([u, v]) =>
            `${((rx - inset) * u).toFixed(2)},${(bottom + (ry - 3) * v).toFixed(2)}`,
        )
        .join("L") +
      "Z"
    );
  }
  const tinFace = outline(102, 35),
    metalFront = side(102, 35, 7, 0, 20);
  const rim = outline(99, 34, -4),
    crustFront = side(99, 34, 8, -4, 18);
  const ridges = Array.from({ length: 14 }, (_, i) => (Math.PI * (i + 1)) / 15);
  const powder = sites(15);
</script>

{#snippet tin()}
  <path d={metalFront} fill="#697e84" stroke="#43565c" />
  <path d={tinFace} fill="#b7c8ca" stroke="#506970" />
  <ellipse
    cy="3"
    rx="85"
    ry="25"
    fill="#acbdc0"
    stroke="#879da2"
    stroke-width="1.3"
  />
  <ellipse
    cy="4"
    rx="79"
    ry="21"
    fill="#bfced0"
    stroke="#93a9ac"
    stroke-width="1.3"
  />
{/snippet}
{#snippet tinFront()}
  <path d={metalFront} fill="#80979b" stroke="#52676b" stroke-width="1.65" />
  {#each ridges as a (a)}
    <path
      d="M{99 * Math.cos(a)} {34 * Math.sin(a) + 2} l{-6 * Math.cos(a)} 15"
      fill="none"
      stroke="#bfcfcd"
      stroke-width="2.6"
    />
  {/each}
{/snippet}

{#snippet ring(i: number, soft = 0)}
  {@const green = (i % 9) / 8}
  <g transform="scale({1 + 0.12 * soft} {1 - 0.38 * soft})" stroke-width="1.25">
    <ellipse
      rx="7.5"
      ry="5.4"
      fill={`hsl(${66 + green * 35} ${30 + green * 9}% ${75 - green * 28 - soft * 5}%)`}
      stroke="#73905b"
    />
    <ellipse rx="5.1" ry="3.4" fill="#e6e9b5" stroke="#a5b87c" />
    <path
      d="M-2.6 .8 C-4 -1 0-2.5 2-1.6 Q4 .1 1.6 1.3 Q-.7 2 -1 .3"
      fill="none"
      stroke="#9ab16e"
      stroke-width=".95"
    />
  </g>
{/snippet}
{#snippet leekBed(soft: number, spread = 1, turn = 0)}
  {#each greens as s (s.i)}
    {@const theta = 0.34 * Math.sin(turn)}
    {@const x = s.x * Math.cos(theta) - s.y * Math.sin(theta)}
    {@const y = s.x * Math.sin(theta) + s.y * Math.cos(theta)}
    <g
      transform="translate({x * 50 * spread} {y * 11 * spread -
        3 -
        7 * (1 - soft) * (1 - x * x)}) rotate({s.angle * 0.46 +
        12 * Math.sin(turn)})"
      ><g transform="scale(.86)">{@render ring(s.i, soft)}</g></g
    >
  {/each}
{/snippet}

{#snippet custard(season = 1)}
  <ellipse rx="61" ry="13" fill="#f2d594" stroke="#bd9f65" stroke-width="1.3" />
  <path
    d="M-42 -2 q15 -6 33 -4 m30 11 q13 .6 22 -3"
    fill="none"
    stroke="#fff0c1"
    stroke-width="1.9"
  />
  <g opacity={season} fill="#8e765a" stroke="none"
    >{#each specks as s (s.i)}<circle
        cx={55 * s.x}
        cy={10 * s.y}
        r={s.i % 3 === 0 ? 1 : 0.64}
      />{/each}</g
  >
{/snippet}
{#snippet filling(level: number, bake: number)}
  {#if level > 0}
    {@const r = Math.sqrt(level)}
    <g transform="translate({-21 * (1 - level)} {2 - 3 * level}) scale({r})">
      <ellipse
        rx="85"
        ry="25"
        fill={`hsl(${45 - 5 * bake} 72% ${79 - 9 * bake}%)`}
        stroke="#c59c5e"
        stroke-width="1.4"
      />
      {#each greens as s (s.i)}
        <g
          transform="translate({76 * s.x} {20 * s.y}) rotate({s.angle *
            0.58}) scale({0.69 + 0.14 * (s.i % 3)})"
          opacity={0.95 - 0.17 * bake}>{@render ring(s.i, 1)}</g
        >
      {/each}
      <g fill="#a96b32" stroke="none" opacity={0.68 * bake}
        >{#each specks as s (s.i)}<ellipse
            cx={74 * s.x + 1}
            cy={21 * s.y + 1}
            rx={2 + (s.i % 4)}
            ry={1.1 + (s.i % 2)}
          />{/each}</g
      >
      <path
        d="M-62 -6 q12 -6 23 -6 M26 13 q14 1 22 -3"
        fill="none"
        stroke="#fff1bb"
        stroke-width="2"
        opacity={1 - bake}
      />
    </g>
  {/if}
{/snippet}

{#snippet shell(edge: number, base: number, holes: number, level = 0, bake = 0)}
  <path
    d={crustFront}
    fill={`hsl(${44 - 10 * edge} 61% ${76 - 20 * edge}%)`}
    stroke="#a88051"
    stroke-width="1.6"
  />
  {#each ridges as a (a)}<path
      d="M{96 * Math.cos(a)} {33 * Math.sin(a) - 3} l{-7 * Math.cos(a)} 15"
      fill="none"
      stroke={`hsl(35 49% ${71 - 18 * edge}%)`}
      stroke-width="2"
    />{/each}
  <path
    d={rim}
    fill={`hsl(${45 - 9 * edge} 75% ${84 - 18 * edge}%)`}
    stroke={`hsl(34 43% ${61 - 18 * edge}%)`}
    stroke-width="1.6"
  />
  <ellipse
    cy="-2"
    rx="87"
    ry="26"
    fill={`hsl(${43 - 4 * base} 64% ${83 - 12 * base}%)`}
    stroke="#c8ab76"
    stroke-width="1.3"
  />
  <path
    d="M-85 -3 Q-64 -27 1 -27 Q58 -26 85 -7 Q47 -21 2 -19 Q-58 -19 -85 -3Z"
    fill="#aa824d"
    opacity=".26"
    stroke="none"
  />
  {#each piercings as h, i (h)}
    {#if i < holes}<g fill="#ad8c57" stroke="none"
        >{#each [-5, -1.7, 1.7, 5] as dx (dx)}<ellipse
            cx={h[0] + dx}
            cy={h[1] + dx * 0.12}
            rx="1.25"
            ry="1"
          />{/each}</g
      >{/if}
  {/each}
  {@render filling(level, bake)}
{/snippet}
{#snippet tart(
  edge: number,
  base: number,
  holes = piercings.length,
  level = 0,
  bake = 0,
)}
  {@render tin()}{@render shell(
    edge,
    base,
    holes,
    level,
    bake,
  )}{@render tinFront()}
{/snippet}

{#snippet paper()}
  <path
    d="M-91 -10 L-100 -41 L-68 -35 L-47 -48 L-15 -39 L9 -44 L45 -35 L73 -37 L87 -20 L101 -14 L89 5 L95 22 L57 21 L35 32 L2 27 L-32 31 L-50 22 L-83 23Z"
    fill="#f3e8cd"
    stroke="#bba780"
    stroke-width="1.6"
  />
  <path
    d="M-100 -41 L-68 -21 L-82 -12 M-47 -48 L-36 -23 M9 -44 L5 -24 M73 -37 L55 -22 L78 -13 M95 22 L70 9 M35 32 L29 17 M-83 23 L-60 12"
    stroke="#cfba96"
    stroke-width="1.4"
    fill="none"
  />
  <ellipse
    cy="-2"
    rx="81"
    ry="23"
    fill="#dfd0ad"
    stroke="#cbb691"
    stroke-width="1"
  />
{/snippet}
{#snippet bakingBean(i: number)}
  <ellipse
    rx="5.8"
    ry="4.3"
    fill={["#ddbc8b", "#e6ceaa", "#caa576", "#d5b080"][i % 4]}
    stroke="#a78861"
    stroke-width="1.05"
  />
  <path
    d="M-3 -1 Q-2 -2.5 0 -2.5"
    fill="none"
    stroke="#f5e1be"
    stroke-width="1.15"
  />
{/snippet}
{#snippet weights()}
  {#each beans as s (s.i)}<g
      transform="translate({76 * s.x} {20 * s.y - 3}) rotate({s.angle})"
      >{@render bakingBean(s.i)}</g
    >{/each}
{/snippet}

{#snippet powderSpoon(
  t: number,
  x: number,
  y: number,
  color: string,
  low = false,
)}
  {@const tip = ease(t, 0.06, 0.24)}
  {@const left = ease(t, 0.65, 0.95)}
  {@const height = low ? 20 : 46}
  {#if left < 1}<g
      transform="translate({x + 32 * left} {y -
        height -
        (low ? 0 : 27) * left}) rotate({(low ? 66 : 0) - 24 * tip}) scale(.64)"
      opacity={1 - left}
    >
      {@render spoon()}
      <ellipse
        rx={12 * (1 - ease(t, 0.18, 0.63))}
        ry={4 * (1 - ease(t, 0.18, 0.63))}
        fill={color}
        stroke="#aa9879"
        stroke-width="1"
      />
    </g>{/if}
  {#each powder as s (s.i)}
    {@const fall = ease(t, 0.18 + 0.025 * s.i, 0.42 + 0.024 * s.i)}
    {#if fall > 0 && fall < 1}<circle
        cx={x - 4 + s.x * (4 + 14 * fall)}
        cy={mix(y - height + 2, y + s.y * 3, fall * fall)}
        r="1.3"
        fill={color}
        stroke="#9c8b72"
        stroke-width=".4"
      />{/if}
  {/each}
{/snippet}
