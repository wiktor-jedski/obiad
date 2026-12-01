<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { chilli } from './SpaghettiAllaPuttanescaFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { coin, food, root } from './TomYumSoupWithPrawnsFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  let {kind,progress:p,active}:{kind:'onion'|'tomato'|'herb'|'galangal'|'chilli';progress:number;active:boolean}=$props();
  const id=$props.id();
  const slice=$derived(kind==='galangal'||kind==='chilli');
  const roughEdges=[-37,-13,4,19,37], sliceEdges=[-37,-25,-14,-3,8,19,37];
  const edges=$derived(slice?sliceEdges:roughEdges);
  const passes=$derived(edges.length-2);
  const cross=$derived(part(p,slice?.03:.34,.94)*passes);
  const stroke=$derived(Math.min(passes-1,Math.floor(cross)));
  const phase=$derived(cross-stroke);
  const x=$derived(mix(edges[stroke+1],edges[Math.min(stroke+2,passes)],ease(phase,.72,1)));
  const y=$derived(-33+64*(part(phase,.05,.6)-ease(phase,.66,.97)));
</script>
<defs>
  <g id="{id}-whole">
    {#if kind==='onion'}<g transform="translate(-32 18) scale(.86 .82)">{@render onionHalf()}</g>
    {:else if kind==='tomato'}{@render tomato(0)}
    {:else if kind==='herb'}{#each [-4,3] as off (off)}<g transform="translate({off} {off}) rotate({2*off}) scale(.94)">{@render sprig()}</g>{/each}
    {:else if kind==='galangal'}{@render root()}
    {:else}<g transform="scale(1.34 1.65)">{@render chilli()}</g>{/if}
  </g>
</defs>
{#if !slice}
  {@const slit=part(p,.035,.28)}
  {#each [0,1] as r (r)}
    {#each edges.slice(0,-1) as left,c (left)}
      {@const right=edges[c+1]}
      {@const mid=(left+right)/2}
      {@const split=ease(slit,(36-mid)/80,(36-mid)/80+.07)}
      {@const cut=Math.min(c,passes-1)+.05+.55*(r?59:30)/64}
      {@const freed=ease(cross,cut,cut+.13)}
      {@const dy=(r?1:-1)*3*split+(r?1:-1)*(3+c%2)*freed}
      {@const cy=r?9:-9}
      <clipPath id="{id}-cell-{r}-{c}"><rect x={left} y={r?0:-30} width={right-left} height="30"/></clipPath>
      <g transform="translate({(c-1.5)*4*freed} {dy}) rotate({(r?1:-1)*(12+c%3*8)*freed} {mid} {cy})">
        <use href="#{id}-whole" clip-path="url(#{id}-cell-{r}-{c})" opacity={1-freed}/>
        {#if freed>0 && (kind==='onion'||kind==='tomato'||kind==='herb')}
          <g transform="translate({mid} {cy}) scale({kind==='herb'?1.5:(right-left)/17} {kind==='herb'?1.2:1.55})" opacity={freed}>{@render food(kind,c)}</g>
        {/if}
      </g>
    {/each}
  {/each}
  {#if active && p<.31}
    <g opacity={1-ease(p,.28,.31)}><ChefKnife transform="translate({36-80*slit} {-20*(1-ease(p,0,.035))}) scale({kind==='herb'?-1:1} 1) rotate(-28) scale(.56) translate(48 22)"/></g>
  {/if}
{:else}
  {@const contact=.05+.55*44/64}
  {@const count=Math.min(passes,Math.floor(cross+1-contact))}
  {#if count<passes}
    <clipPath id="{id}-uncut"><rect x={edges[count]} y="-24" width={38-edges[count]} height="48"/></clipPath>
    <use href="#{id}-whole" clip-path="url(#{id}-uncut)"/>
  {/if}
  {#each edges.slice(0,-1) as left,c (left)}
    {@const cut=Math.min(c,passes-1)+contact}
    {#if cross>=cut}
      {@const slide=ease(cross,cut,cut+.21)}
      {@const right=edges[c+1]}
      {@const mid=(left+right)/2}
      <clipPath id="{id}-cut-{c}"><rect x={left} y="-24" width={right-left} height="48"/></clipPath>
      <g transform="translate({(c-(passes-1))*2.4*slide} {(c%2?7:-6)*slide})">
        <g opacity={1-slide}><use href="#{id}-whole" clip-path="url(#{id}-cut-{c})"/></g>
        <g transform="translate({mid} 0) rotate({(c%2?22:-18)*slide}) scale(.89 1.15)" opacity={slide}>
          {#if kind==='galangal'}{@render coin()}{:else if c===0 || c===passes}<g transform="translate({-mid} 0)"><use href="#{id}-whole" clip-path="url(#{id}-cut-{c})"/></g>{:else}{@render ring(c,0)}{/if}
        </g>
      </g>
    {/if}
  {/each}
{/if}
{#if active && (slice||p>=.31) && p<.995}
  <g opacity={(slice?1:ease(p,.31,.34))*(1-ease(p,.94,.995))}><ChefKnife transform="translate({x} {y}) rotate(-101) scale(.58) translate(48 22)"/></g>
{/if}
