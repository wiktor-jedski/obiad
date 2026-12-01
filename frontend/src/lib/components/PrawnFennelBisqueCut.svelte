<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { bulb, meat } from './PrawnFennelBisqueFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {kind, progress:p, showKnife=true}:{kind:'fennel'|'carrot'|'prawn';progress:number;showKnife?:boolean}=$props();
  const id=$props.id();
  const edgesByKind={fennel:[-36,-20,-6,9,23,41],carrot:[-2,33,57,79,100,120,141],prawn:[-29,-15,-2,10,25]};
  const edges=$derived(edgesByKind[kind]);
  const half=$derived(kind!=='prawn');
  const top=$derived(kind==='fennel'?-28:-18);
  const bottom=$derived(kind==='fennel'?22:17);
  const cols=$derived(edges.length-1);
  const split=$derived(half?ease(p,.195,.25):0);
  const t=$derived(part(p,half?.26:.03,.94)*(cols-1));
  const k=$derived(Math.min(cols-2,Math.floor(t)));
  const f=$derived(t-k);
  const completed=$derived(k+Number(f>=.55));
</script>

<defs><g id="{id}-food">{#if kind==='fennel'}{@render bulb()}{:else if kind==='carrot'}{@render carrot()}{:else}{@render meat()}{/if}</g></defs>
{#each half?[-1,1]:[0] as side (side)}
  {@const y=side>0?0:top}
  {@const height=side<0?-top:bottom-y}
  <g transform="translate(0 {side*3.1*split})">
    {#if completed<cols-1}
      <clipPath id="{id}-uncut-{side}"><rect x={edges[completed]} {y} width={edges[cols]-edges[completed]} {height}/></clipPath>
      <use href="#{id}-food" clip-path="url(#{id}-uncut-{side})"/>
    {/if}
    {#each edges.slice(0,cols) as left,i (left)}
      {#if i<completed || completed===cols-1}
        {@const released=Math.min(i,cols-2)+.55}
        {@const separation=ease(t,released,released+.28)}
        {@const dx=i===cols-1?3.5*separation:-3.8*(Math.max(0,t-released)+separation)}
        <clipPath id="{id}-{side}-{i}"><rect x={left} {y} width={edges[i+1]-left} {height}/></clipPath>
        {@const center=(left+edges[i+1])/2}
        <g transform="translate({dx} {(side || (i%2?1:-1))*separation*(half?2.4:3.3)}) rotate({(i%2?7:-6)*separation} {center} {(y+height/2)})"><use href="#{id}-food" clip-path="url(#{id}-{side}-{i})"/></g>
      {/if}
    {/each}
  </g>
{/each}
{#if showKnife && p>0 && p<.987}
  {#if half && p<.26}
    {@const cut=ease(p,.02,.195)}
    {@const raise=ease(p,.205,.26)}
    <g opacity={Math.min(1,p*60)*(1-raise)}><ChefKnife transform="translate({mix(edges[cols],edges[0],cut)} {-15*(1-ease(p,0,.03))-25*raise}) rotate(-14) scale(.52) translate(48 22)"/></g>
  {:else}
    {@const down=ease(f,.06,.55)-ease(f,.59,.85)}
    {@const x=mix(edges[k+1],edges[Math.min(k+2,cols-1)],ease(f,.82,1))}
    <g opacity={1-ease(p,.94,.987)}><ChefKnife transform="translate({x} {mix(top-1,bottom+4,down)}) rotate(-105) scale({kind==='fennel'?.41:kind==='prawn'?.46:.5}) translate(48 22)"/></g>
  {/if}
{/if}
