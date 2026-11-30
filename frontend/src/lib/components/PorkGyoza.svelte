<svelte:options namespace="svg" />

<script lang="ts">
  import PorkGyozaPrep from "./PorkGyozaPrep.svelte";
  import { wrapper } from "./PorkGyozaFood.svelte";
  import Skillet from "./Skillet.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { ease, part, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";
  import { brushHead } from "./StuffedPeppers.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { cover, steam, thermometer } from "./ChickenCouscousTools.svelte";
  import { plate } from "./PierogiFood.svelte";
  import { pourWater, minutes } from "./MejadraKitchen.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const spots = [
    [84, 112],
    [126, 106],
    [167, 106],
    [207, 112],
    [84, 130],
    [124, 136],
    [169, 138],
    [209, 130],
  ];
  const brushRows = [-12, 0, 12];
  const brush = $derived(part(progress, 0.18, 0.84) * brushRows.length);
  const row = $derived(Math.min(2, Math.floor(brush)));
  const down = $derived(
    ease(progress, 0.07, 0.18) - ease(progress, 0.85, 0.98),
  );
  const pouring = $derived(part(progress, 0, 0.62));
  const liquid = $derived(
    step === 9
      ? ease(pouring, 0.2, 0.73)
      : step === 10
        ? 1 - ease(progress, 0.05, 0.57)
        : 0,
  );
  const browned = $derived(
    step === 8 ? ease(progress, 0.64, 0.98) : Number(step > 8),
  );
  const cooked = $derived(
    step === 10 ? ease(progress, 0.08, 0.56) : Number(step > 10),
  );
  const camera = $derived(step === 11 ? ease(progress, 0.005, 0.23) : 0);
  const panScale = $derived(mix(1, 0.65, camera));
  const panX = $derived(mix(146, 82, camera));
  const panY = $derived(mix(120, 119, camera));
  const plateX = $derived(mix(404, 230, camera));
  function brushedX(i: number, progress: number) {
    const w = i === 1 ? 80 : 64;
    return 146 + (i % 2 ? 1 : -1) * w * (1 - 2 * ease(progress, 0, 0.81));
  }
  function landing(i: number) {
    return step === 8 ? ease(progress, 0.04 + i * 0.059, 0.21 + i * 0.059) : 1;
  }
  function ontoPlate(i: number) {
    return step === 11
      ? ease(
          progress,
          0.24 + Math.floor(i / 2) * 0.168,
          0.39 + Math.floor(i / 2) * 0.168,
        )
      : 0;
  }
  function pose(i: number) {
    const [x, y] = spots[i];
    const land = landing(i),
      travel = ontoPlate(i);
    // Two rows on the tray stay in the same order as the cook spaces the batch in the pan.
    const trayX = 111 + (i % 4) * 32,
      trayY = 48 + Math.floor(i / 4) * 9;
    const sx = panX + (x - 146) * panScale,
      sy = panY + (y - 120) * panScale;
    const dx = plateX - 46 + (i % 4) * 29,
      dy = 119 + Math.floor(i / 4) * 15 + (i % 3) * 1.8;
    return {
      x: mix(mix(trayX, sx, land), dx, travel),
      y:
        mix(mix(trayY, sy, land) - 16 * Math.sin(land * Math.PI), dy, travel) -
        45 * Math.sin(travel * Math.PI),
      size: mix(mix(0.27, 0.355 * panScale, land), 0.286, travel),
    };
  }
</script>

{#snippet brushedOil()}
  {#each brushRows as dy, i (dy)}
    {@const fraction = step === 7 ? part(brush - i, 0, 0.81) : 1}
    {@const x1 = brushedX(i, 0)}
    {@const x2 = brushedX(i, fraction * 0.81)}
    {#if fraction > 0}
      <path
        d="M{x1} {120 + dy} Q{(x1 + x2) / 2} {123 + dy} {x2} {120 + dy}"
        fill="none"
        stroke="#b6a469"
        stroke-width="12.5"
        opacity=".55"
      />
      <path
        d="M{x1} {118 + dy} Q{(x1 + x2) / 2} {121 + dy} {x2} {118 + dy}"
        fill="none"
        stroke="#d7c584"
        stroke-width="2"
        opacity=".68"
      />
    {/if}
  {/each}
{/snippet}

{#snippet pan()}
  <g
    transform="translate({panX} {panY}) scale({panScale}) translate(-146 -120)"
  >
    <g transform="translate(146 170) scale(1.07 .91)"
      >{@render burner(step === 7 ? progress > 0.07 : step < 11)}</g
    >
    <Skillet />{@render brushedOil()}
    {#if liquid > 0}
      <g
        transform="translate(146 120) scale({0.77 + 0.23 * liquid} {0.72 +
          0.28 * liquid})"
        opacity={Math.min(1, liquid * 3)}
      >
        <ellipse
          rx="94"
          ry="30"
          fill="#a4c6bf"
          fill-opacity={0.42 + 0.2 * liquid}
          stroke="#bad9d4"
          stroke-width="1.3"
        />
        <path
          d="M-85 0 q5 6 13 7 M42 19 q13 -2 23 -6 M0 -22 q13 -2 25 0"
          fill="none"
          stroke="#def0de"
          stroke-width="1.6"
        />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet cooking()}
  {@render pan()}
  {#if step === 7}
    {@const contact = brush - row}
    {@const bX = mix(
      brushedX(row, contact),
      row < 2 ? brushedX(row + 1, 0) : brushedX(row, 1),
      ease(contact, 0.81, 1),
    )}
    {@const bY =
      120 + brushRows[row] + (row < 2 ? 12 * ease(contact, 0.81, 1) : 0)}
    <g
      transform="translate({bX} {bY - 3 - 30 * (1 - down)}) rotate({row % 2
        ? -15
        : 15}) scale(.87)">{@render brushHead()}</g
    >
  {:else}
    {#if step === 8 && progress < 0.73}
      {@const leave = ease(progress, 0.63, 0.73)}
      <g transform="translate({159 + 200 * leave} 51) scale(1.17 .7)"
        >{@render plate()}</g
      >
    {/if}
    {#if step === 11}
      <g transform="translate({plateX} 132) scale(1.15 .98)"
        >{@render plate()}</g
      >
      {#each [0, 2, 4, 6] as first (first)}
        {@const start = 0.24 + Math.floor(first / 2) * 0.168}
        {@const visibility =
          ease(progress, start - 0.035, start + 0.013) -
          ease(progress, start + 0.14, start + 0.168)}
        {#if visibility > 0}
          {@const p = pose(first)}
          {@const q = pose(first + 1)}
          <g
            transform="translate({(p.x + q.x) / 2 +
              7 * (1 - visibility)} {(p.y + q.y) / 2 +
              3}) rotate(-8) scale(.86 .7)"
            opacity={visibility}>{@render spatula()}</g
          >
        {/if}
      {/each}
    {/if}
    {#each spots as site, i (site)}
      {@const p = pose(i)}
      <g
        transform="translate({p.x} {p.y}) rotate({i % 2
          ? 4
          : -4}) scale({p.size})">{@render wrapper(1, 1, 1, browned, cooked)}</g
      >
      {#if step === 8 && progress > 0.68 && progress < 0.99}
        {@const pulse = ((progress - 0.68) * 8 + i * 0.19) % 1}
        <ellipse
          cx={p.x + 13}
          cy={p.y + 3}
          rx={1 + 2 * pulse}
          ry={0.65 + pulse}
          stroke="#edda93"
          stroke-width="1.1"
          fill="none"
          opacity={1 - pulse}
        />
      {/if}
    {/each}
    {#if step === 8 && browned > 0.01}{@render minutes(2, 51, 50)}{/if}
    {#if step === 9}{@render pourWater(pouring, 148, 121, 1 / 3)}{@render cover(
        1 - ease(progress, 0.56, 0.91),
        ease(progress, 0.84, 1) * 0.52,
      )}{/if}
    {#if step === 10}
      {@const lift = ease(progress, 0.51, 0.73)}
      {@render cover(lift, 0.52 + 0.4 * Math.sin(progress * Math.PI))}
      <g opacity={Math.min(0.88, 0.16 + Math.sin(progress * Math.PI))}
        >{@render steam(141, 90 - 10 * lift, progress)}</g
      >
      <g transform="translate(-2 -1)">{@render thermometer(progress, "71°C")}</g
      >
    {/if}
    {#if step === 11}
      {@const dip = ease(progress, 0.69, 0.88)}
      <g transform="translate({plateX + 31} 165) scale(.36)"
        >{@render bowl()}<ellipse
          rx="59"
          ry="10"
          fill="#503a2e"
          stroke="#785b42"
        /></g
      >
      {#if dip > 0}
        {@const out = ease(progress, 0.86, 0.98)}
        <g
          transform="translate({plateX + 32 + 22 * out} {143 -
            24 * out}) scale(.46) rotate({35 * dip})"
          opacity={1 - out}
          >{@render spoon()}<ellipse
            rx="11"
            ry="4"
            fill="#dba33b"
            stroke="#ac7b2c"
            stroke-width="1.15"
          /></g
        >
        <path
          d="M{plateX + 31} 144 q-2 6 0 {19 * dip}"
          fill="none"
          stroke="#dca544"
          stroke-width="1.8"
          opacity={1 - out}
        />
      {/if}
    {/if}
  {/if}
{/snippet}

<g
  stroke="#393428"
  stroke-width="2.05"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 6}<PorkGyozaPrep
      {step}
      {progress}
    />{:else}{@render cooking()}{/if}
</g>
