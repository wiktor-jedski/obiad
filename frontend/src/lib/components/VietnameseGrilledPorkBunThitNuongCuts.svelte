<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { roller } from './PierogiDough.svelte';
  import { bite } from './KungPoPrawnsFood.svelte';
  import { shoulder, pork, eggRoll, rollCut, cucumber, coin, chip, mince, bits } from './VietnameseGrilledPorkBunThitNuongFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const meatEdges=[88,105,121,137,153,169,185,201,217];
  const minceEdges=[81,94,105,116,127,138,152];
  const rollEdges=[128,157,184,211,240];
  const vegEdges=[129,143,156,169,182,195,208,221,234];
  const rows=[68,92,116,140];
  const nuts=Array.from({length:18},(_,i)=>({i,x:96+25*(i%6)+3*(Math.floor(i/6)%2),y:102+19*Math.floor(i/6)+2*Math.sin(i),a:i*73%145}));
  const frag=[[-4,-2],[2,-3],[-1,3],[5,1]];
</script>

{#snippet blade(x:number, y:number, size=.64)}
  <ChefKnife transform="translate({x} {y}) rotate({-102-.94*Math.max(0,100-y)}) scale({size}) translate(48 22)"/>
{/snippet}

{#snippet uncut(shape:string, edges:number[], completed:number)}
  {@const n=Math.max(0,Math.floor(completed)+1)}
  {#if n<edges.length-2}
    <clipPath id="{shape}-uncut"><rect x={edges[n]} y="0" width={edges[edges.length-1]-edges[n]} height="200"/></clipPath>
    <use href="#{shape}" clip-path="url(#{shape}-uncut)"/>
  {/if}
{/snippet}
{#snippet cutPork()}
  {@const t=7*part(p,.035,.94)}
  {@const k=Math.min(6,Math.floor(t))}
  {@const f=t-k}
  <g class="raw-board">{@render board()}</g>
  <defs><g id="{id}-shoulder">{@render shoulder()}</g></defs>
  {@render uncut(`${id}-shoulder`,meatEdges,t-.59)}
  {#each meatEdges.slice(0,-1) as left,i (left)}
    {@const next=meatEdges[i+1]}
    {@const release=Math.min(6,i)+.59}
    {@const move=ease(t,release,release+.40)}
    {@const center=(left+next)/2}
    {@const x=mix(center,47+i*30,move)}
    {@const y=108+37*move}
    {#if t>=release && move<1}
      <clipPath id="{id}-p{i}"><rect x={left} y="72" width={next-left} height="68"/></clipPath>
      <g transform="translate({x-center} {37*move})" opacity={1-move}><use href="#{id}-shoulder" clip-path="url(#{id}-p{i})"/></g>
    {/if}
    {#if move>0}<g transform="translate({x} {y}) rotate({-88+11*move}) scale({1.09-.12*move} {.38+.44*move})" opacity={move}>{@render pork(i)}</g>{/if}
  {/each}
  {#if p<.985}<g opacity={1-ease(p,.94,.985)}>{@render blade(mix(meatEdges[k+1],meatEdges[Math.min(7,k+2)],ease(f,.75,1)),77+55*(part(f,.085,.59)-ease(f,.62,.85)))}</g>{/if}
{/snippet}

{#snippet cutAromatics()}
  {@const run=5*part(p,.015,.58)}
  {@const k=Math.min(4,Math.floor(run))}
  {@const f=run-k}
  {@const tip=ease(p,.635,.735)}
  {@const lift=19*tip}
  {@const angle=27*tip}
  {@const rad=angle*Math.PI/180}
  {@const exit=ease(p,.855,.96)}
  {@const lipX=211}
  {@const lipY=129-lift}
  {@const settle=ease(p,.885,1)}
  {@const bx=mix(248,160,settle)}
  {@const by=mix(137,123,settle)}
  {@const bs=mix(.83,1.22,settle)}
  <g transform="translate({bx} {by}) scale({bs})">{@render bowl()}</g>
  <g transform="translate({lipX-162*exit} {lipY-57*exit}) rotate({angle}) translate(-211 -129)" opacity={1-exit}>
    <g transform="translate(1 32) scale(.73 .81)">{@render board()}</g>
    <defs><g id="{id}-allium"><g transform="translate(117 109) scale(1.43 1.06)">{@render shallot()}</g></g><g id="{id}-cloves"><g transform="translate(97 144) rotate(31) scale(.9 .82)">{@render garlic()}</g><g transform="translate(130 145) rotate(49) scale(.89 .76)">{@render garlic()}</g></g></defs>
    {@render uncut(`${id}-allium`,minceEdges,run-.395)}
    {@render uncut(`${id}-cloves`,minceEdges,run-.62)}
  </g>
  {#each bits as b (b.i)}
    {@const garlicBit=b.i%3===0}
    {@const index=Math.floor(b.i/6)}
    {@const j=garlicBit?(b.i%6)/3:([1,2,4,5].indexOf(b.i%6))}
    {@const contacted=run>=Math.min(index,4)+(garlicBit?.62:.395)}
    {@const split=ease(run,Math.min(index,4)+(garlicBit?.62:.395),Math.min(index,4)+(garlicBit?.88:.60))}
    {@const load=.685+.065*(1-index/5)+.011*j}
    {@const slip=ease(p,load,load+.095)}
    {@const fall=part(p,load+.095,load+.205)}
    {@const sx=minceEdges[index]+5+3*(j%2)-3*split}
    {@const sy=garlicBit?139+6*j:102+5.3*j}
    {@const u=(sx-211)*(1-slip)}
    {@const v=(sy-129)*(1-slip)}
    {#if contacted}<g transform="translate({mix(lipX+u*Math.cos(rad)-v*Math.sin(rad),bx+bs*44*b.x,fall)} {mix(lipY+u*Math.sin(rad)+v*Math.cos(rad),by+bs*9*b.y,fall*fall)}) rotate({b.angle*split}) scale({mix(1.16,bs,fall)})">{@render mince(b.i)}</g>{/if}
  {/each}
  {#if p<.635}<g opacity={1-ease(p,.58,.635)}>{@render blade(mix(minceEdges[k+1],minceEdges[Math.min(5,k+2)],ease(f,.81,1)),70+84*(part(f,.065,.62)-ease(f,.65,.87)),.57)}</g>{/if}
{/snippet}

{#snippet rollsAndCucumber()}
  {@const rolls=3*part(p,.025,.59)}
  {@const veg=7*part(p,.61,.955)}
  {@const rk=Math.min(2,Math.floor(rolls))}
  {@const rf=rolls-rk}
  {@const vk=Math.min(6,Math.floor(veg))}
  {@const vf=veg-vk}
  <g transform="translate(0 -61) scale(1 1.47)">{@render board()}</g>
  <defs>{#each rows as y,r (y)}<g id="{id}-roll{r}" transform="translate(184 {y}) scale(1.24 .79)">{@render eggRoll()}</g>{/each}<g id="{id}-cuke" transform="translate(180 166) scale(1 .82)">{@render cucumber()}</g></defs>
  {#each rows as y,r (y)}
    {@const contact=.08+.59*(y+8-51)/99}
    {@render uncut(`${id}-roll${r}`,rollEdges,rolls-contact)}
    {#each rollEdges.slice(0,-1) as left,i (left)}
      {@const next=rollEdges[i+1]}
      {@const hit=Math.min(i,2)+contact}
      {@const spread=ease(rolls,hit,hit+.22)}
      {@const center=(left+next)/2}
      {@const x=mix(center,58+i*55,spread)}
      {#if rolls>=hit && spread<1}
        <clipPath id="{id}-rollcut{r}-{i}"><rect x={left} y={y-10} width={next-left} height="21"/></clipPath>
        <g transform="translate({x-center} 0)" opacity={1-spread}><use href="#{id}-roll{r}" clip-path="url(#{id}-rollcut{r}-{i})"/></g>
      {/if}
      {#if spread>0}<g transform="translate({x} {y}) scale({.91+.1*spread} .79)" opacity={spread}>{@render rollCut(i+r)}</g>{/if}
    {/each}
  {/each}
  {@render uncut(`${id}-cuke`,vegEdges,veg-.59)}
  {#each vegEdges.slice(0,-1) as left,i (left)}
    {@const center=(left+vegEdges[i+1])/2}
    {@const hit=Math.min(i,6)+.59}
    {@const spread=ease(veg,hit,hit+.37)}
    {@const x=mix(center,49+i*26,spread)}
    {#if veg>=hit && spread<1}
      <clipPath id="{id}-veg{i}"><rect x={left} y="152" width={vegEdges[i+1]-left} height="30"/></clipPath>
      <g transform="translate({x-center} 0)" opacity={1-spread}><use href="#{id}-cuke" clip-path="url(#{id}-veg{i})"/></g>
    {/if}
    {#if spread>0}<g transform="translate({x} 166) rotate(-17) scale({.39+.32*spread} .79)" opacity={spread}>{@render coin()}</g>{/if}
  {/each}
  {#if p<.61}
    {@const leave=ease(p,.59,.61)}
    <g opacity={1-leave}>{@render blade(mix(rollEdges[rk+1],rollEdges[Math.min(rk+2,3)],ease(rf,.82,1)),51+99*(part(rf,.08,.67)-ease(rf,.68,.85)),.57)}</g>
  {:else if p<.99}<g opacity={ease(p,.61,.635)-ease(p,.955,.99)}>{@render blade(mix(vegEdges[vk+1],vegEdges[Math.min(7,vk+2)],ease(vf,.8,1)),144+34*(part(vf,.09,.59)-ease(vf,.65,.85)),.57)}</g>{/if}
{/snippet}

{#snippet crush()}
  {@const approach=ease(p,.025,.20)}
  {@const sweep=part(p,.20,.63)}
  {@const back=ease(p,.64,.82)}
  {@const exit=ease(p,.82,.97)}
  {@const y=89+65*sweep-55*back}
  {@render board()}
  {#each nuts as n (n.i)}
    {@const hit=(n.y-10-89)/65}
    {@const crushed=ease(sweep,Math.max(0,hit),hit+.15)}
    {#if crushed<1}<g transform="translate({n.x} {n.y}) rotate({n.a}) scale(1.26)" opacity={1-crushed}>{@render bite('peanut',0,0)}</g>{/if}
    {#if crushed>0}{#each frag as f,j (f)}<g transform="translate({n.x+f[0]*(crushed+.34*back)} {n.y+f[1]*(crushed+.27*back)})" opacity={crushed}>{@render chip(j+n.i)}</g>{/each}{/if}
  {/each}
  {#if exit<1}<g transform="translate({158+17*exit} {y-28*(1-approach)-52*exit}) scale(1 .87)" opacity={1-exit}>{@render roller()}</g>{/if}
{/snippet}

{#if step===1}{@render cutPork()}{:else if step===2}{@render cutAromatics()}{:else if step===11}{@render rollsAndCucumber()}{:else if step===12}{@render crush()}{/if}

<style>
  .raw-board :global(path:nth-child(1)) { fill: #728d9b; }
  .raw-board :global(path:nth-child(2)) { fill: #b7cbd3; }
  .raw-board :global(path:nth-child(3)) { stroke: #91aab6; }
  .raw-board :global(ellipse) { fill: #758f9a; }
</style>
