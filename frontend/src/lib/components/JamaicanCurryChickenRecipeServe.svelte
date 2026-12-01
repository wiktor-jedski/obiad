<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Storage from './BreadOmeletteLeftovers.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { meat, spuds, herbs, chicken, root, aromatic, sauce, finishedBites, gravy } from './JamaicanCurryChickenRecipeFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const scoops=[{bits:[8,9,18,16],from:[-38,10],to:-20},{bits:[10,11,15,17],from:[30,9],to:17}];
  const food=[...meat,...spuds].map((v,i)=>({x:v[0],y:v[1],potato:i>=meat.length,batch:scoops.findIndex(b=>b.bits.includes(i)),i}));
  const time=$derived(2*part(p,.035,.61));
  const k=$derived(Math.min(1,Math.floor(time)));
  const f=$derived(time-k);
  const cold=$derived(ease(p,.65,.79));
  const px=$derived(86-198*cold);
  const sx=$derived(mix(226,74,cold));
  const sy=$derived(mix(137,144,cold));
  const plateSize=$derived(1.13-.14*cold);
  const scoopX=(j:number)=>px+.61*scoops[j].from[0];
  const scoopY=(j:number)=>99+.61*scoops[j].from[1];
  const tip=$derived(43*(ease(f,.56,.67)-ease(f,.76,.87)));
  const carry=$derived(ease(f,.23,.57));
  const back=$derived(ease(f,.84,1));
  const x=$derived(mix(mix(scoopX(k),sx+scoops[k].to*plateSize,carry),k?sx+72:scoopX(1),back));
  const y=$derived(mix(mix(scoopY(k)-20*(1-ease(f,.02,.15)),sy-28,carry)-32*Math.sin(Math.PI*carry),k?69:scoopY(1)-20,back));
  const lipX=$derived(x+12*Math.cos(tip*Math.PI/180));
  const lipY=$derived(y+12*Math.sin(tip*Math.PI/180));
</script>

{#snippet bite(isPotato:boolean)}{#if isPotato}{@render root(1)}{:else}{@render chicken(1,1)}{/if}{/snippet}
{#snippet leftovers()}
  <g transform="scale(.54 .66)">{@render sauce(1,1)}{@render finishedBites(1,1)}</g>
{/snippet}

<g transform="translate({px} 99) scale(.61) translate(-160 -93)">{@render pot('#776a57')}
  <g transform="translate(160 93)">{@render sauce(1,1)}
    {#each herbs as s (s.i)}<g transform="translate({80*s.x} {15*s.y}) rotate({s.angle}) scale(.8)">{@render aromatic(s.i,1)}</g>{/each}
    {#each food as s (s.i)}{#if s.batch===-1}<g transform="translate({s.x} {s.y}) rotate({(s.i%4-1.5)*9}) scale({s.potato?.88:.98})">{@render bite(s.potato)}</g>{/if}{/each}
    {@render steam(-11,-20,p)}
  </g>
</g>
<g transform="translate({sx} {sy}) scale({plateSize})">
  {@render plate()}
  {#each scoops as b,j (b)}
    {@const spread=ease(time-j,.666,.81)}
    {#if spread>0}<g transform="translate({b.to+8} 0) scale({.29*Math.sqrt(spread)} {.47*Math.sqrt(spread)})">{@render sauce(1,1)}</g>{/if}
  {/each}
</g>
{#if p>=.035 && time<2}
  {@const head=ease(f,.62,.666)}
  {@const tail=ease(f,.744,.80)}
  {#if head>tail}<path d="M{lipX} {lipY} q1 7 0 {sy-lipY}" fill="none" stroke={gravy} stroke-width="4.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  <g transform="translate({x} {y}) rotate({tip}) translate(11 1)" opacity={ease(time,0,.06)-ease(time,1.90,2)}><KitchenLadle full={ease(f,.13,.24)-ease(f,.63,.77)} liquid={gravy}/></g>
{/if}
{#each scoops as b,batch (b)}
  {@const g=part(time-batch)}
  {@const gather=ease(g,.135,.235)}
  {#each b.bits as index,j (index)}
    {@const s=food[index]}
    {@const release=part(g,.609+j*.014,.742+j*.014)}
    {@const dx=(-4+j*2.7)*(1-release)+10*release}
    {@const lx=x+dx*Math.cos(tip*Math.PI/180)}
    {@const ly=y-2+dx*Math.sin(tip*Math.PI/180)}
    {@const tx=sx+plateSize*(b.to+(j%2?14:-5))}
    {@const ty=sy+plateSize*(-6+11*Math.floor(j/2))}
    <g transform="translate({mix(mix(px+.61*s.x,lx,gather),tx,release)} {mix(mix(99+.61*s.y,ly,gather),ty,release*release)}) rotate({(index%4-1.5)*9+gather*(1-release)*tip}) scale({mix(.61*(s.potato?.88:.98),plateSize*(s.potato?.80:.93),release)})">{@render bite(s.potato)}</g>
    {#if release>0 && j%2===0}<g transform="translate({tx+5} {ty-3}) scale(.65)" opacity={release}>{@render aromatic(index,1)}</g>{/if}
  {/each}
{/each}
{#if time>.8}<g opacity={ease(time,.8,1)}>{@render steam(sx-8,sy-16,p)}</g>{/if}
{#if p>.65}
  <g transform="translate({105+220*(1-cold)} 18) scale(.66)"><Storage step={6} progress={part(p,.77,.99)} {leftovers}/></g>
{/if}
