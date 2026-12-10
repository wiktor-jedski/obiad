<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";

  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const rows = [0, 1, 2],
    cols = [0, 1, 2, 3, 4];
  const flecks = Array.from({ length: 37 }, (_, i) => ({
    x: 4 + ((i * 37) % 77),
    y: 3 + ((i * 13) % 49),
  }));
  const along = $derived(2 * part(p, 0.035, 0.347));
  const across = $derived(4 * part(p, 0.435, 0.935));
  const rowCuts = $derived(Math.min(2, Math.floor(along + 0.5)));
  const colCuts = $derived(Math.min(4, Math.floor(across + 0.5)));
  const cross = $derived(p >= 0.435);
  const clock = $derived(cross ? across : along);
  const stroke = $derived(Math.min(cross ? 3 : 1, Math.floor(clock)));
  const f = $derived(clock - stroke);
  const down = $derived(ease(f, 0.04, 0.5) - ease(f, 0.59, 0.79));
  const turn = $derived(ease(p, 0.347, 0.435));
  const next = $derived(Math.min(cross ? 3 : 1, stroke + 1));
  const seam = $derived(
    (1 + mix(stroke, next, ease(f, 0.79, 1))) * (cross ? 17 : 19),
  );
  const frontX = $derived((cross ? seam : 17) - 0.36 * 57 - 1);
  const tipX = $derived(mix(-0.36 * seam, frontX, turn));
  const tipY = $derived(
    mix(0.64 * seam, 0.64 * 57 + 3, turn) -
      mix(30, 18, turn) * (1 - down) -
      5 * ease(p, 0.925, 0.99),
  );
</script>

<g transform="translate(0 14)">{@render board()}</g>
<g transform="translate(131 119)">
  <defs>
    <g id="{id}-top" stroke="none">
      <rect x="0" y="0" width="85" height="57" rx="2.6" fill="#edaba1" />
      <path
        d="M1 4 Q10 1 24 2 T51 2 Q69 .2 84 1.5 L84 5 Q64 3 48 5 Q26 4 15 6 Q7 7 1 8Z"
        fill="#faddc4"
      />
      <path
        d="M1.5 2 Q18 -.2 35 1 T70 1 Q78 .2 84 1.4"
        fill="none"
        stroke="#b36b5f"
        stroke-width="2.4"
      />
      {#each flecks as s, i (s)}
        <path
          transform="translate({s.x} {s.y}) rotate({(i % 5) * 13 - 26})"
          d={i % 3 ? "M0 0 q1.2 -1.4 3 -.9" : "m0 0 1.6 .5"}
          fill="none"
          stroke={i % 3 ? "#fbd0bb" : "#cd837b"}
          stroke-width={i % 3 ? 1.5 : 1.1}
        />
      {/each}
    </g>
  </defs>
  <!-- Partition the original, fixed-size upper face only at contact. Each partition gains its cut faces. -->
  {#each rows as row (row)}
    {#if row <= rowCuts}
      {@const y0 = row * 19}
      {@const y1 = row === rowCuts ? 57 : y0 + 19}
      {@const rowGap =
        row < 2 ? (2 - row) * 12 * ease(along, row + 0.5, row + 0.88) : 0}
      {#each cols as col (col)}
        {#if col <= colCuts}
          {@const x0 = col * 17}
          {@const x1 = col === colCuts ? 85 : x0 + 17}
          {@const colGap =
            col < 4 ? (4 - col) * 6.5 * ease(across, col + 0.5, col + 0.9) : 0}
          <g
            transform="translate({(0.36 / 0.64) * rowGap - colGap} {-rowGap})"
            stroke="#a45f57"
            stroke-width="1.25"
          >
            <path
              d="M{x0 - 0.36 * y1} {0.64 * y1} h{x1 - x0} v10.5 h{x0 - x1}Z"
              fill="#db8e84"
            />
            <path
              d="M{x1 - 0.36 * y0} {0.64 * y0} v10.5 l{-0.36 *
                (y1 - y0)} {0.64 * (y1 - y0)} v-10.5Z"
              fill={x1 === 85 ? "#b67564" : "#c97a73"}
            />
            <path
              d="M{x0 - 0.36 * y1 + 3} {0.64 * y1 + 4.4} l2.8 -.6"
              fill="none"
              stroke="#f3bbab"
              stroke-width="1.2"
            />
            <g transform="matrix(1 0 -.36 .64 0 0)">
              <clipPath id="{id}-r{row}c{col}"
                ><rect
                  x={x0}
                  y={y0}
                  width={x1 - x0}
                  height={y1 - y0}
                /></clipPath
              >
              <use href="#{id}-top" clip-path="url(#{id}-r{row}c{col})" />
              <rect
                x={x0}
                y={y0}
                width={x1 - x0}
                height={y1 - y0}
                rx="1"
                fill="none"
              />
            </g>
          </g>
        {/if}
      {/each}
    {/if}
  {/each}
  {#if p < 0.99}
    <g opacity={1 - ease(p, 0.93, 0.99)}>
      <ChefKnife
        transform="translate({tipX} {tipY}) rotate({mix(
          -16,
          -77,
          turn,
        )}) scale({mix(1.09, 0.98, turn)}) translate(48 22)"
      />
    </g>
  {/if}
</g>
