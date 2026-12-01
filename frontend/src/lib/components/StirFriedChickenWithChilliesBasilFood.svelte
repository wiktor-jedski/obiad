<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import { leaf } from './MediterraneanPastaSaladFood.svelte';
  import { morsel } from './ChickenInChineseStyleWithPeanutsFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { bite };
  export type Kind='garlic'|'shallot'|'chicken'|'chilli'|'basil';
  export type Bite={kind:Kind;i:number;x:number;y:number;angle:number;size:number;order:number};
  function batch(kind:Kind,coords:number[][]):Bite[]{return coords.map(([x,y,angle,size],i)=>({kind,i,x,y,angle,size,order:i/(coords.length-1)}));}
  function scatter(kind:Kind,n:number,a:number,size:number){return batch(kind,sites(n).map(s=>[73*(s.x*Math.cos(a)-s.y*Math.sin(a)),16*(s.x*Math.sin(a)+s.y*Math.cos(a)),s.angle*.69,size*(.85+.11*(s.i%4))]));}
  // Four pieces within each reach of the slotted spoon. The broadest chunk, at the
  // near edge of the wok, is the one checked by the probe after the second fry.
  export const chicken=batch('chicken',[
    [-64,-2,10,.79],[-40,-10,-12,.89],[-48,8,-17,.90],[-25,3,7,.82],
    [-13,-11,11,.83],[-12,12,4,.93],[4,2,-13,.86],[15,-11,10,.91],
    [43,-8,6,.86],[65,-1,-12,.83],[50,8,14,.86],[27,14,-7,1.22]
  ]);
  export const food=[...scatter('garlic',16,.8,1),...scatter('shallot',14,1.75,.78),...chicken,
    ...scatter('chilli',12,2.4,.87),...scatter('basil',11,3.8,.56)].sort((a,b)=>a.y-b.y);
</script>

{#snippet bite(s:Bite,cook:number,sauce:number,wilt:number)}
  {#if s.kind==='chicken'}
    {@render cube(cook,.25*sauce)}
    <path d="M-9 -4 L-3 -8 Q-1 -9 2 -8 L9 -5 Q11 -3 10 0 L8 6 L-2 8 L-9 4Z" fill="#713a21" stroke="none" opacity={.13*cook+.34*sauce}/>
    <g opacity={cook} stroke-linecap="round" fill="none"><path d="M-7 1 l2.2 1 M4 -5 l2 1 M3 4 l1.6 -.7" stroke="#9b5836" stroke-width="1.7"/><path d="M-5 -4 q2 -2 4 -2" stroke="#ffd49a" stroke-width="1.3"/></g>
  {:else if s.kind==='shallot'}{@render morsel('shallot',s.i,cook,0,sauce)}
  {:else if s.kind==='garlic'}
    <path d={s.i%2?'M-4 -1 l2.4 -2.4 4.7 1.1 .7 3.2 -3.2 1.5 -4.4 -1Z':'M-3.8 -2.5 l5.4 -.8 2.4 2.1 -1.6 3.7 -5.3 -.5Z'} fill={`rgb(${mix(247,218,cook)} ${mix(230,161,cook)} ${mix(185,77,cook)})`} stroke={cook>.6?'#aa7039':'#bd9f73'} stroke-width=".9"/>
    <path d="m-2 -1.5 2.4 -.5" stroke="#f9dc9d" stroke-width="1"/>
  {:else if s.kind==='chilli'}
    <path d="M-16 -2 Q-12 -4 -6 -1 Q4 4 16 -2 Q9 5 -1 4 Q-8 3 -13 1 Q-16 0 -16 -2Z" fill={sauce>.6?'#c14a32':'#db593b'} stroke="#943b2b" stroke-width=".9"/>
    <path d="M-12 -.8 Q-4 3 3 2.7" fill="none" stroke="#f0a36b" stroke-width="1.05"/>
  {:else}
    <g transform="rotate({9*wilt}) scale({1-.10*wilt} {1-.38*wilt})">{@render leaf()}<path d="M-18 2 Q-15 -8 -4 -10 Q10 -13 20 -3 Q14 8 3 10 Q-10 13 -18 2Z" fill="#275438" stroke="none" opacity={.30*wilt}/></g>
  {/if}
{/snippet}
