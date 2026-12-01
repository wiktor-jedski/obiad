<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites, lentil } from './MejadraKitchen.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  import { halfRing } from './FlemishHutsepotFood.svelte';
  import { sliver } from './GambasAlAjilloPot.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { coin } from './BeefStewFood.svelte';
  export { crescent, squashCube, morsel, finishedChili };
  export const nuts=sites(18);
  export const arc='M-26 -12 Q-24 8 -11 16 Q0 23 14 15 Q24 8 26 -12 L17 -11 Q14 1 4 4 Q-9 8 -17 -11Z';
  export const spots=[[-77,-15],[-26,-15],[25,-15],[76,-15],[-81,13],[-27,13],[27,13],[81,13]];
  export type Kind='onion'|'leek'|'garlic'|'carrot'|'tomato'|'lentil'|'squash';
  const counts:{kind:Kind;n:number;stage:number}[]=[{kind:'onion',n:22,stage:10},{kind:'leek',n:17,stage:10},{kind:'garlic',n:10,stage:11},{kind:'carrot',n:16,stage:13},{kind:'tomato',n:20,stage:13},{kind:'lentil',n:46,stage:17},{kind:'squash',n:15,stage:17}];
  export const ingredients=counts.flatMap(({kind,n,stage},j)=>sites(n).map(s=>({...s,kind,stage,key:kind+s.i,order:s.i/(n-1),x:s.x*Math.cos(j)-s.y*Math.sin(j),y:s.x*Math.sin(j)+s.y*Math.cos(j)}))).sort((a,b)=>a.y-b.y);
</script>

{#snippet crescent(roast=0, underside=0)}
  <path d={arc} transform="translate(0 3)" fill={`hsl(${66-20*roast} 33% ${42-10*roast}%)`} stroke="#675b38" stroke-width="1.7"/>
  <path d={arc} fill={`hsl(${40-11*roast} ${84-5*roast}% ${68-13*roast-3*underside}%)`} stroke="#b87937" stroke-width="1.2"/>
  <path d="M-23 -8q4 13 13 18 M-4 14q7 2 13 -2 M17 6l4 -8" fill="none" stroke="#ffe2a0" stroke-width="1.9"/>
  <path d="M-24 -9q2 13 10 18l-3 -5 -4 -12Z M-8 13q6 4 15 0l-2 2q-7 4 -14 -1Z M17 7q5 -8 6 -15l-1 12 -5 5Z" fill="#9d592f" stroke="none" opacity={roast*(.68+.32*underside)}/>
{/snippet}
{#snippet squashCube(i:number)}
  <path d="M-7 -4l7 -4 7 3v8l-7 4 -7 -3Z" fill="#dd903b" stroke="#99602e" stroke-width="1.1"/>
  <path d="M-7 -4l7 -4 7 3 -7 4Z" fill={i%3?'#f7ba56':'#e7a54a'} stroke="#b97735" stroke-width=".7"/>
  <path d="M0 -1l7 -4v8L0 7Z" fill={i%3?'#b77832':'#6d7842'} stroke="none"/>
  <path d="m-5 -3 3 -1 m4 7 2 -1" stroke={i%4?'#df9f4b':'#9d582f'} fill="none" stroke-width="1.2"/>
{/snippet}
{#snippet morsel(kind:Kind,i:number,soft=1)}
  {#if kind==='onion'}<g opacity={1-.31*soft} transform="scale(.86 .70)">{@render onionDie()}</g>
  {:else if kind==='leek'}<g opacity={1-.15*soft} transform="scale(.57 {.53-.08*soft})">{@render halfRing((i%5)/5)}</g>
  {:else if kind==='garlic'}<g transform="rotate(76) scale(.51 .53)">{@render sliver(.46*soft)}</g>
  {:else if kind==='carrot'}<g transform="scale(.57 .56)">{@render coin()}</g>
  {:else if kind==='tomato'}<g transform="scale(.84 .72)">{@render bite('tomato')}</g>
  {:else if kind==='lentil'}<g transform="scale(.81 .78)">{@render lentil(i,.75,1)}</g>
  {:else if kind==='squash'}<g transform="scale(.94 .80)">{@render squashCube(i)}</g>{/if}
{/snippet}
{#snippet finishedChili()}
  <ellipse rx="88" ry="23" fill="#943e2a" stroke="#813728" stroke-width="1.4"/>
  <path d="M-77 -4q11 -8 26 -9m71 30q12 0 23 -4m19 -18 8 4" fill="none" stroke="#c56940" stroke-width="2.2"/>
  {#each ingredients as s (s.key)}
    {#if s.stage===17 || s.i%3===0}<g transform="translate({81*s.x} {18*s.y}) rotate({s.angle*.72})">{@render morsel(s.kind,s.i)}</g>{/if}
  {/each}
{/snippet}
