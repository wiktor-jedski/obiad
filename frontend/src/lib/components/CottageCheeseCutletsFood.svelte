<svelte:options namespace="svg" />

<script module lang="ts">
  import { curd } from './PierogiFood.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  export { flake, mixture, cutlet };

  const crumbs = Array.from({ length: 49 }, (_, i) => {
    const r = Math.sqrt((i + .4) / 49), a = i * 2.4;
    return { i, x: 82 * r * Math.cos(a), y: 13 * r * Math.sin(a) - 7 * (1-r*r) };
  });
  const crust = [[-18,-1,18],[-13,4,-21],[-9,-5,6],[-3,1,16],[3,-7,-7],[6,5,-12],[12,-2,21],[18,1,-9]];
</script>

{#snippet flake()}
  <path d="M-4 0 Q-3 -2.4 1 -2 Q4 -2 4 .3 Q2 2.8 -2 2 Q-4 1.8 -4 0Z" fill="#dfc18d" stroke="#b4996a" stroke-width=".65" />
  <path d="M-1.9 .6 l3.6 -1.2" fill="none" stroke="#f7e6bd" stroke-width=".8" />
{/snippet}

{#snippet mixture()}
  <path d="M-87 1 Q-88 -4 -80 -6 Q-78 -12 -62 -12 Q-50 -19 -33 -16 Q-21 -23 -6 -18 Q6 -23 20 -18 Q40 -21 54 -14 Q74 -15 76 -8 Q92 -5 87 2 Q85 11 57 13 Q31 20 -3 16 Q-30 20 -51 14 Q-79 13 -87 1Z" fill="#e6c797" stroke="#b39263" stroke-width="1.7" />
  {#each crumbs as c (c.i)}
    <g transform="translate({c.x} {c.y}) rotate({(c.i * 33) % 70 - 35})">
      {#if c.i % 5 === 0}{@render ring(c.i)}
      {:else if c.i % 3 === 0}<g transform="scale(.7 .66)">{@render curd()}</g>
      {:else}{@render flake()}{/if}
    </g>
  {/each}
{/snippet}

{#snippet cutlet(toasted: boolean, bottom: number)}
  <path d="M-25 -1 Q-25 -9 -12 -11 Q0 -15 12 -11 Q26 -9 26 -1 L25 4 Q22 11 11 12 Q0 16 -14 11 Q-24 9 -25 4Z" fill={toasted ? '#bc8643' : '#cbb68b'} stroke="#927448" stroke-width="1.6" />
  <path d="M-24 3 Q-19 10 -7 11 Q6 15 18 8 L24 4 Q19 12 7 13 Q-15 17 -24 7Z" fill="#a6632d" opacity={bottom} stroke="none" />
  <path d="M-25 -2 Q-26 -7 -19 -9 Q-13 -13 -6 -12 Q1 -15 8 -12 Q19 -13 22 -7 Q28 -5 25 1 Q23 8 15 8 Q7 13 -4 10 Q-15 12 -19 6 Q-25 5 -25 -2Z" fill={toasted ? '#dcaa60' : '#ead1a2'} stroke={toasted ? '#9a652e' : '#b59666'} stroke-width="1.3" />
  {#each crust as spot, i (spot)}
    <g transform="translate({spot[0]} {spot[1]}) rotate({spot[2]})">
      {#if toasted}
        <path d="M-4 0 q0 -2 3 -2 q2 -2 4 0 q3 2 0 3 l-5 .3Z" fill={i % 3 === 0 ? '#ac702f' : '#c38a43'} stroke="none" />
      {:else if i % 3 === 0}<g transform="scale(.48 .45)">{@render curd()}</g>
      {:else}<g transform="scale(.73)">{@render flake()}</g>{/if}
    </g>
  {/each}
  <path d="M-16 -5 q2 -1 3 0 M3 2 l3 -1.5 M15 5 q2 .1 3 -1.4" fill="none" stroke={toasted ? '#728048' : '#719052'} stroke-width="1.8" />
{/snippet}
