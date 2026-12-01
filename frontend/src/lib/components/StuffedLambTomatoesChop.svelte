<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { dill } from './CabbageSoupShchiFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { juice, pulp } from './StuffedLambTomatoesFood.svelte';
  let { herbs, progress:p }: { herbs:boolean; progress:number } = $props();
  const id=$props.id();
  const fruit=[67,129,191,253], greens=[81,160,239];
  const cols=[-32,-15,-5,5,15,32], rows=[-29,-5,3,28];
  const strips=rows.slice(0,-1), bands=cols.slice(0,-1);
  const groups=$derived(herbs?greens:fruit);
  const slit=$derived(2*part(p,.035,.28));
  const cross=$derived(groups.length*4*part(p,.31,.965));
  const cutX=(n:number)=>groups[Math.floor(n/4)]+cols[1+n%4];
</script>

{@render board()}
{#if !herbs}
  <path d="M59 88 H255 L277 148 Q277 155 268 155 H49 Q41 154 44 146Z" fill="none" stroke="#c89c6e" stroke-width="2.3" />
  {@render juice(160,129,111+4*ease(p,.12,.95),12+3*ease(p,.12,.95))}
{/if}
<defs>
  {#each groups as x,i (x)}
    <g id="{id}-batch-{i}">
      {#if !herbs}<g transform="scale(1.09 1.23)">{@render pulp()}</g>
      {:else if i===0}{#each [-9,0,9] as y (y)}<g transform="translate({y*.5} {y}) rotate({y*.65}) scale(.98)">{@render dill()}</g>{/each}
      {:else if i===1}<g transform="scale(.95)">{@render sprig()}</g>
      {:else}{#each [-9,4,10] as xj,j (xj)}<g transform="translate({xj} {-7+7*j}) rotate({j*18-19}) scale(.92)">{@render mint()}</g>{/each}{/if}
    </g>
  {/each}
  {#each bands as x,c (x)}{#each strips as y,r (y)}<clipPath id="{id}-cell-{c}-{r}"><rect {x} {y} width={cols[c+1]-x} height={rows[r+1]-y}/></clipPath>{/each}{/each}
</defs>
{#each groups as x,i (x)}
  {#each strips as y,r (y)}
    {#each bands as left,c (left)}
      {@const cx=(left+cols[c+1])/2}
      {@const cy=(y+rows[r+1])/2}
      {@const pass=Math.min(r,1)+.06+.55*(282-x-cx)/244}
      {@const spread=(r-1)*3*ease(slit,pass,pass+.10)}
      {@const hit=4*i+Math.min(c,3)+.04+.57*(32+Math.min(rows[r+1],herbs?24:13)+spread)/66}
      {@const free=ease(cross,hit,hit+.17)}
      {@const dx=(c-2)*2.1+(r-1)*(c%2?3:-3)}
      {@const dy=(r-1)*4.5+((c+i)%2?3.5:-3.5)}
      {@const turn=(31*c+23*r+9*i)%72-36}
      <g transform="translate({x+dx*free} {120+spread+dy*free}) rotate({turn*free} {cx} {cy})"><use href="#{id}-batch-{i}" clip-path="url(#{id}-cell-{c}-{r})" /></g>
    {/each}
  {/each}
{/each}
{#if p<.30}
  {@const n=Math.min(1,Math.floor(slit))}
  {@const f=slit-n}
  {@const slide=part(f,.06,.61)-ease(f,.67,1)}
  <g opacity={1-ease(p,.28,.3)}><ChefKnife transform="translate({282-244*slide} {120+mix(rows[n+1],rows[Math.min(n+2,2)],ease(f,.67,1))-13*Math.sin(Math.PI*part(f,.64,1))}) rotate(-62) scale(.51) translate(48 22)"/></g>
{:else if p<.995}
  {@const n=Math.min(groups.length*4-1,Math.floor(cross))}
  {@const f=cross-n}
  {@const press=part(f,.04,.61)-ease(f,.66,.97)}
  <g opacity={ease(p,.30,.31)-ease(p,.965,.995)}><ChefKnife transform="translate({mix(cutX(n),cutX(Math.min(n+1,groups.length*4-1)),ease(f,.7,.98))} {88+66*press}) rotate(-98) scale(.64) translate(48 22)"/></g>
{/if}
