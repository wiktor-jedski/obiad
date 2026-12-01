<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { basilBit } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { bite as leaf } from './SamlarKariKhmerRedCurryFood.svelte';

  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const groups=[
    {herb:false,x:104,rows:[102,126,150],edges:[-17,-8,-1,6,16]},
    {herb:true,x:197,rows:[104,141],edges:[-28,-17,-8,1,11,26]}
  ];
  const times=$derived([3*part(p,.035,.43),4*part(p,.55,.95)]);
  function knifeX(edges:number[],t:number) {
    const n=Math.min(edges.length-3,Math.floor(t));
    return mix(edges[n+1],edges[Math.min(n+2,edges.length-2)],ease(t-n,.69,1));
  }
</script>

{@render board()}
{#each groups as g,j (g.x)}
  {@const t=times[j]}
  {@const last=g.edges.length-2}
  {@const done=Math.min(last,Math.floor(t+.50))}
  <g transform="translate({g.x} 0)">
    {#if done<last}
      <clipPath id="{id}-remain-{j}"><rect x={g.edges[done]} y="74" width={32-g.edges[done]} height="94" /></clipPath>
      <g clip-path="url(#{id}-remain-{j})">
        {#each g.rows as y,i (y)}
          <g transform="translate(0 {y})">
            {#if g.herb}
              {#each [-1,0,1] as offset (offset)}
                <g transform="translate(0 {8*offset}) rotate({27+offset*13}) scale(1.43 1.08)">{@render leaf('basil',offset+1,0)}</g>
              {/each}
            {:else}<g transform="rotate({65+i*3}) scale(.78)">{@render garlic()}</g>{/if}
          </g>
        {/each}
      </g>
    {/if}
    {#each g.edges.slice(0,-1) as left,col (left)}
      {#if col<done || done===last}
        {@const scatter=ease(t,Math.min(col,last-1)+.50,Math.min(col,last-1)+.86)}
        {@const center=(left+g.edges[col+1])/2+(col-(last+1)/2)*3*scatter}
        {#each g.rows as y,row (y)}
          {#each (g.herb?[-1,0,1]:[-1,1]) as offset (offset)}
            {@const k=col+row+offset+2}
            <g transform="translate({center+offset*((k%3)*1.7+.6)} {y+offset*(g.herb?7:4)+((col+row)%3-1)*1.7}) rotate({(k%4)*19-24}) scale({g.herb?1.04:1.26})">
              {#if g.herb}{@render basilBit(k)}{:else}{@render cutPiece('garlic',k)}{/if}
            </g>
          {/each}
        {/each}
      {/if}
    {/each}
  </g>
{/each}
{#snippet choppingKnife()}
  {@const j=Number(p>=.55)}
  {@const t=times[j]}
  {@const f=t-Math.min(groups[j].edges.length-3,Math.floor(t))}
  {@const down=ease(f,.04,.5)-ease(f,.55,.69)}
  {@const travel=ease(p,.43,.55)}
  {@const x=j?groups[1].x+knifeX(groups[1].edges,t):mix(groups[0].x+knifeX(groups[0].edges,t),groups[1].x+groups[1].edges[1],travel)}
  <ChefKnife transform="translate({x-3} {mix(94+12*travel,164,down)-6*Math.sin(Math.PI*travel)}) rotate({mix(-29-11*travel,-104,down)}) scale(1.02) translate(48 22)" />
{/snippet}
<g opacity={1-ease(p,.95,1)}>{@render choppingKnife()}</g>
