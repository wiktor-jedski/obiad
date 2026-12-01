<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { roller } from './PierogiDough.svelte';
  import { stalk } from './BeefRendangFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { flesh, skin, chunks, edges, chunk } from './ThaiPumpkinSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  // Blade height follows the upper and lower boundaries of the rind in each band.
  const bands=[[-78,-56,-9,11],[-56,-35,-2,23],[-35,-13,2,30],[-13,10,3,33],[10,33,1,33],[33,56,-4,26],[56,79,-14,12]];
  const cutXs=edges.slice(1,-1);
</script>

{@render board()}
{#if step===2}
  {@const t=bands.length*part(p,.035,.94)}
  {@const k=Math.min(bands.length-1,Math.floor(t))}
  {@const f=t-k}
  {@const peel=ease(f,.10,.65)}
  {@const next=bands[Math.min(k+1,bands.length-1)]}
  {@const move=ease(f,.73,1)}
  <defs><g id="{id}-rind">{@render skin()}</g></defs>
  <g transform="translate(162 112)">
    {@render flesh()}
    {#each bands as b,i (b)}
      {@const scrape=ease(t-i,.10,.65)}
      {@const free=ease(t-i,.65,.95)}
      {@const mid=(b[0]+b[1])/2}
      {@const end=mix(b[2],b[3],scrape)}
      {#if scrape<1}<clipPath id="{id}-skin{i}"><rect x={b[0]} y={scrape===0?-40:end} width={b[1]-b[0]+.02} height="85"/></clipPath><use href="#{id}-rind" clip-path="url(#{id}-skin{i})"/>{/if}
      {#if scrape>0}<g transform="translate({mix(mid,-87+i*21,free)} {mix(end,44+(i%2)*3,free)}) rotate({(i%2?14:-17)*free}) scale({scrape})">
        <path d="M-7 -1 C-1 -5 -8 -12 -3 -17 Q1 -20 7 -17 Q1 -13 5 -8 Q11 -1 4 3 Q-3 5 -7 -1Z" fill="#ce642c" stroke="#a14d29" stroke-width="1.1"/><path d="M-2 0q4 -3 1 -8q-2 -4 0 -7" fill="none" stroke="#f39947" stroke-width="2"/>
      </g>{/if}
    {/each}
    {#if p<.99}<g transform="translate({mix((bands[k][0]+bands[k][1])/2,(next[0]+next[1])/2,move)} {mix(mix(bands[k][2],bands[k][3],peel),next[2],move)-20*Math.sin(move*Math.PI)-20*(1-ease(p,0,.048))}) rotate(12) scale(1.33) translate(0 -3)" opacity={1-ease(p,.94,.99)}>{@render peeler()}</g>{/if}
  </g>
{:else if step===3}
  {@const slit=part(p,.09,.26)}
  {@const t=cutXs.length*part(p,.35,.945)}
  {@const k=Math.min(cutXs.length-1,Math.floor(t))}
  {@const f=t-k}
  <defs><g id="{id}-squash">{@render flesh()}</g></defs>
  <g transform="translate(162 112)">
    {#each chunks as c (c.i)}
      {@const cx=(c.left+c.right)/2}
      {@const gap=(c.row?1:-1)*4*ease(p,.25,.32)}
      {@const at=Math.min(c.col,4)+(c.row?.58:.385)}
      {@const free=ease(t,at,at+.22)}
      {@const off=(c.col-2.5)*7*free}
      <clipPath id="{id}-cell{c.i}"><rect x={c.left} y={c.row?2:-45} width={c.right-c.left+.01} height={c.row?36:47}/></clipPath>
      {#if free<1}<g transform="translate({off} {gap})" opacity={1-free}><use href="#{id}-squash" clip-path="url(#{id}-cell{c.i})"/></g>{/if}
      {#if free>0}<g transform="translate({mix(cx,c.x,free)} {gap+c.y}) rotate({c.a*free}) scale(1.23)" opacity={free}>{@render chunk(c.i)}</g>{/if}
    {/each}
    {#if slit>0 && p<.32}<path d="M66 2H{Math.max(-66,Math.min(66,80-160*slit))}" stroke="#c06a30" stroke-width="1.7" fill="none" opacity={1-ease(p,.25,.32)}/>{/if}
    {#if p<.345}<g opacity={1-ease(p,.27,.34)}><ChefKnife transform="translate({80-160*slit} {2-22*(1-ease(p,.012,.09))-25*ease(p,.26,.34)}) rotate(-49) scale(.64) translate(48 22)"/></g>
    {:else if p<.985}
      {@const depth=part(f,.08,.63)-ease(f,.63,.84)}
      <g opacity={ease(p,.345,.36)-ease(p,.945,.985)}><ChefKnife transform="translate({mix(cutXs[k],cutXs[Math.min(4,k+1)],ease(f,.84,1))} {-43+82*depth}) rotate(-104) scale(.49) translate(48 22)"/></g>
    {/if}
  </g>
{:else if step===8}
  {@const hits=3*part(p,.06,.88)}
  {@const k=Math.min(2,Math.floor(hits))}
  {@const f=hits-k}
  {@const down=ease(f,.12,.48)-ease(f,.58,.82)}
  <g transform="translate(158 127) rotate(-5)">
    {#each [-92,-31,30] as x,i (x)}
      {@const bruise=ease(hits,i+.44,i+.56)}
      <clipPath id="{id}-stem{i}"><rect {x} y="-14" width={i===2?65:61} height="30"/></clipPath>
      <g clip-path="url(#{id}-stem{i})"><g transform="scale(1 {1-.23*bruise})">{@render stalk(bruise)}</g></g>
    {/each}
    <g transform="translate({-57+57*(k+(k<2?ease(f,.8,1):0))} {-56+42*down-17*ease(p,.88,1)}) rotate({-8+6*down}) scale(.54 .74)" opacity={1-ease(p,.88,.99)}>{@render roller()}</g>
  </g>
{/if}
