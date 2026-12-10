<svelte:options namespace="svg" />

<script lang="ts">
  import { ease, part, mix } from "./ZucchiniKitchen.svelte";
  import { peppercorn, rubble } from "./SichuanEggplantFood.svelte";
  let { progress: p }: { progress: number } = $props();
  const zones = [-36, -12, 12, 36],
    kernels = [
      [-6, -4],
      [2, -7],
      [7, 1],
      [-3, 5],
    ];
  const clock = $derived(4 * part(p, 0.035, 0.92));
  const k = $derived(Math.min(3, Math.floor(clock)));
  const f = $derived(clock - k);
  const grind = $derived(part(f, 0.45, 0.72));
  const press = $derived(ease(f, 0.04, 0.45) - ease(f, 0.72, 0.95));
</script>

<g transform="translate(153 114)" stroke="#56574f">
  <path
    d="M-74 0 Q-72 27 -47 42 Q-38 48 -34 51 L-35 56 Q-2 65 34 56 L33 51 Q65 36 74 0Z"
    fill="#787b70"
  />
  <path
    d="M-61 16 Q-39 49 -6 48 M-31 54 Q-2 61 29 54"
    stroke="#aaaca0"
    fill="none"
    stroke-width="2.6"
  />
  <path
    d="M-51 26 l2 1 m6 6 2 0 m17 0 2 1 m13 10 2 -1 m19 -.8 1 1 m17 -9 3 -1 m19 -9 2 -1"
    stroke="#5d625a"
    stroke-width="1.7"
  />
  <ellipse rx="75" ry="24" fill="#a2a499" /><ellipse
    cy="-1"
    rx="65"
    ry="17"
    fill="#686c62"
    stroke="#575c52"
  />
  <path
    d="M-56 -4 Q-32 -19 13 -15"
    fill="none"
    stroke="#8a8e7f"
    stroke-width="2.1"
  />
  {#each zones as x, j (x)}{#each kernels as q, i (q)}
      {@const smashed = clock >= j + 0.45}
      {@const spread = ease(clock, j + 0.45, j + 0.71)}
      <g
        transform="translate({x + q[0] * (1 + 0.25 * spread)} {q[1] *
          (1 + 0.35 * spread)}) rotate({j * 17 + i * 29})"
      >
        {#if !smashed}{@render peppercorn(i + j)}{:else}
          <g transform="scale(1.48 1.15)">{@render rubble(i + j)}</g>
          <g transform="translate({3.7 * spread} {3.8 * spread}) scale(.94)"
            >{@render rubble(i + 1)}</g
          >
          <path
            d="M-2 .4 l1 -2 1.8 .8 -.7 1.3Z M2 2.4 l1.6 -.9 .8 1.3 -1.7 .6Z"
            fill="#e1ab79"
            stroke="none"
          />
        {/if}
      </g>
    {/each}{/each}
  {#if p < 0.99}
    <g
      transform="translate({mix(
        zones[k],
        zones[Math.min(3, k + 1)],
        ease(f, 0.82, 1),
      ) +
        5 * Math.sin(grind * 2 * Math.PI)} {-36 +
        42 * press -
        20 * ease(p, 0.92, 0.99)}) rotate({28 +
        10 * Math.sin(2 * Math.PI * grind)})"
      opacity={1 - ease(p, 0.94, 0.99)}
    >
      <path
        d="M-11 -7 Q-16 -14 -11 -25 Q-6 -39 -7 -50 L-7 -74 Q-7 -83 0 -84 Q9 -84 10 -77 L8 -45 Q7 -34 13 -21 Q17 -9 10 -4 Q1 3 -11 -7Z"
        fill="#929589"
      />
      <path
        d="M-3 -74 L-3 -55 M-6 -21 q-4 9 2 13"
        stroke="#c2c2b2"
        fill="none"
        stroke-width="3"
      />
      <path
        d="M6 -33 l1 4 m0 6 1 2 M1 -59 l1 2"
        stroke="#73766b"
        stroke-width="1.4"
      />
    </g>
  {/if}
</g>
