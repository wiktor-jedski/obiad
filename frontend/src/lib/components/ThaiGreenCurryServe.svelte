<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { wok } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { chicken, potatoes, beans, ribbons, basil, garnish, gravy, sauce, morsel, type Piece } from './ThaiGreenCurryFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const source={x:83,y:78,s:.67};
  const selected:Piece[][]=[
    [chicken[0],potatoes[0],chicken[4],beans[0],ribbons[0],basil[0],garnish[4]],
    [potatoes[3],chicken[3],beans[3],potatoes[5],ribbons[4],basil[4],garnish[7]]
  ];
  const batches=selected.map((load,i)=>({load,sx:i?116:48,sy:78,dest:i?171:137,dy:i?153:147}));
  const left=[...chicken,...potatoes,...beans,...ribbons,...basil,...garnish].filter(v=>!selected.some(set=>set.includes(v)));
  const spots=[[[-12,-2],[7,-7],[6,6],[-8,6],[1,-1],[-5,1],[-12,3]], [[-7,-3],[9,-4],[4,6],[-9,7],[2,1],[9,4],[-7,6]]];
  const t=$derived(2*part(p,.015,.97));
  const k=$derived(Math.min(1,Math.floor(t)));
  function pose(i:number) {
    const b=batches[i], f=part(t-i);
    const dip=ease(f,0,.13), scoop=ease(f,.13,.26), travel=ease(f,.26,.57), tip=ease(f,.56,.67)-ease(f,.80,.92), back=ease(f,.83,1);
    const peakX=mix(b.sx,b.dest-9,travel), peakY=mix(b.sy,b.dy-28,travel)-34*Math.sin(Math.PI*travel)-13*(1-dip);
    return {f,scoop,tip,x:mix(peakX,i===0?batches[1].sx:248,back),y:mix(peakY,i===0?batches[1].sy-13:66,back)-20*Math.sin(Math.PI*back),full:scoop*(1-ease(f,.62,.80)),pour:ease(f,.67,.82)};
  }
  const ladle=$derived(pose(k));
  const ang=$derived(ladle.tip*.93);
</script>

<defs><clipPath id="{id}-well"><ellipse cx="187" cy="151" rx="103" ry="25"/></clipPath></defs>
<g transform="translate({source.x} {source.y}) scale({source.s})">
  {@render wok(0)}{@render sauce(1)}
  {#each left as v (v)}<g transform="translate({v.x} {v.y}) rotate({v.a}) scale({v.size})">{@render morsel(v)}</g>{/each}
  <g transform="translate(10 -18)">{@render steam(p,.63)}</g>
</g>
<g transform="translate(187 151) scale(1.40 1.52)">{@render plate()}</g>
<g clip-path="url(#{id}-well)">
  {#each batches as b,i (b)}
    {@const fill=pose(i).pour}
    {#if fill>0}<g transform="translate({b.dest} {b.dy}) scale({Math.sqrt(fill)})">
      <ellipse rx={i?36:33} ry={i?14.8:13.6} fill={gravy} stroke="none"/>
      <path d="M-24 2q2 3 8 4 m21 -14q6 .1 10 2" fill="none" stroke="#e4e6b0" stroke-width="1.55"/>
    </g>{/if}
  {/each}
</g>
<g transform="translate(232 148)">{@render riceMound(35,16,1)}<g transform="translate(0 -14)">{@render steam(p,.38)}</g></g>
{#if p<1}
  <g transform="translate({ladle.x} {ladle.y}) rotate({ladle.tip*53}) scale(1.09) translate(11 1)" opacity={1-ease(p,.94,1)}><KitchenLadle full={ladle.full} liquid={gravy}/></g>
{/if}
{@render jet(ladle.f,.62,.76,ladle.x+13*Math.cos(ang),ladle.y+13*Math.sin(ang),batches[k].dest,batches[k].dy,gravy,5.6)}
{#each batches as b,i (b)}
  {@const at=pose(i)}
  {#each b.load as v,j (v)}
    {@const fall=part(at.f,.65+.01*(j%3),.78+.015*(j%3))}
    {@const fly=at.f>=.83?1:fall}
    {@const sx=source.x+source.s*v.x}
    {@const sy=source.y+source.s*v.y}
    {@const ex=b.dest+spots[i][j][0]}
    {@const ey=b.dy+spots[i][j][1]}
    {@const ox=(j%3-1)*5.8}
    {@const oy=(Math.floor(j/3)-1)*2.8-2}
    {@const x=mix(mix(sx,at.x+ox*Math.cos(at.tip*.93)-oy*Math.sin(at.tip*.93),at.scoop),ex,fly)}
    {@const y=mix(mix(sy,at.y+oy*Math.cos(at.tip*.93)+ox*Math.sin(at.tip*.93),at.scoop),ey,fly*fly)}
    <g transform="translate({x} {y}) rotate({v.a+17*at.tip*(1-fly)}) scale({v.size*mix(source.s,1.03,fly)})">{@render morsel(v)}</g>
  {/each}
{/each}
{#if t>.83}<g transform="translate(152 134)">{@render steam(p,.6*ease(t,.83,1.05))}</g>{/if}
