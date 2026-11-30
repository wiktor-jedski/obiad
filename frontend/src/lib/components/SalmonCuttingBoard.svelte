<svelte:options namespace="svg" />

<script lang="ts">
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const butterCuts = [129, 150, 171];
  const onionCuts = [114, 123, 132, 141, 150, 159, 168, 177, 186];
  const sites = $derived(step === 8 ? butterCuts : onionCuts);
  const time = $derived(progress * sites.length);
  const stroke = $derived(Math.min(sites.length - 1, Math.floor(time)));
  const phase = $derived(time - stroke);
  const completed = $derived(Math.floor(time + 0.5));

  function ease(t: number) {
    t = Math.min(1, Math.max(0, t));
    return t * t * (3 - 2 * t);
  }

  function gapAfter(i: number) {
    return ease((time - i - 0.5) / 0.34);
  }

  // Each stroke opens one gap. Earlier pieces move together, not into one another.
  function displacement(piece: number) {
    let gaps = 0;
    for (let i = piece; i < completed; i++) gaps += gapAfter(i);
    return -gaps * (step === 8 ? 8 : 4.7);
  }

  const knifeX = $derived(
    sites[stroke] +
      ((sites[stroke + 1] ?? sites[stroke]) - sites[stroke]) *
        ease((phase - 0.8) / 0.2),
  );
  const down = $derived(
    ease((phase - 0.05) / 0.45) - ease((phase - 0.56) / 0.24),
  );

  function leafRadius(x: number) {
    return (
      3.2 +
      2.8 * Math.exp(-((x - 108) ** 2) / 130) -
      Math.max(0, x - 184) * 0.15
    );
  }

  function leafY(x: number) {
    return 140 - 0.0008 * (x - 117) ** 2;
  }
</script>

{#snippet butter(from: number, to: number)}
  <path d="M{from} 116 l14 -14 H{to + 14} l-14 14Z" fill="#ffea9e" />
  <path d="M{from} 116 H{to} v23 H{from}Z" fill="#edc665" />
  <path d="M{to} 116 l14 -14 v23 l-14 14Z" fill="#d8a74a" />
  <path d="M{from + 3} 119 H{to - 3}" stroke="#fff0aa" stroke-width="1.7" />
{/snippet}

{#snippet stalk(from: number, to: number)}
  {@const r = leafRadius(from)}
  {@const end = leafRadius(to)}
  {@const mid = (from + to) / 2}
  {@const y = leafY(from)}
  <path
    d="M{from} {y - r} Q{mid} {leafY(mid) - leafRadius(mid)} {to} {leafY(to) -
      end} q4 {end} 0 {2 * end} Q{mid} {leafY(mid) +
      leafRadius(mid)} {from} {y + r}Z"
    fill={`url(#${id}-leaf)`}
  />
  <ellipse
    cx={from}
    cy={y}
    rx="2.9"
    ry={r}
    fill={from > 137 ? "#b3c87c" : "#f2ebc7"}
  />
  <ellipse
    cx={from}
    cy={y}
    rx="1.25"
    ry={r * 0.53}
    fill={from > 137 ? "#516d44" : "#a8b177"}
    stroke="none"
  />
{/snippet}

{#snippet cutRow(butterRow: boolean)}
  {@const start = butterRow ? 108 : 105}
  {@const end = butterRow ? 192 : 195}
  {#each sites as stop, i (stop)}
    {#if i < completed}
      <g transform="translate({displacement(i)} 0)">
        {#if butterRow}{@render butter(
            sites[i - 1] ?? start,
            stop,
          )}{:else}{@render stalk(sites[i - 1] ?? start, stop)}{/if}
      </g>
    {/if}
  {/each}
  <!-- At the final cut this is just the last slice, never an intact duplicate. -->
  {#if butterRow}{@render butter(
      sites[completed - 1] ?? start,
      end,
    )}{:else}{@render stalk(sites[completed - 1] ?? start, end)}{/if}
{/snippet}

<defs>
  <linearGradient
    id={`${id}-leaf`}
    gradientUnits="userSpaceOnUse"
    x1="105"
    x2="193"
  >
    <stop stop-color="#eee5ba" /><stop offset=".32" stop-color="#b8cf88" />
    <stop offset=".7" stop-color="#77a262" /><stop
      offset="1"
      stop-color="#4f8052"
    />
  </linearGradient>
</defs>
<path
  d="M48 103 Q50 97 60 97 H256 Q266 97 270 105 L292 154 v7 q-1 8 -13 9 H39 q-13 -1 -13 -10 v-6Z"
  fill="#b77e52"
/>
<path
  d="M48 102 Q50 96 60 96 H256 Q266 96 270 104 L292 151 q4 11 -10 12 H39 q-17 0 -12 -11Z"
  fill="#e5ba88"
/>
<path
  d="M42 154 q16 -2 29 0 M197 156 q24 -3 53 -1 M68 104 q15 -2 36 0"
  fill="none"
  stroke="#bf936a"
  stroke-width="1.5"
/>
<ellipse cx="268" cy="151" rx="6.5" ry="3.2" fill="#9d694a" />
{#if step === 8}
  {@render cutRow(true)}
{:else}
  <g stroke-width="1.4" transform="translate(12 -12)">{@render cutRow(false)}</g
  >
  <g stroke-width="1.4">{@render cutRow(false)}</g>
{/if}
<!-- The cutting edge follows the diagonal across the board, perpendicular to the food. -->
<g transform="translate({knifeX} {139 - 39 * (1 - down)})">
  <path
    d="M-10 10 Q-7 -13 13 -33 L24 -46 L31 -30 L25 -25 Q9 -7 -10 10Z"
    fill="#bdcdd0"
  />
  <path
    d="M-6 4 Q9 -8 25 -29"
    fill="none"
    stroke="#eef4eb"
    stroke-width="2.2"
  />
  <path d="M22 -43 l7 -8 9 10 -8 12Z" fill="#d5dbce" />
  <path
    d="M28 -50 L54 -79 q4 -4 7 -1 l5 5 q3 3 0 7 L38 -40 q-3 3 -6 0 l-5 -5Z"
    fill="#895840"
  />
  <g fill="#e9d1a1" stroke-width="1.1"
    ><circle cx="38" cy="-49" r="2" /><circle cx="58" cy="-70" r="2" /></g
  >
</g>
