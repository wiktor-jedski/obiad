<svelte:options namespace="svg" />
<script module lang="ts">
  import SalmonFillet from './SalmonFillet.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import { vegetable } from './YakiUdonFood.svelte';
  import { cob } from './ThaiPorkPeanutCurryFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export type Cut = 'shiitake' | 'corn' | 'salmon';
  const foods: Cut[] = ['shiitake','corn','salmon'];
  export const edges = {
    shiitake: [-14,-8,-3,2,7,15], corn: [-16,-9,-2,5,12,20], salmon: [-37,-24,-12,0,12,23,37],
  };
  // Upper and lower edges of the cut through the cap, cob or fillet. The new
  // face unfolds into the gap, without stretching the intact ingredient.
  const sections = {
    shiitake: [[-6.1,3.2],[-9.5,8],[-10,6.6],[-8.2,3.3]],
    corn: [[-3.5,5.7],[-4.0,4.7],[-3.4,3.4],[-2.8,1.8]],
    salmon: [[-19.5,3.8],[-19.5,6.1],[-17.9,6.8],[-12.6,6.7],[-8.7,5.3]],
  };
  export const portions = [[-34,-6],[33,-6],[-34,7],[32,7]];
  export const offsets = [[0,0],[-16,-1],[17,-3],[11,4],[-2,1]];
  export const stockColor = '#dfb66a', soupColor = '#cd7547', seasonedColor = '#bd6b40';
  const oil = sites(28);
  export { definitions, slice, bite, portion, surface };
</script>

{#snippet definitions(id:string)}
  <defs>
    <g id="{id}-shiitake" transform="rotate(9)">{@render vegetable('shiitake',0)}</g>
    <g id="{id}-corn">{@render cob(1)}</g>
    <g id="{id}-salmon"><SalmonFillet/></g><g id="{id}-cooked"><SalmonFillet cooked/></g>
    {#each foods as kind (kind)}
      {#each edges[kind].slice(1) as right,i (right)}
        <clipPath id="{id}-{kind}-section{i}"><rect x={edges[kind][i]} y="-24" width={right-edges[kind][i]} height="42"/></clipPath>
      {/each}
    {/each}
  </defs>
{/snippet}

{#snippet slice(id:string,kind:Cut,i:number,spread:number,cooked=0)}
  {@const last=i===edges[kind].length-2}
  {@const seam=last?i-1:i}
  {@const x=edges[kind][seam+1]}
  {@const top=sections[kind][seam][0]}
  {@const bottom=sections[kind][seam][1]}
  {@const mid=(top+bottom)/2}
  {@const radius=(bottom-top)/2}
  <g clip-path="url(#{id}-{kind}-section{i})">
    <use href="#{id}-{kind}"/>
    {#if kind==='salmon' && cooked>0}<use href="#{id}-cooked" opacity={cooked}/>{/if}
  </g>
  {#if spread>0}
    <g transform="translate({x} 0) scale({(last?-1:1)*spread} 1)" stroke-width=".65">
      {#if kind==='corn'}
        <ellipse cx=".8" cy={mid} rx="2.9" ry={radius} fill="#f2cf66" stroke="#b58e44"/>
        <ellipse cx=".9" cy={mid} rx="1.2" ry={radius*.52} fill="#fff0bb" stroke="#e9bb60"/>
        {#each [0,60,120,180,240,300] as a (a)}
          <path d="M{.85+1.6*Math.cos(a*Math.PI/180)} {mid+.61*radius*Math.sin(a*Math.PI/180)} l{.83*Math.cos(a*Math.PI/180)} {.24*radius*Math.sin(a*Math.PI/180)}" stroke="#ba9749"/>
        {/each}
      {:else if kind==='shiitake'}
        <path d="M0 {top} Q3.8 {top+1} 4.1 {mix(top,bottom,.58)} Q3.2 {mid+2.7} 1.7 {mid+2.6} L1.6 {bottom} Q.6 {bottom+1.8} -.5 {bottom}Z" fill="#e6d3ac" stroke="#846649"/>
        <path d="M.2 {top+.65} Q3.5 {top+1.1} 3.9 {mix(top,bottom,.58)}" fill="none" stroke="#936442" stroke-width="1.45"/>
        <path d="M.6 {mid+1.4} l2 -1.7 M.7 {mid+1.4} l.7 -2.7" stroke="#bb9c78"/>
      {:else}
        <path d="M0 {top} Q3 {top+.4} 4.3 {mid-1} L4.8 {bottom-2} Q3.7 {bottom+.9} -.3 {bottom}Z" fill={`rgb(${mix(250,248,cooked)} ${mix(161,193,cooked)} ${mix(130,155,cooked)})`} stroke="#ab7158"/>
        <path d="M.2 {mix(top,bottom,.28)} Q2.2 {mid-3} 3.8 {mid} M.6 {mix(top,bottom,.59)} Q2.7 {mid+4} 4.4 {bottom-2}" stroke="#ffe0bd" stroke-width="1.35" fill="none"/>
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet bite(id:string,j:number,k:number,soft=1,cooked=1)}
  {#if k===0}<g transform="rotate({j%2?4:-4}) scale(.78 .56)"><NoodleNest bend={soft}/></g>
  {:else}
    {@const kind=k===4?'salmon':k===1?'shiitake':'corn'}
    {@const col=k===4?(j===3?1:2+j%3):1+(j+k)%3}
    {@const cx=(edges[kind][col]+edges[kind][col+1])/2}
    {@const s=k===4?(j===3?.89:.75):k===1?.79:.84}
    <g transform="rotate({(k===4?71:k===1?-49:40)+(j%2?9:-9)}) scale({s}) translate({-cx} {k===4?5:1})">
      {@render slice(id,kind,col,1,cooked)}
    </g>
  {/if}
{/snippet}

{#snippet portion(id:string,j:number)}
  {#each offsets as xy,k (xy)}<g transform="translate({xy[0]} {xy[1]})">{@render bite(id,j,k)}</g>{/each}
{/snippet}

{#snippet surface(cx:number,cy:number,rx:number,ry:number,color:string,rich:number)}
  <ellipse {cx} {cy} {rx} {ry} fill={color} stroke="none"/>
  <g stroke="none" opacity={.38+.48*rich}>
    {#each oil as d (d.i)}<ellipse cx={cx+.93*rx*d.x} cy={cy+.86*ry*d.y} rx={rx*(.010+d.i%3*.008)} ry={ry*(.023+d.i%3*.009)} fill={d.i%3?'#f9c271':'#9b5430'}/>{/each}
  </g>
{/snippet}
