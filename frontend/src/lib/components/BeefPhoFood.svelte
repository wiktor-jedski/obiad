<svelte:options namespace="svg" />
<script module lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { peeledGinger, gingerOutline } from './KidneyBeanCurryFood.svelte';
  import { wholeSpice } from './BeefRendangFood.svelte';
  import { bowl } from './ZucchiniKitchen.svelte';
  export { definitions, aromatic, item, pot, soupBowl, noodles, slice };
  export const stock='#c68a49', seasoned='#ac713b';
  // Whole bulb and root stay in their own coordinate systems until the knife frees a section.
  export const rootEdges=[-38,-10,13,39];
  export const pieces=[0,1,2,3,4,5,6];
  export const centers=[[-19,-17],[19,-17],[-19,15],[19,15],[-24,0],[1,-1],[25,0]];
  export const vegetables=[[-54,-5,-16],[-16,-12,14],[18,10,-10],[52,-3,25],[-41,12,22],[9,-11,-12],[-8,10,19]];
  const spices=[['cinnamon',-36,-6,-12],['anise',12,-9,16],['anise',44,5,0],['clove',-57,7,21],['clove',23,11,-37],['clove',62,-6,9],['clove',-1,2,29]] as const;
  export const items=[...vegetables.map(([x,y,a],i)=>({kind:'veg',x,y,a,i})),...spices.map(([kind,x,y,a],i)=>({kind,x,y,a,i:i+7})),...Array.from({length:18},(_,j)=>({kind:'seed',x:61*Math.cos(j*2.4)*Math.sqrt((j+.5)/18),y:15*Math.sin(j*2.4)*Math.sqrt((j+.5)/18),a:j*47,i:j+14}))];
  export const seasoning=items.slice(7);
  export const veg=items.slice(0,7);
  export const bowls=[80,240], bowlY=136;
  export const servings=[[-39,0,-13],[-24,-4,-10],[-8,-5,-3],[8,-4,4],[24,-3,12],[39,1,15]];
</script>

{#snippet definitions(id:string)}
  <defs>
    <g id="{id}-bulb"><g transform="translate(-148 -117)">{@render peeledOnion()}</g></g>
    <g id="{id}-root">{@render peeledGinger()}</g>
    <clipPath id="{id}-skin"><path d={gingerOutline}/></clipPath>
    {#each pieces as i (i)}
      <clipPath id="{id}-piece{i}">{#if i<4}<rect x={i%2?0:-45} y={i<2?-43:0} width="45" height="43"/>{:else}<rect x={rootEdges[i-4]} y="-31" width={rootEdges[i-3]-rootEdges[i-4]} height="55"/>{/if}</clipPath>
    {/each}
  </defs>
{/snippet}
{#snippet aromatic(id:string,i:number,face:number,char=0)}
  <g transform="translate({-centers[i][0]} {-centers[i][1]})"><g clip-path="url(#{id}-piece{i})">
    {#if i<4}
      <use href="#{id}-bulb"/>
      <g transform="scale({i%2?1:-1} {i<2?-1:1})" opacity={face}>
        <path d="M.7 .6L34 .7Q34 13 24 20Q16 27 1 28Z" fill="#fcf0ce" stroke="#bca776" stroke-width="1.1"/>
        <path d="M1 22Q18 20 27 2M1 16Q14 13 19 2M1 9Q9 8 11 2" fill="none" stroke="#ccb88a" stroke-width="1.2"/>
        <path d="M4 23q9 1 16 -6l6 -9l-7 4l-3 5l-8 2Z M29 3l3 -.5l-2 7l-4 3Z M6 2l8 1l-4 3Z" fill="#4d3222" stroke="#774b29" stroke-width="1.2" opacity={char}/>
      </g>
    {:else}
      <use href="#{id}-root"/>
      <g clip-path="url(#{id}-skin)"><path d="M{rootEdges[i-4]+1.2} -28v46 M{rootEdges[i-3]-1.2} -28v46" stroke="#ffebac" stroke-width="2.3" opacity={face}/>
        <path d="M{centers[i][0]-8} 5q2 -6 6 -5l5 2l5 -3l3 2l-4 5l-5 .3l-5 3Z" fill="#623b23" stroke="#966333" stroke-width="1.6" opacity={char}/></g>
    {/if}
  </g></g>
{/snippet}
{#snippet item(id:string,food:typeof items[number],char=1)}
  {#if food.kind==='veg'}<g transform="scale({food.i<4?.70:.78})">{@render aromatic(id,food.i,1,char)}</g>
  {:else if food.kind==='seed'}<g stroke="#8f6938" stroke-width=".8"><ellipse rx="3" ry="2.5" fill="#cbad68"/><path d="M-1 -1.6q-1 1.8 .4 3.2m1 -3q-.2 1.4 1 2.4" fill="none"/></g>
  {:else}{@render wholeSpice(food.kind)}{/if}
{/snippet}
{#snippet pot(level:number,color=stock)}
  <g transform="translate(-160 -112)"><SoupVessel fill="#816f5d"/></g>
  {#if level>0}<g transform="translate(0 {3.4*(1-level)}) scale({Math.sqrt(level)})"><ellipse rx="61" ry="15.4" fill={color} stroke="none"/><path d="M-50 -3q9 -5 19 -5m42 19q13 1 27 -3" stroke="#f1c48b" fill="none" stroke-width="1.3"/></g>{/if}
{/snippet}
{#snippet soupBowl(fill:number)}
  {@render bowl()}
  {#if fill>0}<ellipse rx={64*Math.sqrt(fill)} ry={14.2*Math.sqrt(fill)} fill={seasoned} stroke="none"/>{/if}
{/snippet}
{#snippet noodles()}<g transform="scale(1.40 .93)"><NoodleNest/></g>{/snippet}
{#snippet slice(cook:number)}
  <path d="M-4 -14 Q.3 -17 4 -14 Q7 -11 4 -4 Q2.5 .5 5.2 6 Q7 11 3 14 Q-.5 17 -4.7 14 Q-7 12 -5.3 7 Q-2.6 1 -4.8 -4 Q-7 -10 -4 -14Z" fill={`rgb(${193-30*cook} ${81+42*cook} ${84+18*cook})`} stroke={`rgb(${133-19*cook} ${58+27*cook} ${59+15*cook})`} stroke-width="1.05"/>
  <path d="M-3.8 -11q3.3 3.3 2.1 8m.5 5q2 4 .3 8M2.4 -11l-.7 3" fill="none" stroke={cook>.6?'#ddbf9c':'#f3bbb0'} stroke-width="1.45"/>
{/snippet}
