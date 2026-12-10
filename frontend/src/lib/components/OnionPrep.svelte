<svelte:options namespace="svg" />

<script module lang="ts">
  /** Peeled yellow onion on the preparation board, centered at (148, 115). */
  export { onion as peeledOnion };
</script>

<script lang="ts">
  import type { Snippet } from "svelte";
  import ChefKnife from "./ChefKnife.svelte";
  import { board, ease, mix, onionDie, part } from "./ZucchiniKitchen.svelte";

  let {
    action,
    progress,
    drawScores = false,
    boardProps,
    surface = board,
  }: {
    action: "peel" | "dice";
    progress: number;
    drawScores?: boolean;
    boardProps?: Snippet;
    surface?: Snippet;
  } = $props();
  const id = $props.id();
  const active = $derived(Math.min(2, Math.floor(progress * 3)));
  const pass = $derived(progress * 3 - active);

  const diceSites = [119, 132, 146, 159, 173, 184];
  const chops = $derived(part(progress, 0.34, 1) * diceSites.length);
  const chop = $derived(Math.min(diceSites.length - 1, Math.floor(chops)));
  const chopPhase = $derived(chops - chop);
  const chopped = $derived(chop + Number(chopPhase >= 0.5));
  const chopDown = $derived(
    ease(chopPhase, 0, 0.5) - ease(chopPhase, 0.55, 0.82),
  );
</script>

{#snippet onion()}
  <path
    d="M109 131 C105 115 114 101 129 94 Q141 87 143 78 L148 82 L152 77 Q152 88 165 94 C186 104 191 124 181 137 Q171 147 151 146 Q120 149 109 131Z"
    fill="#f0e6ba"
  />
  <path
    d="M141 94 Q120 114 127 136 M149 94 Q137 117 142 139 M156 94 Q170 117 163 140 M145 145 l-3 4 m7 -4 -1 5 m6 -6 4 4"
    fill="none"
    stroke="#c1b282"
    stroke-width="1.7"
  />
{/snippet}

{#if action === "peel"}
  {@render board()}
  {@render onion()}
  {#each [0, 1, 2] as i (i)}
    {@const peel = ease(progress * 3 - i, 0.12, 0.86)}
    <g
      transform="translate({(104 - 15 * i) * peel} {(32 + 4 * i) *
        peel}) rotate({(56 - 17 * i) * peel} 148 115)"
    >
      <g
        transform="translate(0 114) scale(1 {1 -
          0.71 * peel}) translate(0 -114)"
      >
        <path
          d={[
            "M143 81 Q141 90 128 95 Q96 114 112 138 Q122 148 137 145 Q118 120 143 81Z",
            "M143 80 Q126 100 126 116 Q122 139 137 146 Q151 150 161 144 Q170 121 151 81Z",
            "M151 80 Q151 91 167 96 Q194 113 182 137 Q174 147 158 145 Q169 119 151 80Z",
          ][i]}
          fill={["#ae7143", "#ce9257", "#ae7348"][i]}
        />
        <path
          d={[
            "M121 105 Q111 120 120 134",
            "M141 95 Q131 118 139 136",
            "M168 103 Q181 118 173 132",
          ][i]}
          fill="none"
          stroke="#e6b878"
        />
      </g>
    </g>
  {/each}
  <g
    transform="translate({119 +
      17 * active +
      47 * ease(pass, 0.12, 0.78) +
      16 * ease(progress, 0.88, 1)} {100 +
      32 * ease(pass, 0.12, 0.78)}) rotate(-18) scale(.7)"
  >
    <ChefKnife transform="translate(48 22)" />
  </g>
{:else}
  {@render surface()}
  {@render boardProps?.()}
  {#if chopped < diceSites.length}
    <clipPath id="{id}-bulb"
      ><rect
        x={diceSites[chopped - 1] ?? 100}
        y="72"
        width="94"
        height="80"
      /></clipPath
    >
    <g clip-path="url(#{id}-bulb)">
      {@render onion()}
      {#each [108, 118, 128] as y, i (y)}
        <path
          d={drawScores
            ? `M117 ${y} Q150 ${y + 8} 181 ${y}`
            : `M181 ${y} Q150 ${y + 8} 117 ${y}`}
          fill="none"
          stroke="#a99b72"
          stroke-width="1.6"
          pathLength="1"
          stroke-dasharray="{ease((progress * 3) / 0.34 - i, 0.08, 0.8)} 2"
        />
      {/each}
    </g>
  {/if}
  {#each diceSites as site, i (site)}
    {#if i < chopped}
      {@const split = ease(chops - i, 0.5, 0.89)}
      {#each [0, 1, 2, 3, 4, 5] as bit (bit)}
        <g
          transform="translate({site -
            8 +
            (bit % 2) * 5 -
            split * (7 + (bit % 2) * 2)} {123 +
            Math.floor(bit / 2) * 8 +
            split * (bit % 2 ? 7 : -2)}) rotate({split * (bit % 2 ? 21 : -14)})"
        >
          {@render onionDie()}
        </g>
      {/each}
    {/if}
  {/each}
  {#if progress < 0.34}
    {@const n = Math.min(2, Math.floor((progress / 0.34) * 3))}
    {@const f = (progress / 0.34) * 3 - n}
    {@const sweep = ease(f, 0.08, 0.8) - ease(f, 0.8, 1)}
    <g
      transform="translate({drawScores
        ? 117 + 64 * sweep
        : 189 - 50 * sweep} {107 +
        n * 10 -
        (drawScores ? 8 * Math.sin(ease(f, 0.8, 1) * Math.PI) : 0)})"
    >
      <ChefKnife
        transform={drawScores
          ? "scale(.72) translate(-23 2)"
          : "scale(.72) translate(48 22)"}
      />
    </g>
  {:else}
    <g
      transform="translate({mix(
        diceSites[chop],
        diceSites[Math.min(chop + 1, 5)],
        ease(chopPhase, 0.82, 1),
      )} {96 + 37 * chopDown})"
    >
      <ChefKnife
        transform="translate(0 12) rotate(-35) scale(.72) translate(48 22)"
      />
    </g>
  {/if}
{/if}
