<svelte:options namespace="svg" />

<script lang="ts">
  let { progress }: { progress: number } = $props();
  // Board position followed by the landing spot on the butter, in pouring order.
  const pieces = [
    [-21, -4, 169, 120],
    [-29, -11, 157, 108],
    [-38, -3, 147, 127],
    [-51, -9, 189, 111],
    [-61, -3, 135, 115],
    [-66, -13, 171, 129],
    [-75, -6, 184, 122],
    [-87, -8, 119, 125],
  ];
  const drops = [0, 1, 2];

  function unit(start: number, end: number) {
    return Math.max(0, Math.min(1, (progress - start) / (end - start)));
  }
  function ease(start: number, end: number) {
    const t = unit(start, end);
    return t * t * (3 - 2 * t);
  }

  const tilt = $derived(3 + 27 * ease(0.01, 0.22));
  const angle = $derived((tilt * Math.PI) / 180);
  const reach = $derived(ease(0.42, 0.57));
  const squeeze = $derived(Math.sin(Math.PI * unit(0.55, 0.87)));
</script>

<!-- Shallow plate and a softened slab with a rounded edge and spatula marks. -->
<ellipse cx="158" cy="146" rx="105" ry="33" fill="#96aaa5" />
<ellipse cx="158" cy="142" rx="105" ry="32" fill="#e4e8db" />
<ellipse cx="158" cy="141" rx="87" ry="24" fill="#cbd8cb" stroke="#9baea0" stroke-width="1.5" />
<path d="M90 125 Q93 116 117 103 L217 105 Q227 108 225 116 L223 134 Q223 140 214 145 L193 157 Q187 160 176 159 L100 154 Q91 153 90 147Z" fill="#eac468" />
<path d="M91 125 Q92 121 99 116 L118 102 Q122 99 132 99 L210 101 Q232 102 223 113 L201 132 Q195 137 183 137 L103 133 Q90 133 91 125Z" fill="#ffea9e" />
<path d="M106 126 q9 -8 23 -12 M155 106 q18 -1 32 2 M177 131 q13 1 18 -3" fill="none" stroke="#fff6c0" stroke-width="2.6" />

<!-- The ingredients slide to the tipped edge before falling onto the slab. -->
<g transform="translate({132 - 165 * ease(0.53, 0.71)} 73) rotate({tilt})">
  <path d="M-106 -4 l16 -17 84 3 q6 0 7 6 l1 11 -17 7 -87 -6Z" fill="#b58158" />
  <path d="M-106 -8 l16 -17 84 3 q8 0 7 6 l-15 17 -85 -5 q-9 0 -7 -4Z" fill="#dfb282" />
  <path d="M-90 -10 l19 1 M-35 -17 l20 1" fill="none" stroke="#bb8c61" stroke-width="1.5" />
</g>
{#each pieces as [x, y, endX, endY], i (endX)}
  {@const start = 0.05 + 0.033 * i}
  {@const slide = 1 - ease(start, start + 0.12)}
  {@const fall = unit(start + 0.12, start + 0.25)}
  {@const px = 132 + slide * (x * Math.cos(angle) - y * Math.sin(angle)) + (endX - 132) * fall}
  {@const py = 73 + slide * (x * Math.sin(angle) + y * Math.cos(angle)) + (endY - 73) * fall * fall}
  <g transform="translate({px} {py}) rotate({tilt + i * 27 + 90 * fall})">
    {#if i % 2 === 0}
      <path d="M-5 -2 q2 -3 8 -1 l1 3 q-3 3 -8 2Z" fill="#d75a43" stroke="#933a30" stroke-width="1.2" />
      <path d="M-2 0 l3 -1" stroke="#ffe0a6" stroke-width="1.4" />
    {:else}
      <path d="M-5 2 l1 -4 3 1 2 -4 2 3 3 -1 q-1 6 -9 6Z" fill="#7fa25c" stroke="#3e6443" stroke-width="1.25" />
    {/if}
  </g>
{/each}

<!-- A cut lime compresses above the butter. Each drop leaves a glint on contact. -->
<g transform="translate({236 - 44 * reach + 158 * ease(0.87, 1)} {41 + 16 * reach}) rotate(-14) scale({1 - 0.21 * squeeze} {1 + 0.07 * squeeze})">
  <path d="M-24 -9 Q-24 16 3 23 Q23 19 26 -7Z" fill="#63944d" stroke="#3e6443" />
  <path d="M-24 -9 Q-4 -18 26 -7 Q21 13 3 17 Q-16 14 -24 -9Z" fill="#cbdc81" stroke="#849e54" />
  <path d="M-3 -8 l-12 5 m13 -4 -6 15 m8 -14 3 17 M2 -7 l12 11 M3 -8 l17 2" fill="none" stroke="#f3f1bd" stroke-width="2" />
</g>
{#each drops as i (i)}
  {@const t = unit(0.57 + i * 0.09, 0.69 + i * 0.09)}
  {@const x = 190 + (i - 1) * 8 * t}
  {@const y = 77 + (35 + i * 3) * t * t}
  {#if t > 0 && t < 1}
    <path transform="translate({x} {y})" d="M0 -6 Q5 0 3 3 Q0 6 -3 3 Q-4 0 0 -6Z" fill="#e3efb9" stroke="#8caa72" stroke-width="1.2" />
  {:else if t === 1}
    <ellipse cx={x} cy={y} rx="5" ry="1.8" fill="#fff4c5" stroke="#c5b771" stroke-width="0.9" />
  {/if}
{/each}
