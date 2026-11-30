<svelte:options namespace="svg" />

<script lang="ts">
  import PistoPan, {
    pistoBite,
    pistoDrift,
    pistoLayers,
    pistoOil,
    pistoSaltSites,
  } from "./PistoPan.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  // Stage is the food already in the skillet. Additions land on top of that food.
  const scenes: Record<
    number,
    { stage: number; add?: number; minutes?: number }
  > = {
    1: { stage: 0 },
    2: { stage: 1, add: 2 },
    3: { stage: 2 },
    4: { stage: 2, minutes: 15 },
    5: { stage: 3, add: 4 },
    6: { stage: 4, minutes: 2 },
    7: { stage: 4, add: 5 },
    8: { stage: 5, minutes: 5 },
    9: { stage: 5, add: 6 },
    10: { stage: 6, add: 7 },
    11: { stage: 7, minutes: 10 },
    12: { stage: 7, add: 8 },
    13: { stage: 8, minutes: 20 },
  };
  const tau = 2 * Math.PI;
  const part = (v: number, start: number, end: number) =>
    Math.max(0, Math.min(1, (v - start) / (end - start)));
  function ease(v: number, start: number, end: number) {
    const t = part(v, start, end);
    return t * t * (3 - 2 * t);
  }
  const scene = $derived(scenes[step]);
  const uncoverToAdd = $derived(step === 5 || step === 9 || step === 12);
  const lid = $derived.by(() => {
    if (step === 3) return ease(progress, 0.06, 0.9);
    if (step === 4) return 1;
    if (uncoverToAdd) return 1 - ease(progress, 0.01, 0.22);
    if (step === 8 || step === 11) return ease(progress, 0.01, 0.28);
    if (step === 13)
      return (
        ease(progress, 0, 0.16) -
        ease(progress, 0.32, 0.46) +
        ease(progress, 0.77, 0.93)
      );
    return 0;
  });
  const heat = $derived(
    step < 8 ||
      (step === 8 && progress < 0.12) ||
      (step === 13 && progress >= 0.09)
      ? "low"
      : "medium",
  );
  const transfer = $derived(
    uncoverToAdd
      ? part(progress, 0.19, 0.67)
      : step === 2
        ? part(progress, 0, 0.61)
        : part(progress, 0.015, 0.95),
  );
  const stir = $derived(
    step === 13
      ? part(progress, 0.42, 0.79)
      : uncoverToAdd
        ? part(progress, 0.6, 0.985)
        : 0,
  );
  const lap = $derived(ease(stir, 0.19, 0.84));
  const turn = $derived(lap > 0 && lap < 1 ? 0.88 * Math.sin(tau * lap) : 0);
  const elapsed = $derived(
    part(
      progress,
      step === 8 || step === 11 ? 0.27 : step === 13 ? 0.15 : 0.045,
      0.97,
    ),
  );
</script>

{#snippet oilBottle()}
  {@const tilted = ease(progress, 0.02, 0.22) - ease(progress, 0.77, 0.94)}
  {@const gone = ease(progress, 0.79, 1)}
  {@const head = part(progress, 0.23, 0.33)}
  {@const tail = part(progress, 0.66, 0.76)}
  {@render pistoOil(ease(progress, 0.32, 0.85))}
  {#if head > tail}
    <g
      fill="none"
      stroke-linecap="butt"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
    >
      <path
        d="M134 64 Q140 70 140 115"
        pathLength="1"
        stroke="#7f6c30"
        stroke-width="5.4"
      />
      <path
        d="M134 64 Q140 70 140 115"
        pathLength="1"
        stroke="#f5ce5b"
        stroke-width="3.4"
      />
    </g>
  {/if}
  <g
    transform="translate({84 + 50 * tilted - 130 * gone} {19 +
      45 * tilted}) rotate({8 + 106 * tilted})"
  >
    <path
      d="M-5 0 H5 V14 Q6 18 13 22 Q16 24 16 30 V57 Q16 62 11 63 H-11 Q-16 62 -16 57 V30 Q-16 24 -13 22 Q-6 18 -5 14Z"
      fill="#76834d"
    />
    <path
      d="M-11 29 V53 M-10 23 l3 -2"
      stroke="#b8bd7d"
      stroke-width="2.6"
      fill="none"
    />
    <rect
      x="-6.7"
      y="-1"
      width="13.4"
      height="4.5"
      rx="1"
      fill="#b8ae73"
      stroke-width="1.3"
    />
    <rect
      x="-13.5"
      y="32"
      width="27"
      height="20"
      rx="3"
      fill="#f2dfa0"
      stroke-width="1.3"
    />
    <path
      d="M-8 47 Q0 42 8 36 M-3 43 Q-7 34 -1 37 Q2 39 -3 43Z"
      fill="#709052"
      stroke="#59683c"
      stroke-width="1.3"
    />
    <ellipse
      cx="4.5"
      cy="43.3"
      rx="3.2"
      ry="4"
      fill="#525a35"
      stroke-width="1"
    />
  </g>
  {#if progress > 0.77}
    <path
      d="M116 115 q6 -3 12 -2 M170 119 q6 1 12 -2"
      fill="none"
      stroke="#fff0a6"
      stroke-width="1.6"
      opacity={ease(progress, 0.77, 0.94)}
    />
  {/if}
{/snippet}

{#snippet addPieces(layer: number)}
  {@const pieces = pistoLayers[layer]}
  {@const t = transfer}
  {@const tilt = ease(t, 0.02, 0.3) - ease(t, 0.76, 0.96)}
  {@const retreat = ease(t, 0.76, 1)}
  {@const angle = -4 + 31 * tilt}
  {@const lipX = 122 + 17 * tilt - 154 * retreat}
  {@const lipY = 59 + 9 * tilt - 7 * retreat}
  {@const length = 32 + Math.ceil(pieces.length / 2) * 19}
  {#if t < 1}
    <g transform="translate({lipX} {lipY}) rotate({angle})">
      {#if layer === 4 || layer === 6}
        <!-- Small ceramic prep dish, seen across its open lip. -->
        <path
          d="M{-length} -8 Q{-length +
            9} -18 -12 -14 Q3 -12 2 -4 Q0 8 -25 9 H{-length + 27} Q{-length -
            1} 7 {-length} -8Z"
          fill="#b7bca7"
        />
        <path
          d="M{-length} -8 Q{-length +
            10} -17 -15 -15 Q-2 -14 2 -6 Q1 1 -21 2 H{-length +
            20} Q{-length} 1 {-length} -8Z"
          fill="#f2ebcf"
          stroke-width="1.7"
        />
      {:else}
        <path
          d="M{-length} -10 L-10 -14 Q-4 -14 1 -8 L1 0 L-5 5 L{-length +
            3} 7 L{-length - 5} 2 V-5Z"
          fill="#d19a64"
        />
        <path
          d="M{-length - 3} -3 L{-length + 4} 1 L-4 -1 L1 -6 M{-length +
            14} -7 l13 -1"
          stroke="#936447"
          stroke-width="1.5"
          fill="none"
        />
      {/if}
    </g>
  {/if}
  {#each pieces as [x, y, restingAngle, kind], i (x)}
    {@const release = 0.34 + (0.36 * i) / (pieces.length - 1)}
    {@const slide = ease(t, release - 0.19, release)}
    {@const fall = part(t, release, release + 0.22)}
    {@const localX = (-14 - 19 * Math.floor(i / 2) - (i % 2) * 8) * (1 - slide)}
    {@const localY = (-3 - (i % 2) * 9) * (1 - slide)}
    {@const theta = (angle * Math.PI) / 180}
    <!-- The moving board carries each piece until its own release. From there it falls independently. -->
    {@const fromX =
      fall > 0
        ? 139
        : lipX + localX * Math.cos(theta) - localY * Math.sin(theta)}
    {@const fromY =
      fall > 0
        ? 68
        : lipY + localX * Math.sin(theta) + localY * Math.cos(theta)}
    <g
      transform="{pistoDrift(x, y, turn)} translate({fromX +
        (x - fromX) * fall} {fromY +
        (y - fromY) * fall * fall}) rotate({restingAngle +
        angle * (1 - fall)}) scale({1.17 - 0.17 * fall})"
    >
      {@render pistoBite(kind)}
    </g>
  {/each}
{/snippet}

{#snippet pinchOfSalt()}
  {@const t = part(progress, 0.43, 1)}
  {@const tip = ease(t, 0.02, 0.26) - ease(t, 0.75, 0.97)}
  {@const shake = 4 * Math.sin(tau * part(t, 0.25, 0.7) * 2) * tip}
  {@const sx = 342 - 151 * tip}
  {@const sy = 58 + 7 * tip}
  <g
    transform="translate({sx} {sy}) rotate({103 - 73 * tip + shake})"
    stroke-width="1.8"
  >
    <path
      d="M-7 -4 L-8 -12 Q-13 -15 -13 -21 V-40 Q-13 -44 -8 -44 H8 Q13 -44 13 -40 V-21 Q13 -15 8 -12 L7 -4Z"
      fill="#eee9d2"
    />
    <path d="M-9 -34 h4 M-9 -29 v5" stroke="#fffcef" fill="none" />
    <path
      d="M3 -33 Q-6 -36 -5 -30 Q-5 -27 0 -26 Q7 -24 3 -20 Q0 -17 -5 -20"
      stroke="#776c57"
      stroke-width="1.9"
      fill="none"
    />
    <path d="M-8 -9 H8 L10 -4 Q11 1 0 2 Q-10 1 -10 -3Z" fill="#b6b9a9" />
    <path d="M-5 -3 h0.5 M0 -2 h0.5 M5 -3 h0.5" />
  </g>
  {#each pistoSaltSites as [x, y], i (x)}
    {@const start = 0.29 + i * 0.083}
    {@const fall = part(t, start, start + 0.24)}
    {#if fall > 0}
      <g
        transform="translate({191 + (x - 191) * fall} {65 +
          (y - 65) * fall * fall})"
      >
        {@render pistoBite("salt")}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet woodenSpoon()}
  {#if stir > 0 && stir < 1}
    {@const dip = ease(stir, 0.0, 0.19) - ease(stir, 0.84, 1)}
    {@const cx = 153 + 38 * Math.cos(tau * lap) + 65 * (1 - dip)}
    {@const cy = 115 + 10 * Math.sin(tau * lap) - 150 * (1 - dip)}
    <g transform="translate({cx} {cy})">
      <path
        d="M-13 2 q-5 3 -12 2 M-11 6 q-5 3 -9 2"
        stroke="#eeb978"
        stroke-width="1.8"
        fill="none"
        opacity={Math.sin(Math.PI * lap)}
      />
      <g transform="rotate({30 + 13 * Math.sin(tau * lap)})">
        <path
          d="M-3 -11 L-3 -65 Q-3 -70 1 -70 Q5 -70 5 -65 L3 -11Z"
          fill="#bb8551"
        />
        <path
          d="M-2 -17 C-11 -18 -14 -6 -9 1 Q-3 8 5 3 C13 -3 10 -14 3 -16Z"
          fill="#d3a36a"
        />
        <path
          d="M-7 -1 Q-9 -8 -4 -12 M0 -24 l1 -28"
          stroke="#a27043"
          stroke-width="1.5"
          fill="none"
        />
      </g>
    </g>
  {/if}
{/snippet}

{#snippet cookingSurface()}
  {#each [[100, 113], [145, 110], [196, 106], [180, 129]] as [x, y] (x)}
    {@const swell = (1 - Math.cos(tau * (progress * 3 + x / 23))) / 2}
    <path
      transform="translate({x} {y}) scale({0.36 + 0.64 * swell})"
      d="M-4 1 Q-4 -4 0 -4 Q4 -4 4 1 Q1 3 -4 1Z"
      fill={step === 13 ? "#cf7752" : "#ddc98b"}
      stroke={step === 13 ? "#8f4933" : "#917044"}
      stroke-width="1.2"
      opacity={0.35 + 0.65 * swell}
    />
  {/each}
{/snippet}

{#snippet steam(x: number, y: number, strength: number)}
  <g
    transform="translate({x} {y})"
    fill="none"
    stroke="#dfd4bc"
    stroke-width="2"
    opacity={strength * 0.72}
  >
    {#each [-6, 5] as dx (dx)}
      {@const bend = 3 * Math.sin(tau * progress * 1.5 + dx)}
      <path
        d="M{dx} 0 C{dx + 8 + bend} -7 {dx - 6 + bend} -12 {dx + bend} {-18 -
          (dx + 6) / 2}"
      />
    {/each}
  </g>
{/snippet}

{#snippet timer(minutes: number)}
  <g transform="translate(35 46)">
    <path
      d="M-3 -20 v-5 h6 v5 M-7 -26 h14"
      stroke="#d8c6aa"
      stroke-width="3.5"
    />
    <circle r="19.5" fill="#f4e6c7" />
    <circle r="14.4" fill="none" stroke="#cec0a6" stroke-width="3" />
    {#if elapsed > 0}
      <circle
        r="14.4"
        transform="rotate(-90)"
        pathLength="1"
        stroke-dasharray="{elapsed} 2"
        fill="none"
        stroke="#b66742"
        stroke-width="3.4"
      />
    {/if}
    <path
      d="M0 2 V-11"
      transform="rotate({elapsed * 360})"
      stroke="#554133"
      stroke-width="2.6"
    />
    <circle r="2.6" fill="#74543e" stroke="none" />
    <text
      x="0"
      y="40"
      text-anchor="middle"
      fill="#f5e7cc"
      stroke="none"
      font-family="sans-serif"
      font-size="16"
      font-weight="bold">{minutes} min</text
    >
  </g>
{/snippet}

{#if scene}
  <g
    stroke="#342d27"
    stroke-width="2.4"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <PistoPan
      stage={scene.stage + (step === 4 ? ease(progress, 0.07, 0.94) : 0)}
      {heat}
      {lid}
      {turn}
      tomatoJuice={step === 12 ? ease(progress, 0.53, 0.91) : undefined}
    >
      {#if step === 1}{@render oilBottle()}{/if}
      {#if scene.add}{@render addPieces(scene.add)}{/if}
      {#if step === 2}{@render pinchOfSalt()}{/if}
      {#if scene.minutes}{@render cookingSurface()}{/if}
      {@render woodenSpoon()}
    </PistoPan>
    {#if scene.minutes}
      {@render steam(218, 106, lid * (0.28 + 0.72 * ease(elapsed, 0.02, 0.3)))}
      {@render steam(
        184,
        99,
        (1 - lid) * (0.2 + 0.8 * ease(elapsed, 0.04, 0.5)),
      )}
      {@render timer(scene.minutes)}
    {/if}
  </g>
{/if}
