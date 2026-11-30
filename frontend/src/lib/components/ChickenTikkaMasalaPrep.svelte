<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import { board, part, mix, ease } from "./ZucchiniKitchen.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const pepperCuts = [91, 107, 125, 143, 161, 179, 197, 216];
  const tomatoEdges = [-48, -26, -6, 14, 33, 48];
  const rows = [0, 1];
  const beats = $derived(part(p, 0.035, 0.9) * (step === 2 ? pepperCuts.length : 6));
  const stroke = $derived(Math.min(step === 2 ? pepperCuts.length - 1 : 5, Math.floor(beats)));
  const beat = $derived(beats - stroke);
  const down = $derived(ease(beat, 0.08, 0.5) - ease(beat, 0.58, 0.84));
  const advance = $derived(ease(beat, 0.84, 1));
  const leave = $derived(ease(p, 0.9, 0.985));
  const done = $derived(Math.floor(beats + 0.5));

  function plumBlade(i: number) {
    if (i < 2) return { x: 149, y: 112 + i * 31, angle: -3, size: 1.28 };
    return { x: 149 + tomatoEdges[i - 1] + 2, y: 130, angle: -85, size: 0.96 };
  }
</script>

{#snippet pepper()}
  <path d="M88 -6 Q92 -13 104 -12 C143 -9 169 6 201 0 Q218 -3 229 -9 Q222 1 207 6 C172 19 135 2 103 6 Q89 9 86 1Z" fill="#518f3f" stroke="#345b32" stroke-width="1.7" />
  <path d="M97 -6 C128 -9 158 8 190 5" fill="none" stroke="#92b95b" stroke-width="2.6" />
  <path d="M73 -15 Q83 -18 88 -10 L96 -10 L94 -4 L89 0 L86 -5 Q82 -12 73 -11Z" fill="#6b743a" stroke="#48572d" stroke-width="1.5" />
{/snippet}

{#snippet ring(n: number)}
  <path d="M-7 0 Q-6 -7 0 -7 Q7 -7 8 -1 L7 3 Q4 9 -2 8 Q-9 7 -7 0Z M-4 0 Q-4 5 0 5 Q5 5 5 0 Q6 -4 1 -4 Q-3 -5 -4 0Z" fill="#6aa44a" fill-rule="evenodd" stroke="#385f33" stroke-width="1.3" />
  <path d="M-4 -1 Q-4 -4 1 -4 L-1 -1Z" fill="#c9d98e" stroke="none" />
  {#if n % 2 === 0}<ellipse cx="0.7" cy="1" rx="1.8" ry="1.15" fill="#eae0a6" stroke="none" />{/if}
{/snippet}

{#snippet plum()}
  <path d="M-45 0 Q-45 -12 -32 -13 C-15 -18 5 -11 17 -13 Q36 -18 43 -7 Q50 2 38 11 C25 19 8 13 -7 14 Q-44 19 -45 0Z" fill="#c64c37" stroke="#943825" stroke-width="1.8" />
  <path d="M-36 -4 Q-34 -11 -22 -10 C-10 -12 0 -5 10 -8 M16 9 Q30 13 38 4" fill="none" stroke="#f18a60" stroke-width="2.8" />
  <path d="M-33 5 Q-17 11 -9 8 M17 -7 l9 -2" fill="none" stroke="#ab3d2c" stroke-width="1.4" />
{/snippet}

{@render board()}
{#if step === 2}
  {#each rows as row (row)}
    {@const y = 114 + 23 * row}
    <g transform="translate(0 {y})">
      {#if done < pepperCuts.length}
        <clipPath id="{id}-pod-{row}"><rect x={done ? pepperCuts[done - 1] : 62} y="-24" width="185" height="50" /></clipPath>
        <g clip-path="url(#{id}-pod-{row})">{@render pepper()}</g>
      {/if}
      {#each pepperCuts as cut, i (cut)}
        {#if i < done}
          {@const split = ease(beats, i + 0.5, i + 0.86)}
          {#if i === 0}
            <!-- The discarded stems stay away from the rings destined for the pan. -->
            <clipPath id="{id}-cap-{row}"><rect x="64" y="-22" width="27" height="44" /></clipPath>
            <g transform="translate({-21 * split} {3 * split})" clip-path="url(#{id}-cap-{row})">{@render pepper()}</g>
          {:else}
            <g transform="translate({cut - 6 - 4 * split} {2 + ((i + row) % 3 - 1) * 4 * split}) rotate({-17 + (i % 3) * 12}) scale({0.91 - 0.04 * i} .84)">
              {@render ring(i)}
            </g>
            {#if i === pepperCuts.length - 1}
              <path d="M{cut + 2} -2 q9 -1 12 -5 q-3 7 -12 10Z" fill="#689948" stroke="#345b32" stroke-width="1.3" />
            {/if}
          {/if}
        {/if}
      {/each}
    </g>
  {/each}
  {#if leave < 1}
    <ChefKnife transform={`translate(${mix(pepperCuts[stroke], pepperCuts[Math.min(7, stroke + 1)], advance) + 2} ${126 - 38 * (1 - down) - 72 * leave}) rotate(-87) scale(.98)`} />
  {/if}
{:else}
  <!-- Keep the can upright with its juice while chopping the peeled fruit. -->
  <g transform="translate(63 77) rotate(-5)" stroke="#4e6766" stroke-width="1.6">
    <path d="M-19 -28 Q0 -34 19 -28 V12 Q0 20 -19 12Z" fill="#aebdb6" />
    <path d="M-19 -17 Q0 -11 19 -17 V3 Q0 11 -19 3Z" fill="#e7cb99" />
    <ellipse cy="-28" rx="19" ry="5.1" fill="#9d422e" />
    <path d="M-16 -23 Q0 -17 16 -23 M-16 9 Q0 15 16 9" fill="none" />
    <path d="M-6 -3 Q-9 -12 -1 -12 Q9 -13 8 -6 Q8 2 -1 2 Q-6 2 -6 -3Z" fill="#bd553b" stroke="#985039" stroke-width="1" />
  </g>
  {#each rows as row (row)}
    {@const halves = ease(beats, row + 0.5, row + 0.86)}
    {#each rows as half (half)}
      {#each tomatoEdges.slice(0, -1) as left, col (left)}
        {@const right = tomatoEdges[col + 1]}
        {@const freed = ease(beats, Math.min(col, 3) + 2.5, Math.min(col, 3) + 2.87)}
        {@const cut = `${id}-plum-${row}-${half}-${col}`}
        {@const sign = half * 2 - 1}
        <clipPath id={cut}><rect x={left} y={half === 0 ? -24 : 0} width={right - left} height="24" /></clipPath>
        <g transform="translate({149 + (col - 2) * freed * 8} {109 + 35 * row + sign * (1.7 * halves + (1 + col % 2) * freed)})">
          <g clip-path="url(#{cut})">
            {@render plum()}
            {#if halves > 0}<path d="M-42 0 Q-19 -2 1 0 T45 0" fill="none" stroke="#ec9b71" stroke-width={5 * halves} />{/if}
            {#if freed > 0}
              <path d="M{left + 1} -12 l1 24 M{right - 1} -12 l-1 24" stroke="#e88a60" stroke-width={2.2 * freed} />
              <ellipse cx={(left + right) / 2} cy={sign * 2.7} rx="1.6" ry=".9" fill="#f2c589" stroke="none" />
            {/if}
          </g>
        </g>
      {/each}
    {/each}
  {/each}
  {#if leave < 1}
    {@const pose = plumBlade(stroke)}
    {@const next = plumBlade(Math.min(stroke + 1, 5))}
    <ChefKnife transform={`translate(${mix(pose.x, next.x, advance)} ${mix(pose.y, next.y, advance) - 38 * (1 - down) - 70 * leave}) rotate(${mix(pose.angle, next.angle, advance)}) scale(${mix(pose.size, next.size, advance)})`} />
  {/if}
{/if}
