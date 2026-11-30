<svelte:options namespace="svg" />

<script lang="ts">
  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const halves = [63, 166];
  const cuts = [18, 37, 55, 68];
  const rows = [-11, -2, 9, 17];
  const time = $derived(progress * halves.length * cuts.length);
  const stroke = $derived(Math.min(7, Math.floor(time)));
  const phase = $derived(time - stroke);
  const completed = $derived(Math.floor(time + 0.5));

  function ease(t: number) {
    t = Math.max(0, Math.min(1, t));
    return t * t * (3 - 2 * t);
  }
  function edge(i: number) {
    return halves[Math.floor(i / cuts.length)] + cuts[i % cuts.length];
  }
  const x = $derived(
    edge(stroke) +
      (edge(Math.min(7, stroke + 1)) - edge(stroke)) *
        ease((phase - 0.8) / 0.2),
  );
  const down = $derived(
    ease((phase - 0.03) / 0.47) - ease((phase - 0.55) / 0.25),
  );
</script>

<path
  d="M46 102 Q48 97 57 97 H262 Q269 97 272 103 L295 155 V163 Q292 171 281 172 H36 Q25 171 25 163 V155Z"
  fill="#b97e4e"
/>
<path
  d="M46 101 Q48 96 57 96 H262 Q269 96 272 103 L295 154 Q296 163 282 164 H37 Q22 163 26 154Z"
  fill="#e7bd89"
/>
<path
  d="M42 156 q15 -2 29 0 M198 156 q22 -3 43 -1 M68 102 q12 -2 26 0"
  fill="none"
  stroke="#b88a61"
  stroke-width="1.6"
/>
<ellipse cx="271" cy="152" rx="6.3" ry="3" fill="#946747" />

{#each halves as left, h (left)}
  {@const n = Math.max(0, Math.min(cuts.length, completed - cuts.length * h))}
  <g transform="translate({left} 133)">
    {#if n < cuts.length}
      {@const stop = n ? cuts[n - 1] : -4}
      <defs>
        <clipPath id={`${id}-half-${h}`}>
          <path d="M{stop} 4 L{stop + 14} -57 H89 V4Z" />
        </clipPath>
      </defs>
      <g clip-path={`url(#${id}-half-${h})`}>
        <path
          d="M0 -2 Q-2 -26 20 -40 Q34 -48 38 -54 Q44 -47 53 -43 Q79 -32 77 -4 Q62 7 0 -2Z"
          fill="#e5c48d"
        />
        <path
          d="M2 -4 Q3 -27 22 -39 Q32 -45 38 -48 Q70 -32 73 -5 Q40 1 2 -4Z"
          fill="#fff0ce"
          stroke-width="1.4"
        />
        <path
          d="M10 -5 Q12 -29 38 -43 Q60 -30 65 -6 M22 -5 Q23 -25 38 -34 Q53 -25 55 -5 M33 -5 Q33 -17 39 -23 Q45 -15 46 -5"
          fill="none"
          stroke="#bc9f72"
          stroke-width="1.8"
        />
        <path
          d="M7 -13 Q36 -10 71 -14 M13 -24 Q38 -20 65 -23"
          fill="none"
          stroke="#d8bc94"
          stroke-width="1.1"
        />
      </g>
    {/if}
    {#each cuts as cut, c (cut)}
      {#if c < n}
        {@const release = ease((time - (h * cuts.length + c) - 0.5) / 0.34)}
        {#each rows as row, r (row)}
          <g
            transform="translate({cut -
              6 -
              release * (7 + (r % 2) * 5) +
              (r % 2) * 7} {row * (0.62 + release * 0.38) +
              (c % 2) * 3}) rotate({((c % 3) - r + 1) * 7 * release})"
          >
            <path
              d="M-4.8 -2.7 l4.4 -2 5 1.3 0.4 5 -5 2 -4.5 -1.5Z"
              fill="#f7e6bc"
              stroke="#92744f"
              stroke-width="1.2"
            />
            <path
              d="M-4 -2.5 l4 1.3 4 -1.4 M0 -1.2 v4"
              fill="none"
              stroke="#c1a174"
              stroke-width="1"
            />
          </g>
        {/each}
      {/if}
    {/each}
  </g>
{/each}

<!-- The lower edge meets the board at the same instant the clip advances. -->
<g transform="translate({x} {136 - 45 * (1 - down)})">
  <path d="M0 1 Q-9 -17 7 -36 L15 -44 L24 -27 Q12 -14 0 1Z" fill="#b6c9ce" />
  <path
    d="M-2 -3 Q11 -17 21 -28"
    fill="none"
    stroke="#f2f7ef"
    stroke-width="2.5"
  />
  <path d="M13 -43 l6 -9 12 10 -8 13Z" fill="#e1e4d7" />
  <path d="M18 -52 l22 -27 q3 -4 7 -1 l6 5 q3 3 0 7 L30 -40Z" fill="#925b41" />
  <g fill="#efe1b7" stroke-width="1.1"
    ><circle cx="28" cy="-52" r="1.8" /><circle cx="44" cy="-71" r="1.8" /></g
  >
</g>
