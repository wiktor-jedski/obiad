<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from "./SoupVessel.svelte";
  import RisottoOnion from "./RisottoOnion.svelte";
  import RisottoPot, { burner, portion } from "./RisottoPot.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const tau = Math.PI * 2;

  function phase(t: number, start: number, end: number) {
    return Math.max(0, Math.min(1, (t - start) / (end - start)));
  }
  function ease(t: number, start: number, end: number) {
    const p = phase(t, start, end);
    return p * p * (3 - 2 * p);
  }

  // Two complete trips: dip in the stockpot, pour into the rice, then stir it almost dry.
  const trip = $derived(progress * 2 - Math.min(1, Math.floor(progress * 2)));
  const brothLevel = $derived(ease(trip, 0.42, 0.55) - ease(trip, 0.59, 0.94));
  const liquid = $derived.by(() => {
    if (step === 7) return ease(progress, 0.31, 0.69);
    if (step === 8) return 1 - 0.96 * ease(progress, 0.03, 0.97);
    if (step === 9) return 0.04 + 0.93 * brothLevel;
    return step > 9 ? 0.04 : 0;
  });
  const cooked = $derived(step === 9 ? progress : Number(step > 9));
  const stirring = $derived(
    step === 3 || step === 5 || step === 9 || step === 13,
  );
  const stirTime = $derived(step === 3 ? phase(progress, 0.52, 1) : progress);
  const stirAngle = $derived(
    tau * (step === 13 ? 4 : step === 9 ? 3 : 2) * stirTime,
  );
  const swirl = $derived(stirring ? Math.sin(stirAngle) : 0);
</script>

{#snippet steam(x: number, y: number, heat: number, size: number)}
  <g
    transform="translate({x} {y}) scale({size})"
    fill="none"
    stroke="#ede5cd"
    stroke-width="2"
    opacity={heat * 0.7}
  >
    {#each [-16, 2, 19] as dx (dx)}
      {@const wave = Math.sin(tau * progress + dx) * 2.4}
      <path d="M{dx} 0 q{5 + wave} -6 1 -12 q{-6 - wave} -7 0 -15" />
    {/each}
  </g>
{/snippet}

{#snippet stockPot(x: number, y: number, scale: number, heat: number)}
  <g transform="translate({x} {y}) scale({scale}) translate(-160 -112)">
    <g transform="translate(160 169) scale(.82 .85)">{@render burner(true)}</g>
    <SoupVessel fill="#766247" />
    <ellipse
      cx="160"
      cy="113"
      rx="58"
      ry="13.4"
      fill="#cd9446"
      stroke="#a8783d"
      stroke-width="1.3"
    />
    <path
      d="M111 113 q6 4 16 4 M169 105 q14 -1 21 1"
      stroke="#f6ca78"
      fill="none"
      stroke-width="1.8"
    />
    <g fill="none" stroke="#ffe4a3" stroke-width="1.5" opacity={heat}>
      {#each [-31, -2, 29] as dx (dx)}
        {@const r = 4 + 2.3 * Math.sin(progress * tau * 2 + dx)}
        <path
          d="M{160 + dx - r} {113 + (dx % 7)} q{r} -3 {r * 2} 0 m-2 2 q{-r *
            0.8} 2 {-r * 1.6} 0"
        />
      {/each}
    </g>
    {@render steam(160, 98, heat, 1.1)}
  </g>
{/snippet}

{#snippet stream(
  x: number,
  y: number,
  endX: number,
  endY: number,
  head: number,
  tail: number,
  color: string,
)}
  {#if head > tail}
    <path
      d="M{x} {y} Q{endX} {y + 6} {endX} {endY}"
      fill="none"
      stroke={color}
      stroke-width="4.5"
      stroke-linecap="round"
      pathLength="1"
      stroke-dasharray="{head - tail} 2"
      stroke-dashoffset={-tail}
    />
  {/if}
{/snippet}

{#snippet ladle()}
  {@const lift = ease(trip, 0.01, 0.13) - ease(trip, 0.86, 0.99)}
  {@const reach = ease(trip, 0.12, 0.31) - ease(trip, 0.65, 0.9)}
  {@const tip = ease(trip, 0.3, 0.38) - ease(trip, 0.58, 0.66)}
  {@const full = 1 - ease(trip, 0.38, 0.53) + ease(trip, 0.96, 1)}
  {@render stream(
    139,
    83,
    149,
    124,
    phase(trip, 0.38, 0.43),
    phase(trip, 0.53, 0.58),
    "#f0bd66",
  )}
  <g
    transform="translate({54 + reach * 85} {67 -
      29 * lift +
      reach * 45}) rotate({tip * 53})"
  >
    <path
      d="M-20 -1 L-24 -9 L-40 -42 q-1 -3 2 -4 q3 -1 4 2 L-16 -9 l6 7Z"
      fill="#adbec1"
      stroke-width="1.6"
    />
    <path
      d="M-41 -41 l-3 -6 q-1 -4 2 -6 q4 -2 6 3 l4 8Z"
      fill="#77533d"
      stroke-width="1.5"
    />
    <path
      d="M-24 -1 Q-22 12 -12 13 Q-1 13 2 -1Z"
      fill="#9aaeb4"
      stroke-width="1.7"
    />
    <ellipse
      cx="-11"
      cy="-1"
      rx="13"
      ry="4.3"
      fill="#596f78"
      stroke-width="1.3"
    />
    {#if full > 0}<ellipse
        cx="-11"
        cy="-0.5"
        rx={11.2 * full}
        ry={2.8 * full}
        fill="#e2aa52"
        stroke="none"
      />{/if}
    <path d="M-20 4 q2 4 5 5" fill="none" stroke="#dce7e1" stroke-width="1.6" />
  </g>
{/snippet}

{#snippet woodenSpoon()}
  {@const enter = step === 3 ? ease(progress, 0.48, 0.61) : 1}
  {@const reach = step === 9 ? 25 : 37}
  <g
    transform="translate({181 +
      reach * Math.cos(stirAngle) +
      (1 - enter) * 116} {126 + swirl * 8 - (1 - enter) * 32}) rotate({5 -
      13 * swirl})"
  >
    <path
      d="M3 -7 L51 -68 Q55 -73 58 -70 Q61 -68 58 -64 L12 -1Z"
      fill="#b47d51"
    />
    <path d="M16 -19 L53 -65" fill="none" stroke="#dca978" stroke-width="1.9" />
    <path
      d="M11 -10 Q15 -5 9 3 Q1 13 -8 10 Q-17 6 -12 -2 Q-7 -11 1 -12 Q6 -13 11 -10Z"
      fill="#bb8859"
    />
    <path
      d="M5 -7 Q-5 -8 -9 2 Q-10 6 -5 6"
      fill="none"
      stroke="#916342"
      stroke-width="1.6"
    />
  </g>
{/snippet}

{#snippet season()}
  {@const shake =
    Math.sin(tau * progress * 5) *
    (ease(progress, 0.04, 0.15) - ease(progress, 0.8, 0.92))}
  {@const away = ease(progress, 0.82, 1)}
  {#each [false, true] as pepper (pepper)}
    {@const side = pepper ? 1 : -1}
    <g
      transform="translate({(pepper ? 195 : 128) +
        side * (24 * away + shake * 2)} {67 -
        14 * away +
        shake * 2}) rotate({side * (25 + 6 * shake)})"
    >
      <path
        d="M-8 -8 L-12 -17 V-41 q0 -5 5 -5 H7 q5 0 5 5 V-17 L8 -8Z"
        fill="#d0dcd5"
      />
      <path
        d="M-8 -13 l-1.7 -6 v-16 q7 -4 19.4 -1 v17 l-1.7 6Z"
        fill={pepper ? "#675a4e" : "#f7f3dc"}
        stroke="none"
      />
      <path
        d="M-6 -19 v-12 M-6 -38 v-2"
        fill="none"
        stroke="#f6faf0"
        stroke-width="1.5"
      />
      <path
        d="M-9 -10 H9 L11 -5 Q10 1 0 2 Q-10 1 -11 -5Z"
        fill="#a7b5b6"
        stroke-width="1.7"
      />
      <path
        d="M-6 -3 l1 0 M-1 -2 l1 0 M4 -3 l1 0"
        fill="none"
        stroke="#3d4e52"
        stroke-width="1.8"
      />
    </g>
  {/each}
{/snippet}

{#snippet wine()}
  {@const tip = ease(progress, 0.04, 0.24) - ease(progress, 0.73, 0.94)}
  {@const angle = 68 * tip}
  {@const level = ease(progress, 0.24, 0.69)}
  {@const away = ease(progress, 0.78, 1)}
  {@const cup = "M-32 0 Q-38 16 -32 28 Q-26 39 -16 39 Q-5 39 0 28 Q5 16 0 0Z"}
  {@render stream(
    126,
    70,
    144,
    124,
    phase(progress, 0.24, 0.31),
    phase(progress, 0.68, 0.75),
    "#f6dfa3",
  )}
  <g
    transform="translate({100 + 26 * tip - 37 * away} {44 +
      26 * tip -
      8 * away}) rotate({angle})"
  >
    <path
      d="M-16 39 V56 M-27 58 Q-16 54 -5 58 Q-14 61 -27 58Z"
      fill="#b8cacc"
      stroke="#c7d2cd"
      stroke-width="2.2"
    />
    <defs><clipPath id={`${id}-wine`}><path d={cup} /></clipPath></defs>
    <path d={cup} fill="#8fa4a8" fill-opacity=".45" stroke="none" />
    <g clip-path={`url(#${id}-wine)`}>
      {#if level < 1}
        <rect
          x="-62"
          y={13 * (1 - tip) + 18 * level}
          width="100"
          height="75"
          transform="rotate({-angle})"
          fill="#edd797"
          stroke="none"
        />
      {/if}
    </g>
    <path d={cup} fill="none" stroke="#d9e2d9" stroke-width="2" />
    <path
      d="M-29 5 q-3 10 0 15"
      fill="none"
      stroke="#f3f7ec"
      stroke-width="2"
    />
  </g>
{/snippet}

{#snippet butter()}
  <!-- The pats leave the dish separately; each melts into the rice under the spoon. -->
  <g transform="translate(84 61) rotate(12)">
    <path
      d="M-33 -3 Q-28 -10 1 -10 Q28 -10 34 -3 L31 3 Q25 8 0 8 Q-25 8 -32 2Z"
      fill="#b3cecd"
    />
    <path
      d="M-32 -3 Q0 4 33 -3"
      fill="none"
      stroke="#edf2df"
      stroke-width="1.5"
    />
  </g>
  {#each [0.05, 0.34, 0.62] as start, i (start)}
    {@const slide = ease(progress, start, start + 0.07)}
    {@const drop = phase(progress, start + 0.07, start + 0.18)}
    {@const size = 1 - ease(progress, start + 0.18, start + 0.34)}
    {#if size > 0}
      <g
        transform="translate({(98 - 17 * i) * (1 - slide) +
          116 * slide +
          (34 + i * 12) * drop} {52 -
          i * 2 +
          (10 + i * 2) * slide +
          62 * drop * drop}) rotate({7 + drop * 19}) scale({size})"
      >
        <path
          d="M-7 -3 l5 -4 11 2 v7 l-5 4 -11 -3Z"
          fill="#ffde77"
          stroke="#a98642"
          stroke-width="1.4"
        />
        <path
          d="M-7 -3 l11 2 5 -4 M4 -1 v6"
          fill="none"
          stroke="#c0994b"
          stroke-width="1.1"
        />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet metalSpoon()}
  <path
    d="M3 -3 L46 -41 Q53 -49 57 -44 Q60 -41 54 -37 L12 1Z"
    fill="#b8c7c7"
    stroke-width="1.8"
  />
  <path d="M18 -13 L51 -40" fill="none" stroke="#edf2e7" stroke-width="1.4" />
  <path
    d="M12 -5 Q20 0 9 7 Q-6 14 -17 9 Q-25 4 -13 -3 Q0 -9 12 -5Z"
    fill="#96adb1"
  />
  <path
    d="M-15 3 Q-8 -2 2 -3"
    fill="none"
    stroke="#dce6df"
    stroke-width="1.5"
  />
{/snippet}

{#snippet tasting()}
  {@const dip = ease(progress, 0.04, 0.32)}
  {@const lift = ease(progress, 0.44, 0.91)}
  {@const load = ease(progress, 0.29, 0.43)}
  <g
    transform="translate({209 - 38 * dip + 46 * lift} {91 +
      33 * dip -
      67 * lift}) rotate({12 - 13 * dip})"
  >
    {@render metalSpoon()}
    {#if load > 0}
      <g transform="translate(-4 0) scale({0.45 * load} {0.62 * load})"
        >{@render portion()}</g
      >
    {/if}
  </g>
{/snippet}

{#snippet plating(serve: boolean)}
  <g transform="translate(-25 -4) scale(.68)"
    ><RisottoPot {step} {progress} liquid={0.04} cooked={1} /></g
  >
  <g transform="translate(213 152)">
    <ellipse cy="3" rx="94" ry="32" fill="#527378" />
    <ellipse rx="94" ry="32" fill="#d9e5df" />
    <ellipse
      rx="77"
      ry="23.5"
      fill="#f6f5df"
      stroke="#9aafaa"
      stroke-width="1.6"
    />
  </g>
  {@const dip = ease(progress, 0.01, 0.15)}
  {@const lift = ease(progress, 0.18, 0.3)}
  {@const across = ease(progress, 0.27, 0.5)}
  {@const tip = ease(progress, 0.5, 0.59) - ease(progress, 0.69, 0.79)}
  {@const retreat = ease(progress, 0.67, 0.88)}
  {@const x = 93 + 112 * across + 29 * retreat}
  {@const y = 58 + 22 * dip - 32 * lift + 83 * across - 48 * retreat}
  {@const drop = phase(progress, 0.56, 0.68)}
  {@const spread = ease(progress, 0.68, 0.98)}
  {@const load = ease(progress, 0.14, 0.22)}
  {@const scale = serve ? 1.37 : 0.75}
  <g transform="translate({x} {y}) rotate({tip * -39}) scale({scale})"
    >{@render metalSpoon()}</g
  >
  {#if load > 0}
    <g
      transform="translate({(drop ? 205 : x) - 5 * scale + 9 * drop} {(drop
        ? 131
        : y) -
        scale * 2 +
        (20 + 2 * scale) * drop * drop}) scale({scale *
        load *
        (0.65 + 0.66 * spread)} {scale * load * (0.87 - 0.13 * spread)})"
    >
      {@render portion()}
    </g>
  {/if}
{/snippet}

{#snippet timer()}
  {@const seconds = Math.ceil((1 - progress) * 60)}
  <g transform="translate(161 50)">
    <path
      d="M-5 -29 v-5 h10 v5 M18 -23 l5 -5"
      fill="none"
      stroke="#b4c6c6"
      stroke-width="4"
    />
    <circle r="28" fill="#7d9396" /><circle
      r="24"
      fill="#f3edd3"
      stroke-width="1.6"
    />
    {#each [0, 60, 120, 180, 240, 300] as a (a)}
      <path
        transform="rotate({a})"
        d="M0 -21 v3"
        stroke="#657575"
        stroke-width="1.4"
      />
    {/each}
    <path
      transform="rotate({progress * 360})"
      d="M0 1 V-16"
      stroke="#a5573d"
      stroke-width="2.7"
    />
    <circle r="2.3" fill="#4d5d60" stroke="none" />
    <rect
      x="-17"
      y="4"
      width="34"
      height="14"
      rx="3"
      fill="#f3edd3"
      stroke="none"
    />
    <text
      y="15"
      text-anchor="middle"
      fill="#3b4e50"
      stroke="none"
      font-family="monospace"
      font-size="12"
      font-weight="bold"
      >{Math.floor(seconds / 60)}:{String(seconds % 60).padStart(2, "0")}</text
    >
  </g>
{/snippet}

<g
  stroke="#342e29"
  stroke-width="2.3"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 1}
    <RisottoOnion {progress} />
  {:else if step === 2}
    {@render stockPot(160, 107, 1.34, ease(progress, 0.2, 0.9))}
  {:else if step === 11 || step === 15}
    {@render plating(step === 15)}
  {:else}
    {#if step === 9}{@render stockPot(49, 67, 0.54, 1)}{/if}
    <RisottoPot {step} {progress} {liquid} {cooked} {swirl} />
    {#if step === 6 || step === 14}
      {@render season()}
    {:else if step === 7}
      {@render wine()}
    {:else if step === 8}
      {@render steam(157, 94, 0.83, 1.18)}
    {:else if step === 9}
      {@render ladle()}
    {:else if step === 10}
      {@render tasting()}
    {:else if step === 12}
      {@render timer()}
    {:else if step === 13}
      {@render butter()}
    {/if}
    {#if stirring}{@render woodenSpoon()}{/if}
  {/if}
</g>
