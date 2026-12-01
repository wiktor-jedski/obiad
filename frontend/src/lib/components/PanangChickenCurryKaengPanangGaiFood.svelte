<svelte:options namespace="svg" />
<script module lang="ts">
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  import { pod } from './LiegeoiseSaladFood.svelte';
  import { ribbon } from './BeefRendangFood.svelte';
  import { bite } from './SamlarKariKhmerRedCurryFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { rings, foodDefs, strip, morsel, sauceGlints };
  export const edges=[94,107,120,133,146,159,172,185,198,214];
  // Midpoints follow the taper of the original breast, for lifting each slice by its centre.
  const midY=[124,121,121,121,122,126,129,133,139];
  export const milk='#fff2d6', curry='#d57b49', amber='#8f562f';
  export type Kind='chicken'|'bean'|'leaf'|'basil';
  const group=(kind:Kind, pts:number[][])=>pts.map(([x,y,a],i)=>({kind,i,x,y,a,key:kind+i}));
  export const pieces=[
    ...group('chicken',[[-38,-5,-12],[-14,-8,14],[12,-9,-10],[34,-5,18],[-28,3,7],[1,1,-9],[31,6,-13],[-12,8,2],[9,9,16]]),
    ...group('bean',[[-43,1,7],[-26,-9,18],[-8,-5,-15],[19,-5,9],[42,-2,-18],[-31,6,-14],[-7,6,16],[19,4,0],[39,4,14],[6,-10,5]]),
    ...group('leaf',[[-32,-7,11],[-22,2,6],[-8,-9,-18],[11,-4,13],[25,8,-2],[36,-3,27],[-7,11,7]]),
    ...group('basil',[[-35,1,13],[-13,-7,20],[12,7,5],[34,-1,-19],[-6,6,-24]])
  ].sort((a,b)=>a.y-b.y);
</script>

{#snippet rings(dry=false)}
  <path d="M-7 0C-6 -4 -1 -6 4 -4C9 -3 8 .7 3 3.5C-3 6 -8 4 -7 0ZM-4 .2C-4 2.4 -.8 2.9 2 1.4C5 -.2 5.2 -1.7 2.8 -2C.2 -2.7 -3 -1.8 -4 .2Z" fill-rule="evenodd" fill={dry?'#9b4935':'#e75339'} stroke={dry?'#773a2c':'#a53a29'} stroke-width="1"/>
  <path d="M-5 -.7q3 -2.7 7 -2.5" fill="none" stroke={dry?'#c88051':'#ffb071'} stroke-width="1.2"/><ellipse cx="2.7" cy="1.3" rx="1.3" ry=".8" fill="#f5d490" stroke="none"/>
{/snippet}
{#snippet foodDefs(id:string)}
  <defs>
    <g id="{id}-raw"><ChickenBreast/></g><g id="{id}-brown"><ChickenBreast cooked/></g>
    <clipPath id="{id}-outline"><path d={breastOutline}/></clipPath>
    {#each edges.slice(0,-1) as left,i (left)}<clipPath id="{id}-slice{i}"><rect x={left} y="86" width={edges[i+1]-left} height="71"/></clipPath>{/each}
    <clipPath id="{id}-bean0"><rect x="-41" y="-22" width="43" height="32"/></clipPath><clipPath id="{id}-bean1"><rect x="2" y="-22" width="45" height="32"/></clipPath>
  </defs>
{/snippet}
{#snippet strip(id:string,i:number,brown:number,cut:number)}
  <g clip-path="url(#{id}-slice{i})">
    <use href="#{id}-raw"/>{#if brown>0}<use href="#{id}-brown" opacity={brown}/>{/if}
    {#if cut>0}<g clip-path="url(#{id}-outline)" opacity={cut} fill="none">
      <path d="M{edges[i]+1.2} 88v68" stroke={brown>.5?'#f2d3a6':'#f6c6b5'} stroke-width="2.5"/>
      <path d="M{edges[i+1]-.65} 88v68" stroke={brown>.5?'#a16a40':'#b57869'} stroke-width="1.3"/>
    </g>{/if}
  </g>
{/snippet}
{#snippet morsel(id:string,kind:Kind,i:number,cook=1)}
  {#if kind==='chicken'}
    <g transform="rotate(83) scale(.48 .48) translate({-(edges[i]+edges[i+1])/2} {-midY[i]})">{@render strip(id,i,cook,1)}</g>
  {:else if kind==='bean'}
    <g transform="scale(.48 .64) translate({i%2?-23:19} {i%2?7:0})"><g clip-path="url(#{id}-bean{i%2})">{@render pod(cook)}</g></g>
  {:else if kind==='leaf'}<g transform="scale(.62)">{@render ribbon(i)}</g>
  {:else}<g transform="scale(.68 .64)">{@render bite('basil',i,cook)}</g>{/if}
{/snippet}
{#snippet sauceGlints()}
  <path d="M-46 0 q4 -4 10 -5 m57 -3 9 2 M-19 10 q9 2 16 1 m32 -4 6 -2" fill="none" stroke="#edaf76" stroke-width="1.3"/>
  <g stroke="none" fill="#b95832"><ellipse cx="-31" cy="3" rx="3" ry="1.1"/><ellipse cx="18" cy="6" rx="2.6" ry="1"/><ellipse cx="-3" cy="-7" rx="2.1" ry=".8"/></g>
{/snippet}
