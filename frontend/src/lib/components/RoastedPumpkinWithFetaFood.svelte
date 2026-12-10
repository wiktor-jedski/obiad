<svelte:options namespace="svg" />

<script module lang="ts">
  import { mix } from "./ZucchiniKitchen.svelte";

  export { pumpkin, half, pulp, cube, vegetable, feta, seasoning };
  export const halfX = [94, 226];
  const ribs = [
    "M-12 -36 C-42 -24 -48 14 -29 30",
    "M-5 -36 C-23 -20 -27 17 -16 35",
    "M4 -34 C-3 -17 -6 22 2 37",
    "M12 -33 C29 -17 29 18 18 34",
    "M22 -27 C42 -12 42 13 33 26",
  ];
  const kernels = [
    [-12, -4, -27],
    [-3, -13, 15],
    [9, -7, 42],
    [-6, 3, -50],
    [9, 6, 12],
    [0, 13, -12],
  ];
  const holes = [
    [-24, -5, 2],
    [-16, 4, 1],
    [-4, -11, 1.3],
    [6, -4, 2.1],
    [12, 3, 1.4],
    [24, -9, 1.2],
    [-29, 11, 1.5],
    [1, 11, 1.2],
    [26, 5, 1.4],
  ];
  export const tones = [
    "#fcf1d8",
    "#514437",
    "#be4830",
    "#617b43",
    "#647d48",
    "#b9472d",
  ];
  // Five staggered rows fit the elliptical baking dish, including the near rim.
  const rows = [5, 7, 8, 7, 5];
  const wedgeIds = new Set([2, 8, 12, 17, 21, 29]);
  const cloveIds = new Set([3, 6, 13, 19, 24, 30]);
  export const sites = rows.flatMap((n, r) =>
    Array.from({ length: n }, (_, c) => {
      const i = rows.slice(0, r).reduce((a, b) => a + b, 0) + c;
      return {
        i,
        x: (c - (n - 1) / 2) * (r === 2 ? 23 : 24),
        y: (r - 2) * 10 - 3 + (i % 2) * 2,
        a: ((i * 17) % 47) - 23,
        kind: wedgeIds.has(i) ? 1 : cloveIds.has(i) ? 2 : 0,
      };
    }),
  );
  export const crumbs = [
    [-54, -17],
    [-17, -18],
    [21, -16],
    [62, -12],
    [-70, 3],
    [-27, 2],
    [8, 0],
    [44, 6],
    [-46, 16],
    [-8, 17],
    [24, 18],
    [68, 13],
  ];
</script>

{#snippet pumpkin()}
  <path
    d="M-5 -40 C-14 -42 -20 -36 -26 -33 C-45 -25 -52 -7 -47 10 C-44 27 -32 36 -20 36 Q-10 41 2 38 Q13 42 24 35 C43 32 50 16 48 0 C47 -17 36 -31 21 -34 Q10 -42 -5 -40Z"
    fill="#d85624"
    stroke="#783c24"
  />
  <path
    d="M-8 -36 C-29 -22 -35 6 -29 21 M5 -32 C0 -20 -4 -6 -3 8 M18 -29 Q33 -16 33 -3"
    fill="none"
    stroke="#f9893b"
    stroke-width="4.3"
  />
  <g stroke="#aa4725" fill="none" stroke-width="1.7"
    >{#each ribs as rib (rib)}<path d={rib} />{/each}</g
  >
  <path
    d="M30 7 q4 -4 9 -3 l3 5 -4 5 -6 -1Z"
    fill="#855337"
    stroke="#a45a32"
    stroke-width="1.2"
  />
  <path
    d="M-13 -36 Q-6 -42 -9 -52 L-14 -58 Q-12 -64 -6 -62 Q4 -56 3 -45 L11 -37 5 -34 -2 -38 -8 -34Z"
    fill="#74814a"
    stroke="#4e5634"
  />
  <path
    d="M-9 -58 Q-1 -54 -3 -43"
    stroke="#acac71"
    stroke-width="2"
    fill="none"
  />
{/snippet}

{#snippet half()}
  <path
    d="M-15 -35 H14 C33 -31 47 -13 46 7 Q45 24 31 33 Q26 37 18 37 H-20 C-38 33 -48 20 -47 2 C-46 -14 -35 -29 -15 -35Z"
    fill="#df6428"
    stroke="#883f25"
  />
  <path
    d="M-15 -33 H13 Q36 -27 41 -6 C47 13 36 27 22 31 Q5 37 -17 32 C-34 28 -43 15 -42 1 Q-40 -21 -15 -33Z"
    fill="#ffb442"
    stroke="#f08b30"
    stroke-width="2"
  />
  <path
    d="M-6 -23 C5 -26 18 -15 22 -6 C32 12 16 25 -2 23 C-20 23 -31 9 -24 -5 Q-18 -16 -6 -23Z"
    fill="#e28a31"
    stroke="#e89936"
  />
  <path
    d="M-21 7 Q-15 21 2 20 Q12 20 18 13 M-37 -2 Q-34 -18 -21 -24"
    fill="none"
    stroke="#ffd263"
    stroke-width="2.3"
  />
{/snippet}

{#snippet pulp()}
  <g fill="none" stroke="#be7028" stroke-width="1.5">
    <path
      d="M-20 5 Q-16 -12 -3 -19 Q13 -18 13 -6 T20 7 M-18 10 C-5 7 -14 -12 2 -12 S14 13 -1 16 M-16 -4 Q1 -6 -3 10 Q5 20 17 6 M-21 -2 Q-12 17 1 17"
    />
  </g>
  {#each kernels as [x, y, a] (a)}<path
      transform="translate({x} {y}) rotate({a})"
      d="M0 -5 C5 -1 5 4 1 5 C-3 6 -4 1 -2 -3Z"
      fill="#fff0c8"
      stroke="#ab7b43"
      stroke-width="1.2"
    />{/each}
{/snippet}

{#snippet cube(roast = 0)}
  <path
    d="M-9 -3 L-2 -8 9 -4 9 4 2 9 -9 5Z"
    fill={`hsl(${24 - 6 * roast} 80% ${53 - 10 * roast}%)`}
    stroke="#944c28"
    stroke-width="1.2"
  />
  <path
    d="M-9 -3 L-2 -8 9 -4 2 1Z"
    fill={`hsl(${36 - 7 * roast} 95% ${66 - 10 * roast}%)`}
    stroke="#c1742b"
    stroke-width=".9"
  />
  <path
    d="M2 1 L9 -4 V4 L2 9Z"
    fill="#cd5726"
    stroke="#a44925"
    stroke-width=".85"
  />
  <path d="M-7 -2 l5 -3 4 1" stroke="#ffd67c" stroke-width="1.1" fill="none" />
  {#if roast > 0}<path
      d="M-7 -3 l5 -3 4 1 -5 1Z M3 2 l5 -3 -1 3 -4 2Z"
      fill="#964c27"
      stroke="none"
      opacity={roast}
    />{/if}
{/snippet}

{#snippet vegetable(kind: number, roast = 0)}
  {#if kind === 0}{@render cube(roast)}
  {:else if kind === 1}
    <path
      d="M-12 5 Q-6 -4 11 -9 C12 -5 8 7 -3 8 Q-9 9 -12 5Z"
      fill={`hsl(${46 - 11 * roast} 58% ${87 - 17 * roast}%)`}
      stroke="#a99369"
      stroke-width="1.3"
    />
    <path
      d="M-10 5 Q0 5 10 -7 M-7 6 Q1 7 6 1"
      fill="none"
      stroke="#c3aa76"
      stroke-width="1.2"
    />
  {:else}
    <path
      d="M-8 5 Q-9 -3 -3 -6 Q1 -9 2 -11 Q9 -4 6 2 Q2 9 -8 5Z"
      fill={`hsl(${45 - 9 * roast} 70% ${89 - 16 * roast}%)`}
      stroke="#ae956a"
      stroke-width="1.1"
    />
    <path d="M-5 4 Q3 2 3 -5" stroke="#d7be87" stroke-width="1.3" fill="none" />
  {/if}
{/snippet}

{#snippet seasoning(kind: number)}
  {#if kind === 3 || kind === 4}
    <path
      d="M-2 1 l4 -2 M0 1 l1 1"
      fill="none"
      stroke={tones[kind]}
      stroke-width="1.7"
    />
  {:else if kind === 5 || kind === 2}<path
      d="M-1.6 -1.1 l3.6 .1 -1.4 2.2 -1.8 -.25Z"
      fill={tones[kind]}
      stroke="none"
    />
  {:else}<circle r="1.35" fill={tones[kind]} stroke="none" />{/if}
{/snippet}

{#snippet feta(gold = 0, herbs = 0, oil = 0)}
  <path
    d="M-37 -7 L-18 -18 36 -11 37 6 18 16 -36 9Z"
    fill={`hsl(${42 - 3 * gold} 49% ${85 - 10 * gold}%)`}
    stroke="#968567"
    stroke-width="1.65"
  />
  <path
    d="M-37 -7 L-18 -18 36 -11 17 0Z"
    fill={`rgb(${mix(252, 236, gold)} ${mix(247, 188, gold)} ${mix(227, 108, gold)})`}
    stroke="#b6a387"
    stroke-width="1.3"
  />
  <path
    d="M17 0 l1 16 19 -10 -1 -17Z"
    fill={`hsl(41 48% ${79 - 12 * gold}%)`}
    stroke="#b5a080"
    stroke-width="1.05"
  />
  {#each holes as [x, y, r] (x)}<ellipse
      cx={x}
      cy={y}
      rx={r}
      ry={r * 0.62}
      fill="#b6a582"
      stroke="none"
    />{/each}
  {#if gold > 0}<path
      d="M-22 -10 l7 -5 7 2 -5 3Z M-1 -9 l5 -2 6 1 -5 3Z M14 -6 l7 -5 9 .6 -7 4Z M-29 -5 l7 1 -1 2 -7 -1Z"
      fill="#b57c3e"
      opacity={gold * 0.9}
      stroke="none"
    />{/if}
  {#each Array(20) as _, i (i)}
    {#if herbs > (i + 0.2) / 20}<g
        transform="translate({-23 + (i % 10) * 5.1 + (i % 2) * 3} {-10 +
          Math.floor(i / 10) * 4 +
          (i % 3) * 1.3}) rotate({i * 31}) scale(.8)"
        >{@render seasoning(i < 10 ? 4 : 5)}</g
      >{/if}
  {/each}
  {#if oil > 0}<path
      d="M-26 -8 q6 -5 10 -1 t12 1 t12 -1 t12 0"
      pathLength="1"
      stroke-dasharray="{oil} 1"
      fill="none"
      stroke="#edc35c"
      stroke-width="2.3"
    />{/if}
{/snippet}
