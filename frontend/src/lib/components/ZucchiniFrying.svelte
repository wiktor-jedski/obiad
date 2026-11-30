<svelte:options namespace="svg" />

<script lang="ts">
  import {
    batter,
    ease,
    mix,
    onionDie,
    part,
    spoon,
  } from "./ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const sites = [
    { x: 175, y: 111, towelX: 210, towelY: 110 },
    { x: 118, y: 133, towelX: 238, towelY: 139 },
  ];
  const flecks = [
    [-16, 0, -18],
    [-8, -5, 12],
    [0, 1, -16],
    [10, -3, 3],
    [15, 4, -20],
    [-7, 6, 9],
  ];
  const cookedSide = [
    [-17, -1, -22],
    [-9, 5, 14],
    [-6, -5, -5],
    [3, 0, -18],
    [12, -5, 9],
    [17, 3, -21],
  ];
  const reframe = $derived(
    step < 24 ? 0 : step === 24 ? ease(progress, 0, 0.22) : 1,
  );
  const panScale = $derived(1 - 0.34 * reframe);
  const panX = $derived(
    -36 * reframe - (step === 25 ? 200 * ease(progress, 0, 0.23) : 0),
  );
  const panY = $derived(18 * reframe);
  const oil = $derived(step === 18 ? ease(progress, 0.27, 0.68) : 1);
  const hot = $derived(step === 18 ? ease(progress, 0.43, 0.96) : 1);
  const plateX = $derived(
    109 -
      211 * (1 - ease(progress, 0.01, 0.2)) +
      46 * ease(progress, 0.83, 0.99),
  );
  const transferTime = $derived(
    part(progress, 0.22, step === 24 ? 0.91 : 0.83) * 2,
  );
</script>

{#snippet pan()}
  <g transform="translate({panX} {panY}) scale({panScale})">
    <path
      d="M67 165 Q139 150 214 165 L220 175 Q146 190 62 175Z"
      fill="#655f57"
    />
    <g opacity={hot}>
      {#each [91, 110, 129, 148, 167, 186] as x (x)}
        <path
          d="M{x - 5} 171 Q{x - 8} 163 {x} 153 Q{x + 1} 159 {x + 5} 162 Q{x +
            9} 173 {x - 5} 171Z"
          fill="#efad54"
          stroke-width="1.4"
        />
      {/each}
    </g>
    <path
      d="M228 111 L283 81 Q291 76 299 83 Q305 90 295 95 L237 127Z"
      fill="#ad7f54"
    />
    <path
      d="M254 105 l33 -17"
      fill="none"
      stroke="#dfb784"
      stroke-width="2.5"
    />
    <ellipse cx="293" cy="86" rx="3.6" ry="2" fill="#494638" />
    <path
      d="M43 120 Q48 148 72 157 Q147 182 215 154 Q240 143 249 120Z"
      fill="#667579"
    />
    <path
      d="M55 136 Q81 162 137 161"
      fill="none"
      stroke="#a6b7b3"
      stroke-width="2.8"
    />
    <ellipse cx="146" cy="120" rx="103" ry="38" fill="#b6c1b9" />
    <ellipse
      cx="146"
      cy="120"
      rx="97"
      ry="32.5"
      fill="#4d5b5c"
      stroke-width="1.6"
    />
    {#if oil > 0}
      <g transform="translate(146 121) scale({oil})">
        <path
          d="M-82 1 Q-83 -10 -50 -16 Q-24 -22 -2 -18 Q24 -25 51 -16 Q82 -11 81 1 Q76 14 46 17 Q23 24 0 20 Q-29 23 -52 16 Q-78 13 -82 1Z"
          fill="#9b8d4b"
          stroke="#716f49"
          stroke-width="1.5"
        />
        <path
          d="M-65 -4 Q-50 -13 -34 -13 M39 12 Q58 10 65 4"
          fill="none"
          stroke="#e7d88b"
          stroke-width="2"
        />
        <g opacity={hot} stroke="#f7e8a2" fill="none" stroke-width="1.5">
          <path
            d="M-59 4 q8 -4 17 -3 m39 -15 q11 -3 25 -1 m27 13 q7 -3 15 -3"
            transform="translate({step === 18
              ? 2 * Math.sin(progress * 12)
              : 0} 0)"
          />
        </g>
      </g>
    {/if}
  </g>
{/snippet}

{#snippet bottle()}
  {@const tilt = ease(progress, 0.04, 0.22) - ease(progress, 0.58, 0.78)}
  {@const head = part(progress, 0.2, 0.29)}
  {@const tail = part(progress, 0.55, 0.64)}
  {#if head > tail}
    <path
      d="M128 64 Q137 75 145 122"
      fill="none"
      stroke="#eed570"
      stroke-width="4"
      stroke-linecap="butt"
      pathLength="1"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
    />
  {/if}
  <g
    transform="translate({mix(92, 128, tilt) -
      63 * ease(progress, 0.69, 0.88)} {mix(26, 64, tilt)}) rotate({10 +
      111 * tilt})"
    opacity={1 - ease(progress, 0.68, 0.88)}
  >
    <path
      d="M-5 0 H5 V12 Q6 16 13 19 Q17 21 17 28 V55 Q17 61 11 61 H-11 Q-16 61 -16 55 V28 Q-16 22 -12 19 Q-5 15 -5 12Z"
      fill="#adb06e"
    />
    <rect x="-7" y="-2" width="14" height="5" rx="1" fill="#d2cbb3" />
    <path d="M-13 32 Q0 30 14 33 V56 H-13Z" fill="#e5c859" stroke="none" />
    <path d="M-9 26 V49" stroke="#f2efb6" fill="none" />
  </g>
{/snippet}

{#snippet pancake(flat: number, gold: boolean, crust = 0)}
  <!-- The raw top stays pale while the first side browns against the pan. -->
  <g transform="scale({mix(0.61, 1, flat)} {mix(1.23, 1, flat)})">
    <path
      d="M-26 -1 Q-25 -7 -17 -8 Q-10 -13 -3 -10 Q7 -13 15 -9 Q23 -10 27 -4 Q31 3 24 7 Q20 12 11 11 Q3 15 -5 12 Q-15 15 -20 10 Q-28 9 -26 -1Z"
      fill={gold || crust > 0.55 ? "#b47b37" : "#acac70"}
    />
    <path
      d="M-26 -2 Q-27 -7 -18 -9 Q-13 -14 -4 -11 Q3 -15 13 -11 Q22 -12 25 -6 Q32 -5 28 2 Q27 8 18 8 Q12 13 4 10 Q-4 14 -12 10 Q-22 11 -23 6 Q-29 5 -26 -2Z"
      fill={gold ? "#d99f4f" : "#d2d098"}
      stroke={gold ? "#945e2e" : "#8f915e"}
      stroke-width="1.4"
    />
    {#each flecks as [x, y, angle], i (x)}
      <g transform="translate({x} {y}) rotate({angle})">
        <path
          d="M-4 1 Q-1 -3 4 -1"
          fill="none"
          stroke={gold ? "#79904a" : "#67964e"}
          stroke-width="2.4"
        />
        {#if !gold && i % 2 === 0}
          <g transform="translate(2 4) scale(.43)">{@render onionDie()}</g>
        {/if}
      </g>
    {/each}
    {#if gold}
      {#each cookedSide as [x, y, angle] (x)}
        <path
          d="M-4 0 q0 -3 5 -2 l2 2 q-3 2 -7 0Z"
          transform="translate({x} {y}) rotate({angle})"
          fill="#a76831"
          stroke="none"
        />
      {/each}
      <path
        d="M-19 5 l4 1 M7 -9 l5 0"
        fill="none"
        stroke="#f0c978"
        stroke-width="1.6"
      />
    {/if}
  </g>
{/snippet}

{#snippet spatula()}
  <!-- Wide slotted blade, narrow bent steel neck and a riveted handle. -->
  <path d="M3 -7 L15 -21 L42 -43 L46 -38 L22 -15 L13 -2Z" fill="#c0d1ce" />
  <path
    d="M-23 5 L-7 -14 Q-4 -17 0 -16 L14 -10 Q17 -8 13 -3 L-2 13 Q-5 15 -9 13 L-22 9Z"
    fill="#c6d4d1"
  />
  <path
    d="M-15 5 l11 -13 M-10 7 l11 -13 M-5 9 l11 -13"
    fill="none"
    stroke="#667778"
    stroke-width="2.7"
  />
  <path
    d="M38 -43 L59 -65 Q64 -70 69 -64 Q71 -61 68 -58 L46 -34 Q43 -32 40 -36Z"
    fill="#a76f48"
  />
  <circle cx="61" cy="-58" r="2" fill="#efd2a4" stroke-width="1" />
{/snippet}

{#snippet sizzling(x: number, y: number, t: number)}
  <g
    transform="translate({x} {y})"
    fill="none"
    stroke="#e8e0ab"
    stroke-width="1.5"
  >
    {#each [-24, -16, 9, 23] as dx, i (dx)}
      {@const bubble = (t * 5 + i / 4) % 1}
      <ellipse
        cx={dx}
        cy={i % 2 ? -6 - bubble * 2 : 7 - bubble * 2}
        rx={1 + 2.2 * bubble}
        ry={0.7 + 1.7 * bubble}
        opacity={1 - bubble}
      />
    {/each}
  </g>
{/snippet}

{#snippet towel()}
  {@const enter = 110 * (1 - reframe)}
  <g
    transform="translate({enter +
      (step === 25 ? 106 * ease(progress, 0.83, 1) : 0)} 0)"
  >
    <path
      d="M173 88 L263 83 L286 152 L186 168 L165 96Z"
      fill="#bebbac"
      stroke="#9d9e92"
    />
    <path
      d="M167 87 L260 81 L280 151 L184 163Z"
      fill="#e8e5d6"
      stroke="#b3b8aa"
    />
    <path
      d="M171 91 L257 86 L274 147 L188 158Z"
      fill="none"
      stroke="#a9b3ae"
      stroke-dasharray="2 3"
      stroke-width="1.4"
    />
    <path
      d="M180 102 l8 4 7 -6 8 4 7 -6 8 4 M223 152 l7 -6 8 3 7 -6 8 3"
      fill="none"
      stroke="#c9cbbf"
      stroke-width="1.6"
    />
    {#each sites as site, i (site)}
      {@const absorbed = step === 25 ? 1 : ease(transferTime - i, 0.67, 0.99)}
      <g
        transform="translate({site.towelX} {site.towelY}) scale({absorbed})"
        fill="#c6bf98"
        stroke="none"
      >
        <path
          d="M-30 0 Q-28 -12 -10 -12 Q2 -18 17 -12 Q32 -8 29 2 Q31 10 15 12 Q3 17 -12 13 Q-30 14 -30 0Z"
        />
        <ellipse cx="29" cy="7" rx="3.3" ry="2.1" />
      </g>
    {/each}
  </g>
{/snippet}

{@render pan()}
{#if step === 18}
  {@render bottle()}
{:else if step < 24}
  {#each sites as site, i (site)}
    {@const local = part(progress * 2 - i)}
    {#if step === 19}
      {@const lower = ease(local, 0.05, 0.3) - ease(local, 0.61, 0.89)}
      {@const drop = part(local, 0.33, 0.61)}
      {#if local < 0.99 && (i === 0 || progress >= 0.5)}
        <g
          transform="translate({site.x - 16 * (1 - lower)} {site.y -
            71 +
            50 * lower}) rotate({-38 * ease(local, 0.28, 0.51)})"
          opacity={1 - ease(local, 0.77, 0.99)}
        >
          {@render spoon()}
          {#if drop === 0}<g transform="rotate(-18) scale(.26 .45)"
              >{@render batter()}</g
            >{/if}
        </g>
      {/if}
      {#if drop > 0}
        <g
          transform="translate({site.x} {site.y -
            20 * (1 - drop * drop)}) scale({mix(0.8, 1, drop)})"
          >{@render pancake(0, false)}</g
        >
      {/if}
    {:else if step === 20}
      {@const flatten = ease(local, 0.33, 0.65)}
      {@const lower = ease(local, 0.03, 0.32) - ease(local, 0.65, 0.92)}
      <g transform="translate({site.x} {site.y})"
        >{@render pancake(flatten, false)}</g
      >
      {#if local < 0.99 && (i === 0 || progress >= 0.5)}
        <g
          transform="translate({site.x + 7 * flatten} {site.y -
            39 +
            31 * lower}) rotate(-9)"
          opacity={1 - ease(local, 0.79, 0.99)}>{@render spoon()}</g
        >
      {/if}
    {:else if step === 21}
      {@const brown = ease(progress, 0.1, 0.94)}
      <g transform="translate({site.x} {site.y})">
        {@render pancake(1, false, brown)}
        <path
          d="M-23 7 Q-17 13 -11 11 Q-2 16 6 11 Q19 14 25 6"
          fill="none"
          stroke="#ce8c3b"
          stroke-width="2.8"
          opacity={brown}
        />
      </g>
      {@render sizzling(site.x, site.y, progress)}
    {:else if step === 22}
      {@const under = ease(local, 0.05, 0.29) - ease(local, 0.77, 0.97)}
      {@const lift = ease(local, 0.26, 0.49) - ease(local, 0.62, 0.78)}
      {@const turn = ease(local, 0.37, 0.7)}
      {@const face = Math.cos(Math.PI * turn)}
      {#if (i === 0 || progress >= 0.5) && local < 0.995}
        <g
          transform="translate({site.x + 63 * (1 - under) + 5} {site.y -
            28 * lift -
            12 * (1 - under)}) rotate({-13 * lift})"
          opacity={1 - ease(local, 0.82, 0.995)}>{@render spatula()}</g
        >
      {/if}
      <g
        transform="translate({site.x - 4 * lift} {site.y -
          32 * lift}) rotate({-12 * lift}) scale(1 {Math.max(
          0.075,
          Math.abs(face),
        )})"
      >
        {@render pancake(1, face < 0, 1)}
      </g>
    {:else}
      {@const brown = ease(progress, 0.14, 0.87)}
      {@const peek =
        i === 1
          ? ease(progress, 0.66, 0.85) - 0.66 * ease(progress, 0.89, 1)
          : 0}
      {#if peek > 0}
        <g
          transform="translate({site.x + 54 * (1 - peek)} {site.y -
            2}) rotate(-5)"
          opacity={peek}>{@render spatula()}</g
        >
      {/if}
      <g transform="translate({site.x} {site.y - 7 * peek})">
        <path
          d="M-25 0 Q0 {24 * peek + 10} 26 0 Q11 -8 -25 0Z"
          fill="#bd7e36"
          opacity={brown}
        />
        <g transform="scale(1 {1 - 0.63 * peek})"
          >{@render pancake(1, true, 1)}</g
        >
        <path
          d="M-21 7 Q-13 13 -7 10 Q3 15 9 10 Q17 12 22 7"
          fill="none"
          stroke="#b77532"
          stroke-width="2.7"
          opacity={brown}
        />
      </g>
      {@render sizzling(site.x, site.y, progress)}
    {/if}
  {/each}
{:else}
  {@render towel()}
  {#if step === 25}
    <g transform="translate({plateX} 132)">
      <ellipse cy="4" rx="68" ry="25" fill="#739198" />
      <ellipse rx="69" ry="24" fill="#dbe4d6" />
      <ellipse
        rx="54"
        ry="16"
        fill="#c2d3c7"
        stroke="#a3b8b0"
        stroke-width="1.4"
      />
    </g>
  {/if}
  {#each sites as site, i (site)}
    {@const local = part(transferTime - i)}
    {@const travel = ease(local, 0.29, 0.69)}
    {@const lift = ease(local, 0.19, 0.35) - ease(local, 0.59, 0.7)}
    {@const size = step === 24 ? mix(panScale, 0.94, travel) : 0.94}
    {@const fromX = step === 24 ? panX + site.x * panScale : site.towelX}
    {@const fromY = step === 24 ? panY + site.y * panScale : site.towelY}
    {@const toX = step === 24 ? site.towelX : plateX + (i ? 18 : -16)}
    {@const toY = step === 24 ? site.towelY : i ? 137 : 126}
    {@const x = mix(fromX, toX, travel)}
    {@const y = mix(fromY, toY, travel) - 28 * lift}
    {#if transferTime > i && local < 1}
      {@const under = ease(local, 0, 0.19) - ease(local, 0.7, 0.93)}
      <g
        transform="translate({x + 32 * (1 - under) + 4} {y -
          5 * (1 - under)}) scale({size})"
        opacity={ease(local, 0, 0.12) - ease(local, 0.79, 0.98)}
        >{@render spatula()}</g
      >
    {/if}
    <g transform="translate({x} {y}) scale({size})"
      >{@render pancake(1, true, 1)}</g
    >
  {/each}
  {#if step === 25}
    <g
      transform="translate({plateX} 104)"
      fill="none"
      stroke="#e2dcc8"
      stroke-width="2.2"
      opacity={0.78 * ease(progress, 0.77, 0.96)}
    >
      <path
        d="M-15 4 q-5 -6 -1 -11 q4 -5 0 -10 M2 0 q-5 -6 -1 -11 q4 -5 0 -10 M16 6 q-5 -6 -1 -11"
      />
    </g>
  {/if}
{/if}
