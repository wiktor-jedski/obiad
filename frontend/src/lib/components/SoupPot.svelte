<svelte:options namespace="svg" />

<script module lang="ts">
  /** Draw a sliced button mushroom, centered on its exposed cap and stem. */
  export { mushroom };
</script>

<script lang="ts">
  import SoupVessel from "./SoupVessel.svelte";

  let { step, progress }: { step: number; progress: number } = $props();

  function part(start: number, end: number) {
    return Math.max(0, Math.min(1, (progress - start) / (end - start)));
  }
  function ease(start: number, end: number) {
    const t = part(start, end);
    return t * t * (3 - 2 * t);
  }
  const rad = Math.PI / 180;
  const onionPieces = [
    [117, 111, -18],
    [132, 105, 23],
    [146, 117, -8],
    [158, 104, 14],
    [170, 112, -24],
    [184, 118, 18],
    [196, 107, -13],
    [132, 120, -28],
  ];
  // Position along the board, landing position, rotation, garlic (rather than mushroom).
  const boardPieces = [
    [-15, 120, 111, -16, 0],
    [-30, 144, 105, 9, 0],
    [-43, 131, 120, 28, 1],
    [-52, 168, 115, -19, 0],
    [-63, 155, 120, -14, 1],
    [-76, 193, 109, 20, 0],
    [-79, 183, 103, 14, 1],
  ];
  // Position in the scoop and landing position in the pot.
  const groats = [
    [-6, -3, 125, 114],
    [-14, -4, 138, 119],
    [-22, -5, 148, 112],
    [-28, -3, 133, 107],
    [-39, -3, 156, 118],
    [-12, 0, 149, 103],
    [-20, 1, 169, 121],
    [-31, 0, 174, 107],
    [-35, -8, 120, 108],
    [-24, -10, 163, 111],
    [-16, -9, 184, 119],
    [-8, -8, 190, 112],
  ];
  const grains = Array.from({ length: 12 }, (_, i) => i);
  const flames = [111, 127, 143, 160, 177, 193, 209];
  const bubbleSites = [
    [113, 111, 0.15],
    [135, 104, 0.76],
    [170, 119, 0.42],
    [194, 107, 0.59],
  ];
  const boardAngle = $derived(
    -3 + 33 * ease(0.05, 0.36) - 22 * ease(0.66, 0.89),
  );
  const scoopAngle = $derived(
    -4 + 36 * ease(0.04, 0.31) - 26 * ease(0.59, 0.8),
  );
  const jugAngle = $derived(-46 * ease(0.02, 0.23) + 46 * ease(0.84, 1));
  const water = $derived(ease(0.37, 0.86));
  const lift = $derived(ease(0.69, 0.93));
</script>

{#snippet burner(heat: number)}
  <path d="M91 175 H229 L232 180 H88Z" fill="#5c5650" />
  <path d="M103 176 H217" stroke="#bcaaa0" stroke-width="1.4" />
  {#if heat > 0}
    {#each flames as x (x)}
      <g transform={`translate(${x} 175) scale(1 ${heat})`}>
        <path
          d="M-5 0 Q-7 -4 -2 -9 Q1 -12 0 -16 Q7 -10 6 -4 Q6 -1 3 0Z"
          fill="#e49340"
          stroke-width="1.5"
        />
        <path d="M-1 -1 Q-2 -4 2 -8 Q5 -3 2 -1Z" fill="#ffe384" stroke="none" />
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet oil(t: number)}
  <g
    transform={`translate(158 113) scale(${0.55 + 0.45 * t} ${0.78 + 0.22 * t})`}
  >
    <path
      d="M-47 -2 C-45 -7 -26 -11 -8 -9 C9 -8 12 -13 32 -9 C52 -6 60 0 48 4 C39 8 20 5 8 9 C-6 13 -13 7 -27 8 C-42 9 -54 3 -47 -2Z"
      fill="#e4ae3d"
      stroke="#715125"
      stroke-width="1.5"
    />
    <path
      d="M-37 0 Q-31 -5 -18 -5 M16 -6 Q30 -8 37 -4"
      fill="none"
      stroke="#fff0a4"
      stroke-width="2.4"
    />
  </g>
{/snippet}

{#snippet onions(cooking: boolean)}
  {#each onionPieces as [x, y, angle] (y)}
    {@const start = 0.22 + (x - 116) * 0.0041}
    {@const soft = cooking ? ease(start, start + 0.32) : 1}
    <g
      transform={`translate(${x + 4 * soft} ${y + soft}) rotate(${angle + 14 * soft}) scale(1 ${1 - 0.27 * soft})`}
      stroke-width="1.4"
    >
      {#if soft < 1}
        <g opacity={1 - soft}>
          <path d="M-7 -3 L-2 -6 L6 -4 L8 2 L3 6 L-5 5Z" fill="#fff5df" />
          <path
            d="M-7 -3 L1 -1 L6 -4 M1 -1 L3 6"
            fill="none"
            stroke="#b8a48a"
          />
        </g>
      {/if}
      {#if soft > 0}
        <g opacity={soft}>
          <path d="M-8 -4 Q-1 -1 7 -4 Q5 5 -1 6 Q-7 5 -8 -4Z" fill="#eac783" />
          <path d="M-5 -1 Q-1 4 4 0" fill="none" stroke="#fff0c5" />
        </g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet mushroom()}
  <path
    d="M-13 1 C-13 -5 -7 -11 0 -11 S13 -6 13 1 Q10 5 4 2 L5 9 Q1 12 -5 9 L-3 2 Q-9 5 -13 1Z"
    fill="#edd0a8"
  />
  <path
    d="M-12 -1 Q0 -6 12 -1 M-9 1 L-6 -1 M7 -1 L10 1"
    fill="none"
    stroke="#965d3b"
    stroke-width="1.7"
  />
{/snippet}

{#snippet fungi(adding: boolean)}
  {#each boardPieces as [along, x, y, angle, garlic], i (along)}
    {@const release = 0.21 + i * 0.046}
    {@const slide = adding ? ease(release - 0.16, release) : 1}
    {@const fall = adding ? part(release, release + 0.18) : 1}
    {@const cooked = adding ? ease(release + 0.19, 0.97) : 1}
    {@const theta = boardAngle * rad}
    {@const localX = along * (1 - slide)}
    {@const localY = -(garlic ? 3 : 7) * (1 - fall)}
    <g
      transform={`translate(${136 + Math.cos(theta) * localX - Math.sin(theta) * localY + (x - 136) * fall} ${72 + Math.sin(theta) * localX + Math.cos(theta) * localY + (y - 72) * fall * fall}) rotate(${angle + (1 - fall) * boardAngle}) scale(${1 - 0.24 * cooked} ${1 - 0.41 * cooked})`}
      stroke-width="1.9"
    >
      {#if garlic}
        <path d="M-8 2 Q-3 -6 7 -4 Q7 1 1 5 Q-4 7 -8 2Z" fill="#fff0bf" />
      {:else}
        {@render mushroom()}
        {#if cooked > 0}<path
            d="M-9 -4 Q-1 -10 7 -5"
            stroke="#ae734e"
            stroke-width="3"
            opacity={cooked}
            fill="none"
          />{/if}
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet panJuices(t: number)}
  {#if t > 0}
    <g
      transform={`translate(160 112) scale(${t} ${t})`}
      opacity={Math.min(1, t * 2)}
    >
      <ellipse
        rx="59"
        ry="14.3"
        fill="#c79052"
        stroke="#865a36"
        stroke-width="1.2"
      />
      <path
        d="M-47 1 Q-41 5 -32 5 M17 -7 Q28 -9 35 -5 M3 10 L10 9"
        stroke="#ffe4a2"
        fill="none"
        stroke-width="2"
      />
    </g>
  {/if}
{/snippet}

{#snippet seasoning(pepper: boolean, falling: boolean)}
  {#each grains as i (i)}
    {@const start = (pepper ? 0.38 : 0.15) + i * 0.032}
    {@const t = falling ? part(start, start + 0.17) : 1}
    {@const x = pepper ? 188 : 132}
    {@const y = pepper ? 71 : 75}
    {@const endX = (pepper ? 152 : 116) + ((i * 17) % 48)}
    {@const endY = 103 + ((i * 7 + (pepper ? 5 : 0)) % 18)}
    {#if t > 0}
      <g
        transform={`translate(${x + (endX - x) * t} ${y + (endY - y) * t * t}) scale(${1.1 - t * 0.18})`}
      >
        {#if pepper}<circle r="1.6" fill="#433b30" stroke-width=".6" />
        {:else}<path
            d="M0 -2.2 L2.1 .1 L0 2.1 L-2.1 .3Z"
            fill="#fff8e6"
            stroke="#796855"
            stroke-width=".8"
          />{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet shaker(pepper: boolean)}
  {@const t = pepper ? part(0.26, 0.91) : part(0.03, 0.69)}
  {@const tip = Math.min(1, t * 5, (1 - t) * 6)}
  {@const angle =
    (pepper ? 1 : -1) * (82 - tip * 48 + tip * 6 * Math.sin(t * 24))}
  <g
    transform={`translate(${pepper ? 188 : 132} ${pepper ? 71 : 75}) rotate(${angle})`}
    stroke-width="1.8"
  >
    <path
      d="M-8 -8 L-10 -13 Q-14 -15 -14 -20 L-14 -38 Q-14 -42 -10 -42 H10 Q14 -42 14 -38 V-20 Q14 -16 10 -13 L8 -8Z"
      fill={pepper ? "#dbbe96" : "#f7ebcd"}
    />
    <path
      d="M-11 -24 Q-3 -20 11 -24 V-18 L6 -12 H-6 L-11 -18Z"
      fill={pepper ? "#685447" : "#fffdf3"}
      stroke="none"
    />
    <path d="M-10 -10 H10 L11 -4 Q10 1 0 1 Q-10 1 -11 -4Z" fill="#b5bbb3" />
    <path d="M-6 -4 h1 M-1 -3 h1 M4 -4 h1" />
    <text
      x="0"
      y="-26"
      text-anchor="middle"
      stroke="none"
      fill="#342d27"
      font-size="13"
      font-family="sans-serif"
      font-weight="bold"
      transform="rotate(180 0 -30)">{pepper ? "P" : "S"}</text
    >
  </g>
{/snippet}

{#snippet kernel(pale = false)}
  <path
    d="M-3 1 L-.7 -3.5 Q.1 -4.2 1 -3.1 L3.8 1.4 L.5 3Z"
    fill={pale ? "#edd29a" : "#b78248"}
    stroke-width="1.05"
  />
  <path
    d="M-.6 -2.3 L.4 1.9"
    stroke={pale ? "#b79063" : "#f0c485"}
    stroke-width=".9"
  />
{/snippet}

{#snippet leaf()}
  <path
    d="M-16 1 Q-5 -13 16 -3 Q6 10 -10 7Z"
    fill="#94a36b"
    stroke-width="1.6"
  />
  <path
    d="M-20 6 L-13 3 Q1 1 12 -3 M-5 2 L-3 -4 M0 1 L5 4"
    fill="none"
    stroke="#4b593c"
    stroke-width="1.35"
  />
{/snippet}

{#snippet cube()}
  <path
    d="M-9 -6 L1 -10 L11 -6 L10 6 L0 10 L-9 6Z"
    fill="#d5a14a"
    stroke-width="1.7"
  />
  <path d="M-9 -6 L1 -2 L11 -6 L1 -10Z" fill="#f1c777" stroke-width="1.2" />
  <path
    d="M1 -2 V9 M-6 0 L-4 1 M4 4 L7 3"
    fill="none"
    stroke="#866137"
    stroke-width="1.2"
  />
{/snippet}

{#snippet addDry(adding: boolean)}
  {#each groats as [u, v, x, y], i (x)}
    {@const release = 0.19 + i * 0.024}
    {@const slide = adding ? ease(release - 0.16, release) : 1}
    {@const fall = adding ? part(release, release + 0.17) : 1}
    {@const a = scoopAngle * rad}
    {@const localX = u * (1 - slide)}
    {@const localY = v * (1 - slide)}
    <g
      transform={`translate(${145 + localX * Math.cos(a) - localY * Math.sin(a) + (x - 145) * fall} ${74 + localX * Math.sin(a) + localY * Math.cos(a) + (y - 74) * fall * fall}) rotate(${i * 27})`}
    >
      {@render kernel()}
    </g>
  {/each}
  {@const glide = adding ? ease(0.4, 0.78) : 1}
  <g
    transform={`translate(${183 + 4 * glide + 7 * Math.sin(glide * 6.28)} ${42 + 70 * glide}) rotate(${-62 + 76 * glide + 20 * Math.sin(glide * 8)}) scale(${1 - 0.28 * glide})`}
  >
    {@render leaf()}
  </g>
  {@const drop = adding ? part(0.66, 0.88) : 1}
  <g
    transform={`translate(${222 - 67 * drop} ${60 - 7 * Math.sin(drop * Math.PI) + 54 * drop * drop}) rotate(${drop * 16}) scale(${1 - 0.24 * drop})`}
  >
    {@render cube()}
  </g>
{/snippet}

{#snippet steam(x: number, y: number, t: number)}
  <path
    d="M0 0 Q-6 -5 -1 -12 Q4 -18 0 -23"
    transform={`translate(${x} ${y - 4 * t})`}
    fill="none"
    opacity={t * 0.7}
    stroke="#a28461"
    stroke-width="2.3"
  />
{/snippet}

<g
  stroke="#342d27"
  stroke-width="2.3"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {@render burner(step === 4 ? ease(0.12, 0.45) : step === 10 ? 0.57 : 0.88)}
  <SoupVessel fill={step === 10 ? "#d7ad73" : "#aa9174"} />

  {#if step === 4}
    {@const heat = ease(0.32, 0.9)}
    {@render oil(heat)}
    <g transform="translate(58 100)">
      <path
        d="M0 19 V43 Q0 48 5 50 L29 67"
        fill="none"
        stroke="#a38c72"
        stroke-width="1.4"
      />
      <rect x="-31" y="-37" width="62" height="59" rx="10" fill="#e9decb" />
      <text
        x="0"
        y="-23"
        fill="#634b39"
        stroke="none"
        text-anchor="middle"
        font-size="9.5"
        font-family="sans-serif"
        font-weight="bold">MED</text
      >
      <path
        d="M-20 6 L-16 4 M-15 -13 L-12 -10 M0 -19 V-15 M15 -13 L12 -10 M20 6 L16 4"
      />
      <circle r="11.5" fill="#776958" />
      <path
        d="M0 -3 V-9"
        transform={`rotate(${-110 + 110 * ease(0.04, 0.44)})`}
        stroke="#fff0ce"
        stroke-width="3.2"
      />
    </g>
    {#if heat > 0}
      <g opacity={heat} fill="none" stroke="#fff5c4" stroke-width="2">
        <path d="M126 113 q8 -4 15 -2 t15 -2 M166 117 q6 -3 12 -2 t13 -2" />
      </g>
      {@render steam(147, 94, heat)}
      {@render steam(170, 89, heat * 0.8)}
    {/if}
  {:else if step === 5}
    {@render oil(1)}
    {@render onions(true)}
    {@const press = ease(0.03, 0.21)}
    {@const sweep = ease(0.19, 0.6)}
    {@const back = ease(0.61, 0.87)}
    <g
      transform={`translate(${112 + 92 * sweep - 49 * back} ${79 + 34 * press - 7 * Math.sin(sweep * Math.PI) - 31 * ease(0.86, 1)}) rotate(${29 - 15 * sweep + 23 * back})`}
    >
      <path
        d="M-9 3 Q-12 -1 -10 -9 L-7 -21 Q-5 -26 -2 -26 L-2 -54 Q-2 -60 2 -60 Q7 -60 6 -54 L5 -25 Q10 -23 10 -18 L10 -3 Q9 3 6 4Z"
        fill="#b67d4b"
      />
      <path
        d="M-6 -2 L-4 -15 M0 -3 L1 -17 M5 -4 L6 -14"
        fill="none"
        stroke="#784f32"
        stroke-width="1.6"
      />
    </g>
  {:else}
    {#if step !== 10}
      {@render oil(1)}
      {@render panJuices(step === 6 ? ease(0.41, 0.96) : 1)}
      {@render onions(false)}
      {#if step === 6}
        <g
          transform={`translate(136 72) rotate(${boardAngle})`}
          opacity={1 - ease(0.72, 0.93)}
        >
          <path d="M-89 -7 H-8 L1 -1 L0 4 H-83 L-92 -2Z" fill="#d49a5b" />
          <path
            d="M-91 -2 H0 M-76 -5 H-57"
            fill="none"
            stroke="#916740"
            stroke-width="1.4"
          />
        </g>
      {/if}
      {@render fungi(step === 6)}
    {/if}

    {#if step === 7}
      {@render shaker(false)}
      {@render shaker(true)}
    {/if}
    {#if step >= 7 && step !== 10}
      {@render seasoning(false, step === 7)}
      {@render seasoning(true, step === 7)}
    {/if}

    {#if step === 8}
      <g
        transform={`translate(145 74) rotate(${scoopAngle})`}
        opacity={1 - ease(0.66, 0.89)}
      >
        <path
          d="M-49 -5 L-78 -10 Q-84 -11 -84 -7 Q-84 -4 -80 -3 L-46 4Z"
          fill="#ac7752"
        />
        <path d="M-51 -4 Q-49 14 -28 16 Q-7 18 1 0Z" fill="#b6beb1" />
        <ellipse cx="-24.5" cy="-2" rx="25.5" ry="6.5" fill="#e8ddbc" />
      </g>
      <g opacity={1 - ease(0.72, 0.95)}>
        <path
          d="M206 63 L198 53 L212 54 L219 45 L228 52 L242 50 L237 62 L242 69 L224 72 L210 69 L201 73Z"
          fill="#d5cdb3"
          stroke-width="1.3"
        />
        <path
          d="M201 54 L218 65 L238 51 M204 70 L221 66 L239 68"
          fill="none"
          stroke="#9c927d"
          stroke-width="1.1"
        />
      </g>
    {/if}
    {#if step === 8 || step === 9}{@render addDry(step === 8)}{/if}

    {#if step === 9}
      {@const drain = ease(0.28, 0.81)}
      {@const tipped = ease(0.02, 0.21)}
      {#if water > 0}
        <ellipse
          cx={154 + 6 * water}
          cy="112"
          rx={60.2 * water}
          ry={15.1 * water}
          fill="#d7ad73"
          opacity={Math.min(1, 2 * water)}
          stroke="none"
        />
        <g opacity={water}>
          <path
            d="M111 113 q7 -4 13 -1 M173 119 q7 2 14 -1 M186 104 l7 1"
            fill="none"
            stroke="#fff0c2"
            stroke-width="1.8"
          />
          <g transform="translate(187 112) rotate(14) scale(.72 .52)"
            >{@render leaf()}</g
          >
        </g>
      {/if}
      {@const head = part(0.21, 0.37)}
      {@const tail = part(0.78, 0.85)}
      {#if head > tail}
        <g
          fill="none"
          stroke-dasharray={`${head - tail} 2`}
          stroke-dashoffset={-tail}
        >
          <path
            d="M178 68 Q159 73 154 112"
            pathLength="1"
            stroke="#628b8e"
            stroke-width="6"
          />
          <path
            d="M178 68 Q159 73 154 112"
            pathLength="1"
            stroke="#c6e5dd"
            stroke-width="3.2"
          />
        </g>
      {/if}
      {#if head === 1 && tail < 1}
        <path
          d="M143 111 q10 6 21 1 M149 109 l-4 -3 M160 108 l3 -3"
          fill="none"
          stroke="#fff1c9"
          stroke-width="1.8"
        />
      {/if}
      <g
        transform={`translate(${178 + 24 * (1 - ease(0.02, 0.21)) + 24 * ease(0.85, 1)} 68) rotate(${jugAngle})`}
      >
        <path
          d="M43 1 Q62 -4 59 13 Q57 25 43 26 L43 20 Q51 19 53 12 Q55 5 44 8Z"
          fill="#bdd4cf"
        />
        <path
          d="M0 0 L9 2 L44 -3 L42 33 Q42 39 36 40 H16 Q11 40 10 36 L7 12Z"
          fill="#e1eee6"
        />
        {#if drain < 1}
          <path
            d={`M${10 - 7 * tipped + 10 * drain} ${12 - 9 * tipped + 32 * drain} L40 ${11 + 18 * tipped + 6 * drain} L39 34 Q39 37 35 37 H16 Q13 37 13 34Z`}
            fill="#a8d1cd"
            stroke="#709e9d"
            stroke-width="1.2"
            opacity={1 - ease(0.73, 0.81)}
          />
        {/if}
        <path
          d="M27 8 h7 M29 15 h5 M27 22 h7 M29 29 h5"
          fill="none"
          stroke="#628483"
          stroke-width="1.7"
        />
      </g>
    {:else if step === 10}
      <g transform="translate(187 112) rotate(14) scale(.72 .52)"
        >{@render leaf()}</g
      >
      {#each groats as [u, v, x, y], i (x)}
        {#if i % 3 === 0}
          <g
            transform={`translate(${x} ${y}) rotate(${i * 27}) scale(${0.57 + 0.39 * ease(0.18, 0.72)} ${0.48 + 0.29 * ease(0.18, 0.72)})`}
          >
            {@render kernel(true)}
          </g>
        {/if}
      {/each}
      {#each bubbleSites as [x, y, offset] (x)}
        {@const cycle = (progress * 2.1 + offset) % 1}
        {#if cycle < 0.75}
          <g
            transform={`translate(${x} ${y}) scale(${0.25 + cycle})`}
            opacity={ease(0.04, 0.28) * (1 - cycle * 0.85)}
          >
            <ellipse
              rx="5"
              ry="2.9"
              fill="#f3d28d"
              stroke="#87683d"
              stroke-width="1.5"
            />
            <path d="M-2 -.7 L-.5 -1.5" stroke="#fff5cf" stroke-width="1.4" />
          </g>
        {/if}
      {/each}
      {@render steam(130, 94, ease(0.08, 0.43))}
      {@render steam(170, 86, 0.84 * ease(0.16, 0.57))}
      {@const lower = ease(0.35, 0.59)}
      <g
        transform={`translate(${201 - 44 * lower + 22 * lift} ${68 + 45 * lower - 48 * lift})`}
      >
        <path
          d="M5 -4 L49 -32 Q53 -35 55 -32 Q57 -29 53 -27 L10 0Z"
          fill="#a8afa8"
        />
        <ellipse rx="15" ry="7" transform="rotate(-15)" fill="#d4d8c9" />
        <path
          d="M-10 3 Q-3 6 5 2"
          fill="none"
          stroke="#89968b"
          stroke-width="1.4"
        />
        <g opacity={ease(0.59, 0.68)}>
          <g transform="translate(-6 -1) rotate(-12)">{@render kernel(true)}</g>
          <g transform="translate(.8 -3) rotate(24) scale(1.18)"
            >{@render kernel(true)}</g
          >
          <g transform="translate(3 1) rotate(-23)">{@render kernel(true)}</g>
        </g>
      </g>
    {/if}
  {/if}
</g>
