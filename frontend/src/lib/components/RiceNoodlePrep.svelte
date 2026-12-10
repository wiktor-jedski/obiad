<svelte:options namespace="svg" />

<script lang="ts">
  import NoodleNest from "./NoodleNest.svelte";

  let {
    action,
    minutes,
    progress,
  }: {
    action: "soak" | "drain" | "rinse";
    minutes: 2 | 4;
    progress: number;
  } = $props();

  function phase(from: number, to: number) {
    const t = Math.min(1, Math.max(0, (progress - from) / (to - from)));
    return t * t * (3 - 2 * t);
  }

  const water = "#8bd2e1";
</script>

{#snippet steam(x: number, y: number)}
  <g
    transform={`translate(${x} ${y - 3 * Math.sin(progress * 10)})`}
    fill="none"
    stroke="#ede8d8"
    stroke-width="1.8"
  >
    <path d="M-9 0q4-4 0-8t1-8 M3 2q4-5 0-9t0-8" />
  </g>
{/snippet}

{#snippet bowl(full: number)}
  <path d="M-58 0Q-54 33-23 40Q0 46 23 40Q54 33 58 0Z" fill="#bc7d55" />
  <path d="M-42 17Q-3 39 40 18" fill="none" stroke="#e5b88a" />
  <ellipse rx="58" ry="15" fill="#f3ddba" />
  {#if full > 0}<ellipse
      rx={53 * full}
      ry={11 * full}
      fill="#91bec3"
      stroke="none"
    />{/if}
{/snippet}

{#snippet sieve()}
  <path
    d="M-57 -1q-17 -9 -20 -1t19 10 M50 -2l48 -19q8 -3 10 2t-6 7L53 7Z"
    fill="#bf966d"
  />
  <path d="M-58 0q6 35 56 39q52 0 61 -39Z" fill="#a0afad" />
  <path
    d="M-45 9q46 22 90 0 M-31 25q34 13 65 -1 M-34 6q5 19 24 30 M-12 8q3 18 10 29 M12 8q0 18 -8 29 M36 6q-5 19 -22 29"
    fill="none"
    stroke="#586c70"
    stroke-width="1.6"
  />
  <ellipse rx="58" ry="12" fill="#8a9d9b" stroke="#e4ded1" />
{/snippet}

{#snippet runoff(x: number, y: number, flow: number)}
  <g
    transform={`translate(${x} ${y})`}
    stroke={water}
    stroke-width="2.2"
    opacity={flow}
  >
    {#each [-20, -7, 8, 22] as dx, i (dx)}
      <path
        d={`M${dx} ${(-3 * Math.abs(dx)) / 22}v${4 + 9 * flow}`}
        fill="none"
      />
      <circle
        cx={dx}
        cy={13 + ((progress * 54 + i * 5) % 15)}
        r="1.6"
        fill={water}
        stroke="none"
      />
    {/each}
  </g>
{/snippet}

<g
  stroke="#3b342e"
  stroke-width="2.4"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if action === "soak"}
    {@const pour = phase(0.06, 0.25) - phase(0.48, 0.64)}
    {@const full = phase(0.19, 0.55)}
    {@const elapsed = phase(0.5, 0.94)}
    <g transform="translate(163 120)">
      {@render bowl(full)}
      <g transform="translate(0 -2)"><NoodleNest bend={elapsed} /></g>
      <ellipse
        rx="55"
        ry="12"
        fill={water}
        opacity={0.29 * full}
        stroke="none"
      />
    </g>
    <g
      transform={`translate(${163 + 9 * (1 - pour)} 50) rotate(${-30 * pour})`}
    >
      <path
        d="M27 -15q23 -12 22 8q0 13 -19 17l-1 -6q15 -5 14 -13q-1 -7 -15 0Z"
        fill="#b8a285"
      />
      <path d="M-1 -3l7 2 4 -20h23l3 37q0 5 -6 6H10L7 6Z" fill="#91aaa9" />
      <path d="M9 -18h23l-2 -4H12Z" fill="#d4d6c8" />
      <path d="M20 -23v-3h5v3" fill="#b58a62" />
      {@render steam(0, -6)}
    </g>
    {#if pour > 0}
      <path
        d="M164 50q-13 18 -11 58"
        pathLength="1"
        stroke-dasharray={`${Math.max(0, phase(0.07, 0.2) - phase(0.47, 0.63))} 1`}
        stroke-dashoffset={-phase(0.47, 0.63)}
        stroke={water}
        stroke-width="4"
        fill="none"
      />
    {/if}
    <g transform="translate(71 64)">
      <path d="M-4 -21h8v6h-8Z" fill="#c7b492" />
      <circle r="17" fill="#f5e9d0" />
      <path
        d="M0 -12V0l4 3"
        fill="none"
        transform={`rotate(${elapsed * 300})`}
      />
      <text
        y="35"
        stroke="none"
        text-anchor="middle"
        fill="#f6e9d0"
        font-size="13"
        font-weight="bold">{minutes} min</text
      >
    </g>
  {:else if action === "drain"}
    {@const tip = phase(0.02, 0.29) - phase(0.76, 0.98)}
    {@const travel = phase(0.31, 0.66)}
    {@const flow = phase(0.2, 0.39) - phase(0.7, 0.92)}
    {@render runoff(190, 158, flow)}
    <g transform="translate(190 120)">{@render sieve()}</g>
    <g
      transform={`translate(${115 - 9 * (1 - tip)} ${57 - 8 * tip}) rotate(${34 * tip}) scale(.82)`}
    >
      {@render bowl(1 - phase(0.19, 0.7))}
      {#if progress <= 0.31}<g
          transform={`translate(${50 * phase(0.09, 0.31)} 0)`}><NoodleNest /></g
        >{/if}
    </g>
    {#if flow > 0}<path
        d="M154 74Q173 81 177 120"
        fill="none"
        stroke={water}
        stroke-width={5 * flow}
      />{/if}
    {#if progress > 0.31}
      <g
        transform={`translate(${149 + 41 * travel} ${72 + 45 * travel}) rotate(${29 * (1 - travel)}) scale(${0.82 + 0.18 * travel})`}
        ><NoodleNest /></g
      >
    {/if}
  {:else}
    {@const flow = phase(0.07, 0.22)}
    <path
      d="M59 132V61q0 -29 29 -29h41q22 0 22 22v8h-13v-9q0 -9 -10 -9H89q-17 0 -17 17v71Z"
      fill="#a4b5b5"
    />
    <path d="M55 133h22v7H55Z M136 61h17v5h-17Z" fill="#d2d8c9" />
    <path
      d={`M68 82l${15 + 4 * flow} ${-12 + 9 * flow}`}
      stroke="#cbd6d4"
      stroke-width="5"
    />
    {@render runoff(151, 161, flow)}
    <g transform="translate(151 123)">{@render sieve()}<NoodleNest /></g>
    <g opacity={flow} stroke={water} fill="none" stroke-width="2.3">
      <path
        d="M140 67l-3 47 M145 67v49 M150 67l3 47 M133 117l-4 -4 M156 118l5 -4"
      />
    </g>
  {/if}
</g>
