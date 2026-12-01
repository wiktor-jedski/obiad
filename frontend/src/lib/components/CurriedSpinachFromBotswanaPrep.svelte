<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { chunk, tomato } from './RatatouilleFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { progress }: { progress: number } = $props();
  const id = $props.id();
  const tomatoes = [[106, 92], [91, 150]];
  const xs = [-45, -20, 0, 20, 45], ys = [-34, -8, 8, 34];
  const bunch = [[-22,-7,-26],[-4,-13,28],[19,-10,-14],[24,5,39],[-18,9,38],[1,11,-22],[0,-3,8]];
  const babyLeaves = [[-12,-1,-15],[0,-4,40],[12,-2,2],[-3,1,-29],[6,2,61]];
  const edges = [-54, -25, -7, 12, 31, 54];
  const t = $derived(part(progress, .49, .99));
  const along = $derived(part(t, .045, .28));
  const across = $derived(4 * part(t, .35, .91));
  const cuts = $derived(Math.min(4, Math.floor(across + .5)));
</script>

{#snippet chopTomato(p: number, active: boolean)}
  {@const strips = 2 * part(p,.02,.4)}
  {@const n = Math.min(2,Math.floor(strips+.5))}
  {@const chops = 3 * part(p,.44,.95)}
  {@const pieces = Math.min(3,Math.floor(chops+.5))}
  {#each [0,1,2] as row (row)}
    {#if row <= n}
      {@const bottom = row < n ? ys[row+1] : ys[3]}
      {@const dy = row === 0 ? -3*ease(strips,.5,.9) : row === 2 ? 3*ease(strips,1.5,1.9) : 0}
      <g transform="translate(0 {dy})">
        {#if pieces < 3}
          <svg x={xs[pieces]} y={ys[row]} width={45-xs[pieces]} height={bottom-ys[row]} viewBox="{xs[pieces]} {ys[row]} {45-xs[pieces]} {bottom-ys[row]}">
            <g transform="scale(1.38 1.16)">{@render tomato(0)}</g>
          </svg>
        {/if}
        {#each [0,1,2,3] as col (col)}
          {#if col < pieces || pieces === 3}
            {@const split = ease(chops,Math.min(col,2)+.5,Math.min(col,2)+.94)}
            {@const x = (xs[col]+xs[col+1])/2 + (col-1.5)*4*split}
            {@const y = (ys[row]+ys[row+1])/2 + ((row-1)*3+(col%2)*2)*split}
            <g transform="translate({x} {y}) rotate({(row-col)*7*split})">{@render chunk('tomato')}</g>
          {/if}
        {/each}
      </g>
    {/if}
  {/each}
  {#if active && p < .99}
    {@const cross = p >= .42}
    {@const cuts = cross ? chops : strips}
    {@const last = cross ? 2 : 1}
    {@const i = Math.min(last,Math.floor(cuts))}
    {@const f = cuts-i}
    {@const bounds = cross ? xs : ys}
    {@const at = mix(bounds[i+1],bounds[Math.min(last,i+1)+1],ease(f,.81,1))}
    {@const lift = 20*(1-ease(f,.04,.5)+ease(f,.55,.81))}
    <g opacity={1-ease(p,.95,.99)}>
      <ChefKnife transform={cross
        ? `translate(${at} ${34-lift}) rotate(-105.5) scale(.91) translate(48 22)`
        : `translate(-44 ${at-lift}) rotate(-15.5) scale(1.11) translate(48 22)`} />
    </g>
  {/if}
{/snippet}

<g transform="translate(0 -38) scale(1 1.28)">{@render board()}</g>
{#each tomatoes as xy, i (xy)}
  {@const clock = 2 * part(progress, .01, .49)}
  <g transform="translate({xy[0]} {xy[1]}) scale(.78)">
    {@render chopTomato(part(clock-i),clock >= i && clock < i+1)}
  </g>
{/each}

<!-- The small baby leaves stay whole in their own dish, away from the blade. -->
<g transform="translate(244 41)">
  <g transform="scale(.39 .31)">{@render bowl()}</g>
  {#each babyLeaves as leaf (leaf)}
    <g transform="translate({leaf[0]} {leaf[1]-1}) rotate({leaf[2]}) scale(.44)">{@render spinach(0)}</g>
  {/each}
</g>

<g transform="translate(209 122)">
  <defs>
    <g id="{id}-bunch">
      {#each bunch as leaf (leaf)}
        <g transform="translate({leaf[0]} {leaf[1]}) rotate({leaf[2]}) scale(1.23 1.04)">{@render spinach(0)}</g>
      {/each}
    </g>
  </defs>
  {#if along < .5}
    <use href="#{id}-bunch" />
  {:else}
    {#each [-1, 1] as side (side)}
      {@const y = side < 0 ? -43 : 0}
      <g transform="translate(0 {side*3.1*ease(along,.5,.88)})">
        {#if cuts < 4}
          <clipPath id="{id}-uncut-{side}"><rect x={edges[cuts]} {y} width={54-edges[cuts]} height="43" /></clipPath>
          <use href="#{id}-bunch" clip-path="url(#{id}-uncut-{side})" />
        {/if}
        {#each edges.slice(0,-1) as left, col (left)}
          {#if col < cuts || cuts === 4}
            {@const split = ease(across - Math.min(col,3), .5, .88)}
            {@const dx = (col === 4 ? 4 : -4.5*(4-col)) * split}
            <clipPath id="{id}-piece-{side}-{col}"><rect x={left} {y} width={edges[col+1]-left} height="43" /></clipPath>
            <g transform="translate({dx} {side*(col%2)*3*split}) rotate({side*(col%2 ? 12 : -9)*split} {(left+edges[col+1])/2} {side*12})">
              <use href="#{id}-bunch" clip-path="url(#{id}-piece-{side}-{col})" />
            </g>
          {/if}
        {/each}
      </g>
    {/each}
  {/if}
  {#if t > 0 && t < .32}
    {@const down = ease(along,.03,.5) - ease(along,.56,.91)}
    <g opacity={ease(t,0,.04)-ease(t,.28,.32)}><ChefKnife transform="translate(-48 {-23*(1-down)}) rotate(-15.5) scale(1.22) translate(48 22)" /></g>
  {:else if t >= .32 && t < .99}
    {@const i = Math.min(3, Math.floor(across))}
    {@const f = across-i}
    {@const down = ease(f,.04,.5)-ease(f,.55,.81)}
    {@const x = mix(edges[i+1],edges[Math.min(4,i+2)],ease(f,.81,1))}
    <g opacity={ease(t,.32,.35)-ease(t,.91,.99)}><ChefKnife transform="translate({x} {34-25*(1-down)}) rotate(-105.5) scale(.92) translate(48 22)" /></g>
  {/if}
</g>
