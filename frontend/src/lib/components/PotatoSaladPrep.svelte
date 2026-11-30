<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";
  import { half, mint, whole } from "./PotatoSaladFood.svelte";
  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const tubers = [
    [77, 124],
    [133, 132],
    [189, 121],
    [245, 132],
  ];
  const scallionCuts = [115, 125, 135, 145, 155, 165, 175, 185, 195];
  const mintCuts = [122, 130, 138, 146, 154, 162, 170, 178, 186];
  const herbLeaves = [
    [130, 118, -19],
    [148, 132, 11],
    [167, 121, -8],
    [183, 129, 20],
    [145, 117, 6],
    [162, 133, -16],
  ];
  const sites = $derived(step === 4 ? scallionCuts : mintCuts);
  const count = $derived(step === 6 ? tubers.length : sites.length);
  const time = $derived(part(progress, 0.05, 0.95) * count);
  const stroke = $derived(Math.min(count - 1, Math.floor(time)));
  const phase = $derived(time - stroke);
  const completed = $derived(Math.min(count, Math.floor(time + 0.48)));
  const down = $derived(ease(phase, 0.12, 0.52) - ease(phase, 0.58, 0.85));
  const move = $derived(ease(phase, 0.81, 1));
  const x = $derived(
    step === 6
      ? mix(tubers[stroke][0], tubers[Math.min(count - 1, stroke + 1)][0], move)
      : mix(sites[stroke], sites[Math.min(count - 1, stroke + 1)], move),
  );
  const y = $derived(
    step === 6
      ? mix(tubers[stroke][1], tubers[Math.min(count - 1, stroke + 1)][1], move)
      : 126,
  );
  function split(i: number) {
    return ease(time, i + 0.52, i + 0.85);
  }
</script>

{#snippet scallions()}
  {#each [112, 120, 128, 136] as y, i (y)}
    <g transform="translate(0 {y})" stroke-width="1.3">
      <path
        d="M104 0 Q103 -4 112 -5 C126 -7 135 -2 150 -3 L192 -4 L204 -1 L190 2 L145 3 Q130 2 116 5 Q105 5 104 0Z"
        fill={`url(#${id}-stalk)`}
        stroke="#63814c"
      />
      <path
        d="M144 -1 Q168 -2 184 -4 L203 -6 Q195 -2 178 1 L147 2"
        fill="#719749"
        stroke="#557c46"
      />
      <path d="M109 -1 q5 -2 12 -1" fill="none" stroke="#f8edc9" />
    </g>
  {/each}
{/snippet}

{#snippet herb(i: number)}
  {@const leaf = herbLeaves[i]}
  <g transform="translate({leaf[0]} {leaf[1]}) rotate({leaf[2]})"
    >{@render mint()}</g
  >
{/snippet}

{@render board()}
{#if step === 6}
  {#each tubers as p, i (p)}
    <g transform="translate({p[0]} {p[1]})">
      {#if i >= completed}
        {@render whole()}
      {:else}
        {@const s = split(i)}
        <g transform="translate({-7 * s} 0) rotate({-14 * s})"
          >{@render half(s, 0)}</g
        >
        <g transform="translate({7 * s} {s}) rotate({18 * s}) scale(-1 1)"
          >{@render half(s, 0)}</g
        >
      {/if}
    </g>
  {/each}
{:else}
  <defs>
    <linearGradient
      id={`${id}-stalk`}
      gradientUnits="userSpaceOnUse"
      x1="109"
      x2="193"
      ><stop stop-color="#f3eaca" /><stop
        offset=".39"
        stop-color="#c4d28a"
      /><stop offset=".72" stop-color="#8bad60" /><stop
        offset="1"
        stop-color="#5e884d"
      /></linearGradient
    >
    <clipPath id={`${id}-uncut`}
      ><rect
        x={sites[completed - 1] ?? 90}
        y="90"
        width="145"
        height="68"
      /></clipPath
    >
  </defs>
  {#if completed < count}
    <g clip-path={`url(#${id}-uncut)`}>
      {#if step === 4}{@render scallions()}{:else}
        {#each herbLeaves as leaf, i (leaf)}{@render herb(i)}{/each}
      {/if}
    </g>
  {/if}
  {#each [...sites, 215] as end, i (end)}
    {#if i < completed || (i === count && completed === count)}
      {@const start = sites[i - 1] ?? 91}
      {@const s = split(Math.min(i, count - 1))}
      {@const dx =
        i === count ? 3 * s : -3.8 * (Math.max(0, completed - i - 1) + s)}
      <defs
        ><clipPath id={`${id}-piece-${i}`}
          ><rect x={start} y="88" width={end - start} height="70" /></clipPath
        ></defs
      >
      {#if step === 4}
        <g transform="translate({dx} {(i % 2) * 1.6 * s})">
          <g clip-path={`url(#${id}-piece-${i})`}>{@render scallions()}</g>
          {#each [112, 120, 128, 136] as row (row)}
            {@const cut = i === count ? start : end}
            <ellipse
              cx={cut}
              cy={row}
              rx={2.2 * s}
              ry={i < 2 ? 4.1 : 3.2}
              fill={i < 3 ? "#e1e4b7" : "#9dbe77"}
              stroke="#607e4e"
              stroke-width="1.3"
            />
            <ellipse
              cx={cut}
              cy={row}
              rx={1.2 * s}
              ry={i < 2 ? 2 : 1.55}
              fill="#718d58"
              stroke="none"
            />
          {/each}
        </g>
      {:else}
        {#each herbLeaves as leaf, j (leaf)}
          <g
            transform="translate({dx + ((j % 3) - 1) * 2.1 * s} {((j % 3) - 1) *
              5 *
              s}) rotate({(((j + i) % 3) - 1) * 12 * s} {(start + end) /
              2} {leaf[1]})"
          >
            <g clip-path={`url(#${id}-piece-${i})`}>{@render herb(j)}</g>
          </g>
        {/each}
      {/if}
    {/if}
  {/each}
{/if}
<ChefKnife
  transform="translate({x + 3} {y +
    5 -
    40 * (1 - down)}) rotate(-103) scale(.74)"
/>
