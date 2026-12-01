<svelte:options namespace="svg" />
<script lang="ts">
  import { fork } from './CarbonaraFood.svelte';
  import { board, ease, part } from './ZucchiniKitchen.svelte';
  import { joint, seasonedBase, solids, beanLayer } from './BraisedBeefChilliFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  // Shared jagged edges tile the original roast exactly. Three opposing strokes each release two rows along the grain.
  const edges=[-28,-17,-8,0,9,17,28];
  const wiggle=[0,2,-1,-3,0,1.8,-1];
  function seam(row:number,col:number){
    const offset=col*3;
    return Array.from({length:4},(_,j)=>[(-69+(offset+j)*23)+(offset+j===3?(row%2?3:-2):0),edges[row]+wiggle[offset+j]+(row%2?1:-1)*Math.sin(j*Math.PI/3)]);
  }
  const strips=edges.slice(0,-1).flatMap((e,r)=>[0,1].map(c=>{
    const upper=seam(r,c),lower=seam(r+1,c);
    return {r,c,i:r*2+c,mx:c?34:-34,my:(e+edges[r+1])/2,side:c?1:-1,path:`M${[...upper,...lower.reverse()].map(pt=>pt.join(' ')).join('L')}Z`};
  }));
  const time=$derived(3*part(p,.035,.94));
  const pass=$derived(Math.min(2,Math.floor(time)));
  const beat=$derived(time-pass);
</script>
<defs>
  <g id="{id}-roast">{@render joint(id,1,1)}</g>
  {#each strips as s (s.i)}<clipPath id="{id}-piece{s.i}"><path d={s.path}/></clipPath>{/each}
</defs>
<g transform="translate(160 164) scale(.81 .26) translate(-160 -125)">{@render board()}</g>
{@render seasonedBase(-1,1,1)}{@render solids()}{@render beanLayer(1)}
{#each strips as s (s.i)}
  {@const pull=ease(time-Math.floor(s.r/2),.20,.69)}
  {@const x=157+.73*s.mx+s.side*(13+5*(s.r%3))*pull}
  {@const y=88+.65*s.my+(s.r<2?5:1)*pull}
  {@const angle=s.side*(s.r%2?7:-5)*pull}
  <g transform="translate({x} {y}) rotate({angle}) scale(.73 {.65*(1-.27*pull)}) translate({-s.mx} {-s.my})" clip-path="url(#{id}-piece{s.i})">
    <use href="#{id}-roast"/>
    {#if pull>0}<g clip-path="url(#{id}-beef)" opacity={pull} fill="none">
      <path d="M{s.mx-31} {s.my+2}q12 -1 19 -3t17 1t27 -2" stroke="#deab7f" stroke-width="2.6"/>
      <path d="M{s.mx-24} {s.my+4}q13 -2 19 -3t18 0" stroke="#c28c63" stroke-width="1.6"/>
    </g>{/if}
  </g>
{/each}
{#if p<.955}
  {@const grip=ease(beat,.035,.20)-ease(beat,.72,.95)}
  {@const draw=ease(beat,.20,.69)-ease(beat,.77,.99)}
  {#each [-1,1] as side (side)}
    <g transform="translate({157+side*(11+18*draw)} {88+.65*edges[pass*2+1]-19*(1-grip)}) rotate({side*(37+8*draw)-24}) scale(.93)" opacity={1-ease(p,.905,.955)}>{@render fork()}</g>
  {/each}
{/if}
