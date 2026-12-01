<svelte:options namespace="svg" />
<script module lang="ts">
  import { broth,beef,meatSites,food,type Addition } from './VenezuelanSancochoFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  export { meats,addition,seasoning,dish,helping };
  const helpingKinds=['corn','yautia','squash','yam','cassava','leek','pepper','cilantro','cilantro','mince','scallion'] as const;
  const garnishSites=[[-28,0],[26,-4],[7,4],[-14,-7],[28,4],[12,-7],[-34,5],[2,-6],[-19,6],[1,8],[39,1]];
  const spins=(n:number,i:number)=>i*2.39996+n*.4;
</script>

{#snippet meats(turn=0)}
  {#each meatSites as pt,i (pt)}<g transform="translate({160+pt[0]+2*Math.sin(turn+i)*Math.sin(turn)} {112+pt[1]+Math.sin(turn)*1.8}) rotate({pt[2]+5*Math.sin(turn)}) scale(.72 .58)">{@render beef(i)}</g>{/each}
{/snippet}
<!-- All subsequent simmering and serving steps use the same positions reached by the tilted prep dish. -->
{#snippet addition(id:string,items:Addition[],t=1,turn=0)}
  {@const tilt=27*(ease(t,.045,.22)-ease(t,.756,.887))}
  {@const rad=tilt*Math.PI/180}
  {@const away=ease(t,.78,1)}
  {#if t<1}<g transform="translate({135-65*away} {63-21*away}) rotate({tilt}) translate(-48 0) scale(.80 .86)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each items as v,j (v.i)}
    {@const at=.20+.38*(1-Math.floor(j%7)/7)+.035*Math.floor(j/7)}
    {@const slide=ease(t,at-.137,at)}
    {@const fall=part(t,at,at+.132)}
    {@const dx=(-50+v.x*.79)*(1-slide)}
    {@const dy=v.y*.88*(1-slide)}
    {@const sx=135+dx*Math.cos(rad)-dy*Math.sin(rad)}
    {@const sy=63+dx*Math.sin(rad)+dy*Math.cos(rad)}
    {@const x=160+v.x*Math.cos(turn)-v.y*4*Math.sin(turn)}
    {@const y=112+v.x*.25*Math.sin(turn)+v.y*Math.cos(turn)}
    <g transform="translate({mix(sx,x,fall)} {mix(sy,y,fall*fall)}) rotate({(v.i%5-2)*9+tilt*(1-fall)+8*Math.sin(turn)}) scale({v.s*mix(1.34,1,fall)} {v.s*mix(1.34,.83,fall)})">{@render food(v.kind,id,v.i)}</g>
  {/each}
{/snippet}
{#snippet seasoning(amount:number)}
  {#each [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] as i (i)}
    {@const r=Math.sqrt((i+.5)/16)}
    {#if amount>i/16}<ellipse cx={160+51*r*Math.cos(spins(0,i))} cy={112+11*r*Math.sin(spins(0,i))} rx="1.15" ry=".76" fill={i<8?'#eee2b8':'#4c443c'} stroke="none"/>{/if}
  {/each}
{/snippet}
{#snippet helping(id:string,portion:number,index:number)}
  {#if portion>0}
    {#each helpingKinds as k,i (i)}
      {@const pos=garnishSites[i]}
      <g transform="translate({pos[0]*(index?-1:1)*portion} {pos[1]*portion}) rotate({(i%3-1)*11}) scale({(k==='corn'?1:k==='cilantro'?1.25:k==='leek'?.57:.83)*portion} {(k==='corn'?.83:k==='leek'?.49:.72)*portion})">{@render food(k,id,i)}</g>
    {/each}
    <g transform="translate({-5*portion} {-1*portion}) scale({.99*portion} {.74*portion})">{@render beef(index)}</g>
  {/if}
{/snippet}
{#snippet dish(id:string,level:number,index:number)}
  {@render bowl()}
  {#if level>0}<ellipse cy={4*(1-level)} rx={63*Math.sqrt(level)} ry={13.6*Math.sqrt(level)} fill={broth} stroke="none"/>
    <path d="M-48 -2q7 -4 16 -4m39 16q15 -.2 22 -3" fill="none" stroke="#ebc282" stroke-width="1.4" opacity={level}/>
  {/if}
  {@render helping(id,level,index)}
{/snippet}
