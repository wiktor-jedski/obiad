<svelte:options namespace="svg" />
<script module lang="ts">
  import NoodleNest from './NoodleNest.svelte';
  import SalmonFillet from './SalmonFillet.svelte';
  import { leafDefs, leafPiece } from './KidneyBeanCurryFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';

  type Kind = 'noodle' | 'pea' | 'onion' | 'herb' | 'salmon';
  function pieces(kind:Kind, count:number, turn:number, width:number, depth:number) {
    return sites(count).map(s => ({kind, key:kind+s.i, i:s.i, order:s.i/(count-1),
      x:width*(s.x*Math.cos(turn)-s.y*Math.sin(turn)), y:depth*(s.y*Math.cos(turn)+s.x*Math.sin(turn))-4,
      a:s.angle*(kind==='noodle'?.49:.87)}));
  }
  export const noodles=pieces('noodle',7,.42,60,14);
  export const peas=pieces('pea',12,1.62,74,14);
  export const base=[...noodles,...peas];
  export const toppings=[pieces('onion',18,1.8,81,15),pieces('herb',12,.84,77,14),pieces('salmon',13,2.1,74,13)];
  export const salad=[...base,...toppings.flat()];
  export type Bite=typeof base[number];
  export const podSeeds=[-30,-18,-5,9,23,34];
  export const podTop='M-47 0 Q-38 -3 -32 -8 Q-21 -14 -12 -11 Q-4 -14 5 -11 Q16 -13 26 -9 Q37 -8 47 0Z';
  export const podBottom='M-47 0H47 Q33 10 18 10 Q5 14 -9 11 Q-24 13 -34 7Z';
  const flakeEdges=[-25,-11,2];
  export { definitions, peaHalf, onionRing, bite, saladBowl, tossedFood, tossingTool, pretzel };

  // Each half of the salad is scooped up once, folded to the other side and released.
  export function resting(b:Bite, oiled:boolean, dressed=false) {
    const first=oiled && (b.kind==='pea' || b.kind==='noodle');
    const x=first?-b.x:b.x;
    const y=first?-8-b.y:b.y;
    const a=first?10-b.a:b.a;
    return {x:dressed?-x:x,y:dressed?-8-y:y,a:dressed?10-a:a};
  }
  function scoop(x:number,y:number,a:number,t:number) {
    const sign=x<0?-1:1;
    const f=part(2*t-(sign===1?1:0));
    const pinch=ease(f,.16,.35)-ease(f,.67,.91);
    const fold=ease(f,.28,.8);
    const height=36*Math.sin(Math.PI*fold);
    return {x:mix(mix(x,-x,fold),sign*39*(1-2*fold),.62*pinch), y:mix(mix(y,-8-y,fold),-5,.64*pinch)-height, a:mix(a,10-a,fold)+sign*23*Math.sin(Math.PI*fold), fold};
  }
</script>

{#snippet definitions(id:string)}
  {@render leafDefs(id)}
  <defs>
    <g id="{id}-fillet"><SalmonFillet cooked/></g>
    {#each flakeEdges as x,i (x)}
      <clipPath id="{id}-flake{i}"><path d="M{x-1} -23l13 1 -2 6 3.5 4 -2 4 5 5 -1 11h-15l.3 -9 -5 -5 1.8 -4 -2.7 -5Z"/></clipPath>
    {/each}
  </defs>
{/snippet}

{#snippet peaHalf(upper:boolean)}
  <path d={upper?podTop:podBottom} fill={upper?'#9dc865':'#8cbb5d'} stroke="#4b7941" stroke-width="1.45"/>
  {#each podSeeds as x,i (x)}
    <ellipse cx={x} cy={(upper?-1:1)*(i===0||i===5?2.1:3.4)} rx={i===5?2.8:4.15} ry={i===5?1.5:2.6} fill={upper?'#d8e394':'#b8d779'} stroke="#7aa052" stroke-width=".7"/>
  {/each}
  <path d={upper?'M-39 -.7Q-11 -2 36 -1.2':'M-39 1Q-9 2 37 1'} fill="none" stroke="#e1e9ab" stroke-width="1.15"/>
{/snippet}

{#snippet onionRing(green:number)}
  <g transform="rotate(-53)" stroke-width="1">
    <path d="M-7.5 0Q-5 -3 1 -3.2Q7 -3.5 7.5 -1V.5Q3.5 4 -3.5 3.4Q-7.4 3.3 -7.5 .8Z" fill={`hsl(${84+31*green} 32% ${66-32*green}%)`} stroke="#62804f"/>
    <ellipse cy="-.5" rx="7.2" ry="2.65" fill={`hsl(${69+27*green} 42% ${88-23*green}%)`} stroke="#7c9a68"/>
    <ellipse cy="-.5" rx="4.65" ry="1.1" fill={`hsl(${82+34*green} 29% ${71-34*green}%)`} stroke="none"/>
  </g>
{/snippet}

{#snippet bite(id:string,b:Bite,soft=1,coat=0,oil=0)}
  {#if b.kind==='noodle'}
    <g transform="scale(.86 .69)">
      {#if coat<1}<NoodleNest bend={soft}/>{/if}
      {#if coat>0}<g opacity={coat}><NoodleNest dressed bend={soft}/></g>{/if}
      {#if oil>0 && coat<1}<path d="M-26 -5q4 -3 9 -.5m15 9q6 2 11 -1m8 -9q5 -2 9 .5" fill="none" stroke="#f6d88c" stroke-width="1.8" opacity={.88*oil*(1-coat)}/>{/if}
    </g>
  {:else if b.kind==='pea'}
    <g transform="scale(.37 .58)">{@render peaHalf(b.i%2===0)}</g>
  {:else if b.kind==='onion'}
    <g transform="scale(.91)">{@render onionRing((b.i%7)/6)}</g>
  {:else if b.kind==='herb'}
    <g transform="scale(.93)">{@render leafPiece(id,b.i%2)}</g>
  {:else}
    {@const ix=b.i%3}
    <g transform="scale(.84 .67) rotate({(ix-1)*11}) translate({-flakeEdges[ix]-6} 6)">
      <use href="#{id}-fillet" clip-path="url(#{id}-flake{ix})"/>
      <path d="M{flakeEdges[ix]+1} -12l2.4 3 -1.5 3 3.5 3" fill="none" stroke="#fbd0a7" stroke-width="1.2"/>
    </g>
  {/if}
  {#if (coat>0 && b.kind!=='noodle') || (oil>0 && b.kind==='pea')}
    {@const surface=b.kind==='pea' ? `translate(0 ${b.i%2===0?-2:2})`
      : b.kind==='onion' ? 'rotate(-53) translate(0 1) scale(.65 .48)'
      : b.kind==='herb' ? `translate(${b.i%2===0?-3:4} -2) scale(.38 .55)`
      : 'rotate(21) scale(.76 1)'}
    <g transform={surface}>
      <path d="M-7 0Q-2 -2 4 -.9L7 .1Q1 2.8 -4 1.7Z" fill="#a36637" stroke="none" opacity={.74*coat}/>
      <path d="M-4 -.2q2.3 -.8 5 -.6" fill="none" stroke="#f8d999" stroke-width="1.25" opacity={Math.max(coat,b.kind==='pea'?oil:0)}/>
    </g>
  {/if}
{/snippet}

{#snippet saladBowl()}
  <g transform="scale(1.47 1.09)">{@render bowl()}</g>
{/snippet}

{#snippet tossedFood(id:string,items:Bite[],t:number,oiled:boolean,dressing=false)}
  {#each items as b (b.key)}
    {@const start=resting(b,oiled)}
    {@const pose=scoop(start.x,start.y,start.a,t)}
    <g transform="translate({pose.x} {pose.y}) rotate({pose.a})">
      {@render bite(id,b,1,dressing?pose.fold:0,oiled?1:pose.fold)}
    </g>
  {/each}
{/snippet}

{#snippet tossingTool(t:number)}
  {#if t>0 && t<1}
    {@const n=Math.min(1,Math.floor(t*2))}
    {@const f=t*2-n}
    {@const sign=n===0?-1:1}
    {@const grip=ease(f,.02,.20)-ease(f,.76,.98)}
    {@const pose=scoop(sign*39,-5,0,t)}
    <g transform="translate({pose.x} {pose.y-27*(1-grip)}) scale({-sign*.86} .86)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#snippet pretzel()}
  {@const rope='M-21 7C-12 6 3 -1 14 -16C26 -32 40 -18 34 -4C28 12 16 21 0 23C-17 21 -30 12 -35 -3C-42 -23 -25 -32 -14 -16C-5 -3 9 10 22 9'}
  <g fill="none" stroke-linecap="round">
    <path d={rope} stroke="#774227" stroke-width="13"/>
    <path d={rope} stroke="#bd7337" stroke-width="10.2"/>
    <path d={rope} transform="translate(0 -.9)" stroke="#e1a153" stroke-width="6.4"/>
    <path d="M-31 -16l1 -1 M-24 10l2 1 M-12 18l1 1 M4 21l2 -.6 M28 5l1 -1.2 M30 -18l-1 -.8 M10 -10l1 -1.5 M-6 -4l1 1.5 M13 7l1.5 .7" stroke="#fff0c8" stroke-width="2.15"/>
  </g>
{/snippet}
