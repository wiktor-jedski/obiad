<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { chunk, whole, pepperInterior } from "./RatatouilleFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const seq = (n: number) => Array.from({ length: n }, (_, i) => i);
  const rows = seq(4),
    columns = seq(5),
    sectors = seq(8);
  const tau = Math.PI * 2;
  function stroke(t: number, n: number) {
    const pos = part(t) * n,
      i = Math.min(n - 1, Math.floor(pos)),
      phase = pos - i;
    return {
      i,
      phase,
      done: i + Number(phase >= 0.5),
      down: ease(phase, 0.08, 0.5) - ease(phase, 0.55, 0.88),
      advance: ease(phase, 0.86, 1),
    };
  }
  function point(a: number, r: number) {
    return `${r * Math.cos(a)},${0.76 * r * Math.sin(a)}`;
  }
</script>

{#snippet diced(
  kind: "eggplant" | "zucchini" | "pepper",
  t: number,
  index: number,
  key: string,
  active = true,
)}
  {@const trim = kind !== "pepper"}
  {@const stems = stroke(part(t, 0, 0.19), 2)}
  {@const n = kind === "pepper" ? 3 : 4}
  {@const m = kind === "pepper" ? 3 : 5}
  {@const halfHeight = kind === "pepper" ? 25 : kind === "eggplant" ? 16 : 10}
  {@const planks = stroke(part(t, 0.19, 0.4), 3)}
  {@const stacked = kind === "eggplant" ? ease(t, 0.4, 0.48) : 0}
  {@const slitStart = kind === "eggplant" ? 0.48 : trim ? 0.2 : 0}
  {@const slitEnd = kind === "eggplant" ? 0.69 : 0.54}
  {@const crossStart = slitEnd + 0.015}
  {@const slit = stroke(part(t, slitStart, slitEnd), n - 1)}
  {@const cross = stroke(part(t, crossStart, 0.98), m - 1)}
  {@const lo = -39}
  {@const hi = 44}
  {@const dx = (hi - lo) / m}
  {@const dy = (2 * halfHeight) / n}
  <defs>
    <g id="{key}-uncut">
      {#if kind === "pepper"}
        {@render pepperInterior(key, index, 1)}
      {:else}
        {@render whole(kind)}
        {#if stacked > 0}
          <g opacity={stacked}>
            {#each [3, 2, 1, 0] as h (h)}
              <path
                d="M-39 -8 Q-9 -12 12 -17 Q30 -20 44 -16 L44 9 Q24 17 -3 9 L-39 3Z"
                transform="translate(0 {h * 3})"
                fill={h === 0 ? "#ead6ae" : "#936c82"}
                stroke="#6b4c62"
                stroke-width="1.25"
              />
            {/each}
          </g>
        {/if}
      {/if}
    </g>
  </defs>
  {#each rows.slice(0, n) as row (row)}
    {@const cutRow = slit.done > row || slit.done === n - 1}
    {@const fan =
      kind === "eggplant" && (planks.done > row || planks.done === 3)
        ? (row - 1.5) *
          4 *
          ease(part(t, 0.19, 0.4) * 3 - Math.min(2, row), 0.5, 0.9) *
          (1 - stacked)
        : 0}
    {@const spread =
      fan +
      (cutRow
        ? (row - (n - 1) / 2) *
          5.5 *
          ease(
            part(t, slitStart, slitEnd) * (n - 1) - Math.min(n - 2, row),
            0.5,
            0.9,
          )
        : 0)}
    {#each columns.slice(0, m) as col (col)}
      {@const finished = cross.done > col || cross.done === m - 1}
      {@const settle = finished
        ? ease(
            part(t, crossStart, 0.98) * (m - 1) - Math.min(m - 2, col),
            0.5,
            0.92,
          )
        : 0}
      {@const shift = (-m + col + 1) * 3 * settle}
      {@const x = lo + col * dx}
      {@const y = -halfHeight + row * dy}
      {@const left = col === 0 ? (trim && stems.done > 0 ? lo : -60) : x}
      {@const right =
        col === m - 1 ? (trim && stems.done === 2 ? hi : 60) : x + dx}
      {@const top = row === 0 ? -38 : y}
      {@const bottom = row === n - 1 ? 38 : y + dy}
      <clipPath id="{key}-{row}-{col}"
        ><rect
          x={left}
          y={top}
          width={right - left}
          height={bottom - top}
        /></clipPath
      >
      <g transform="translate({shift} {spread})">
        <g clip-path="url(#{key}-{row}-{col})" opacity={1 - settle}>
          <use href="#{key}-uncut" />
          {#if kind === "eggplant" && planks.done > row && stacked < 1}
            <path
              d="M-39 {y + dy} Q0 {y + dy - 2} 44 {y + dy} v-2 L-39 {y +
                dy -
                3}Z"
              fill="#ead6ae"
              stroke="none"
            />
          {/if}
          {#if cutRow && kind !== "pepper"}
            <path
              d="M-39 {y + dy - 1} Q0 {y + dy - 3} 44 {y + dy - 1} v{-Math.min(
                3,
                dy / 2,
              )} Q0 {y + dy - 5} -39 {y + dy - 4}Z"
              fill={kind === "eggplant" ? "#ead6ae" : "#d5e5a5"}
              stroke="none"
            />
          {/if}
        </g>
        {#if settle > 0}
          <g
            transform="translate({x + dx / 2} {y + dy / 2}) scale({Math.min(
              1,
              dx / 17,
            )} {Math.min(1, (dy + 3) / 14)})"
            opacity={settle}>{@render chunk(kind, index)}</g
          >
        {/if}
      </g>
    {/each}
  {/each}
  {#if trim}
    {#each [-1, 1] as side, i (side)}
      {#if stems.done > i}
        {@const move = ease(part(t, 0, 0.19) * 2 - i, 0.5, 1)}
        <clipPath id="{key}-end{i}"
          ><rect
            x={i === 0 ? -65 : hi}
            y="-30"
            width={i === 0 ? 65 + lo : 24}
            height="60"
          /></clipPath
        >
        <g
          transform="translate({side * 14 * move} {8 * move}) rotate({side *
            12 *
            move} {i === 0 ? lo : hi} 0)"
          opacity={1 - ease(t, 0.21, 0.33)}
          ><g clip-path="url(#{key}-end{i})">{@render whole(kind)}</g></g
        >
      {/if}
    {/each}
  {/if}
  {#if active && trim && t < 0.195}
    <ChefKnife
      transform="translate({stems.i === 0
        ? mix(lo, hi, stems.advance)
        : hi} {-36 + 36 * stems.down}) rotate(-75) scale(.71) translate(-5 0)"
    />
  {:else if active && kind === "eggplant" && t >= 0.19 && t < 0.4}
    {@const level =
      -halfHeight + dy * (planks.i + 1 + (planks.i < 2 ? planks.advance : 0))}
    <ChefKnife
      transform="translate({-21 + 43 * planks.down} {level -
        21 +
        21 * planks.down}) scale(.9)"
    />
  {:else if active && t >= slitStart && t < slitEnd}
    {@const yy =
      -halfHeight + dy * (1 + slit.i + slit.advance * (slit.i < n - 2 ? 1 : 0))}
    <ChefKnife
      transform="translate({-22 + 45 * slit.down} {yy -
        24 +
        24 * slit.down}) scale(.9)"
    />
  {:else if active && t >= crossStart && t < 0.985}
    {@const xx =
      lo + dx * (1 + cross.i + cross.advance * (cross.i < m - 2 ? 1 : 0))}
    <ChefKnife
      transform="translate({xx} {-32 +
        32 * cross.down}) rotate(-77) scale(.95) translate(-7 0)"
    />
  {/if}
{/snippet}

{@render board()}
{#if step === 2 || step === 4}
  {@const kind = step === 2 ? "eggplant" : "zucchini"}
  {#if step === 4}
    <g transform="translate(164 100) scale(1.13)"
      >{@render diced(kind, part(p, 0, 0.5), 0, `${id}-first`, p < 0.5)}</g
    >
    <g transform="translate(164 149) scale(1.13)"
      >{@render diced(kind, part(p, 0.5, 1), 1, `${id}-second`, p >= 0.5)}</g
    >
  {:else}
    <g transform="translate(157 124) scale(1.65)"
      >{@render diced(kind, p, 0, id)}</g
    >
  {/if}
{:else if step === 6}
  {#each [0, 1, 2] as i (i)}
    {@const t = part(p, i / 3, (i + 1) / 3)}
    {#each [0, 1] as half (half)}
      <g transform="translate({85 + i * 75} {103 + half * 39}) scale(.63)"
        >{@render diced(
          "pepper",
          part(t * 2 - half),
          i,
          `${id}-${i}-${half}`,
          p >= i / 3 &&
            p < (i + 1) / 3 &&
            Math.min(1, Math.floor(t * 2)) === half,
        )}</g
      >
    {/each}
  {/each}
{:else if step === 8}
  {@const peel = ease(p, 0.08, 0.31)}
  {@const chops = stroke(part(p, 0.36, 0.95), 5)}
  {@const edges = [-26, -15, -7, 2, 11, 16]}
  <g transform="translate(153 130) scale(1.5)">
    {#if chops.done < 5}
      <clipPath id="{id}-rest"
        ><rect
          x={edges[chops.done]}
          y="-32"
          width={54 - edges[chops.done]}
          height="56"
        /></clipPath
      >
      <g clip-path="url(#{id}-rest)">{@render whole("garlic")}</g>
    {/if}
    <g
      transform="translate({-40 * peel} {-18 * Math.sin(Math.PI * peel) +
        7 * peel}) rotate({-43 * peel})"
      opacity={1 - ease(p, 0.33, 0.41)}
    >
      <path
        d="M-5 -29 Q-10 -16 -18 -11 Q-27 4 -14 15 L-7 12 Q-20 1 -11 -10Z"
        fill="#c79c84"
      />
      <path d="M-18 7 q-4 -9 5 -19" fill="none" stroke="#e9c5a5" />
    </g>
    {#each columns as i (i)}
      {#if chops.done > i}
        {@const slide = ease(part(p, 0.36, 0.95) * 5 - i, 0.5, 0.9)}
        {#each [0, 1, 2] as j (j)}
          <g
            transform="translate({edges[i] + 5 - (5 - i) * slide + j * 2} {-9 +
              j * 9 +
              (j - 1) * 3 * slide}) rotate({j * 26 - i * 16}) scale(.65)"
            >{@render chunk("garlic")}</g
          >
        {/each}
      {/if}
    {/each}
    {#if p >= 0.33 && p < 0.98}<ChefKnife
        transform="translate({mix(
          edges[Math.min(5, chops.i + 1)],
          edges[Math.min(5, chops.i + 2)],
          chops.advance,
        )} {-28 + 26 * chops.down}) rotate(-74) scale(.72)"
      />{/if}
  </g>
{:else if step === 10}
  {@const halving = stroke(part(p, 0, 0.46), 4)}
  {@const grid = part(p, 0.48, 0.59)}
  {@const cross = stroke(part(p, 0.61, 0.985), 8)}
  <g transform="translate(147 122)">
    {#each sectors as i (i)}
      {@const a = (i * tau) / 8}
      {@const b = a + tau / 8}
      {@const angle = (a + b) / 2}
      {@const dx = mix(0, (-1.5 + (i % 4)) * 44, grid)}
      {@const dy = mix(0, (-0.5 + Math.floor(i / 4)) * 31, grid)}
      <g
        transform="translate({dx} {dy}) rotate({-((angle * 180) / Math.PI) *
          grid})"
      >
        {#each [0, 1] as half (half)}
          {@const cut =
            cross.done > i ? ease(part(p, 0.61, 0.985) * 8 - i, 0.5, 0.95) : 0}
          <clipPath id="{id}-w{i}-{half}"
            ><rect
              x={half === 0 ? -50 : 20}
              y="-50"
              width={half === 0 ? 70 : 40}
              height="100"
              transform="rotate({(angle * 180) / Math.PI})"
            /></clipPath
          >
          <g
            transform="translate({half * cut * 6 * Math.cos(angle)} {half *
              cut *
              6 *
              Math.sin(angle)})"
            clip-path="url(#{id}-w{i}-{half})"
          >
            <path
              d="M0 0 L{point(a, 42)} A42 31.92 0 0 1 {point(b, 42)}Z"
              fill="#e99172"
              stroke="none"
            />
            <path
              d="M{point(a, 42)} A42 31.92 0 0 1 {point(b, 42)}"
              fill="none"
              stroke="#b45b49"
              stroke-width="2.5"
            />
            {#if halving.done > i % 4}<path
                d="M0 0 L{point(a, 42)}"
                fill="none"
                stroke="#b65b47"
                stroke-width="2"
              />{/if}
            {#if halving.done === 4}<path
                d="M{point(angle, 17)} l2 -2 m4 4 2 -1"
                stroke="#f5cd7a"
                fill="none"
                stroke-width="2.2"
              />{/if}
          </g>
        {/each}
      </g>
    {/each}
    {#if p < 0.47}<ChefKnife
        transform="translate(0 {-33 + 33 * halving.down}) rotate({halving.i *
          45 +
          halving.advance * (halving.i < 3 ? 45 : 0)}) scale(.91)"
      />
    {:else if p > 0.6 && p < 0.99}
      <ChefKnife
        transform="translate({(-1.5 + (cross.i % 4)) * 44 + 20} {(-0.5 +
          Math.floor(cross.i / 4)) *
          31 -
          27 +
          27 * cross.down}) rotate(-74) scale(.72)"
      />
    {/if}
  </g>
{/if}
