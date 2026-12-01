<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BainganBhartaPrep.svelte';
  import Smoke from './BainganBhartaSmoke.svelte';
  import Pan from './BainganBhartaPan.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import SoupPrep from './SoupPrep.svelte';
  import HerbChop from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import TomatoDice from './ZucchiniLecsoGridDice.svelte';
  import { definitions } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { chili } from './LambBiryaniFood.svelte';
  import { ring } from './ChickenHandiFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { blades } from './BainganBhartaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-41,-30,-20,-11,-2,7,16,24,35];
  const starts=edges.slice(0,-1);
</script>

{#snippet chilliPod(t:number)}
  {@const strokes=7*part(t,.035,.94)}
  {@const k=Math.min(6,Math.floor(strokes))}
  {@const f=strokes-k}
  {@const count=Math.min(7,Math.floor(strokes+.48))}
  {@const at=mix(edges[k+1],edges[Math.min(k+2,7)],ease(f,.85,1))}
  {@const down=ease(f,.045,.53)-ease(f,.62,.85)}
  <defs><g id="{id}-pod">{@render chili(0)}</g></defs>
  {#if count<7}<clipPath id="{id}-uncut"><rect x={edges[count]} y="-15" width={35-edges[count]} height="30"/></clipPath><use href="#{id}-pod" clip-path="url(#{id}-uncut)"/>{/if}
  {#each starts as a,i (a)}
    {#if i<count || count===7}
      {@const away=ease(strokes,Math.min(i,6)+.52,Math.min(i,6)+.90)}
      {@const mid=(a+edges[i+1])/2}
      {@const dx=i===7?4:-2.3-(6-i)*1.15}
      {@const dy=i%2?7:-5}
      <g transform="translate({dx*away} {dy*away})">
        {#if i===0 || i===7 || away<1}
          <clipPath id="{id}-pep-{i}"><rect x={a} y="-15" width={edges[i+1]-a} height="30"/></clipPath><use href="#{id}-pod" clip-path="url(#{id}-pep-{i})" opacity={i===0 || i===7?1:1-away}/>
        {/if}
        {#if i>0 && i<7}<g transform="translate({mid} {mix(mid/16+1,0,away)}) rotate({i%2?13:-12}) scale(.94 .85)" opacity={away}>{@render ring(i)}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if t>0 && t<1}<g opacity={1-ease(t,.94,1)}><ChefKnife transform={blades(at,-18+30*down,-105,.47)}/></g>{/if}
{/snippet}
{#snippet chopProduce()}
  <g transform="translate(-5 -48) scale(1.03 1.35)">{@render board()}</g>
  <g transform="translate(111 91) scale(1.13)">{@render chilliPod(part(p,.01,.27))}</g>
  {#each [[209,88],[235,137]] as xy,i (xy)}
    {@const cut=part(p,.28+i*.16,.44+i*.16)}
    <g class="tomato" transform="translate({xy[0]} {xy[1]}) scale(.68)"><TomatoDice kind="tomato" progress={cut} knife={cut>0 && cut<1}/></g>
  {/each}
  <g class="herbs" class:waiting={p<=.61} transform="translate(109 144) scale(.64) translate(-158 -123)"><HerbChop step={5} progress={part(p,.61,.985)}/></g>
{/snippet}
<g stroke="#493c33" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=13}
    {@render definitions(id)}
    {#if step>=7 && step<=11}<Smoke {step} progress={p} {id}/>{:else}<Prep {step} progress={p} {id}/>{/if}
  {:else if step===14}<SoupPrep step={1} progress={p}/>
  {:else if step===15}{@render chopProduce()}
  {:else if step>=16 && step<=23}<Pan {step} progress={p}/>{/if}
</g>
<style>
  .herbs :global(>path),.herbs :global(>ellipse),.waiting :global(g[opacity]){display:none}
  .tomato :global(use){filter:saturate(2.1) brightness(.83) hue-rotate(-10deg)}
</style>
