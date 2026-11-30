<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import {
    board,
    bowl,
    sieve,
    ease,
    part,
    mix,
  } from "./ZucchiniKitchen.svelte";
  import { chopped, sprig, pea, peas } from "./ChickenCouscousFood.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const onionCuts = [113, 123, 133, 143, 153, 163, 173, 183];
  const herbCuts = [107, 120, 133, 146, 159, 172, 185];
  const meatCuts = [111, 130, 120, 142, 164, 186]; // Two lengthwise cuts, then four crosscuts.
  const cuts = $derived(
    step === 1 ? onionCuts : step === 2 ? herbCuts : meatCuts,
  );
  const t = $derived(
    part(progress, 0.035, step === 2 ? 0.77 : 0.93) * cuts.length,
  );
  const index = $derived(Math.min(cuts.length - 1, Math.floor(t)));
  const beat = $derived(t - index);
  const done = $derived(Math.min(cuts.length, Math.floor(t + 0.52)));
  const down = $derived(ease(beat, 0.07, 0.48) - ease(beat, 0.58, 0.82));
  const travel = $derived(ease(beat, 0.79, 1));
  const away = $derived(
    ease(progress, step === 2 ? 0.76 : 0.91, step === 2 ? 0.86 : 1),
  );
  const blade = $derived.by(() => {
    const poses = (k: number) =>
      step === 3 && k < 2
        ? { x: 163, y: cuts[k] + 5, a: -6, size: 1.53 }
        : {
            x: cuts[k] + 7,
            y: step === 3 ? 121 : 117,
            a: -103,
            size: step === 3 ? 1.03 : 0.86,
          };
    const start = poses(index),
      next = poses(Math.min(index + 1, cuts.length - 1));
    return `translate(${mix(start.x, next.x, travel) + away * 12} ${mix(start.y, next.y, travel) - 25 * (1 - down) - away * 45}) rotate(${mix(start.a, next.a, travel)}) scale(${mix(start.size, next.size, travel)})`;
  });
  const breast =
    "M97 125 Q94 110 107 99 Q122 87 144 92 Q161 95 177 106 Q198 118 209 136 Q214 145 199 148 Q174 153 145 151 Q119 153 105 145 Q99 141 97 125Z";
  const free = (n: number) => ease(t, n + 0.48, n + 0.84);
  function opened(from: number, until: number) {
    let distance = 0;
    for (let k = from; k < until; ++k) distance += free(k);
    return distance;
  }
  const rows = $derived(Math.min(done, 2));
  const cols = $derived(Math.max(0, done - 2));
  const rowEdges = [84, 111, 130, 158];
  const colEdges = [91, 120, 142, 164, 186, 215];
  const batch = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  const bunch = [
    [123, 117, 6],
    [132, 128, -12],
    [148, 112, -6],
    [162, 125, 10],
    [174, 118, -4],
  ];
  const herbBits = Array.from({ length: 40 }, (_, i) => ({
    i,
    group: Math.floor(i / 5),
    x: 97 + Math.floor(i / 5) * 13 + (i % 5) * 1.6,
    y: 112 + ((i * 37) % 24),
  }));
</script>

{#snippet onionBody()}
  <path
    d="M102 129 Q100 110 116 96 Q130 82 148 83 Q151 79 156 78 L155 84 Q180 90 188 106 Q198 120 193 129 Q154 141 102 129Z"
    fill="#e9d9b2"
    stroke="#987951"
  />
  <path
    d="M108 127 Q111 99 145 87 M119 129 Q119 107 148 87 M132 130 Q134 103 151 87 M148 132 Q145 108 153 87 M164 131 Q164 104 156 88 M182 128 Q179 106 159 88"
    stroke="#c5ac83"
    stroke-width="2"
    fill="none"
  />
  <path
    d="M105 128 Q151 137 192 127"
    stroke="#fff1cc"
    stroke-width="2.4"
    fill="none"
  />
{/snippet}

{#snippet crescent(i: number)}
  {@const r = 9 + 12 * Math.sin(((i + 1) * Math.PI) / 10)}
  <path
    d="M{-r * 0.63} 6 Q{-r * 0.68} {-r * 0.77} 0 {-r * 0.85} Q{r * 0.75} {-r *
      0.9} {r * 0.68} 8 Q{r * 0.6} 12 {r * 0.48} 8 Q{r * 0.44} {-r *
      0.65} 0 {-r * 0.63} Q{-r * 0.53} {-r * 0.58} {-r * 0.46} 7Z"
    fill="#fcf0d7"
    stroke="#ad9169"
    stroke-width="1.3"
  />
{/snippet}

{#snippet meat()}
  <path d={breast} fill="#de9791" stroke="#9c6660" />
  <path
    d="M99 123 Q97 108 114 99 Q132 89 153 99 C169 105 185 116 198 131 Q166 116 145 123 Q114 135 99 123Z"
    fill="#efb6ad"
    stroke="none"
  />
  <path
    d="M107 125 Q119 108 146 103 M108 132 Q131 116 153 113 M117 138 Q141 125 162 122 M150 142 q19 -7 33 -6"
    stroke="#f2c5b9"
    stroke-width="1.6"
    fill="none"
  />
{/snippet}

{#if step < 4}
  {@render board()}
  <defs>
    <clipPath id={`${id}-tail`}
      ><rect
        x={done ? cuts[done - 1] : 80}
        y="65"
        width="145"
        height="93"
      /></clipPath
    >
    <clipPath id={`${id}-breast`}><path d={breast} /></clipPath>
  </defs>
  {#if step === 1}
    {#if done < cuts.length}
      <g clip-path={`url(#${id}-tail)`}>{@render onionBody()}</g>
    {/if}
    {#each batch.slice(0, done + Number(done === cuts.length)) as i (i)}
      {@const s = free(Math.min(i, cuts.length - 1))}
      <g
        transform="translate({(cuts[i] ?? 194) -
          3 -
          opened(i, cuts.length) * 3.1} {125 +
          8 * s +
          (i % 2) * 2}) rotate({-17 * s}) scale({0.38 + 0.35 * s} 1)"
        >{@render crescent(i)}</g
      >
    {/each}
  {:else if step === 2}
    {@const collect = ease(progress, 0.79, 0.96)}
    <g transform="translate(251 116) scale(.43)">{@render bowl()}</g>
    {#if done < cuts.length}<g clip-path={`url(#${id}-tail)`}>
        {#each bunch as b (b)}<g
            transform="translate({b[0]} {b[1]}) rotate({b[2]})"
            >{@render sprig()}</g
          >{/each}
      </g>{/if}
    {#each herbBits as bit (bit.i)}
      {#if bit.group < done || done === cuts.length}
        <g
          transform="translate({mix(
            bit.x - opened(Math.min(bit.group, 6), cuts.length) * 1.9,
            250 + (bit.x - 146) * 0.39,
            collect,
          )} {mix(bit.y, 114 + (bit.y - 122) * 0.31, collect) -
            20 * Math.sin(collect * Math.PI)}) rotate({bit.i * 37})"
          >{@render chopped()}</g
        >
      {/if}
    {/each}
    {#if collect > 0 && collect < 1}
      <!-- The broad side carries the chopped leaves from the board to the dish. -->
      <ChefKnife
        transform={`translate(${mix(146, 254, collect)} ${mix(145, 119, collect) - 20 * Math.sin(collect * Math.PI)}) rotate(-8) scale(.94)`}
      />
    {/if}
  {:else}
    <!-- Clip the same breast into strips and then dice. Never shrink another intact breast behind them. -->
    {#each batch.slice(0, rows + 1) as r (r)}
      {#each batch.slice(0, cols + 1) as c (c)}
        {@const x = colEdges[c]}
        {@const y = rowEdges[r]}
        {@const right = c < cols ? colEdges[c + 1] : 215}
        {@const bottom = r < rows ? rowEdges[r + 1] : 158}
        {@const clip = `${id}-piece-${r}-${c}`}
        <defs
          ><clipPath id={clip}
            ><rect {x} {y} width={right - x} height={bottom - y} /></clipPath
          ></defs
        >
        <g
          transform="translate({-5 * opened(c + 2, cuts.length)} {-4.3 *
            opened(r, 2)})"
        >
          <g clip-path={`url(#${clip})`}>
            {@render meat()}
            <g clip-path={`url(#${id}-breast)`}>
              {#if c > 0}<path
                  d="M{x + 0.8} {y} V{bottom}"
                  stroke="#fad7c6"
                  stroke-width="3"
                />{/if}
              {#if r > 0}<path
                  d="M{x} {y + 0.5} H{right}"
                  stroke="#fbd6c7"
                  stroke-width="3"
                />{/if}
              {#if c < cols}<path
                  d="M{right - 0.7} {y} V{bottom}"
                  stroke="#a96662"
                  stroke-width="2"
                />{/if}
              {#if r < rows}<path
                  d="M{x} {bottom - 0.5} H{right}"
                  stroke="#ad6a64"
                  stroke-width="2"
                />{/if}
            </g>
          </g>
        </g>
      {/each}
    {/each}
  {/if}
  {#if away < 1}<g opacity={1 - away}><ChefKnife transform={blade} /></g>{/if}
{:else}
  {@const pour = ease(progress, 0.02, 0.22) - ease(progress, 0.44, 0.55)}
  {@const leave = ease(progress, 0.45, 0.58)}
  {@const rinsing = ease(progress, 0.44, 0.5) - ease(progress, 0.74, 0.8)}
  {@const drips = ease(progress, 0.21, 0.32) - ease(progress, 0.83, 0.97)}
  <g transform="translate(152 153) scale(.95 .75)">{@render bowl()}</g>
  <ellipse
    cx="152"
    cy="152"
    rx={57 * ease(progress, 0.19, 0.85)}
    ry={8 * ease(progress, 0.19, 0.85)}
    fill="#a8cec4"
    stroke="none"
  />
  <g transform="translate(151 96)">{@render sieve()}</g>
  <g transform="translate({98 - 130 * leave} 58) rotate({35 * pour})">
    <path d="M-48 -32 L-2 -24 L-.4 3 Q-19 9 -49 -2Z" fill="#becbba" />
    <path
      d="M-48 -28 L-2 -20 L-1 -5 Q-24 -1 -48 -8Z"
      fill="#99b09a"
      stroke="none"
    />
    <g transform="translate(-25 -14) scale(.85)">{@render pea()}</g>
    <ellipse
      cx="0"
      cy="-10"
      rx="8"
      ry="15"
      transform="rotate(-8)"
      fill="#727c73"
    />
    <path
      d="M-47 -31 l43 8 M-47 -3 q20 7 42 5"
      fill="none"
      stroke="#e1e4d7"
      stroke-width="2"
    />
  </g>
  {#each peas as p (p.i)}
    {@const release = 0.12 + (p.i / peas.length) * 0.24}
    {@const q = part(progress, release, release + 0.14)}
    {#if progress >= release}
      <g
        transform="translate({mix(103, 151 + (p.x - 146) * 0.56, q)} {mix(
          53,
          92 + (p.y - 120) * 0.33,
          q * q,
        )}) rotate({p.angle})">{@render pea()}</g
      >
    {/if}
  {/each}
  <!-- Rinse from above the beans, then let the remaining drops run through the mesh. -->
  <path
    d="M271 24 H212 Q198 24 198 39 V44 H182 V36 Q182 10 207 10 H271Z"
    fill="#b2c3c4"
  />
  <path d="M184 43 h14" stroke="#718a8d" stroke-width="4" />
  {#if rinsing > 0}<g opacity={rinsing} stroke-linecap="round" fill="none">
      <path d="M189 45 Q190 69 181 92" stroke="#9cdae4" stroke-width="6" />
      <path
        d="M192 46 Q193 70 184 90 M181 90 l-7 -4 m10 2 l5 -4"
        stroke="#d8f4ec"
        stroke-width="2"
      />
    </g>{/if}
  {#if drips > 0}<g
      opacity={drips}
      fill="#b6e2de"
      stroke="#6999a2"
      stroke-width=".7"
    >
      {#each [-27, -10, 8, 24] as x, i (x)}
        {@const f = (progress * 8 + i * 0.24) % 1}
        <ellipse
          cx={151 + x}
          cy={131 + f * 18 - Math.abs(x) * 0.1}
          rx="1.4"
          ry="2.6"
        />
      {/each}
    </g>{/if}
{/if}
