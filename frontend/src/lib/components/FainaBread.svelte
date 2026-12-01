<svelte:options namespace="svg" />

<script module lang="ts">
  import { ease, part } from './ZucchiniKitchen.svelte';
  export { bread, bakeTin };
  import { tin } from './RadishPieFood.svelte';
  const blisters = Array.from({length: 44}, (_, i) => {
    const a = i * 2.399963, r = Math.sqrt((i+.6)/44)*73;
    return {i, x: r*Math.cos(a), y: r*Math.sin(a), a: (i*37)%175};
  });
</script>

<!-- Circular in plan. Callers project this same surface onto the tin, board and plate. -->
{#snippet bread(bake: number)}
  <circle r="82" fill={`hsl(${43-15*bake} 66% ${72-30*bake}%)`} stroke={`hsl(${42-18*bake} 50% ${63-28*bake}%)`} stroke-width="1.7" />
  <path d="M-78 -3 Q-78 -29 -63 -46 Q-49 -64 -28 -72 Q-7 -82 16 -76 Q37 -75 53 -59 Q71 -47 76 -24 Q86 5 73 27 Q64 54 43 65 Q22 80 2 77 Q-22 81 -42 66 Q-65 54 -72 34 Q-81 17 -78 -3Z"
    fill={`hsl(${44-6*bake} ${67+10*bake}% ${76-16*bake}%)`} stroke="none" />
  <g opacity={ease(bake,.1,.97)}>
    {#each blisters as v (v.i)}
      <g transform="translate({v.x} {v.y}) rotate({v.a}) scale({.48+(v.i%5)*.24})">
        <path d="M-4 -.6 Q-2.8 -3 1 -2.5 Q4.8 -2.1 5 .4 Q3.3 2.5 -.8 1.8 Q-3.1 1.7 -4 -.6Z" fill={v.i%4===0?'#ab632f':v.i%3===0?'#eed07d':'#d99b48'} stroke="none" />
        {#if v.i%4===0}<path d="M-3 -1.2 q1.8 -1.7 4.7 -1.1" stroke="#f3d28a" stroke-width=".9" fill="none" />{/if}
      </g>
    {/each}
    <path d="M-73.2 -20 Q-67 -44 -47 -58 M23 -73 q12 3 21 9 M68 32 q-5 13 -15 21 M-35 67 q-10 -4 -16 -11" fill="none" stroke="#eca95a" stroke-width="2.3" />
  </g>
  <g opacity={1-ease(bake,0,.53)} fill="none" stroke="#fff1bb" stroke-width="2.1">
    <path d="M-56 -24 q10 -15 26 -18 M34 39 q8 -4 13 -10" />
  </g>
{/snippet}

{#snippet bakeTin(oil: number, batter: number, bake: number, heat: number)}
  <g transform="scale(1 .77)">{@render tin()}</g>
  {#if oil > 0}
    <g transform="scale({Math.sqrt(oil)} {Math.sqrt(oil)})">
      <ellipse rx="92" ry="23.5" fill="#d7be59" fill-opacity=".87" stroke="#aaa24d" stroke-width="1.15" />
      <path d="M-76 -1 q7 -9 34 -13 M33 16 q23 -1 36 -7" fill="none" stroke="#f8e796" stroke-width="2" />
      <g opacity={heat} stroke="#f8e89c" fill="none" stroke-width="1.25">
        <path d="M-63 7 q13 -4 25 -1 t26 -1 M15 -9 q12 2 21 0 t19 1" />
      </g>
    </g>
  {/if}
  {#if batter > 0}
    {@const r = Math.sqrt(batter)}
    <g transform="translate({-9*(1-r)} 0) scale({1.104*r} {.278*r})">
      {@render bread(bake)}
    </g>
    {#if heat > 0 && batter < 1}
      <g opacity={heat*(1-ease(batter,.82,1))}>
        {#each [-1,1] as side (side)}
          {#each [0,1,2,3] as i (i)}
            {@const pulse = part((batter*4+.27*i)%1)}
            <ellipse cx={-9*(1-r)+side*(77+i*3)*r} cy={(i-1.6)*4*r} rx={1.3+pulse} ry={.85+.5*pulse} fill="#fbeaae" stroke="#bc9d53" stroke-width=".7" />
          {/each}
        {/each}
      </g>
    {/if}
  {/if}
{/snippet}
