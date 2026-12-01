<svelte:options namespace="svg" />
<script module lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  import { leaf } from './MediterraneanPastaSaladFood.svelte';
  import { sirloin } from './BeefAndBroccoliStirFryFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { broccoliDefs, segment, bite };
  export const broccoliEdges=[-73,-40,-8,24,76];
  const starts=broccoliEdges.slice(0,-1);
  export type Kind='noodles'|'aromatic'|'steak'|'broccoli'|'basil';
  type Food={kind:Kind; i:number; x:number; y:number; angle:number; size:number; order:number};
  function batch(kind:Kind, positions:number[][]):Food[]{
    return positions.map(([x,y,angle,size],i)=>({kind,i,x,y,angle,size,order:i/(positions.length-1)}));
  }
  // Layer noodles underneath the toppings. The largest steak strip stays visible
  // near the front right for the probe, including after the toss.
  export const food:Food[]=[
    ...batch('noodles',[[-34,-1,-10,1.08],[31,-3,8,1.09],[0,6,-3,1.12]]),
    ...batch('aromatic',sites(44).map(s=>[s.x*75,s.y*15,s.angle,.70+s.i%3*.09])),
    ...batch('steak',[[-55,-4,-12,.85],[-32,-11,12,.87],[-6,-11,-6,.90],[25,-12,9,.86],[53,-6,-12,.88],[-45,10,9,.88],[-16,4,-16,.84],[13,-1,0,.85],[55,5,7,.80],[28,11,-7,1.06]]),
    ...batch('broccoli',[[-34,2,18,.64],[-10,11,9,.59],[46,-6,-12,.61],[3,-12,-12,.59],[65,0,13,.53],[7,10,-16,.57],[-24,-8,5,.62],[-62,2,11,.58]]),
    ...batch('basil',[[-35,6,-15,.59],[11,-8,15,.53],[53,0,-12,.58],[-9,-9,-18,.47],[0,9,10,.50],[-54,-6,-8,.48],[34,0,23,.50],[-22,0,-18,.46]])
  ];
</script>

{#snippet broccoliDefs(id:string)}
  <defs>
    <g id="{id}-stem">
      <path d="M-71 -3 Q-40 -5 -12 -3 Q12 0 42 -5 L49 -4 L47 1 Q13 7 -12 4 Q-36 3 -70 6 Q-74 3 -71 -3Z" fill="#88b765" stroke="#587b44" stroke-width="1.7"/>
      <path d="M-67 1 Q-38 -1 -23 0 M-4 1 Q20 3 39 -2" fill="none" stroke="#c2d995" stroke-width="1.6"/>
      <path d="M-17 1 Q-7 -4 -5 -9 Q-2 -15 10 -16 Q9 -7 0 -7 Q-5 -3 -12 1 M23 -1 Q36 3 40 11 Q28 11 24 4Z" fill="#729e52" stroke="#527942" stroke-width="1.2"/>
      <g transform="translate(40 -4) rotate(60) scale(.67)">{@render floret()}</g>
      <g transform="translate(54 0) rotate(97) scale(.86)">{@render floret()}</g>
      <g transform="translate(41 5) rotate(123) scale(.59)">{@render floret()}</g>
    </g>
    {#each starts as left,i (left)}<clipPath id="{id}-green{i}"><rect x={left} y="-23" width={broccoliEdges[i+1]-left} height="46"/></clipPath>{/each}
  </defs>
{/snippet}

{#snippet segment(id:string,i:number)}
  <use href="#{id}-stem" clip-path="url(#{id}-green{i})"/>
{/snippet}

{#snippet bite(id:string,kind:Kind,i:number,cook:number,dress:number,wilt:number)}
  {#if kind==='noodles'}
    {#if dress<1}<NoodleNest/>{/if}
    {#if dress>0}<g opacity={dress}><NoodleNest dressed/></g>{/if}
  {:else if kind==='steak'}{@render sirloin(cook,dress)}
  {:else if kind==='broccoli'}
    {@const index=i%4}
    <g transform="scale({1-.05*wilt} {1-.12*wilt}) translate({-(broccoliEdges[index]+broccoliEdges[index+1])/2} 0)">{@render segment(id,index)}</g>
  {:else if kind==='basil'}
    <g transform="rotate({8*wilt}) scale(1 {.97-.39*wilt})"><g transform="scale(1 .8)">{@render leaf()}</g><path d="M-18 2 l-4 1" stroke="#755770" stroke-width="1.9"/></g>
  {:else if i%2===0}
    <path d="M-3.1 -.6 l2.2 -1.9 3.8 1.1 -.3 2.4 -3.2 1.2 -2.4 -1Z" fill={`rgb(${mix(245,223,cook)} ${mix(225,178,cook)} ${mix(176,100,cook)})`} stroke="#ac8659" stroke-width=".8"/>
  {:else}
    <path d={i%3?'M-3 -1.6 q2 .7 5.2 -1.2 l1 2.9 q-4 2.9 -6.5 .4Z':'M-3 0 l1.6 -2.5 4.1 .4 -.2 3.9 -4.1 -.1Z'} fill={cook>.65?'#bf4f33':'#d6563d'} stroke="#954830" stroke-width=".9"/>
    {#if i%3===0}<ellipse rx=".95" ry=".65" fill="#f1d490" stroke="none"/>{/if}
  {/if}
{/snippet}
