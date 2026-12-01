<svelte:options namespace="svg" />
<script module lang="ts">
  import { sprig as thyme } from './BeefPumpkinStewFood.svelte';
  import { sprig as parsley } from './ChickenCouscousFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { bone } from './AjiFood.svelte';
  import { thigh } from './PolloEnSalsaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { onionDie, mix } from './ZucchiniKitchen.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { potatoBite } from './BengaliChickenCurryWithPotatoesFood.svelte';
  export { pinto, bundle, definitions, skin, femur, joint, torn, sausage, morsel };
  export const kinds = ['bean','onion','potato','chorizo','chicken','spinach'] as const;
  export type Kind = typeof kinds[number];
  export type Piece = {i:number; kind:Kind; x:number; y:number; a:number; size:number};
  const counts = [45,25,12,5,12,16];
  const sizes = [.79,.66,.85,1.04,.82,.71];
  // Distinct positions for each ingredient, retained from the dry pan through serving.
  export const beds = kinds.map((kind,k) => sites(counts[k]).map(s=>{
    const angle=k*1.1;
    return {i:s.i,kind,x:72*(s.x*Math.cos(angle)-s.y*Math.sin(angle)),y:15*(s.x*Math.sin(angle)+s.y*Math.cos(angle)),a:s.angle,size:sizes[k]};
  }));
  export const joints = [[-41,-6,-12],[14,-7,7],[-13,5,4],[43,5,-11]];
  export const plateSites = [[-34,-13],[28,-13],[-29,11],[31,12]];
  export const centres = [-14,0,15];
  const body='M-11 0 Q-10 -7 -1 -11 Q7 -14 14 -10 Q22 -9 24 -3 Q25 2 19 6 Q17 11 7 11 Q-1 14 -12 9 Q-20 8 -22 5 Q-23 0 -18 -2Z';
  const leftSeam='-4,-17 -4,-7 -6,-3 -4,-4 -5,1 -7,5 -5,4 -6,17';
  const rightSeam='10,-17 9,-7 7,-2 10,-4 8,2 6,6 8,5 7,17';
  const reverseRight=rightSeam.split(' ').reverse().join(' ');
</script>

{#snippet pinto(i:number,cooked=0)}
  <path d="M-7 1C-9 -2.5 -6 -5.8 -2 -5.4Q3 -6.6 6.7 -3.2Q9.2 -.3 6.5 3.2Q3.4 6.8 -.6 4Q-2.6 2.2 -4.1 3.6Q-6.1 4.7 -7 1Z" fill={`hsl(${31-7*cooked+i%4} 51% ${72-15*cooked-i%3}%)`} stroke="#85543d" stroke-width="1"/>
  <g stroke="#976048" stroke-width="1.45" fill="none"><path d="m-5.8 -.9 1.5 -1.6m5.9 -1.3 2.1 .7m-1 5.3 1.2 -.4"/>{#if i%3!==0}<path d="m-1.6 -3.6 .8 -.4m5.7 2 .7 .8"/>{/if}</g>
  <path d="M-3.1 1.7q1.9 -2 4.2 -.8" stroke="#eed8b7" stroke-width="1.1" fill="none"/>
{/snippet}

{#snippet bundle(gather:number,tie:number,wilt=0)}
  {#each [0,1,2,3,4,5,6] as i (i)}
    <g transform="translate({mix(i<3?-43:i<5?2:43,0,gather)} {mix((i%3-1)*11,(i-3)*1.6,gather)}) rotate({mix((i%3-1)*14,(i-3)*7,gather)})">
      {#if i<3}{@render thyme(wilt)}{:else if i<5}<g transform="scale(1.37)">{@render bay()}</g>{:else}<g transform="scale(.86)">{@render parsley()}</g>{/if}
    </g>
  {/each}
  {#if tie>0}<g fill="none" stroke-linecap="round">
    {#each ['#856740','#f5e4bd'] as color,j (color)}<path d="M-12 -9q5 7 3 19m2 -20q4 9 2 19m-3 -1q-15 8 -15 3q0 -4 15 -4q11 -10 14 -5q2 4 -14 6l12 6" pathLength="1" stroke={color} stroke-width={j?1.8:3.3} stroke-dasharray="{tie} 2"/>{/each}
  </g>{/if}
{/snippet}

{#snippet definitions(id:string)}
  <defs>
    <g id="{id}-cooked"><path d={body} fill="#deba96" stroke="#936b51" stroke-width="1.5"/><path d="M-17 1q7 .8 14 -7m-11 11q9 -1 16 -9m-9 12q9 -2 16 -11m-5 12q6 -4 11 -10m-3 7 6 -4" stroke="#f2d9b7" stroke-width="1.5" fill="none"/></g>
    <clipPath id="{id}-meat"><path d={body}/></clipPath>
    <clipPath id="{id}-piece0"><polygon points="-28,-17 {leftSeam} -28,17"/></clipPath>
    <clipPath id="{id}-piece1"><polygon points="{leftSeam} {reverseRight}"/></clipPath>
    <clipPath id="{id}-piece2"><polygon points="{rightSeam} 26,17 26,-17"/></clipPath>
  </defs>
{/snippet}
{#snippet skin(cook:number)}
  <path d="M-18 1q-3 -4 4 -6q2 -6 8 -5q5 -5 11 -1q7 -2 13 3q3 4 -2 7q-6 2 -10 6q-5 4 -11 1q-5 1 -7 -3Z" fill={`hsl(${31+3*cook} 63% ${88-15*cook}%)`} stroke="#ab8465" stroke-width="1.15"/>
  <path d="M-13 -2q3 -3 8 -4m2 -1q5 -3 10 -.6m-15 9q6 1 11 -3" stroke="#f5deb8" fill="none" stroke-width="1.6"/><path d="m-9 -.7 1 -.4m13 -3 1 -.4m-2 4 .8 -.6m5 -6 1 -.2" stroke="#c89f79" stroke-width="1.3"/>
{/snippet}
{#snippet femur()}<g transform="translate(0 -.5) rotate(4) scale(.75 .60)">{@render bone()}</g>{/snippet}
{#snippet joint(id:string,cook:number)}
  {#if cook<1}{@render thigh(0)}{/if}
  {#if cook>0}<use href="#{id}-cooked" opacity={cook}/>{/if}
  {@render femur()}{@render skin(cook)}
{/snippet}
{#snippet torn(id:string,i:number,split=1)}
  <g transform="translate({-centres[i]} 0)" clip-path="url(#{id}-piece{i})"><use href="#{id}-cooked"/>
    {#if split>0}
      <g clip-path="url(#{id}-meat)" fill="none" opacity={split}>
        {#if i<2}<polyline points={i===0?leftSeam:rightSeam} stroke="#ac805f" stroke-width="2.4"/>{/if}
        {#if i>0}<polyline points={i===1?leftSeam:rightSeam} stroke="#ffe0b4" stroke-width="3"/>{/if}
      </g>
    {/if}
  </g>
{/snippet}
{#snippet sausage(cooked:number)}
  <path d="M-8 -5q4 -3 13 -2.8q4 1 4.3 6.9q.3 5.2 -3.1 6.8l-13 1Z" fill={`hsl(${11-2*cooked} 57% ${45-6*cooked}%)`} stroke="#76392a" stroke-width="1.25"/>
  <ellipse cx="-6.4" cy=".45" rx="4.7" ry="6.6" transform="rotate(-8 -6 .5)" fill="#ce7450" stroke="#833d30" stroke-width="1.15"/>
  <path d="m-8 -2.4 1 .8m.6 3.5 1.1 -1m-.2 -4.4 .8 .6m-1.1 6.6 .9 -.4m3.3 -9.1 4.4 -.4" stroke="#f4c098" stroke-width="1.3" fill="none"/>
{/snippet}
{#snippet morsel(id:string,s:Piece,cook:number,wilt:number)}
  {#if s.kind==='bean'}{@render pinto(s.i,cook)}{:else if s.kind==='onion'}<g opacity={1-.3*cook}>{@render onionDie()}</g>
  {:else if s.kind==='potato'}{@render potatoBite(cook)}{:else if s.kind==='chorizo'}{@render sausage(cook)}
  {:else if s.kind==='chicken'}{@render torn(id,s.i%3)}{:else}{@render spinach(wilt)}{/if}
{/snippet}
