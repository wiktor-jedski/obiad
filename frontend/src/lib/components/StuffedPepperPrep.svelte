<svelte:options namespace="svg" />

<script lang="ts">
  import {
    bite,
    core,
    ease,
    pepperHalf,
    spoon,
  } from "./StuffedPepperFood.svelte";

  let {
    action,
    progress,
    id,
  }: {
    action: "halve" | "core" | "chop";
    progress: number;
    id: string;
  } = $props();

  const blade = $derived(-64 + 120 * ease(progress, 0.13, 0.57));
  const open = $derived(ease(progress, 0.57, 0.94));
  const cuts = [88, 104, 120, 138, 175, 190, 223, 239];
  const clock = $derived(progress * cuts.length);
  const index = $derived(Math.min(cuts.length - 1, Math.floor(clock)));
  const stroke = $derived(clock - index);
  const down = $derived(ease(stroke, 0.05, 0.49) - ease(stroke, 0.53, 0.86));
  const count = $derived(Math.min(cuts.length, Math.floor(clock + 0.51)));
  const knifeX = $derived(
    cuts[index] +
      ((cuts[index + 1] ?? cuts[index]) - cuts[index]) * ease(stroke, 0.86, 1),
  );
  const sections = [
    { first: 0, end: 4, x: 64, right: 141 },
    { first: 4, end: 6, x: 156, right: 196 },
    { first: 6, end: 8, x: 205, right: 246 },
  ];
</script>

{#snippet board()}
  <path
    d="M27 78 Q28 71 40 71 H273 Q284 71 286 79 L305 160 Q307 173 293 176 H26 Q12 176 14 163Z"
    fill="#a97150"
    stroke="#5e4539"
  />
  <path
    d="M27 74 Q29 67 40 67 H273 Q283 67 285 74 L304 156 Q307 168 293 169 H26 Q13 169 15 157Z"
    fill="#d7ad7e"
    stroke="#81583e"
  />
  <path
    d="M30 157 q21 -3 39 0 M216 76 q22 -2 39 0 M247 160 l25 -1"
    fill="none"
    stroke="#b38b65"
    stroke-width="1.5"
  />
  <ellipse cx="284" cy="155" rx="6" ry="3.3" fill="#895e45" stroke="none" />
{/snippet}

{#snippet skin()}
  <path
    d="M-40 -7 Q-52 -8 -58 -18 L-64 -14 Q-57 0 -41 4Z"
    fill="#68814a"
    stroke="#354b33"
  />
  <path
    d="M-43 -3 C-52 -16 -46 -30 -32 -31 Q-23 -33 -16 -27 C4 -31 22 -21 36 -21 Q51 -20 52 -9 Q55 -4 51 0 C62 13 47 24 35 23 Q26 24 20 23 Q-5 35 -22 27 C-39 36 -54 20 -47 7Z"
    fill="#548b49"
    stroke="#345b36"
  />
  <path
    d="M-39 -17 Q-33 -26 -21 -22 M-13 -22 Q-2 -23 9 -19"
    fill="none"
    stroke="#a5c47d"
    stroke-width="4"
  />
  <path
    d="M-39 2 Q-29 -7 -13 -5 Q8 -2 27 -4 Q42 -6 49 -2 M-24 23 Q-9 14 15 15"
    fill="none"
    stroke="#46753e"
    stroke-width="2.7"
  />
{/snippet}

{#snippet knife()}
  <!-- Leading tip at the origin, sharpened edge on the board. -->
  <path
    d="M0 0 Q-22 -2 -48 -2 L-48 -20 Q-18 -18 0 0Z"
    fill="#c3d0d1"
    stroke="#53646c"
  />
  <path
    d="M-44 -6 Q-20 -6 -6 -2"
    fill="none"
    stroke="#f3f7ee"
    stroke-width="2"
  />
  <path
    d="M-48 -21 L-49 -9 L-79 -11 Q-87 -11 -86 -18 Q-85 -23 -81 -23Z"
    fill="#87553b"
    stroke="#4c352d"
  />
  <g fill="#eac7a2" stroke="none"
    ><circle cx="-55" cy="-15" r="1.6" /><circle cx="-75" cy="-17" r="1.6" /></g
  >
{/snippet}

{@render board()}
{#if action === "halve"}
  <g transform="translate(156 114) scale(1.1 .99)">
    <defs>
      <clipPath id="{id}-uncut"
        ><rect
          x={blade}
          y="-38"
          width={Math.max(0, 57 - blade)}
          height="79"
        /></clipPath
      >
      <clipPath id="{id}-upper"
        ><rect x="-66" y="-38" width={blade + 66} height="38" /></clipPath
      >
      <clipPath id="{id}-lower"
        ><rect x="-66" y="0" width={blade + 66} height="40" /></clipPath
      >
    </defs>
    {#if blade < 55}
      <g clip-path="url(#{id}-uncut)">{@render skin()}</g>
    {/if}
    {#each [-1, 1] as side (side)}
      <g
        transform="translate(0 {side *
          (0.8 * ease(progress, 0.13, 0.57) + 34 * open)})"
      >
        {#if open < 1}
          <g
            transform="scale(1 {1 - open})"
            clip-path="url(#{id}-{side < 0 ? 'upper' : 'lower'})"
            >{@render skin()}</g
          >
        {/if}
        {#if open > 0}
          <g transform="scale(1 {open})">
            {@render pepperHalf(id)}{@render core()}
          </g>
        {/if}
      </g>
    {/each}
    {#if open < 1}
      <g
        transform="translate({blade} {-26 * (1 - ease(progress, 0, 0.13)) -
          67 * open}) rotate(2)"
        opacity={1 - open}
      >
        {@render knife()}
      </g>
    {/if}
  </g>
{:else if action === "core"}
  <ellipse cx="268" cy="103" rx="37" ry="24" fill="#a3bbb9" stroke="#537274" />
  <ellipse
    cx="268"
    cy="102"
    rx="30"
    ry="18"
    fill="#dae1d0"
    stroke="#829a95"
    stroke-width="1.5"
  />
  {#each [-1, 1] as side (side)}
    <g transform="translate(156 {114 + side * 34.8 * 0.99}) scale(1.1 .99)"
      >{@render pepperHalf(id)}</g
    >
  {/each}
  {#each [-1, 1] as side, i (side)}
    {@const t = Math.max(0, Math.min(1, progress * 2 - i))}
    {@const travel = ease(t, 0.35, 0.8)}
    {@const startY = 114 + side * 34.8 * 0.99}
    {@const x = 156 + (136 + 10 * i) * travel}
    {@const y =
      startY +
      (100 + 10 * i - startY) * travel -
      35 * Math.sin(Math.PI * travel)}
    {#if t > 0 && t < 1}
      <g
        transform="translate({x - 24 - 16 * (1 - ease(t, 0.02, 0.35))} {y +
          5 -
          34 * (1 - ease(t, 0.02, 0.35)) -
          33 * ease(t, 0.83, 1)}) scale(.8)"
      >
        {@render spoon()}
      </g>
    {/if}
    <g
      transform="translate({x} {y}) scale({1.1 - 0.47 * travel} {0.99 -
        0.35 * travel}) rotate({travel * (i ? 20 : -17)})">{@render core()}</g
    >
  {/each}
{:else}
  {#each sections as section, i (section.first)}
    {#if count < section.end}
      {@const edge = count <= section.first ? section.x : cuts[count - 1]}
      <defs
        ><clipPath id="{id}-aromatic-{i}"
          ><rect
            x={edge}
            y="77"
            width={section.right - edge}
            height="63"
          /></clipPath
        ></defs
      >
      <g clip-path="url(#{id}-aromatic-{i})">
        {#if i === 0}
          <path
            d="M64 138 Q64 111 88 101 L100 87 Q102 96 110 99 Q138 110 141 138 Q103 146 64 138Z"
            fill="#f1d79f"
            stroke="#a57e53"
          />
          <path
            d="M73 136 Q74 117 99 102 Q124 114 132 136 M84 136 Q86 122 99 111 Q117 125 122 136 M97 136 Q96 129 101 121"
            fill="none"
            stroke="#cbad77"
          />
        {:else}
          <g transform="translate({section.x} 137)">
            <path
              d="M0 -2 Q-2 -13 11 -18 Q24 -21 30 -34 Q45 -18 36 -6 Q23 5 0 -2Z"
              fill="#f5e6b9"
              stroke="#b39c77"
            />
            <path d="M6 -4 Q25 -10 30 -24" fill="none" stroke="#d1bb8a" />
          </g>
        {/if}
      </g>
    {/if}
    {#each cuts.slice(section.first, section.end) as x, j (x)}
      {#if count > section.first + j}
        {@const fall = ease(clock - section.first - j, 0.49, 0.85)}
        {#each [-1, 0, 1] as row (row)}
          {#each [-1, 1] as col (col)}
            <g
              transform="translate({x - 7 + col * (3 + 2 * fall)} {133 +
                row * (3 + 4 * fall) +
                col * 2 +
                fall * 4}) rotate({row * col * 19 * fall})"
            >
              {@render bite(i === 0 ? "onion" : "garlic")}
            </g>
          {/each}
        {/each}
      {/if}
    {/each}
  {/each}
  <g transform="translate({knifeX} {95 + 44 * down}) rotate(3) scale(-1 1)"
    >{@render knife()}</g
  >
{/if}
