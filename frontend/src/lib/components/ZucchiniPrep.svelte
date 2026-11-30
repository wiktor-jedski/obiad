<svelte:options namespace="svg" />

<script lang="ts">
  import BoxGrater from "./BoxGrater.svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import OnionPrep from "./OnionPrep.svelte";
  import {
    board,
    bowl,
    ease,
    mix,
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
  <BoxGrater />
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
{:else}
  <OnionPrep action={step === 9 ? "peel" : "dice"} {progress} />
{/if}
