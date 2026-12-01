<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { grass, oyster } from './TomKhaGaiFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {kind,progress:p,active}:{kind:'trim'|'grass'|'oyster'|'thigh';progress:number;active:boolean}=$props();
  const id=$props.id();
  const bounds={trim:[-96,-73,77,96],grass:[-73,-22,27,77],oyster:[-43,-13,11,39],thigh:[-48,-32,-20,-8,4,16,28,40,52]};
  const edges=$derived(bounds[kind]);
  const passes=$derived(edges.length-2);
  const run=$derived(passes*part(p,.035,.94));
  const stroke=$derived(Math.min(passes-1,Math.floor(run)));
  const phase=$derived(run-stroke);
  const count=$derived(Math.min(passes,Math.floor(run+.45)));
  const last=$derived(kind==='oyster'?26:kind==='thigh'?22:10);
  const x=$derived(mix(edges[stroke+1],edges[Math.min(stroke+2,passes)],ease(phase,.76,1)));
  const raised=$derived(kind==='oyster'?-40:kind==='thigh'?-28:-18);
  const y=$derived(mix(raised,last,ease(phase,.07,.55)-ease(phase,.63,.94)));
  const flesh=$derived(kind==='thigh'?'#d99288':kind==='oyster'?'#d6c4a4':'#dcdfa4');
  const edge=$derived(kind==='thigh'?'#9b6159':kind==='oyster'?'#9b836c':'#94a06c');
</script>
<defs><g id="{id}-whole">
  {#if kind==='trim' || kind==='grass'}{@render grass(Number(kind==='grass'),kind==='grass')}
  {:else if kind==='thigh'}
    <path d="M-44 4Q-42 -4 -28 -7Q-17 -20 1 -21Q18 -24 30 -15Q46 -12 48 -2Q49 8 34 14Q23 22 4 20Q-11 24 -26 15Q-45 14 -44 4Z" fill="#e2a39b" stroke="#975f57" stroke-width="2.2"/>
    <path d="M-34 5q9 -1 16 -10t18 -10m-21 25q10 -1 17 -8t21 -12m-10 23q11 -2 17 -8t12 -6" fill="none" stroke="#f1c0b3" stroke-width="2"/>
  {:else}{@render oyster()}{/if}
</g>
  <mask id="{id}-silhouette" style="mask-type: alpha" maskUnits="userSpaceOnUse" x="-98" y="-42" width="196" height="80"><use href="#{id}-whole"/></mask>
</defs>
{#if count<passes}
  <clipPath id="{id}-remainder"><rect x={edges[count]} y="-42" width={edges[edges.length-1]-edges[count]} height="80"/></clipPath>
  <use href="#{id}-whole" clip-path="url(#{id}-remainder)"/>
{/if}
{#each edges.slice(0,-1) as left,i (left)}
  {#if i<count || count===passes}
    {@const release=Math.min(i,passes-1)+.55}
    {@const slide=ease(run,release,release+.29)}
    {@const dx=kind==='trim'?(i===0?-14:i===2?14:0):kind==='grass'?(i-1)*11:kind==='thigh'?(i===passes?3:(i-passes)*2.1):(i-1)*9}
    {@const dy=kind==='trim'?(i===0?-6:i===2?6:0):kind==='thigh'?(i%2?7:-5):(i%2?4:-4)}
    {@const turn=kind==='oyster'?(i-1)*12:kind==='thigh'?(i%2?6:-4):0}
    <clipPath id="{id}-piece-{i}"><rect x={left} y="-42" width={edges[i+1]-left} height="80"/></clipPath>
    <g transform="translate({dx*slide} {dy*slide}) rotate({turn*slide} {(left+edges[i+1])/2} 0)">
      <g clip-path="url(#{id}-piece-{i})">
        <use href="#{id}-whole"/>
        <g mask="url(#{id}-silhouette)" opacity={slide}>
          {#if i>0}<path d="M{left+.55} -42v80" stroke={edge} stroke-width="1.3"/>{/if}
          {#if i<passes}<path d="M{edges[i+1]-1.6} -42v80" stroke={flesh} stroke-width="3.2"/><path d="M{edges[i+1]-.5} -42v80" stroke={edge} stroke-width="1.2"/>{/if}
        </g>
      </g>
    </g>
  {/if}
{/each}
{#if active}<g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({x} {y}) rotate(-105) scale(.57) translate(48 22)"/></g>{/if}
