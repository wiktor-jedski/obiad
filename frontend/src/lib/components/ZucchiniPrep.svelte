<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import {
    board,
    bowl,
    ease,
    mix,
    onionDie,
    part,
    ribbons,
    shred,
    zucchini,
  } from "./ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [95, 122, 149];
  const vegX = 109;
  const ends = [9, 86];
  const cutting = $derived(Math.min(5, Math.floor(progress * 6)));
  const cutPhase = $derived(progress * 6 - cutting);
  const down = $derived(
    ease(cutPhase, 0.07, 0.47) - ease(cutPhase, 0.57, 0.79),
  );
  const cutCount = $derived(cutting + Number(cutPhase >= 0.47));
  const next = $derived(Math.min(cutting + 1, 5));
  const advance = $derived(ease(cutPhase, 0.79, 1));

  const active = $derived(Math.min(2, Math.floor(progress * 3)));
  const pass = $derived(progress * 3 - active);
  const work = $derived(part(pass, 0.17, 0.95) * 2);
  const stroke = $derived(Math.min(1, Math.floor(work)));
  const phase = $derived(work - stroke);
  const grind = $derived(ease(phase, 0, 0.65));
  const slide = $derived(grind * (1 - ease(phase, 0.65, 1)));
  const remainingEnd = $derived(mix(86, 9, (stroke + grind) / 2));
  const approach = $derived(ease(pass, 0, 0.17));

  const diceSites = [119, 132, 146, 159, 173, 184];
  const chops = $derived(part(progress, 0.34, 1) * diceSites.length);
  const chop = $derived(Math.min(diceSites.length - 1, Math.floor(chops)));
  const chopPhase = $derived(chops - chop);
  const chopped = $derived(chop + Number(chopPhase >= 0.5));
  const chopDown = $derived(
    ease(chopPhase, 0, 0.5) - ease(chopPhase, 0.55, 0.82),
  );
</script>

{#snippet trimmed(left: number, right: number, clip: string)}
  <clipPath id={clip}
    ><rect
      x={left}
      y="-15"
      width={Math.max(0, right - left)}
      height="30"
    /></clipPath
  >
  <g clip-path="url(#{clip})">{@render zucchini()}</g>
  {#if left === 9}<ellipse
      cx="9"
      rx="2"
      ry="6.5"
      fill="#d6e8a3"
      stroke-width="1.2"
    />{/if}
  {#if right <= 86}<path
      d="M{right} -9 V9"
      fill="none"
      stroke="#bdcf88"
      stroke-width="2"
    />{/if}
{/snippet}

{#snippet wetVeg(i: number, wet: number)}
  <g transform="translate({vegX} {rows[i]})">
    {@render zucchini()}
    <g opacity={wet} fill="#ade1ed" stroke="#608d99" stroke-width="1">
      <path
        d="M18 -5 q-6 7 0 8 q6 0 0 -8Z M53 -6 q-6 7 0 8 q6 0 0 -8Z M77 0 q-5 6 0 7 q5 0 0 -7Z"
      />
    </g>
  </g>
{/snippet}

{#snippet onion()}
  <path
    d="M109 131 C105 115 114 101 129 94 Q141 87 143 78 L148 82 L152 77 Q152 88 165 94 C186 104 191 124 181 137 Q171 147 151 146 Q120 149 109 131Z"
    fill="#f0e6ba"
  />
  <path
    d="M141 94 Q120 114 127 136 M149 94 Q137 117 142 139 M156 94 Q170 117 163 140 M145 145 l-3 4 m7 -4 -1 5 m6 -6 4 4"
    fill="none"
    stroke="#c1b282"
    stroke-width="1.7"
  />
{/snippet}

{#if step === 1}
  {@const spray = ease(progress, 0.03, 0.12) - ease(progress, 0.86, 0.98)}
  {@const nozzle = 151 - 31 * Math.cos(2 * Math.PI * part(progress, 0.1, 0.86))}
  <path
    d="M61 81 Q65 76 77 76 H237 Q252 76 256 87 L275 150 Q278 171 258 175 H59 Q40 171 44 153Z"
    fill="#a4bbbd"
  />
  <path
    d="M69 90 Q71 85 82 85 H231 Q241 85 245 94 L262 149 Q265 163 249 165 H68 Q53 164 56 153Z"
    fill="#6a868c"
  />
  <ellipse cx="225" cy="147" rx="10" ry="5" fill="#455b62" />
  <path
    d="M76 89 V50 Q76 28 95 28 H{nozzle - 18} Q{nozzle} 29 {nozzle} 48"
    fill="none"
    stroke="#4b5f63"
    stroke-width="13"
  />
  <path
    d="M76 89 V50 Q76 28 95 28 H{nozzle - 18} Q{nozzle} 29 {nozzle} 48"
    fill="none"
    stroke="#bfced0"
    stroke-width="8"
  />
  <rect x={nozzle - 7} y="46" width="14" height="8" rx="2" fill="#dce3dd" />
  {#each rows as y, i (y)}
    {@render wetVeg(i, ease(progress, 0.14 + i * 0.06, 0.72))}
  {/each}
  <g opacity={spray} stroke="#b1e5ee" fill="none" stroke-width="2.5">
    {#each [-2, -1, 0, 1, 2] as line (line)}
      <path
        d="M{nozzle + line * 2} 55 L{nozzle + line * 9} {143 -
          5 * Math.abs(line)}"
        stroke-dasharray="5 6"
        stroke-dashoffset={-progress * 170}
      />
    {/each}
  </g>
{:else if step === 2}
  {@render board()}
  {#each rows as y, i (y)}
    {@render wetVeg(i, 1 - ease(progress * 3 - i, 0.28, 0.66))}
  {/each}
  {@const pat = ease(pass, 0.02, 0.28) - ease(pass, 0.69, 0.94)}
  {@const sweep = ease(pass, 0.68, 1)}
  <g
    transform="translate({mix(156, 258, ease(progress, 0.92, 1))} {mix(
      rows[active],
      rows[Math.min(2, active + 1)],
      sweep,
    ) -
      29 +
      24 * pat})"
  >
    <path
      d="M-49 -14 Q-32 -21 -14 -14 Q5 -24 28 -15 L48 -8 L42 11 Q27 17 12 10 Q-5 16 -19 11 Q-32 16 -50 8Z"
      fill="#eee1c8"
    />
    <path
      d="M-39 -13 Q-34 -2 -43 10 M-34 -14 Q-28 -2 -37 11 M27 -12 Q33 -4 25 10 M-17 -11 Q-4 -3 7 -11"
      fill="none"
      stroke="#9d6c62"
      stroke-width="2.5"
    />
  </g>
{:else if step === 3}
  {@render board()}
  {#each rows as y, i (y)}
    {@const left = cutCount > i * 2}
    {@const right = cutCount > i * 2 + 1}
    <g transform="translate({vegX} {y})">
      {@render trimmed(left ? 9 : -9, right ? 86 : 99, `${id}-veg-${i}`)}
      {#each ends as end, side (end)}
        {#if cutCount > 2 * i + side}
          {@const move = ease(progress * 6 - (2 * i + side), 0.47, 0.81)}
          <g transform="translate({(side ? 13 : -13) * move} {3 * move})">
            {@render trimmed(
              side ? 86 : -9,
              side ? 99 : 9,
              `${id}-tip-${i}-${side}`,
            )}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  <g
    transform="translate({vegX +
      mix(ends[cutting % 2], ends[next % 2], advance)} {mix(
      rows[Math.floor(cutting / 2)],
      rows[Math.floor(next / 2)],
      advance,
    ) -
      25 +
      25 * down})"
  >
    <ChefKnife
      transform="translate(0 12) rotate(-35) scale(.72) translate(48 22)"
    />
  </g>
{:else if step === 4}
  <path d="M153 43 L211 47 L226 140 L195 153 L125 143Z" fill="#708487" />
  <path d="M153 43 L211 47 L195 153 L125 143Z" fill="#bdcacc" />
  <path
    d="M165 44 L168 31 Q169 25 178 25 L189 26 Q198 26 197 34 L196 46"
    fill="none"
    stroke="#788d90"
    stroke-width="7"
  />
  {#each [0, 1, 2, 3, 4, 5] as row (row)}
    {#each [0, 1, 2, 3] as col (col)}
      <g
        transform="translate({157 - row * 3.7 + col * 13 + (row % 2) * 2} {57 +
          row * 14 +
          col * 0.8}) rotate(7)"
      >
        <path
          d="M-4 2 Q-3 -5 1 -5 Q6 -4 5 2Z"
          fill="#536268"
          stroke-width="1.2"
        />
        <path
          d="M-4 2 Q0 5 5 2"
          stroke="#f4f4e2"
          fill="none"
          stroke-width="2.3"
        />
      </g>
    {/each}
  {/each}
  {#each rows as y, i (y)}
    {#if i > active}
      <g transform="translate(20 {128 + 17 * i})"
        >{@render trimmed(9, 86, `${id}-queue-${i}`)}</g
      >
    {/if}
  {/each}
  {#if remainingEnd > 9}
    <g
      transform="translate({mix(
        20,
        172 - 15 * slide - remainingEnd,
        approach,
      )} {mix(128 + 17 * active, 64 + 56 * slide, approach)})"
    >
      {@render trimmed(9, remainingEnd, `${id}-grating`)}
    </g>
  {/if}
  <g transform="translate(190 149) scale(.85)">{@render bowl()}</g>
  {#each ribbons as ribbon, i (ribbon)}
    {@const start =
      Math.floor(i / 16) +
      0.17 +
      (Math.floor((i % 16) / 8) + 0.08 + (i % 8) * 0.072) * 0.39}
    {@const fall = part(progress * 3, start, start + 0.16)}
    {#if fall > 0}
      <g
        transform="translate({mix(
          172 + (i % 4) * 4,
          190 + ribbon.x * 0.85,
          fall,
        )} {mix(
          115 + (i % 8) * 1.4,
          148 + ribbon.y * 0.85,
          fall * fall,
        )}) rotate({mix(62, ribbon.angle, fall)}) scale(.85)"
      >
        {@render shred(i)}
      </g>
    {/if}
  {/each}
{:else if step === 9}
  {@render board()}
  {@render onion()}
  {#each [0, 1, 2] as i (i)}
    {@const peel = ease(progress * 3 - i, 0.12, 0.86)}
    <g
      transform="translate({(104 - 15 * i) * peel} {(32 + 4 * i) *
        peel}) rotate({(56 - 17 * i) * peel} 148 115)"
    >
      <g
        transform="translate(0 114) scale(1 {1 -
          0.71 * peel}) translate(0 -114)"
      >
        <path
          d={[
            "M143 81 Q141 90 128 95 Q96 114 112 138 Q122 148 137 145 Q118 120 143 81Z",
            "M143 80 Q126 100 126 116 Q122 139 137 146 Q151 150 161 144 Q170 121 151 81Z",
            "M151 80 Q151 91 167 96 Q194 113 182 137 Q174 147 158 145 Q169 119 151 80Z",
          ][i]}
          fill={["#ae7143", "#ce9257", "#ae7348"][i]}
        />
        <path
          d={[
            "M121 105 Q111 120 120 134",
            "M141 95 Q131 118 139 136",
            "M168 103 Q181 118 173 132",
          ][i]}
          fill="none"
          stroke="#e6b878"
        />
      </g>
    </g>
  {/each}
  <g
    transform="translate({119 +
      17 * active +
      47 * ease(pass, 0.12, 0.78) +
      38 * ease(progress, 0.88, 1)} {100 +
      32 * ease(pass, 0.12, 0.78)}) rotate(-18) scale(.7)"
  >
    <ChefKnife transform="translate(48 22)" />
  </g>
{:else}
  {@render board()}
  {#if chopped < diceSites.length}
    <clipPath id="{id}-bulb"
      ><rect
        x={diceSites[chopped - 1] ?? 100}
        y="72"
        width="94"
        height="80"
      /></clipPath
    >
    <g clip-path="url(#{id}-bulb)">
      {@render onion()}
      {#each [108, 118, 128] as y, i (y)}
        <path
          d="M181 {y} Q150 {y + 8} 117 {y}"
          fill="none"
          stroke="#a99b72"
          stroke-width="1.6"
          pathLength="1"
          stroke-dasharray="{ease((progress * 3) / 0.34 - i, 0.08, 0.8)} 2"
        />
      {/each}
    </g>
  {/if}
  {#each diceSites as site, i (site)}
    {#if i < chopped}
      {@const split = ease(chops - i, 0.5, 0.89)}
      {#each [0, 1, 2, 3, 4, 5] as bit (bit)}
        <g
          transform="translate({site -
            8 +
            (bit % 2) * 5 -
            split * (7 + (bit % 2) * 2)} {123 +
            Math.floor(bit / 2) * 8 +
            split * (bit % 2 ? 7 : -2)}) rotate({split * (bit % 2 ? 21 : -14)})"
        >
          {@render onionDie()}
        </g>
      {/each}
    {/if}
  {/each}
  {#if progress < 0.34}
    {@const n = Math.min(2, Math.floor((progress / 0.34) * 3))}
    {@const f = (progress / 0.34) * 3 - n}
    <g
      transform="translate({189 -
        50 * (ease(f, 0.08, 0.8) - ease(f, 0.8, 1))} {107 + n * 10})"
    >
      <ChefKnife transform="scale(.72) translate(48 22)" />
    </g>
  {:else}
    <g
      transform="translate({mix(
        diceSites[chop],
        diceSites[Math.min(chop + 1, 5)],
        ease(chopPhase, 0.82, 1),
      )} {96 + 37 * chopDown})"
    >
      <ChefKnife
        transform="translate(0 12) rotate(-35) scale(.72) translate(48 22)"
      />
    </g>
  {/if}
{/if}
