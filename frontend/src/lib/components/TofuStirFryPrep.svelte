<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import PotatoSaladPrep from "./PotatoSaladPrep.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";
  import { floret, pakChoi, chilli } from "./TofuStirFryFood.svelte";
  import { garlic } from "./FalafelPitaFood.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const branches = [
    { x: 116, y: 107, a: -58, tx: 65, ty: 118 },
    { x: 126, y: 99, a: -30, tx: 80, ty: 142 },
    { x: 140, y: 96, a: -6, tx: 107, ty: 135 },
    { x: 154, y: 100, a: 18, tx: 174, ty: 140 },
    { x: 167, y: 108, a: 47, tx: 202, ty: 136 },
    { x: 170, y: 121, a: 65, tx: 233, ty: 126 },
  ];
  const garlicSites = [140, 146, 152, 158, 164, 170];
  const chilliSites = [
    119, 126, 133, 140, 147, 154, 161, 168, 175, 182, 189, 196, 203,
  ];
  const sites = $derived(step === 2 ? garlicSites : chilliSites);
  const start = $derived(step === 3 ? 0.54 : 0.04);
  const clock = $derived(part(progress, start, 0.97) * sites.length);
  const cut = $derived(Math.min(sites.length - 1, Math.floor(clock)));
  const sub = $derived(clock - cut);
  const done = $derived(Math.min(sites.length, Math.floor(clock + 0.48)));
  const split = $derived(ease(progress, 0.16, 0.29));
  const scrape = $derived(ease(progress, 0.31, 0.49));
  const bulbCuts = [0, -1, 1];
  const seeds = [
    [-32, -4],
    [-25, -3],
    [-17, -1],
    [-10, 1],
    [0, 2],
    [8, 3],
    [17, 3],
  ];
</script>

{#snippet parallelFood()}
  {#if step === 2}
    {#each [93, 107, 121, 135] as y, i (y)}
      <g
        transform="translate({151 + (i % 2) * 2} {y}) rotate(76) scale(.98 .99)"
        >{@render garlic()}</g
      >
    {/each}
  {:else}
    {#each [-1, 1] as side (side)}
      <g
        transform="translate(161 {120 + side * 10 * split})"
        clip-path={`url(#${id}-chilli-${side})`}
      >
        {@render chilli(split > 0)}
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet sliced()}
  <defs>
    <clipPath id={`${id}-uncut`}
      ><rect
        x={sites[done - 1] ?? 60}
        y="77"
        width="205"
        height="84"
      /></clipPath
    >
    <clipPath id={`${id}-chilli--1`}
      ><path d="M-67 -40H56 V-7 Q26 7 4 3 Q-17 1 -42 -8 L-62 -14Z" /></clipPath
    >
    <clipPath id={`${id}-chilli-1`}
      ><path d="M-67 30H56 V-7 Q26 7 4 3 Q-17 1 -42 -8 L-62 -14Z" /></clipPath
    >
  </defs>
  {#if done < sites.length}<g clip-path={`url(#${id}-uncut)`}
      >{@render parallelFood()}</g
    >{/if}
  {#each [...sites, 234] as edge, i (edge)}
    {#if i < done || (done === sites.length && i === done)}
      {@const prev = sites[i - 1] ?? 62}
      {@const slide = ease(
        clock,
        Math.min(i, sites.length - 1) + 0.52,
        Math.min(i, sites.length - 1) + 0.87,
      )}
      <defs
        ><clipPath id={`${id}-slice-${i}`}
          ><rect x={prev} y="76" width={edge - prev} height="85" /></clipPath
        ></defs
      >
      <g
        transform="translate({i === sites.length
          ? 4 * slide
          : -(Math.max(0, done - i - 1) + slide) * (step === 3 ? 2.3 : 4)} {(i %
          2 ===
        0
          ? -1
          : 1) *
          2.1 *
          slide})"
        ><g clip-path={`url(#${id}-slice-${i})`}>{@render parallelFood()}</g></g
      >
    {/if}
  {/each}
  {#if step === 3}
    {#each seeds as [x, y], i (x)}
      {@const lift = ease(progress, 0.31 + i * 0.014, 0.405 + i * 0.014)}
      <ellipse
        cx={mix(161 + x, 79 + ((i * 3) % 11), lift)}
        cy={mix(124 + y, 88 + ((i * 5) % 9), lift) -
          9 * Math.sin(lift * Math.PI)}
        rx="2.5"
        ry="1.7"
        fill="#f2d69a"
        stroke="#b68d59"
        stroke-width=".65"
        opacity={split}
      />
    {/each}
  {/if}
  {#if progress >= start || step === 2}
    {@const x = mix(
      sites[cut],
      sites[Math.min(cut + 1, sites.length - 1)],
      ease(sub, 0.81, 1),
    )}
    {@const down = ease(sub, 0.09, 0.52) - ease(sub, 0.59, 0.81)}
    <ChefKnife
      transform={`translate(${x + 3} ${130 - 39 * (1 - down)}) rotate(-103) scale(.76)`}
    />
  {:else if step === 3}
    <!-- Draw the blade along the pepper, then scrape the loose seeds away from the open flesh. -->
    {@const opening = ease(progress, 0.025, 0.165)}
    <ChefKnife
      transform={progress < 0.28
        ? `translate(${121 + 79 * opening} ${111 + 6 * opening - 24 * ease(progress, 0.18, 0.27)}) rotate(8) scale(.67)`
        : `translate(${178 - 80 * scrape} ${121 - 28 * scrape}) rotate(-12) scale(.63)`}
    />
  {/if}
{/snippet}

{#snippet broccoli()}
  {@const t = part(progress, 0.02, 0.96) * branches.length}
  {@const n = Math.min(branches.length - 1, Math.floor(t))}
  {@const f = t - n}
  {@const toward = ease(f, 0.79, 1)}
  {@const current = branches[n]}
  {@const next = branches[Math.min(n + 1, branches.length - 1)]}
  {@const contact = (b: typeof current) => ({
    x: b.x - 12 * Math.sin((b.a * Math.PI) / 180),
    y: b.y + 12 * Math.cos((b.a * Math.PI) / 180),
  })}
  {@const at = contact(current)}
  {@const after = contact(next)}
  <g
    transform="translate({-14 * ease(progress, 0.91, 1)} {8 *
      ease(progress, 0.91, 1)})"
  >
    <path
      d="M120 144 Q128 132 126 115 Q140 110 154 116 L166 120 L158 130 L138 148Z"
      fill="#a6c379"
      stroke="#79975b"
    />
    <path
      d="M128 140 l9 -15 M138 142 l7 -15"
      stroke="#d7dea7"
      stroke-width="2"
    />
  </g>
  {#each branches as b, i (b.x + ":" + i)}
    {@const lift = ease(t, i + 0.52, i + 0.95)}
    <g
      transform="translate({mix(b.x, b.tx, lift)} {mix(b.y, b.ty, lift) -
        8 * Math.sin(lift * Math.PI)}) rotate({mix(
        b.a,
        ((i % 3) - 1) * 23,
        lift,
      )})"
    >
      {@render floret()}
    </g>
  {/each}
  {@const down = ease(f, 0.05, 0.52) - ease(f, 0.59, 0.83)}
  <ChefKnife
    transform={`translate(${mix(at.x, after.x, toward)} ${mix(at.y, after.y, toward) - 27 * (1 - down)}) rotate(-16) scale(.64)`}
  />
{/snippet}

{#snippet quarterHeads()}
  <!-- Cut through the root, open the halves, then cut each half through its own root. -->
  {@const t = part(progress, 0.025, 0.97) * 6}
  {@const current = Math.min(5, Math.floor(t))}
  {@const f = t - current}
  {#each [90, 214] as center, h (center)}
    {@const time = t - h * 3}
    {@const opened = ease(time, 0.52, 0.9)}
    {#each [-2, -1, 1, 2] as quarter (quarter)}
      {@const side = Math.sign(quarter)}
      {@const inner = Math.abs(quarter) === 1}
      {@const splitTime = side < 0 ? 1 : 2}
      {@const splitQ = ease(time, splitTime + 0.52, splitTime + 0.91)}
      {@const move = side * opened * 8 + (inner ? -1 : 1) * side * 5 * splitQ}
      <defs
        ><clipPath id={`${id}-${h}-${quarter}`}>
          {#if quarter === -2}<path d="M0 22 L-18 -62 H-55 V22Z" />
          {:else if quarter === -1}<path d="M0 22 L-18 -62 H0Z" />
          {:else if quarter === 1}<path d="M0 22 L18 -62 H0Z" />
          {:else}<path d="M0 22 L18 -62 H55 V22Z" />{/if}
        </clipPath></defs
      >
      <g
        transform="translate({center + move} 136) rotate({side * 10 * opened +
          (inner ? -1 : 1) * side * 6 * splitQ}) translate(0 -17)"
      >
        <g clip-path={`url(#${id}-${h}-${quarter})`}>{@render pakChoi()}</g>
      </g>
    {/each}
  {/each}
  {@const headX = current < 3 ? 90 : 214}
  {@const side = bulbCuts[current % 3]}
  {@const down = ease(f, 0.04, 0.52) - ease(f, 0.6, 0.87)}
  <ChefKnife
    transform={`translate(${headX + side * 14} ${134 - 33 * (1 - down)}) rotate(${68 + side * 19}) scale(.79)`}
  />
{/snippet}

<g
  stroke="#352e29"
  stroke-width="2.2"
  stroke-linejoin="round"
  stroke-linecap="round"
>
  {#if step === 4}<PotatoSaladPrep step={4} {progress} />
  {:else}
    {@render board()}
    {#if step === 1}{@render broccoli()}{:else if step === 5}{@render quarterHeads()}{:else}{@render sliced()}{/if}
  {/if}
</g>
