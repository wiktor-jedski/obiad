<svelte:options namespace="svg" />

<script lang="ts">
  import ChickenCouscousPrep from "./ChickenCouscousPrep.svelte";
  import Skillet from "./Skillet.svelte";
  import { burner } from "./RisottoPot.svelte";
  import { ease, part, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";
  import {
    onions,
    chicken,
    grains,
    apricots,
    peas,
    herbs,
    shreds,
    type Site,
    onion,
    cube,
    pea,
    apricot,
    couscous,
    chopped,
  } from "./ChickenCouscousFood.svelte";
  import {
    oilBottle,
    thermometer,
    gingerGrater,
    harissa,
    stockpot,
    cover,
    fork,
    harissaDish,
    circle,
    forkStroke,
  } from "./ChickenCouscousTools.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const oil = $derived(step === 5 ? ease(progress, 0.055, 0.23) : 1);
  const soft = $derived(step === 5 ? ease(progress, 0.73, 0.96) : 1);
  const gold = $derived(
    step === 6 ? ease(progress, 0.43, 0.81) : Number(step > 6),
  );
  const coat = $derived(
    step === 8 ? ease(progress, 0.41, 0.83) : Number(step > 8),
  );
  const soaked = $derived(
    step === 11 ? ease(progress, 0.35, 0.93) : Number(step > 11),
  );
  const liquid = $derived(
    (step === 10 ? ease(progress, 0.14, 0.48) : Number(step > 10)) *
      (1 - soaked),
  );
  const fluff = $derived(
    step === 12 ? part(progress, 0.2, 0.88) : Number(step > 12),
  );
  const turn = $derived(
    step === 10
      ? part(progress, 0.65, 0.9)
      : step === 8
        ? part(progress, 0.4, 0.85)
        : step === 6
          ? part(progress, 0.39, 0.69)
          : step === 5
            ? part(progress, 0.69, 0.97)
            : 0,
  );
  const s = $derived(forkStroke(progress));
  // One bowl empties into the pan. All solids start inside the bowl, slide to its lip,
  // then fall independently of the retreating bowl. Do not replay a deposit on later steps.
  const transfer = $derived(
    step === 5
      ? part(progress, 0.25, 0.69)
      : step === 6
        ? part(progress, 0, 0.48)
        : step === 13
          ? part(progress, 0, 0.78)
          : part(progress, 0.01, 0.95),
  );
  const tipping = $derived(
    ease(transfer, 0.01, 0.24) - ease(transfer, 0.77, 0.94),
  );
  const dishScale = $derived(step === 13 ? 0.44 : 0.65);
  const tilt = $derived(36 * tipping);
  const bowlX = $derived(
    116 +
      (step === 13 ? 68 * ease(transfer, 0.22, 0.71) : 0) -
      205 * ease(transfer, 0.77, 0.99),
  );
  const bowlY = $derived(66 - 24 * ease(transfer, 0.77, 0.99));
  function foodPose(
    site: Site,
    adding: boolean,
    count: number,
    stagger = 0,
    size = 1,
    x = site.x,
    y = site.y,
  ) {
    // The stir carries food along an ellipse and back; the stock is only stirred once.
    const pulse = Math.sin(turn * Math.PI),
      wave = Math.sin(turn * 2 * Math.PI);
    x += (146 - site.x) * 0.12 * pulse - (site.y - 120) * 0.55 * wave;
    y += (site.x - 146) * 0.065 * wave;
    if (!adding)
      return `translate(${x} ${y}) rotate(${site.angle + 13 * wave}) scale(${size})`;
    const release = 0.24 + stagger + 0.31 * (site.i / Math.max(1, count - 1));
    const slide = ease(transfer, release - 0.17, release);
    const drop = part(transfer, release, release + 0.19);
    const lx = (1 - slide) * (-71 + (site.x - 146) * 0.64) * dishScale;
    const ly = (1 - slide) * (-5 + (site.y - 120) * 0.39) * dishScale;
    const a = (tilt * Math.PI) / 180;
    const fromX = bowlX + lx * Math.cos(a) - ly * Math.sin(a),
      fromY = bowlY + lx * Math.sin(a) + ly * Math.cos(a);
    return `translate(${mix(fromX, x, drop)} ${mix(fromY, y, drop * drop)}) rotate(${site.angle + tilt * (1 - drop)}) scale(${size * mix(0.68, 1, drop)})`;
  }
  function siteFluff(x: number) {
    if (step !== 12) return fluff;
    // Fluff from left to right, with the tines physically lifting each patch.
    const zone = Math.max(0, Math.min(2, Math.round((x - 103) / 40)));
    return part(
      progress,
      0.19 + (0.72 / 3) * (zone + 0.39),
      0.19 + (0.72 / 3) * (zone + 0.82),
    );
  }
</script>

{#snippet transferDish()}
  {#if transfer < 1}<g
      transform="translate({bowlX} {bowlY}) rotate({tilt}) scale({dishScale}) translate(-71 0)"
      >{@render bowl()}</g
    >{/if}
{/snippet}

{#snippet bed()}
  {@const filled = step === 9 ? ease(transfer, 0.42, 0.83) : 1}
  <!-- Initially a compact mound of semolina. Individual grains swell above the last of the broth. -->
  {#if filled > 0}
    <ellipse
      cx="146"
      cy={121 - 1.6 * soaked}
      rx={87 * filled}
      ry={23 * filled + 2 * soaked}
      fill={soaked > 0 ? "#d9af66" : "#dbbb75"}
      stroke="#b38c54"
      stroke-width="1.2"
      opacity={1 - 0.52 * fluff}
    />
  {/if}
  {#each grains as g (g.i)}
    {@const open = siteFluff(g.x)}
    {@const inFork =
      step === 12
        ? Math.max(0, 1 - Math.abs(g.x - s.start - 8) / 28) *
          Math.max(0, 1 - Math.abs(g.y - 122) / 24)
        : 0}
    {@const carry = inFork * (ease(s.t, 0.34, 0.57) - ease(s.t, 0.66, 0.85))}
    {@const x =
      146 + (g.x - 146) * (0.93 + 0.07 * open) + inFork * 4 * open + carry * 11}
    {@const y =
      120 + (g.y - 120) * (0.79 + 0.21 * open) - soaked * 1.6 - carry * 31}
    <g
      transform={foodPose(
        g,
        step === 9,
        grains.length,
        0.04,
        1 + 0.12 * soaked,
        x,
        y,
      )}
    >
      {@render couscous(open)}
    </g>
  {/each}
  {#if liquid > 0}
    <ellipse
      cx="146"
      cy="120"
      rx={90 * ease(liquid, 0, 0.78)}
      ry={27 * ease(liquid, 0, 0.78)}
      fill="#cc9b58"
      fill-opacity={0.69 * liquid}
      stroke="#f2cf89"
      stroke-width={1.6 * liquid}
    />
    <g stroke="#f8d994" opacity={0.9 * liquid} stroke-width="1.55" fill="none"
      ><path
        d="M72 120 q9 -4 17 -2 M132 137 q16 3 26 -.4 M192 114 q11 2 17 0"
      /></g
    >
  {/if}
{/snippet}

<g
  stroke="#352e29"
  stroke-width="2.1"
  stroke-linecap="round"
  stroke-linejoin="round"
>
  {#if step <= 4}
    <ChickenCouscousPrep {step} {progress} />
  {:else}
    <g transform="translate(146 170) scale(1.09 .92)"
      >{@render burner(step < 11 || (step === 11 && progress < 0.12))}</g
    >
    <Skillet />
    {#if oil > 0}<ellipse
        cx="147"
        cy="120"
        rx={83 * oil}
        ry={22 * oil}
        fill="#c79e4f"
        opacity=".77"
        stroke="#e1c174"
        stroke-width="1.3"
      />{/if}
    {#if step === 5 || step === 6 || step === 9}{@render transferDish()}{/if}
    {#each onions as o (o.i)}
      <g transform={foodPose(o, step === 5, onions.length)}
        >{@render onion(soft, gold, coat)}</g
      >
    {/each}
    {#if step >= 9}{@render bed()}{/if}
    {#if step >= 6}
      {#each chicken as c (c.i)}
        <g
          transform={foodPose(
            c,
            step === 6,
            chicken.length,
            0,
            c.i === 0 ? 1.18 : 0.86,
          )}>{@render cube(gold, coat)}</g
        >
      {/each}
    {/if}
    {#if step === 7 || step === 8}
      {#each shreds as g (g.i)}
        {@const pass = Math.floor(g.i / 9)}
        {@const strand = g.i % 9}
        {@const release = 0.07 + (0.75 / 3) * (pass + 0.16 + strand * 0.052)}
        {@const fall = step === 7 ? part(progress, release, release + 0.13) : 1}
        {@const spread = step === 8 ? coat : 0}
        {#if fall > 0 && spread < 1}
          <path
            d="M-2 0 q3 -3 5 -.6"
            transform="translate({mix(
              141,
              g.x - (146 - g.x) * spread,
              fall,
            )} {mix(76 + strand * 2, g.y, fall * fall)}) rotate({g.angle})"
            fill="none"
            stroke="#f6d894"
            stroke-width="1.6"
            opacity={1 - spread}
          />
        {/if}
      {/each}
    {/if}
    {#if step >= 9}
      {#each peas as p (p.i)}<g
          transform={foodPose(p, step === 9, peas.length, 0.01, 0.85)}
          >{@render pea()}</g
        >{/each}
      {#each apricots as a (a.i)}<g
          transform={foodPose(a, step === 9, apricots.length, 0, 0.86)}
          >{@render apricot()}</g
        >{/each}
    {/if}
    {#if step === 5}
      {@render oilBottle(progress)}
      {#if progress > 0.69 && progress < 0.98}
        {@const t = part(progress, 0.69, 0.97)}
        {@const orbit = circle(t, 144, 114, 42, 6)}
        <g
          transform="translate({orbit.x} {orbit.y -
            38 * (1 - ease(t, 0, 0.2) + ease(t, 0.78, 1))}) scale(.83)"
          opacity={ease(t, 0, 0.13) - ease(t, 0.83, 1)}>{@render spoon()}</g
        >
      {/if}
    {:else if step === 6}
      {#if progress > 0.39 && progress < 0.69}
        {@const t = part(progress, 0.39, 0.69)}
        {@const orbit = circle(t, 141, 115, 41, 7)}
        <g
          transform="translate({orbit.x} {orbit.y -
            27 * (1 - ease(t, 0, 0.15) + ease(t, 0.83, 1))}) scale(.85)"
          opacity={ease(t, 0, 0.12) - ease(t, 0.88, 1)}>{@render spoon()}</g
        >
      {/if}
      {@render thermometer(progress)}
    {:else if step === 7}
      {@render gingerGrater(progress)}
    {:else if step === 8}
      {@render harissa(progress)}
    {:else if step === 10}
      {@render stockpot(progress)}
    {:else if step === 11}
      {@render cover(1 - ease(progress, 0.02, 0.34), soaked)}
    {:else if step === 12}
      {@render cover(ease(progress, 0.005, 0.23), 1)}
      {@render fork(progress)}
    {:else if step === 13}
      {@render transferDish()}
      {#each herbs as h (h.i)}<g transform={foodPose(h, true, herbs.length)}
          >{@render chopped()}</g
        >{/each}
      <!-- Extra harissa stays beside the pan, never mixed into the finished dish. -->
      {@const served = ease(progress, 0.72, 0.95)}
      {#if served > 0}<g
          transform="translate({70 * (1 - served)} 0)"
          opacity={served}>{@render harissaDish()}</g
        >{/if}
    {/if}
  {/if}
</g>
