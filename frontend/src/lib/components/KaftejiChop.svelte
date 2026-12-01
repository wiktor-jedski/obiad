<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { dish } from './KaftejiFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const xEdges=[-94,-73,-49,-27,-4,20,45,68,94];
  const yEdges=[-36,-8,11,36];
  const cells=yEdges.slice(0,-1).flatMap((top,r)=>xEdges.slice(0,-1).map((left,c)=>{
    const right=xEdges[c+1],bottom=yEdges[r+1],x=(left+right)/2,y=(top+bottom)/2;
    return {i:r*8+c,r,c,left,right,top,bottom,x,y};
  }));
  const long=$derived(2*part(p,.035,.28));
  const cross=$derived(7*part(p,.30,.76));
  const sweep=$derived(part(p,.78,.96));
</script>


<g transform="translate(1 19)">{@render board()}</g>
<defs><g id="{id}-cooked">{@render dish(id,1,1,1,1)}</g></defs>
<g transform="translate(159 138)">
  {#each cells as s (s.i)}
    {@const first=ease(long,.73,.98)}
    {@const second=ease(long,1.73,1.98)}
    {@const dy=s.r===0?-3.2*first:s.r===2?3.4*second:0}
    {@const at=Math.min(s.c,6)+.07+.62*(s.bottom+dy+43)/85}
    {@const release=ease(cross,at,at+.19)}
    {@const gap=s.c===7?3:-(7-s.c)*3.1}
    {@const toss=ease(sweep,.08+s.c*.024,.64+s.c*.03)}
    {@const turn=((s.i*37)%77-38)*toss+(s.i%3-1)*8*release}
    {@const fx=((s.c^1)-3.5)*18+(s.r-1)*3}
    {@const fy=((s.r+1+s.c%2)%3-1)*15+(s.c%3-1)*2}
    <clipPath id="{id}-cell{s.i}"><rect x={s.left} y={s.top} width={s.right-s.left+.025} height={s.bottom-s.top+.025}/></clipPath>
    <g transform="translate({mix(s.x+gap*release,fx,toss)} {mix(s.y+dy,fy,toss)-9*Math.sin(toss*Math.PI)}) rotate({turn}) translate({-s.x} {-s.y})">
      <use href="#{id}-cooked" clip-path="url(#{id}-cell{s.i})"/>
    </g>
  {/each}
  {#if p<.30}
    {@const n=Math.min(1,Math.floor(long))}
    {@const f=long-n}
    {@const along=ease(f,.08,.73)}
    {@const reset=ease(f,.76,1)}
    {@const edge=yEdges[n+1]}
    {@const x=88-176*(along-(n===0?reset:0))}
    {#if f>.08 && f<.76}<path d="M83 {edge}H{mix(83,-83,along)}" fill="none" stroke="#9f753c" stroke-width="1.1"/>{/if}
    <g opacity={1-ease(p,.272,.30)}><ChefKnife transform="translate({x} {edge-22*(1-ease(f,0,.08))-24*Math.sin(reset*Math.PI)+(n===0?19*reset:0)}) rotate(-37) scale(.63) translate(48 22)"/></g>
  {:else if p<.78}
    {@const n=Math.min(6,Math.floor(cross))}
    {@const f=cross-n}
    {@const down=part(f,.07,.69)-ease(f,.72,.90)}
    <g opacity={ease(p,.295,.316)-ease(p,.755,.78)}><ChefKnife transform="translate({mix(xEdges[n+1],xEdges[Math.min(7,n+2)],ease(f,.90,1))} {-43+85*down}) rotate(-92) scale(.67) translate(48 22)"/></g>
  {:else if sweep<1}
    {@const press=ease(sweep,0,.11)-ease(sweep,.87,1)}
    <g opacity={Math.min(1,3*press)}><ChefKnife transform="translate({mix(-103,85,ease(sweep,.07,.87))} {7-27*(1-press)+9*Math.sin(sweep*2*Math.PI)}) rotate(-78) scale(.68) translate(48 22)"/></g>
  {/if}
</g>
