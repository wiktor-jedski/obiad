<svelte:options namespace="svg" />

<script lang="ts">
  import {
    batter,
    bowl,
    ease,
    heap,
    mix,
    onionDie,
    part,
    spoon,
  } from "./ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const onion = Array.from({ length: 22 }, (_, i) => ({
    x: -34 + ((i * 17) % 31),
    y: -3 + ((i * 11) % 15),
    angle: ((i * 19) % 56) - 28,
  }));
  const dots = Array.from({ length: 22 }, (_, i) => ({
    x: -38 + ((i * 31) % 77),
    y: -10 + ((i * 17) % 21),
    pale: i < 6,
  }));
  const settle = $derived(step === 12 ? ease(progress, 0, 0.26) : 1);
  const mixIn = $derived(
    step < 16 ? 0 : step === 16 ? ease(progress, 0.15, 0.87) : 1,
  );
  const stir = $derived(
    step === 16
      ? part(progress, 0.09, 0.9)
      : step === 17
        ? part(progress, 0.43, 0.83)
        : 0,
  );
  const lap = $derived(4 * Math.PI * stir);
  const egg = $derived(
    step < 13 ? 0 : step === 13 ? part(progress, 0.3, 0.72) : 1,
  );
  const flour = $derived(
    step < 14 ? 0 : step === 14 ? ease(progress, 0.32, 0.82) : 1,
  );
</script>

{#snippet flourMound()}
  <path
    d="M-22 4 Q-23 0 -17 -1 Q-12 -5 -9 -7 Q-3 -14 3 -12 Q7 -12 11 -6 Q17 -6 18 -2 Q25 1 22 4 Q9 11 -5 7 Q-17 9 -22 4Z"
    fill="#f4edcd"
    stroke="#c7b994"
    stroke-width="1.4"
  />
  <path
    d="M-7 -6 l3 -2 M6 -4 l4 3 M-15 2 l3 -1"
    fill="none"
    stroke="#d4caab"
    stroke-width="1.5"
  />
{/snippet}

{#snippet eggContents()}
  <path
    d="M-20 3 Q-22 -4 -13 -8 Q-5 -14 4 -9 Q9 -6 16 -6 Q27 -6 24 1 Q22 8 10 8 Q2 13 -8 8 Q-17 10 -20 3Z"
    fill="#ede5ab"
    stroke="#b3ad79"
    stroke-width="1.5"
  />
  <ellipse
    cy="-2"
    rx="9"
    ry="7.5"
    fill="#efac38"
    stroke="#b38538"
    stroke-width="1.3"
  />
  <path d="M-5 -4 q1 -2 4 -2" fill="none" stroke="#ffe496" stroke-width="2.1" />
{/snippet}

{#snippet shells()}
  {@const open = ease(progress, 0.17, 0.43)}
  {@const exit = ease(progress, 0.63, 0.93)}
  <g transform="translate(179 {58 - 54 * exit})" opacity={1 - exit}>
    <g transform="translate({-16 * open - 21 * exit} 0) rotate({22 * open})">
      <path
        d="M0 -18 C-8 -20 -20 -9 -19 4 Q-19 17 0 18 L3 12 L-2 7 L2 0 L-2 -6 L1 -11Z"
        fill="#ce966c"
      />
      <path
        d="M-12 -3 q0 -6 6 -9"
        fill="none"
        stroke="#f0cda1"
        stroke-width="2.5"
      />
    </g>
    <g transform="translate({16 * open + 21 * exit} 0) rotate({-22 * open})">
      <path
        d="M0 -18 C9 -17 21 -5 19 7 Q17 17 0 18 L3 12 L-2 7 L2 0 L-2 -6 L1 -11Z"
        fill="#e3ac82"
      />
    </g>
  </g>
{/snippet}

{#snippet powderStream(
  x: number,
  y: number,
  endX: number,
  endY: number,
  flow: number,
)}
  {#each dots as dot, i (dot)}
    {@const fall = (flow * 3 + i / dots.length) % 1}
    <ellipse
      cx={mix(x, endX, fall) + dot.x * 0.17 * fall}
      cy={mix(y, endY, fall * fall)}
      rx={1.6 + (i % 3) * 0.5}
      ry="1.7"
      fill="#f5eed5"
      stroke="none"
    />
  {/each}
{/snippet}

{#snippet shaker(salt: boolean)}
  <rect
    x="-8"
    y="-31"
    width="16"
    height="28"
    rx="5"
    fill={salt ? "#e1e5da" : "#967957"}
  />
  <path
    d="M-7 -27 H7 M-7 -7 H7"
    fill="none"
    stroke={salt ? "#adb8b3" : "#695940"}
    stroke-width="1.3"
  />
  <rect x="-9" y="-5" width="18" height="7" rx="2.8" fill="#a9bbbc" />
  <path
    d="M-5 0 h1 m3 0 h1 m3 0 h1"
    stroke="#596468"
    fill="none"
    stroke-width="1.4"
  />
{/snippet}

<g
  transform="translate({mix(211, 160, settle)} {mix(
    124,
    119,
    settle,
  )}) scale({mix(0.86, 1, settle)})"
>
  {@render bowl()}
  {#if mixIn < 1}
    <g
      opacity={1 - mixIn}
      transform="translate({5 * Math.sin(lap)} 0) rotate({8 *
        Math.sin(lap)}) scale(1 .64)">{@render heap()}</g
    >
    {#each onion as bit, i (bit)}
      {@const fall =
        step === 12 ? part(progress, 0.3 + 0.012 * i, 0.56 + 0.012 * i) : 1}
      {#if fall > 0}
        <g
          transform="translate({mix(83, bit.x + 13 * Math.sin(lap), fall)} {mix(
            -51,
            bit.y,
            fall * fall,
          )}) rotate({mix(46, bit.angle, fall)})"
          opacity={1 - mixIn}
        >
          {@render onionDie()}
        </g>
      {/if}
    {/each}
    {#if egg > 0}
      <g
        transform="translate({19 + 6 * Math.sin(lap)} {mix(
          -44,
          2,
          egg * egg,
        )}) scale({mix(0.48, 1, egg) + mixIn * 0.75} {mix(1.2, 1, egg) -
          mixIn * 0.55})"
        opacity={1 - mixIn}
      >
        {@render eggContents()}
      </g>
    {/if}
    {#if flour > 0}
      <g
        transform="translate(-7 {-4 + 4 * Math.sin(lap)}) scale({flour *
          (1 + 0.4 * mixIn)} {flour * (1 - 0.4 * mixIn)})"
        opacity={1 - mixIn}
      >
        {@render flourMound()}
      </g>
    {/if}
    {#if step >= 15}
      {#each dots as dot, i (dot)}
        {@const offset = dot.pale ? 0.13 + i * 0.024 : 0.48 + (i - 6) * 0.014}
        {@const fall = step === 15 ? part(progress, offset, offset + 0.22) : 1}
        {#if fall > 0}
          <circle
            cx={mix(dot.pale ? -17 : 25, dot.x, fall)}
            cy={mix(-52, dot.y, fall * fall)}
            r={dot.pale ? 1.8 : 1.5}
            fill={dot.pale ? "#fcf9de" : "#504535"}
            stroke={dot.pale ? "#a49f80" : "none"}
            stroke-width=".6"
            opacity={1 - mixIn}
          />
        {/if}
      {/each}
    {/if}
  {/if}
  {#if mixIn > 0}
    <g opacity={mixIn} transform="rotate({7 * Math.sin(lap)})"
      >{@render batter()}</g
    >
  {/if}
</g>

{#if step === 12}
  {@const tip = ease(progress, 0.14, 0.29)}
  <g
    transform="translate({mix(278, 260, tip)} {57 -
      25 * ease(progress, 0.81, 1)}) rotate({-35 * tip}) scale(.47)"
    opacity={1 - ease(progress, 0.82, 1)}
  >
    <path d="M-49 1 Q-36 33 1 33 Q35 33 49 1Z" fill="#d39469" />
    <ellipse rx="49" ry="10" fill="#f1ce9f" />
    {#each onion as bit, i (bit)}
      {#if progress <= 0.3 + 0.012 * i}
        <g transform="translate({bit.x * 1.7 + 30} {bit.y - 5})"
          >{@render onionDie()}</g
        >
      {/if}
    {/each}
  </g>
{:else if step === 13}
  {#if egg > 0 && egg < 0.86}
    <path
      d="M177 67 Q177 76 173 {77 + egg * egg * 36} Q178 {84 +
        egg * egg * 36} 182 {76 + egg * egg * 36} Q179 75 182 67Z"
      fill="#eae4b4"
      stroke="none"
    />
  {/if}
  {@render shells()}
{:else if step === 14}
  {@const tip = ease(progress, 0.05, 0.31) - ease(progress, 0.78, 1)}
  <g
    transform="translate(159 {50 - 26 * ease(progress, 0.8, 1)}) rotate({-41 *
      tip})"
    opacity={1 - ease(progress, 0.83, 1)}
  >
    <path d="M-22 0 Q-19 20 -4 24 Q13 22 22 0Z" fill="#cf9168" />
    <ellipse rx="22" ry="6.5" fill="#ead1ac" />
    <g transform="scale({1 - flour} {1 - flour})">{@render flourMound()}</g>
  </g>
  {#if progress > 0.25 && progress < 0.79}
    {@render powderStream(142, 65, 152, 113, part(progress, 0.25, 0.79))}
  {/if}
{:else if step === 15}
  {#each [true, false] as salt (salt)}
    {@const shake = part(progress, salt ? 0.05 : 0.4, salt ? 0.39 : 0.89)}
    <g
      transform="translate({salt ? 143 : 185} {62 -
        5 * Math.sin(shake * 5 * Math.PI)}) rotate({(salt ? -18 : 18) +
        5 * Math.sin(shake * 5 * Math.PI)})"
      opacity={1 - ease(shake, 0.82, 1)}
    >
      {@render shaker(salt)}
    </g>
  {/each}
{:else if step === 16}
  {@const dip = ease(progress, 0, 0.12) - ease(progress, 0.87, 1)}
  <g
    transform="translate({160 + 28 * Math.sin(lap)} {71 +
      44 * dip -
      7 * Math.sin(lap / 2) ** 2}) rotate({9 * Math.sin(lap)})"
  >
    {@render spoon()}
  </g>
{:else}
  {@const add = ease(progress, 0.21, 0.49) - ease(progress, 0.51, 0.72)}
  {#if add > 0}
    <g transform="translate(150 115) scale({0.64 * add})"
      >{@render flourMound()}</g
    >
  {/if}
  {#if progress < 0.52}
    <g
      transform="translate(135 64) rotate({-63 *
        ease(progress, 0.21, 0.36)}) scale(.75)"
      opacity={ease(progress, 0.12, 0.23) - ease(progress, 0.4, 0.52)}
    >
      {@render spoon()}
      <g transform="scale({0.52 * (1 - ease(progress, 0.22, 0.37))})"
        >{@render flourMound()}</g
      >
    </g>
    {#if progress > 0.23 && progress < 0.47}{@render powderStream(
        131,
        70,
        149,
        116,
        part(progress, 0.23, 0.47),
      )}{/if}
  {/if}
  {@const lower = ease(progress, 0.15, 0.33) - ease(progress, 0.82, 0.97)}
  <g transform="translate({174 + 26 * Math.sin(lap)} {76 + 39 * lower})">
    {@render spoon()}
    <g transform="rotate(-17) scale(.235 .36)">{@render batter()}</g>
    {#if progress < 0.24}
      <path
        d="M-8 3 Q-8 12 -10 23 Q-8 28 -7 21 L-4 2Z"
        fill="#cbc895"
        stroke="#9d9b65"
        stroke-width="1"
      />
      <ellipse
        cx="-9"
        cy={29 + ((progress * 65) % 13)}
        rx="2.3"
        ry="3.3"
        fill="#cbca98"
        stroke="none"
      />
    {/if}
  </g>
{/if}
