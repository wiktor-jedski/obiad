<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import ChickenBreast from "./ChickenBreast.svelte";
  import { board, ease, part, zucchini } from "./ZucchiniKitchen.svelte";
  import { whole, pepperInterior } from "./RatatouilleFood.svelte";
  import { pepperDefs, core } from "./StuffedPepperFood.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cells = [0, 1, 2, 3],
    halves = [-1, 1];
  const sectors = Array.from({ length: 6 }, (_, i) => {
    const a = (i * Math.PI) / 3,
      b = a + Math.PI / 3;
    return {
      i,
      a: (a + b) / 2,
      d: `M0 0 L${70 * Math.cos(a)} ${70 * Math.sin(a)} L${70 * Math.cos(b)} ${70 * Math.sin(b)}Z`,
    };
  });
  function separation(t: number, n: number) {
    let distance = 0;
    for (let j = n; j < 3; j++) distance += ease(t, j + 0.49, j + 0.84);
    return -4 * distance;
  }
  function drift(a: number, t: number, j: number) {
    return (
      Math.sign(Math.sin(a - (j * Math.PI) / 3)) * ease(t, j + 0.49, j + 0.85)
    );
  }
</script>

{#snippet courgetteHalf(side: number)}
  <g clip-path="url(#{id}-long-{side})" transform="translate(0 {side * 2})"
    ><g transform="translate(-44 0)">{@render zucchini()}</g></g
  >
  <path
    d="M-48 0 Q-44 -4 -36 -3 Q-3 -5 31 -8 Q48 -9 50 -2 Q53 4 43 7 Q18 10 -16 6 Q-43 5 -48 0Z"
    fill="#d5e4ad"
    stroke="#6d985e"
    stroke-width="1.3"
  />
  <path
    d="M-33 1 q24 2 47 -1 l24 -2"
    fill="none"
    stroke="#e9edc9"
    stroke-width="3"
    stroke-dasharray="3 4"
  />
{/snippet}

{#snippet onion()}
  <path
    d="M-43 3 Q-47 -20 -27 -36 Q-15 -46 1 -42 Q22 -46 36 -29 Q49 -11 43 12 Q38 34 15 41 Q-11 50 -31 31 Q-42 21 -43 3Z"
    fill="#b27390"
    stroke="#73445c"
  />
  <path
    d="M-38 8 Q-36 32 -14 36 M-34 -11 Q-31 -28 -15 -33 M30 -20 Q43 -4 35 14 M26 23 q-7 12 -23 14"
    fill="none"
    stroke="#d7a4b9"
    stroke-width="3"
  />
  <path
    d="M-4 -1 l5 -2 6 4 -5 4 -7 -1Z"
    fill="#916d55"
    stroke="#745c4d"
    stroke-width="1"
  />
{/snippet}

<g style:filter={step === 4 ? "hue-rotate(143deg) saturate(.34)" : undefined}
  >{@render board()}</g
>
{#if step === 1 || step === 2}
  {@const pepper = step === 1}
  {@const open = ease(p, 0.15, 0.32)}
  {@const lift = pepper ? ease(p, 0.31, 0.48) : 1}
  {@const t = part(p, pepper ? 0.49 : 0.35, 0.95) * 3}
  {@const k = Math.min(2, Math.floor(t))}
  {@const beat = t - k}
  {@const down = ease(beat, 0.12, 0.49) - ease(beat, 0.57, 0.87)}
  {#if pepper}{@render pepperDefs(id)}{/if}
  <defs>
    {#each halves as side (side)}
      <clipPath id="{id}-long-{side}"
        ><rect
          x="-58"
          y={side < 0 ? -22 : 0}
          width="118"
          height="22"
        /></clipPath
      >
      <g id="{id}-half-{side}"
        >{#if pepper}<g transform="scale(.93 .59)"
            >{@render pepperInterior(id, 1, 1)}</g
          >{:else}{@render courgetteHalf(side)}{/if}</g
      >
    {/each}
  </defs>
  <g transform="translate(156 121)">
    {#if p < 0.15}
      {#if pepper}{@render whole("pepper", 1)}{:else}<g
          transform="translate(-44 0)">{@render zucchini()}</g
        >{/if}
    {:else}
      {#each halves as side (side)}
        <g transform="translate(0 {side * (pepper ? 20 : 17) * open})">
          {#each cells as n (n)}
            {@const l = -58 + n * 29}
            {@const dx = separation(t, n)}
            <clipPath id="{id}-slab-{side}-{n}"
              ><rect x={l} y="-35" width="29" height="70" /></clipPath
            >
            <g transform="translate({dx} 0)"
              ><g clip-path="url(#{id}-slab-{side}-{n})">
                <use href="#{id}-half-{side}" />
              </g></g
            >
          {/each}
          {#if pepper && lift < 1}
            <g
              transform="translate({-66 * lift} {-31 * lift}) scale(.79 .55)"
              opacity={1 - lift}>{@render core()}</g
            >
          {/if}
        </g>
      {/each}
    {/if}
    {#if p < 0.28}<ChefKnife
        transform={`translate(11 ${7 - 40 * (1 - ease(p, 0, 0.15)) - 42 * ease(p, 0.17, 0.28)}) rotate(-3) scale(1.55)`}
      />
    {:else if p >= (pepper ? 0.48 : 0.34) && p < 0.98}<ChefKnife
        transform={`translate(${-29 + k * 29 + 6} ${-6 - 38 * (1 - down) - 57 * ease(p, 0.94, 0.98)}) rotate(-90) scale(1.28)`}
      />{/if}
  </g>
{:else if step === 3}
  {@const t = part(p, 0.035, 0.94) * 3}
  {@const k = Math.min(2, Math.floor(t))}
  {@const beat = t - k}
  <g transform="translate(158 121) scale(1 .8)">
    {#each sectors as s (s.i)}
      {@const b = drift(s.a, t, 1)}
      {@const c = drift(s.a, t, 2)}
      {@const dx = -3.9 * (b + c)}
      {@const dy = 4.5 * drift(s.a, t, 0) + 2.25 * (b - c)}
      <clipPath id="{id}-sector-{s.i}"><path d={s.d} /></clipPath>
      <g transform="translate({dx} {dy})"
        ><g clip-path="url(#{id}-sector-{s.i})">
          {@render onion()}
          {#each [0, 1] as edge (edge)}
            {@const boundary = (s.i + edge) % 3}
            {@const show = ease(t, boundary + 0.49, boundary + 0.77)}
            <g
              transform="rotate({(s.i + edge) * 60}) scale(1 {edge ? -1 : 1})"
              opacity={show}
            >
              <path
                d="M0 0 L42 0 Q40 7 32 9 Q17 7 0 0Z"
                fill="#eacddd"
                stroke="#97617c"
                stroke-width="1.3"
              />
              <path
                d="M5 1 q16 3 28 4"
                fill="none"
                stroke="#c58da8"
                stroke-width="1"
              />
            </g>
          {/each}
        </g></g
      >
    {/each}
    {#if p < 0.98}<g transform="rotate({k * 60})"
        ><ChefKnife
          transform={`translate(9 ${7 - 42 * (1 - ease(beat, 0.11, 0.49) + ease(beat, 0.58, 0.86)) - 60 * ease(p, 0.93, 0.98)}) scale(1.42)`}
        /></g
      >{/if}
  </g>
{:else}
  {@const t = part(p, 0.02, 0.94) * 6}
  <defs><g id="{id}-breast"><ChickenBreast /></g></defs>
  {#each [95, 219] as cx, i (cx)}
    {@const local = Math.max(0, Math.min(3, t - 3 * i))}
    <g transform="translate({cx} 124) scale(.93) translate(-153 -122)">
      {#each [0, 1] as r (r)}
        {#each [0, 1, 2] as c (c)}
          {@const x = [92, 135, 172][c]}
          {@const y = r === 0 ? 86 : 121}
          <clipPath id="{id}-chicken-{i}-{r}-{c}"
            ><rect
              {x}
              {y}
              width={[43, 37, 44][c]}
              height={r === 0 ? 35 : 36}
            /></clipPath
          >
          <g
            transform="translate({(c === 0 ? -5 : 2) * ease(local, 1.49, 1.85) +
              (c === 2 ? 5 : 0) * ease(local, 2.49, 2.85)} {(r === 0 ? -4 : 4) *
              ease(local, 0.49, 0.85)})"
          >
            <g clip-path="url(#{id}-chicken-{i}-{r}-{c})"
              ><use href="#{id}-breast" /></g
            >
          </g>
        {/each}
      {/each}
      {#if t >= 3 * i && (t < 3 * (i + 1) || (i === 1 && p < 0.98))}
        {@const k = Math.min(2, Math.floor(local))}
        {@const beat = local - k}
        {@const hover =
          32 * (1 - ease(beat, 0.1, 0.49) + ease(beat, 0.6, 0.87)) +
          45 * ease(p, 0.94, 0.98)}
        <ChefKnife
          transform={k === 0
            ? `translate(165 ${129 - hover}) rotate(-2) scale(1.5)`
            : `translate(${[0, 140, 177][k]} ${119 - hover}) rotate(-91) scale(1.05)`}
        />
      {/if}
    </g>
  {/each}
{/if}
