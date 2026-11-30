<svelte:options namespace="svg" />

<script module lang="ts">
  import { chunk } from './RatatouilleFood.svelte';
  import { bite } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export type Kind='sausage'|'onion'|'pepper'|'zucchini'|'tomato';
  const batches: [Kind,number][]=[['sausage',15],['onion',16],['pepper',13],['zucchini',24],['tomato',15]];
  export const pieces=batches.flatMap(([kind,n],b)=>Array.from({length:n},(_,i)=>{
    const a=2.4*i+1.23*b, r=Math.sqrt((i+.5)/n);
    return {kind,i,n,key:kind+i,angle:24*Math.sin(a), x:r*Math.cos(a),y:r*Math.sin(a)};
  })).sort((a,b)=>a.y-b.y);
  export type Piece=typeof pieces[number];
  export const fried=pieces.filter(s=>s.kind==='sausage'||s.kind==='onion'||s.kind==='pepper');
  export const zuke=pieces.filter(s=>s.kind==='zucchini');
  export const tomatoes=pieces.filter(s=>s.kind==='tomato');
  export function site(s:Piece,pan:boolean,turn=0) {
    const a=turn*2*Math.PI, c=Math.cos(a), sn=Math.sin(a);
    return {x:(pan?146:160)+(s.x*c-s.y*sn)*(pan?82:82),y:(pan?120:103)+(s.x*sn+s.y*c)*(pan?24:19)};
  }
  export { morsel, vessel, waterColor };
  const waterColor='#a2cacf';
</script>

{#snippet morsel(s:Piece, brown:number, soft:number)}
  {#if s.kind==='sausage'}{@render bite('sausage',s.i,brown)}
  {:else if s.kind==='onion'}<g opacity={1-.24*soft} transform="scale({1.12-.12*soft} {1.10-.30*soft})">{@render chunk('onion')}</g>
  {:else}
    <g transform="scale({s.kind==='zucchini'?1.07:.96} {1-.23*soft})">
      {@render chunk(s.kind,1)}
      {#if s.kind==='zucchini'}<path d="M-8 -3 L-3 -7 7 -5 2 -.6Z" fill="#d7ce88" stroke="none" opacity={soft*.85} /><path d="m-6 1 4 2" stroke="#8f985a" fill="none" opacity={soft} />
      {:else if s.kind==='pepper'}<path d="m-6 1 5 1" stroke="#9b5236" fill="none" opacity={soft} />{/if}
    </g>
  {/if}
{/snippet}

{#snippet vessel(water:number, tomato:number, finish=0)}
  <g transform="translate(0 10)">{@render pot('#92806d')}</g>
  {#if water>0}<ellipse cx="160" cy="103" rx={93*water**.42} ry={23*water**.42} fill={waterColor} stroke="none" />
    <ellipse cx="160" cy="103" rx={93*water**.42} ry={23*water**.42} fill="#b9905e" stroke="none" opacity={.70+.30*ease(water)} />
  {/if}
  {#if tomato>0}<ellipse cx="160" cy="103" rx="93" ry="23" fill="#c66544" stroke="none" opacity={tomato} />{/if}
  {#if finish>0}<ellipse cx="160" cy="103" rx="93" ry="23" fill="#a75138" stroke="none" opacity={mix(0,.68,finish)} />{/if}
{/snippet}
