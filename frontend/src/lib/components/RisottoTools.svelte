<svelte:options namespace="svg" />

<script module lang="ts">
  function sites(count: number, rx: number, ry: number) {
    return Array.from({ length: count }, (_, id) => {
      const a = id * 2.399963;
      const r = Math.sqrt((id + 0.5) / count);
      return {
        id,
        x: rx * r * Math.cos(a),
        y: ry * r * Math.sin(a),
        angle: ((id * 47) % 76) - 38,
      };
    });
  }
  export { sites, portion, burner, grain };
  const sample = sites(24, 26, 7.5);
</script>

{#snippet burner(heat: boolean)}
  <ellipse rx="74" ry="8" fill="#51565b" stroke="#24282c" />
  <path d="M-65 1 Q0 12 65 1" fill="none" stroke="#96938b" stroke-width="2" />
  {#if heat}
    {#each [-47, -31, -15, 1, 17, 33, 49] as x (x)}
      <g transform="translate({x} {-2 - Math.abs(x) * 0.034})">
        <path
          d="M-5 1 q-3 -5 2 -10 l3 -6 q1 5 5 9 q3 6 -2 8Z"
          fill="#e9934c"
          stroke-width="1.4"
        />
        <path
          d="M-1 0 q-2 -3 1 -8 q1 3 3 5 l-1 3Z"
          fill="#ffe184"
          stroke="none"
        />
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet grain(toast: number, plump: number)}
  <ellipse
    rx={3.65 + plump}
    ry={1.72 + 0.54 * plump}
    fill="#fff4d6"
    fill-opacity={1 - toast * 0.41 + plump * 0.35}
    stroke="#a68b61"
    stroke-width="0.85"
  />
  {#if toast > 0}
    <path
      d="M-1.25 -0.15 q1.1 -0.6 2 -0.25"
      fill="none"
      stroke="#fff9df"
      stroke-width="1.2"
      opacity={toast}
    />
  {/if}
{/snippet}

<!-- Same plump grains travel on the spoon and spread on the plate. -->
{#snippet portion()}
  <path
    d="M-30 1 Q-30 -4 -23 -5 Q-20 -9 -12 -8 Q-5 -12 3 -10 Q13 -12 17 -7 Q25 -8 27 -3 Q34 1 27 5 Q20 9 12 8 Q4 12 -5 10 Q-14 11 -18 7 Q-29 8 -30 1Z"
    fill="#e8cfa0"
    stroke="#a78a60"
    stroke-width="1.4"
  />
  {#each sample as g (g.id)}
    <g transform="translate({g.x} {g.y}) rotate({g.angle}) scale(.76)">
      {@render grain(1, 1)}
    </g>
  {/each}
  <path
    d="M-19 0 l1.3 0.6 M7 6 l1.4 -0.3 M15 -4 l1 0.7"
    fill="none"
    stroke="#6b594b"
    stroke-width="1.1"
  />
{/snippet}
