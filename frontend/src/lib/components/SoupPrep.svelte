<svelte:options namespace="svg" />

<script lang="ts">
  let { step, progress }: { step: number; progress: number } = $props();
  const sceneId = $props.id();

  function ease(t: number) {
    t = Math.max(0, Math.min(1, t));
    return t * t * (3 - 2 * t);
  }

  // The blade reaches the board halfway through each stroke. Only then do pieces separate.
  const chopSites = [90, 110, 133, 177, 207];
  const sliceSites = [95, 117, 186, 207];
  const sites = $derived(step === 1 ? chopSites : sliceSites);
  const time = $derived(progress * sites.length);
  const stroke = $derived(Math.min(sites.length - 1, Math.floor(time)));
  const phase = $derived(time - stroke);
  const down = $derived(
    ease((phase - 0.06) / 0.44) - ease((phase - 0.56) / 0.31),
  );
  const advance = $derived(ease((phase - 0.87) / 0.13));
  const knifeX = $derived(
    sites[stroke] +
      (sites[Math.min(stroke + 1, sites.length - 1)] - sites[stroke]) * advance,
  );
  const completedCuts = $derived(
    Math.min(sites.length, Math.floor(time + 0.5)),
  );

  function cutEdge(first: number) {
    return completedCuts <= first ? 0 : sites[completedCuts - 1];
  }
  function separated(cut: number) {
    return ease((time - cut - 0.5) / 0.34);
  }

  // Each row is a cut location and the resting positions of the pieces from that cut.
  const dice = [
    [
      [69, 130, -12],
      [83, 123, 9],
      [65, 144, 4],
      [83, 146, -13],
    ],
    [
      [97, 127, -8],
      [106, 137, 11],
      [91, 139, -14],
      [103, 152, 6],
    ],
    [
      [123, 125, 15],
      [134, 137, -13],
      [118, 143, 6],
      [135, 153, 4],
    ],
    [
      [163, 134, -15],
      [177, 138, 18],
      [157, 145, 10],
      [174, 149, -9],
    ],
    [
      [197, 129, 8],
      [212, 136, -17],
      [192, 143, -9],
      [207, 150, 13],
    ],
  ];

  const kernels = [
    [-39, 1, -21],
    [-26, -3, 16],
    [-10, -6, -28],
    [6, -7, 19],
    [22, -4, -8],
    [38, 0, 22],
    [-51, 7, 6],
    [-34, 7, -14],
    [-17, 4, 19],
    [0, 3, -10],
    [16, 4, -27],
    [32, 6, 12],
    [49, 7, -17],
    [-23, 11, -29],
    [-6, 10, 13],
    [10, 11, -8],
    [25, 11, 30],
  ];
  const wet = $derived(ease((progress - 0.22) / 0.55));
  const streamHead = $derived(ease((progress - 0.08) / 0.14));
  const streamTail = $derived(ease((progress - 0.75) / 0.1));
  const running = $derived(streamHead - streamTail);
  const pouringOut = $derived(
    ease((progress - 0.25) / 0.13) - ease((progress - 0.84) / 0.12),
  );
  const raised = $derived(ease((progress - 0.83) / 0.16));
</script>

{#snippet board()}
  <path
    d="M48 109 Q51 103 61 103 L261 103 Q269 103 273 109 L295 157 L295 163 Q295 170 285 172 L37 172 Q25 171 25 163 L25 156Z"
    fill="#b77e52"
  />
  <path
    d="M48 108 Q51 102 61 102 H261 Q269 102 273 108 L294 154 Q298 164 285 165 H37 Q22 164 26 155Z"
    fill="#e5ba88"
  />
  <path
    d="M41 157 Q66 155 76 157 M196 159 Q221 156 253 158 M248 111 l11 1"
    fill="none"
    stroke="#ba895d"
    stroke-width="1.5"
  />
  <ellipse
    cx="274"
    cy="152"
    rx="6"
    ry="3.1"
    fill="#9d694a"
    stroke-width="1.4"
  />
{/snippet}

{#snippet knife(x: number, y: number, angle: number)}
  <g transform="translate({x} {y}) rotate({angle})">
    <path
      d="M-48 -22 Q-13 -27 24 -26 L29 -21 L28 -1 Q-19 3 -48 -22Z"
      fill="#b6c6ca"
    />
    <path
      d="M-39 -20 Q-15 -23 17 -22"
      fill="none"
      stroke="#eef6ef"
      stroke-width="2.8"
    />
    <path
      d="M-30 -13 Q-7 -1 23 -4"
      fill="none"
      stroke="#758d92"
      stroke-width="1.4"
    />
    <path d="M23 -26 L31 -26 L34 -17 L28 -13 L24 -14Z" fill="#e4e7d9" />
    <path
      d="M30 -27 Q49 -24 74 -31 Q81 -33 83 -28 L85 -22 Q86 -17 80 -16 Q53 -15 36 -13 L32 -15Z"
      fill="#87513a"
    />
    <g fill="#eac99d" stroke-width="1.1"
      ><circle cx="43" cy="-20" r="2.2" /><circle cx="72" cy="-23" r="2.2" /></g
    >
  </g>
{/snippet}

{#snippet onion()}
  <g transform="translate(145 136)">
    <path
      d="M-67 -3 C-77 -23 -62 -38 -46 -46 Q-38 -50 -37 -56 Q-33 -51 -24 -46 C-7 -38 5 -20 -1 -4 Q-32 4 -67 -3Z"
      fill="#c58b58"
    />
    <path
      d="M-64 -6 C-70 -24 -56 -37 -44 -44 L-36 -50 Q-31 -45 -25 -43 C-9 -33 -2 -19 -5 -7 Q-31 -1 -64 -6Z"
      fill="#f8e4b4"
      stroke-width="1.5"
    />
    <path
      d="M-55 -7 Q-62 -25 -37 -44 Q-12 -28 -14 -7 M-46 -7 Q-50 -23 -37 -35 Q-22 -21 -24 -6 M-36 -7 Q-40 -16 -36 -23"
      fill="none"
      stroke="#bd995e"
      stroke-width="2"
    />
  </g>
{/snippet}

{#snippet clove(x: number, angle: number)}
  <g transform="translate({x} 134) rotate({angle})">
    <path
      d="M-15 -5 C-16 -16 -4 -21 0 -27 Q3 -31 2 -35 Q18 -28 16 -13 Q14 0 -1 1 Q-11 2 -15 -5Z"
      fill="#fff1ce"
    />
    <path
      d="M-8 -4 Q-6 -16 4 -24 M-6 0 l9 -1"
      fill="none"
      stroke="#c8ab87"
      stroke-width="1.8"
    />
  </g>
{/snippet}

{#snippet chunk(garlic: boolean)}
  {#if garlic}
    <path
      d="M-5 2 L-4 -5 L2 -7 L6 -3 L5 3 L0 5Z"
      fill="#fff0c7"
      stroke-width="1.6"
    />
    <path
      d="M-4 -4 L1 -1 L5 -3 M1 -1 L0 4"
      fill="none"
      stroke="#c2a57f"
      stroke-width="1"
    />
  {:else}
    <path
      d="M-8 -4 L-2 -8 L7 -6 L8 2 L1 6 L-7 3Z"
      fill="#f5dda7"
      stroke-width="1.8"
    />
    <path
      d="M-8 -4 L1 -1 L7 -6 M1 -1 V5"
      fill="none"
      stroke="#957549"
      stroke-width="1.3"
    />
    <path d="M-5 -4 L1 -3" stroke="#fff6d8" stroke-width="1.3" />
  {/if}
{/snippet}

{#snippet button()}
  <path
    d="M-12 -31 Q-11 -18 -17 -7 Q-17 1 0 2 Q14 3 16 -3 Q11 -18 13 -30Z"
    fill="#f6e7cd"
  />
  <path
    d="M-4 -18 L-6 -5 M4 -12 l1 7"
    fill="none"
    stroke="#c7ae91"
    stroke-width="1.6"
  />
  <path
    d="M-34 -27 C-32 -46 -19 -59 -1 -59 C20 -60 35 -45 37 -28 Q36 -19 15 -18 Q-21 -16 -34 -27Z"
    fill="#d3b18b"
  />
  <path
    d="M-33 -27 Q-14 -20 2 -23 Q25 -27 36 -28 Q31 -17 9 -17 Q-20 -16 -33 -27Z"
    fill="#99765f"
    stroke-width="1.6"
  />
  <path
    d="M-23 -37 Q-18 -48 -7 -51"
    fill="none"
    stroke="#f3dcc0"
    stroke-width="3"
  />
{/snippet}

{#snippet section()}
  <path
    d="M-23 -21 C-22 -33 -11 -42 1 -42 C14 -42 24 -32 25 -20 Q23 -15 8 -17 L11 -4 Q8 0 -1 0 Q-10 0 -10 -4 L-7 -17 Q-20 -14 -23 -21Z"
    fill="#fbecd4"
  />
  <path
    d="M-23 -21 C-20 -34 -9 -42 2 -41 Q18 -41 24 -23"
    fill="none"
    stroke="#bb936d"
    stroke-width="2.8"
  />
  <path
    d="M-20 -22 Q-13 -25 -7 -22 L-7 -17 Q-16 -15 -20 -22Z M9 -22 Q16 -26 22 -22 Q19 -17 8 -17Z"
    fill="#8b6555"
    stroke-width="1.1"
  />
  <path
    d="M-2 -14 L-3 -4 M-14 -22 l1 4 M16 -22 l-2 4"
    fill="none"
    stroke="#c6a581"
    stroke-width="1.2"
  />
{/snippet}

{#snippet mushroom(x: number, firstCut: number)}
  {@const a = separated(firstCut)}
  {@const b = separated(firstCut + 1)}
  {@const clipId = `${sceneId}-mushroom-${firstCut}`}
  {#if completedCuts < firstCut + 2}
    <defs>
      <clipPath id={clipId}>
        <rect x={cutEdge(firstCut)} y="60" width="320" height="100" />
      </clipPath>
    </defs>
    <g clip-path={`url(#${clipId})`}>
      <g transform="translate({x} 136)">{@render button()}</g>
    </g>
  {/if}
  <g transform="translate({x} 136)">
    {#if a > 0}
      <g transform="translate({-8 - 18 * a} {3 + 5 * a}) rotate({-31 * a})"
        >{@render section()}</g
      >
    {/if}
    {#if b > 0}
      <g transform="translate({6 - 4 * b} {2 + 10 * b}) rotate({-12 * b})"
        >{@render section()}</g
      >
    {/if}
  </g>
{/snippet}

<g
  stroke="#342d27"
  stroke-width="2.5"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step === 1}
    {@render board()}
    {#if completedCuts < 3}
      <defs>
        <clipPath id={`${sceneId}-onion`}>
          <rect x={cutEdge(0)} y="60" width="320" height="100" />
        </clipPath>
      </defs>
      <g clip-path={`url(#${sceneId}-onion)`}>{@render onion()}</g>
    {/if}
    {#if !separated(3)}{@render clove(177, -12)}{/if}
    {#if !separated(4)}{@render clove(207, 14)}{/if}
    {#each dice as batch, cut (batch)}
      {@const out = separated(cut)}
      {#if out > 0}
        {#each batch as spot (spot)}
          <g
            transform="translate({chopSites[cut] +
              (spot[0] - chopSites[cut]) * out} {134 +
              (spot[1] - 134) * out}) rotate({spot[2] * out})"
          >
            {@render chunk(cut >= 3)}
          </g>
        {/each}
      {/if}
    {/each}
    {@render knife(knifeX, 69 + 67 * down, -8 * (1 - down))}
  {:else if step === 2}
    {@render board()}
    {@render mushroom(104, 0)}
    {@render mushroom(200, 2)}
    {@render knife(knifeX + 6 - 14 * down, 67 + 69 * down, -5 + 7 * down)}
  {:else if step === 3}
    <!-- The counter lip anchors the tap; the stream and drain both end over the sink. -->
    <path
      d="M27 155 H71 M74 159 Q80 174 100 174 H221 Q240 173 250 160 H290"
      fill="none"
      stroke="#b4b6a8"
      stroke-width="3"
    />
    <path d="M31 151 L34 143 H63 L68 151Z" fill="#b1bcad" />
    <path
      d="M39 143 V72 C39 40 55 21 89 21 H111 Q145 21 147 48 L147 58 H135 V48 Q133 32 110 32 H89 C62 32 53 49 53 72 V143Z"
      fill="#b4c4c1"
    />
    <path
      d="M44 83 V71 Q44 40 66 31"
      fill="none"
      stroke="#f5f2dc"
      stroke-width="2.7"
    />
    <path d="M133 53 H149 V61 H133Z" fill="#839c9f" />
    <path
      d="M50 85 L{66 + 9 * running} {67 + 10 * running}"
      fill="none"
      stroke-width="8"
    />
    <path
      d="M50 85 L{66 + 9 * running} {67 + 10 * running}"
      fill="none"
      stroke="#b8c8c5"
      stroke-width="3.8"
    />

    {#if pouringOut > 0}
      <g fill="none" stroke="#68a5b2" stroke-width="2.4" opacity={pouringOut}>
        {#each [124, 134, 147, 158, 171] as x, i (x)}
          {@const end =
            144 + pouringOut * (14 + 5 * Math.sin(progress * 35 + i * 2))}
          <path d="M{x} 133 Q{x + 1} 145 {x - 2} {end}" />
          <circle
            cx={x - 2}
            cy={end + 6}
            r="1.65"
            fill="#99cbd0"
            stroke="none"
          />
        {/each}
      </g>
    {/if}

    <g transform="translate(0 {-raised * 6}) rotate({-raised * 4} 145 103)">
      <!-- An open wire basket: a rolled elliptical rim, bowed ribs and circumferential wires. -->
      <path
        d="M207 101 L278 76 Q287 73 290 79 Q293 85 283 88 L210 111Z"
        fill="#aa7853"
      />
      <path
        d="M216 100 L220 108 M278 83 l4 -1"
        fill="none"
        stroke-width="1.8"
      />
      <path
        d="M83 99 C88 124 106 146 146 147 C185 147 204 126 212 99Z"
        fill="#dadfd0"
      />
      <path
        d="M91 111 Q145 137 205 111 M102 130 Q148 151 194 129 M94 106 Q105 132 126 143 M113 109 Q119 136 137 146 M137 111 Q139 133 146 146 M165 111 Q160 136 154 146 M190 106 Q181 135 164 144 M203 105 Q195 125 181 137"
        fill="none"
        stroke="#718783"
        stroke-width="1.6"
      />
      <ellipse cx="147" cy="99" rx="65" ry="13" fill="#a0b0a8" />
      <path
        d="M88 99 Q93 92 102 90 Q119 76 139 80 Q151 73 169 83 Q189 82 205 99 Q151 119 88 99Z"
        fill={wet > 0.4 ? "#99734f" : "#ae8862"}
        stroke-width="1.6"
      />
      {#each kernels as seed, i (seed)}
        <g
          transform="translate({147 +
            seed[0] +
            wet * running * Math.sin(progress * 25 + i)} {87 +
            seed[1]}) rotate({seed[2]})"
        >
          <path
            d="M-6 3 L-2 -5 Q0 -7 2 -4 L7 2 L1 5Z"
            fill={i % 3 === 0 ? "#dbaf77" : "#bc8a5f"}
            stroke-width="1.3"
          />
          <path
            d="M-1 -3 L1 3 L5 2"
            fill="none"
            stroke="#80583e"
            stroke-width="1"
          />
        </g>
      {/each}
      <path
        d="M82 98 C98 112 192 117 212 98 L211 104 C188 119 102 116 83 104Z"
        fill="#c2cec4"
        stroke-width="2.1"
      />
      <g opacity={wet} fill="#a5d6d6" stroke="#548b95" stroke-width="1.1">
        <path
          d="M110 93 q-5 5 -1 6 q5 1 1 -6Z M176 87 q-4 5 0 5 q4 -1 0 -5Z M140 145 q-5 7 0 8 q5 -1 0 -8Z"
        />
        <ellipse cx="163" cy="103" rx="3" ry="1.6" />
      </g>
    </g>

    {#if running > 0}
      <path
        d="M137 {61 + 26 * streamTail} L{136 - running} {61 +
          26 * streamHead} Q141 {63 + 26 * streamHead} 146 {61 +
          26 * streamHead} L145 {61 + 26 * streamTail}Z"
        fill="#a2d4d9"
        stroke="#538a9a"
        stroke-width="1.5"
      />
      <path
        d="M140 {62 + 23 * streamTail} V{62 + 23 * streamHead}"
        stroke="#e0f2e9"
        stroke-width="1.5"
      />
    {/if}
    {#if progress > 0.22 && running > 0}
      <g
        opacity={running}
        fill="none"
        stroke="#6ba8b8"
        stroke-width="2.5"
        transform="translate(0 {Math.sin(progress * 38) * 1.4})"
      >
        <path d="M134 86 q-4 -6 -9 -7 M148 85 q4 -6 10 -6 M151 88 l6 -2" />
      </g>
    {/if}
  {/if}
</g>
