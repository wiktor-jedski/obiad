<svelte:options namespace="svg" />
<script module lang="ts">
  import {sites} from './MejadraKitchen.svelte';
  import {ring} from './FlamicheFood.svelte';
  import {bean} from './EasyWhiteBeanSoupFood.svelte';
  import {chunk} from './RatatouilleFood.svelte';
  import {ease} from './ZucchiniKitchen.svelte';
  export {morsel, broth, surface, pistou};
  export type Kind='leek'|'courgette'|'cannellini'|'pod'|'tomato';
  export const kinds:Kind[]=['leek','courgette','cannellini','pod','tomato'];
  const counts=[10,12,12,8,8];
  // The same positions follow the vegetables from the initial sauté through serving.
  const positions=sites(50);
  export const vegetables=kinds.flatMap((kind,k)=>Array.from({length:counts[k]},(_,i)=>{
    const n=counts.slice(0,k).reduce((a,b)=>a+b,0)+i;
    return {...positions[(n*17)%50],i,kind,key:n};
  }));
  export type Vegetable=typeof vegetables[number];
  export const gold='#dba84f', finished='#a5a451', paste='#829747';
  const flecks=sites(33);
  export function orbit(s:Vegetable,angle:number){
    const a=angle*(1+.12*(s.i%3));
    return {x:64*(s.x*Math.cos(a)-s.y*Math.sin(a)),y:13*(s.x*Math.sin(a)+s.y*Math.cos(a))};
  }
</script>

{#snippet morsel(kind:Kind,i:number,soft=0)}
  {#if kind==='leek'}<g transform="scale(.86 .8)">{@render ring(i,soft)}</g>
  {:else if kind==='courgette'}<g transform="scale({.55-.05*soft} {.55-.11*soft})">{@render chunk('zucchini',i)}</g>
  {:else if kind==='cannellini'}<g transform="scale(.81 .78)">{@render bean(i)}</g>
  {:else if kind==='pod'}<g transform="scale(1 {1-.12*soft})"><path d="M-7 -2.4 Q-2 -3.4 6 -2.7 Q8 -1.6 7 1.7 Q2 3.2 -6 2.4Z" fill={soft>.5?'#719249':'#629c48'} stroke="#476b36" stroke-width=".95"/><path d="M-5 -.8Q1 -1.8 5 -1.4" stroke="#b2ca81" stroke-width="1"/><ellipse cx="6.4" cy="-.5" rx="1.6" ry="2.2" fill="#d3dca2" stroke="#739455" stroke-width=".7"/></g>
  {:else}<g transform="scale(.65 {.64-.09*soft})">{@render chunk('tomato',i,soft)}</g>{/if}
{/snippet}

{#snippet broth(id:string,level:number,green:number)}
  <clipPath id={id}><ellipse rx="71.5" ry="18"/></clipPath>
  {#if level>0}<g clip-path="url(#{id})"><g transform="translate(0 {35.5*(1-level)})">
    <ellipse rx="71.5" ry="18" fill={gold} stroke="none"/><ellipse rx="71.5" ry="18" fill={finished} opacity={green} stroke="none"/>
    <path d="M-57 -4q6 -3 13 -4m55 -6q9 .3 16 2m25 15q-6 3.5 -14 4M-16 13q6 1 11 .8" stroke="#f3d288" opacity=".77" stroke-width="1.6"/>
    {#if green>0}<g opacity={green}>{#each flecks as f (f.i)}<path d="m-1 0 1.7 -.35" transform="translate({64*f.x} {14*f.y}) rotate({f.angle})" stroke="#738144" stroke-width="1.1"/>{/each}</g>{/if}
  </g></g>{/if}
{/snippet}
{#snippet surface(soft:number,swirl=0,baseOnly=false)}
  {#each vegetables as s (s.key)}
    {#if !baseOnly || s.kind==='leek' || s.kind==='courgette'}
      {@const pos=orbit(s,swirl)}
      <g transform="translate({pos.x} {pos.y}) rotate({s.angle+12*Math.sin(swirl)})">{@render morsel(s.kind,s.i,soft)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet pistou(smooth:number,cheese=0)}
  {#if smooth>0}<g transform="scale({.1+.90*smooth} {.25+.75*smooth})" opacity={ease(smooth,0,.2)}>
    <path d="M-58 1Q-61 -5 -48 -8Q-37 -14 -20 -10Q-6 -15 5 -12Q20 -15 35 -10Q47 -12 54 -5Q66 .5 57 5Q47 11 30 10Q15 16 -1 12Q-15 17 -31 11Q-47 13 -54 7Q-62 6 -58 1Z" fill={paste} stroke="#687840" stroke-width="1.4"/>
    <path d="M-48 -2q8 -5 19 -4m6 11q12 3 21 0m18 -10q8 -2 17 2m2 6q8 1 13 -2" fill="none" stroke={cheese>.5?'#b8bd78':'#a7b768'} stroke-width="1.9"/>
    {#each flecks as f (f.i)}<path d="m-1.1 .1 2 -.5" transform="translate({53*f.x} {9*f.y}) rotate({f.angle})" stroke={f.i%4===0?'#d2ba77':'#637e3f'} stroke-width="1.15"/>{/each}
  </g>{/if}
{/snippet}
