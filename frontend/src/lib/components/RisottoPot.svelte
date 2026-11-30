<svelte:options namespace="svg" />

<script module lang="ts">
  function sites(count: number, rx: number, ry: number) {
    return Array.from({ length: count }, (_, id) => {
      const a = id * 2.399963;
      const r = Math.sqrt((id + 0.5) / count);
      return {
        id,
        x: rx * r * Math.cos(a),
        y: ry * r * Math.sin(a),
        angle: ((id * 47) % 76) - 38,
      };
    });
  }
  const grains = sites(79, 76, 20);
  const onion = sites(27, 80, 20);
  const sample = sites(24, 26, 7.5);
  const seasoning = sites(14, 68, 17);
  export { portion, burner, grain };
</script>

<script lang="ts">
  let {
    step,
    progress,
    liquid,
    cooked,
    swirl = 0,
  }: {
    step: number;
    progress: number;
    liquid: number;
    cooked: number;
    swirl?: number;
  } = $props();

  function phase(t: number, a: number, b: number) {
    return Math.max(0, Math.min(1, (t - a) / (b - a)));
  }
  function ease(t: number, a: number, b: number) {
    const p = phase(t, a, b);
    return p * p * (3 - 2 * p);
  }

  const soft = $derived(step === 3 ? ease(progress, 0.54, 0.96) : 1);
  const toasted = $derived(
    step === 5 ? ease(progress, 0.05, 0.94) : Number(step > 5),
  );
  const creamy = $derived(step === 13 ? progress : Number(step > 13));
  const riceBed = $derived(
    step === 4 ? ease(progress, 0.34, 0.79) : Number(step > 4),
  );
  const adding = $derived(step === 3 || step === 4);
  const transfer = $derived(step === 3 ? phase(progress, 0, 0.6) : progress);
  const tilt = $derived(
    ease(transfer, 0.01, 0.24) - ease(transfer, 0.79, 0.99),
  );
  const angle = $derived(tilt * 34);
  const retreat = $derived(ease(transfer, 0.79, 1));
  const lipX = $derived(104 + 20 * tilt - 142 * retreat);
  const lipY = $derived(54 + 14 * tilt - 9 * retreat);

  // All pieces have a resting site. Before release, use coordinates on the tipped dish;
  // after release the dish can leave while its contents follow an independent arc.
  function placement(
    site: (typeof grains)[number],
    pouring: boolean,
    count: number,
  ) {
    const { x, y, id, angle: spin } = site;
    const endX = 161 + x - y * swirl * 0.63;
    const endY = 125 + y + x * swirl * 0.045;
    if (!pouring) return `translate(${endX} ${endY}) rotate(${spin})`;
    const release = 0.24 + (id / (count - 1)) * 0.38;
    const slide = 1 - ease(transfer, release - 0.16, release);
    const drop = phase(transfer, release, release + 0.16);
    const localX = (-32 + x * 0.31) * slide;
    const localY = (-6 + y * 0.31) * slide;
    const a = (angle * Math.PI) / 180;
    const fromX = drop
      ? 124
      : lipX + localX * Math.cos(a) - localY * Math.sin(a);
    const fromY = drop
      ? 68
      : lipY + localX * Math.sin(a) + localY * Math.cos(a);
    return `translate(${fromX + (endX - fromX) * drop} ${fromY + (endY - fromY) * drop * drop}) rotate(${spin + angle * (1 - drop)})`;
  }
</script>

{#snippet burner(heat: boolean)}
  <ellipse rx="74" ry="8" fill="#51565b" stroke="#24282c" />
  <path d="M-65 1 Q0 12 65 1" fill="none" stroke="#96938b" stroke-width="2" />
  {#if heat}
    {#each [-47, -31, -15, 1, 17, 33, 49] as x (x)}
      <g transform="translate({x} {-2 - Math.abs(x) * 0.034})">
        <path
          d="M-5 1 q-3 -5 2 -10 l3 -6 q1 5 5 9 q3 6 -2 8Z"
          fill="#e9934c"
          stroke-width="1.4"
        />
        <path
          d="M-1 0 q-2 -3 1 -8 q1 3 3 5 l-1 3Z"
          fill="#ffe184"
          stroke="none"
        />
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet grain(toast: number, plump: number)}
  <ellipse
    rx={3.65 + plump}
    ry={1.72 + 0.54 * plump}
    fill="#fff4d6"
    fill-opacity={1 - toast * 0.41 + plump * 0.35}
    stroke="#a68b61"
    stroke-width="0.85"
  />
  {#if toast > 0}
    <path
      d="M-1.25 -0.15 q1.1 -0.6 2 -0.25"
      fill="none"
      stroke="#fff9df"
      stroke-width="1.2"
      opacity={toast}
    />
  {/if}
{/snippet}

<!-- Same plump grains travel on the spoon and spread on the plate. -->
{#snippet portion()}
  <path
    d="M-30 1 Q-30 -4 -23 -5 Q-20 -9 -12 -8 Q-5 -12 3 -10 Q13 -12 17 -7 Q25 -8 27 -3 Q34 1 27 5 Q20 9 12 8 Q4 12 -5 10 Q-14 11 -18 7 Q-29 8 -30 1Z"
    fill="#e8cfa0"
    stroke="#a78a60"
    stroke-width="1.4"
  />
  {#each sample as g (g.id)}
    <g transform="translate({g.x} {g.y}) rotate({g.angle}) scale(.76)">
      {@render grain(1, 1)}
    </g>
  {/each}
  <path
    d="M-19 0 l1.3 0.6 M7 6 l1.4 -0.3 M15 -4 l1 0.7"
    fill="none"
    stroke="#6b594b"
    stroke-width="1.1"
  />
{/snippet}

<g transform="translate(161 182)">{@render burner(step < 12)}</g>
<g transform="translate(161 124)">
  <path
    d="M-90 0 Q-121 -17 -126 -3 Q-130 8 -96 17 M90 0 Q121 -17 126 -3 Q130 8 96 17"
    fill="none"
    stroke-width="8"
  />
  <path
    d="M-90 0 Q-121 -17 -126 -3 Q-130 8 -96 17 M90 0 Q121 -17 126 -3 Q130 8 96 17"
    fill="none"
    stroke="#abbcb7"
    stroke-width="4"
  />
  <path
    d="M-99 0 L-92 32 Q-86 53 -22 57 Q53 64 84 42 Q92 36 94 28 L99 0Z"
    fill="#4c6971"
  />
  <path
    d="M-87 20 l3 11 q2 9 19 13 M-58 47 l10 2"
    fill="none"
    stroke="#96aea9"
    stroke-width="3.1"
  />
  <path
    d="M27 54 q37 -3 52 -15"
    fill="none"
    stroke="#314951"
    stroke-width="2"
  />
  <ellipse rx="99" ry="31" fill="#c2cabe" />
  <ellipse rx="94" ry="26.5" fill="#625b51" stroke-width="1.5" />
  {#if step === 3}
    <ellipse
      cy="2"
      rx={58 + soft * 19}
      ry={15 + soft * 5}
      fill="#eec777"
      stroke="#b69855"
      stroke-width="1.4"
    />
    {#if progress < 0.5}
      <g transform="translate(-3 3) scale({1 - ease(progress, 0, 0.5)})">
        <path
          d="M-11 -3 l9 -5 15 4 -1 7 -9 4 -14 -4Z"
          fill="#ffe082"
          stroke="#ba924c"
        />
        <path
          d="M-10 -3 l13 3 10 -4 M3 0 v6"
          fill="none"
          stroke="#c4a14e"
          stroke-width="1.3"
        />
      </g>
    {/if}
  {:else}
    <ellipse
      cy="2"
      rx="77"
      ry="20"
      fill="#eac679"
      stroke="#b99856"
      stroke-width="1.4"
    />
  {/if}
  {#if riceBed > 0}
    <g
      transform="translate(0 2) scale({riceBed *
        (0.89 + 0.11 * cooked)} {riceBed})"
    >
      <path
        d="M-86 1 Q-86 -9 -66 -13 Q-55 -20 -34 -19 Q-16 -24 3 -22 Q31 -24 47 -18 Q66 -19 76 -11 Q92 -8 88 2 Q88 10 68 14 Q54 21 33 19 Q13 24 -8 21 Q-34 24 -49 17 Q-72 18 -77 10 Q-87 9 -86 1Z"
        fill="#d5bc8f"
        stroke="#b69d76"
        stroke-width="1.2"
      />
      <ellipse
        rx="85"
        ry="21"
        fill="#ead3a6"
        opacity={cooked * 0.76 + creamy * 0.24}
        stroke="none"
      />
    </g>
  {/if}
  {#if liquid > 0}
    <!-- Free liquid rises up the inside wall and runs into the channels between grains. -->
    <g
      transform="translate(0 {5 - 5 * liquid}) scale({0.48 +
        0.52 * liquid} {0.32 + 0.68 * liquid})"
      opacity={Math.min(1, liquid * 2.7)}
    >
      <ellipse
        rx="92"
        ry="25"
        fill={step === 7 || step === 8 ? "#e7cb84" : "#dba951"}
        stroke="#a88447"
        stroke-width="1.2"
      />
      <path
        d="M-81 4 q6 7 20 8 M-58 -10 q10 -5 22 -5 M45 12 q16 -2 23 -6 M-11 4 q9 -3 16 -1"
        fill="none"
        stroke="#fff0af"
        stroke-width="2.3"
      />
    </g>
  {/if}
</g>

{#if adding && retreat < 1}
  <g transform="translate({lipX} {lipY}) rotate({angle})">
    {#if step === 3}
      <path d="M-67 -12 h58 l10 8 1 6 -6 4 h-63 l-7 -8Z" fill="#dfa974" />
      <path
        d="M-71 -1 l6 3 h63"
        fill="none"
        stroke="#9b6d4a"
        stroke-width="1.6"
      />
    {:else}
      <path d="M-70 -5 Q-63 17 -42 19 Q-10 21 1 -3Z" fill="#6c9796" />
      <path
        d="M-70 -5 Q-69 -14 -37 -14 Q-8 -14 1 -5 Q0 2 -34 3 Q-63 2 -70 -5Z"
        fill="#e1eee1"
        stroke-width="1.7"
      />
      <path
        d="M-59 5 q9 8 22 8"
        fill="none"
        stroke="#b8d4c5"
        stroke-width="2"
      />
    {/if}
  </g>
{/if}

{#each onion as p (p.id)}
  <g transform={placement(p, step === 3, onion.length)}>
    <path
      d="M-4.4 -1.8 l3 -2.1 5.2 1.1 0.2 3.7 -4.1 1.8 -4.3 -1.5Z"
      fill="#fff1c7"
      fill-opacity={1 - 0.25 * soft}
      stroke="#b69c70"
      stroke-width="1.05"
    />
    <path
      d="M-3.7 -1.7 l3.7 1.2 3.5 -1.1"
      fill="none"
      stroke="#d7bb89"
      stroke-width="0.9"
    />
  </g>
{/each}
{#if step >= 4}
  {#each grains as g (g.id)}
    <g transform={placement(g, step === 4, grains.length)}
      >{@render grain(toasted, cooked)}</g
    >
  {/each}
{/if}

{#each [6, 14] as seasoningStep (seasoningStep)}
  {#if step >= seasoningStep}
    {@const now = step === seasoningStep ? progress : 1}
    {#each seasoning as s (s.id)}
      {@const pepper = s.id % 2 === 1}
      {@const startX = pepper ? 195 : 128}
      {@const start = 0.18 + Math.floor(s.id / 2) * 0.079}
      {@const drop = phase(now, start, start + 0.19)}
      {#if drop > 0}
        {@const x = 161 + s.x * (seasoningStep === 14 ? -1 : 1)}
        <ellipse
          cx={startX + (x - startX) * drop}
          cy={67 + (58 + s.y) * drop * drop}
          rx={pepper ? 1.9 : 1.65}
          ry="1.2"
          fill={pepper ? "#51483b" : "#fffbee"}
          stroke={pepper ? "#393329" : "#b8ad95"}
          stroke-width="0.6"
        />
      {/if}
    {/each}
  {/if}
{/each}
