<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { vessel, curry, bite, finished, groups, type Ingredient } from './SamlarKariKhmerRedCurryFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const pickX=[-29,30];
  const potX=82, potScale=.62;
  const garnish=[[-18,-4,-18],[6,-7,14],[-4,3,-8],[20,2,24]];
  const pieces=['onion','chicken','chicken','shoot','pepper','basil','shoot','basil'] as const;
  const land=[[-27,-2],[-38,-5],[-8,4],[-14,-8],[-43,3],[-25,3],[-37,0],[-8,-5]];
  const seen=new Set<string>();
  // Scoop the morsels closest to each dip; those actual morsels leave the pot.
  const portions=pickX.map(x=>pieces.map(kind=>{
    const source=groups[kind].filter(s=>!seen.has(kind+s.i)).reduce((closest,s)=>Math.hypot(s.x-x,s.y)<Math.hypot(closest.x-x,closest.y)?s:closest);
    seen.add(kind+source.i);
    return {kind,source};
  }));
  const t=(n:number)=>part(p,n*.39,n*.39+.39);
  function picked(kind:Ingredient,i:number){return portions.some((batch,n)=>t(n)>.21 && batch.some(b=>b.kind===kind && b.source.i===i));}
  const serve=$derived(ease(p,.80,.99));
  const bx=$derived(217-70*serve), by=$derived(115-8*serve), bs=$derived(.99+.15*serve);
  const amount=$derived(.50*ease(t(0),.67,.82)+.50*ease(t(1),.67,.82));
  function pose(n:number,f:number){
    const move=ease(f,.34,.62), dump=ease(f,.62,.70)-ease(f,.81,.90),back=ease(f,.84,1);
    const sx=potX+potScale*pickX[n], tx=bx+(n===0?-20:17);
    const x=mix(sx,tx,move)+back*(n===0?potX+potScale*pickX[1]-tx:24);
    const y=mix(103-25*(1-ease(f,.02,.20)),by-27,move)-36*Math.sin(Math.PI*move)-back*(n===0?9:30);
    return {x,y,dump,angle:36*dump,full:ease(f,.20,.33)-ease(f,.65,.82)};
  }
</script>

<g transform="translate({potX} 103) scale({potScale})" opacity={1-serve}>
  {@render vessel(curry)}{@render finished(picked)}{@render steam(10,-12,p)}
</g>
<g transform="translate({bx} {by}) scale({bs})">
  <g transform="translate(0 46) scale(1.02 .69)">{@render plate()}</g>
  {@render bowl()}
  {#if amount>0}
    <clipPath id="{id}-soup"><ellipse rx="65" ry="14.35"/></clipPath>
    <g clip-path="url(#{id}-soup)"><ellipse cx={-19*(1-amount)} cy={4*(1-amount)} rx={67*Math.sqrt(amount)} ry={16*Math.sqrt(amount)} fill={curry} stroke="#bb6139" stroke-width=".9"/>
      <path d="M-48 5 Q-40 9 -29 9 M17 -9 q12 0 17 2" fill="none" stroke="#e9a363" stroke-width="1.6" opacity={amount}/>
    </g>
  {/if}
</g>
{#each portions as batch,n (batch)}
  {@const f=t(n)}
  {@const a=pose(n,f)}
  {@const head=ease(f,.63,.69)}
  {@const tail=ease(f,.76,.83)}
  {@const ax=a.x+12*Math.cos(a.angle*Math.PI/180)}
  {@const ay=a.y+12*Math.sin(a.angle*Math.PI/180)}
  {#if f<1 && (n===0 || f>0)}
    {#if head>tail}<path d="M{ax} {ay} Q{ax+3} {ay+8} {ax+2} {by+1}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={curry} stroke-width="5.6"/>{/if}
    <g transform="translate({a.x} {a.y}) rotate({a.angle}) translate(11 1)" opacity={n?1-ease(f,.91,1):1}><KitchenLadle full={a.full} liquid={curry}/></g>
  {/if}
  {#each batch as item,j (item.source)}
    {#if f>.21}
      {@const gather=ease(f,.21,.33)}
      {@const fall=part(f,.64+j*.012,.74+j*.012)}
      {@const aboardX=(j%4-1.5)*3.9}
      {@const aboardY=-3+Math.floor(j/4)*2.5}
      {@const x=mix(mix(potX+potScale*item.source.x,a.x+aboardX+8*a.dump,gather),bx+bs*(n?-land[j][0]:land[j][0]),fall)}
      {@const y=mix(mix(103+potScale*item.source.y,a.y+aboardY+3*a.dump,gather),by+bs*(n?-land[j][1]:land[j][1]),fall*fall)}
      {@const size=mix(mix(potScale*(item.kind==='chicken'?.83:1),.48,gather),.86*bs,fall)}
      <g transform="translate({x} {y}) rotate({item.source.angle+17*a.dump*(1-fall)}) scale({size})">{@render bite(item.kind,item.source.i,1,.65)}</g>
    {/if}
  {/each}
{/each}
{#if amount>0}<g opacity={amount}>{@render steam(bx,by-17,p)}</g>{/if}
<g transform="translate({255-9*serve} {152-3*serve})" opacity={serve}>
  <g transform="scale(.60 .64)">{@render plate()}</g>
  {#each garnish as v (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]}) scale(.79)"><PadThaiBite kind="lime"/></g>{/each}
</g>
