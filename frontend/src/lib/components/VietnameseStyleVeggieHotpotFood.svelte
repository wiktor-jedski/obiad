<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { leaf } from './ThaiFriedRiceWithPrawnsPeasFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { morsel };
  export type Kind='mince'|'squash'|'beans'|'onions'|'leaves';
  export type Spot={kind:Kind;i:number;x:number;y:number;angle:number};
  export const cx=144,cy=118,broth='#b7793e';
  function places(kind:Kind,n:number,turn:number):Spot[] {
    const c=Math.cos(turn),s=Math.sin(turn);
    return sites(n).map(v=>({kind,i:v.i,x:62*(v.x*c-v.y*s),y:11.2*(v.x*s+v.y*c),angle:v.angle})).sort((a,b)=>a.y-b.y);
  }
  export const food={mince:places('mince',31,.5),squash:places('squash',10,.87),beans:places('beans',22,1.35),onions:places('onions',19,-1.7),leaves:places('leaves',7,2.1)};
  export function rotated(v:Spot,turn:number){
    const a=turn*(1.15+.09*(v.i%4)),c=Math.cos(a),s=Math.sin(a);
    return {x:v.x*c-v.y*5.5*s,y:v.x*s/5.5+v.y*c};
  }
  export const finished=Object.values(food).flat().map(v=>({...v,...rotated(v,v.kind==='leaves'?0:1)}));
</script>

{#snippet morsel(kind:Kind,i:number,cook:number)}
  {#if kind==='squash'}<g transform="rotate({i%2?7:-9}) scale({.91+.06*(i%3)} {.88-.16*cook})">{@render cube()}<path d="M-7 3q4 2 7 2" fill="none" stroke="#e99c44" stroke-width="1.7" opacity={cook}/></g>
  {:else if kind==='beans'}
    <path d="M-5 -2.2l3.7 -1.6 6.4 1.9 .1 4L.9 4.1 -5 1.9Z" fill={`hsl(${mix(110,84,cook)} 34% ${mix(44,40,cook)}%)`} stroke="#48683b" stroke-width="1.1"/>
    <ellipse cx="2.4" cy=".1" rx="2.7" ry="3.15" transform="rotate(-16 2.4 .1)" fill={cook>.6?'#b8c386':'#c6da97'} stroke="#67864a" stroke-width=".8"/>
    <path d="M2 -1q1 0 1.1 1.9" fill="none" stroke="#e6e5ad" stroke-width="1.2"/>
  {:else if kind==='onions'}{@render ring(i%4===0?0:1+i%2)}
  {:else if kind==='leaves'}<g transform="scale(.60 .57)">{@render leaf()}</g>
  {:else}
    <path d={i%2?'M-3 -1.4l2 -1.2 3.8 1.1 -.7 2.2 -3.4 .4Z':'M-2.4 -1.8l3.3 -.5 1.7 2.4 -2.1 1.5 -3 -1Z'} fill={i%2?`hsl(39 70% ${mix(73,61,cook)}%)`:`hsl(46 64% ${mix(88,69,cook)}%)`} stroke={i%2?'#b18c52':'#b89f70'} stroke-width=".72"/>
  {/if}
{/snippet}
