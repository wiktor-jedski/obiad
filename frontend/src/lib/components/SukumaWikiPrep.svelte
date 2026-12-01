<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { leaf } from './RibollitaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [99, 130, 157];
  const center = 180, sx = .94, sy = .62, trimX = -68;
  const edges = Array.from({ length: 17 }, (_, i) => trimX + i * 9);
  const starts = edges.slice(0, -1);
  const lastStroke = starts.length - 2;
  // Bottom edge of the ruffled leaf at each seam, in the unscaled leaf drawing.
  const bottoms = [4, 7, 9, 10, 12, 12, 13, 13, 12, 11, 9, 8, 6, 4, 2];
  const trimHit = (y: number) => .08 + .52 * (y + 3 - 75) / 90;
  const ribbonHit = (y: number, cut: number) => .08 + .52*(y+sy*bottoms[cut]-74)/92;
  const strokes = $derived((lastStroke + 1) * part(p, .035, .945));
  const k = $derived(Math.min(lastStroke, Math.floor(strokes)));
  const f = $derived(strokes - k);
  const binOut = $derived(ease(p, .86, .98));
</script>

{@render board()}
<defs>
  {#each rows as y, i (y)}
    <g id="{id}-leaf-{i}">
      {@render leaf(i)}
      <path d="M-111 5 Q-91 2 -71 .2 L-51 -.5 Q-59 2 -70 4.7 L-106 10 Q-112 11 -111 5Z" fill="#9eae76" stroke="#687e50" stroke-width="1.5" />
      <path d="M-106 6.7 Q-90 4 -71 2.5" fill="none" stroke="#ced5a3" stroke-width="1.2" />
    </g>
  {/each}
  <clipPath id="{id}-tip"><rect x="-114" y="-32" width={114+trimX} height="58" /></clipPath>
  <clipPath id="{id}-trimmed"><rect x={trimX} y="-32" width="145" height="58" /></clipPath>
  {#each starts as left, j (left)}
    <clipPath id="{id}-ribbon-{j}"><rect x={left} y="-32" width={edges[j+1]-left} height="58" /></clipPath>
  {/each}
</defs>

{#if step === 2}
  <g transform="translate({35-80*binOut} 142) scale(.43)">{@render bowl()}</g>
  {#each rows as y, i (y)}
    {@const apart = ease(p, trimHit(y), trimHit(y)+.12)}
    {@const discard = ease(p, .62+i*.036, .78+i*.033)}
    <g transform="translate({center} {y}) scale({sx} {sy})">
      <use href="#{id}-leaf-{i}" clip-path="url(#{id}-trimmed)" />
    </g>
    <g transform="translate({mix(center-90*sx-5*apart,35-80*binOut,discard)} {mix(y,140+(i-1)*3,discard)-24*Math.sin(Math.PI*discard)}) rotate({(i-1)*9*apart+discard*(i===0?-10:14)}) scale({sx*(1-.28*discard)} {sy}) translate(90 0)">
      <use href="#{id}-leaf-{i}" clip-path="url(#{id}-tip)" />
    </g>
  {/each}
  {#if p < .78}
    {@const leave = ease(p, .61, .78)}
    <g opacity={1-leave}><ChefKnife transform={`translate(${center+sx*trimX+14*leave} ${75+90*part(p,.08,.60)-70*leave}) rotate(-105) scale(.52) translate(48 22)`} /></g>
  {/if}
{:else}
  {#each rows as y, i (y)}
    {@const count = k + Number(f >= ribbonHit(y, k))}
    {#if count <= lastStroke}
      <clipPath id="{id}-rest-{i}"><rect x={edges[count]} y="-32" width={edges.at(-1)!-edges[count]} height="58" /></clipPath>
      <g transform="translate({center} {y}) scale({sx} {sy})">
        <use href="#{id}-leaf-{i}" clip-path="url(#{id}-rest-{i})" />
      </g>
    {/if}
    {#each starts as left, j (left)}
      {@const cut = Math.min(j, lastStroke)}
      {#if cut < count}
        {@const hit = ribbonHit(y, cut)}
        {@const release = ease(strokes, cut+hit, cut+hit+.23)}
        {@const offset = (j-starts.length/2)*3.2 - 22}
        {@const tilt = ((5*j+3*i)%9-4)*3*release}
        <g transform="translate({center+offset*release} {y+((i+j)%3-1)*1.5*release}) scale({sx} {sy}) rotate({tilt} {left+4.5} 0)">
          <use href="#{id}-leaf-{i}" clip-path="url(#{id}-ribbon-{j})" />
        </g>
      {/if}
    {/each}
  {/each}
  {#if p < .987}
    {@const x = center+sx*mix(edges[k+1],edges[Math.min(k+2,lastStroke+1)],ease(f,.77,1))}
    {@const y = 74+92*(part(f,.08,.60)-ease(f,.64,.90))}
    <g opacity={1-ease(p,.945,.987)}><ChefKnife transform={`translate(${x} ${y}) rotate(-105) scale(.52) translate(48 22)`} /></g>
  {/if}
{/if}
