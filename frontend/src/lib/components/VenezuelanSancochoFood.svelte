<svelte:options namespace="svg" />
<script module lang="ts">
  import { cornDefs } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { ring } from './FishInGreekStyleFood.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  import { garlic as mince } from './CoqAuVinFood.svelte';
  import { garlic as clove } from './ChorizoSoftBoiledEggSaladFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  export { definitions,root,chunk,bell,onion,onionFace,leaves,coinFace,cornCoin,food,beef,bone,scallionRing };
  export const broth='#bf8748';
  export const skin=['#845737','#795645','#9a7958','#d6a86e'];
  const flesh=['#fff5d8','#ead3c9','#f4e3b2','#f6a349'];
  const shade=['#dfd0ac','#c3a9a0','#d3bf91','#dc853b'];
  const outline=[
    'M-37 4 Q-34 -2 -23 -6 Q-9 -11 8 -11 Q25 -15 34 -9 Q41 -4 33 4 Q17 11 -3 10 Q-20 11 -37 6Z',
    'M-37 6 Q-27 0 -25 -7 Q-22 -15 -10 -15 Q5 -20 20 -13 Q36 -12 37 -1 Q36 9 23 14 Q8 21 -10 14 L-22 12Z',
    'M-38 2 Q-38 -10 -24 -12 Q-9 -14 5 -11 Q13 -11 19 -15 Q33 -17 37 -7 Q43 2 31 10 Q20 16 7 12 Q-3 10 -16 13 Q-33 16 -38 2Z',
    'M-36 -9 Q-32 -17 -20 -18 Q-8 -18 -3 -12 Q4 -8 16 -9 L31 -10 Q38 -11 39 -4 L39 4 Q38 10 32 10 L13 9 Q5 8 -1 13 Q-9 22 -21 19 Q-36 17 -38 7Z'
  ];
  export const aromatics=[[-32,-4],[-14,-8],[13,-6],[29,-3],[-38,6],[23,5],[34,6],[43,2],[13,9]];
  export type Kind='onion'|'pepper'|'leek'|'scallion'|'corn'|'mince'|'cassava'|'yautia'|'yam'|'squash'|'cilantro';
  export type Addition={kind:Kind;i:number;x:number;y:number;s:number};
  const little=['onion','pepper','leek','scallion','mince'] as const;
  export const first:Addition[]=[...Array.from({length:25},(_,i)=>{const a=i*2.4,r=Math.sqrt((i+.5)/25); return {kind:little[i%5],i,x:54*r*Math.cos(a),y:11.5*r*Math.sin(a),s:[.55,.65,.36,.71,1][i%5]};}),...Array.from({length:8},(_,i)=>({kind:'corn' as const,i:i+25,x:[-40,25,5,39,-23,-10,12,47][i],y:[-3,6,-7,-5,6,-1,2,2][i],s:.45}))];
  export const roots:Addition[]=Array.from({length:12},(_,i)=>{const a=1+i*2.4,r=Math.sqrt((i+.5)/12);return {kind:(['yautia','yam','squash'] as const)[i%3],i,x:48*r*Math.cos(a),y:10*r*Math.sin(a),s:.62};});
  export const finish:Addition[]=Array.from({length:22},(_,i)=>{const a=2+i*2.4,r=Math.sqrt((i+.5)/22);return {kind:i%4===0?'cassava':i%4===1?'mince':'cilantro',i,x:51*r*Math.cos(a),y:11*r*Math.sin(a),s:i%4===0?.65:i%4===1?.83:.79};});
  export const cassava=[[-40,-2],[-20,-6],[-1,-6],[22,-7],[39,1],[-29,6],[-8,4],[12,7],[28,4]];
  export const meatSites=[[-16,4,-20],[4,5,19],[-6,-4,-12]];
</script>

{#snippet definitions(id:string)}
  {@render cornDefs(id)}
  <defs><clipPath id="{id}-section"><rect x="-11" y="-17" width="22" height="34"/></clipPath></defs>
{/snippet}
{#snippet root(k:number,peeled:boolean)}
  <path d={outline[k]} fill={peeled?flesh[k]:skin[k]} stroke={peeled?shade[k]:'#735844'} stroke-width="1.7"/>
  {#if peeled}<path d="M-24 0Q-9 -8 7 -6m1 12 16 -4" stroke={shade[k]} stroke-width="1.3" fill="none"/>
  {:else if k===3}<path d="M-29 -9Q-41 7 -25 13 M-18 -14Q-27 -1 -16 14 M4 -6Q19 -4 32 -7" fill="none" stroke="#edc596" stroke-width="1.8"/>
  {:else if k===1}<path d="M-22 -8q8 11 5 19m2 -24q10 10 9 24m1 -26q10 11 8 24m2 -22q9 8 7 18m2 -16 6 11" fill="none" stroke="#ae8b74" stroke-width="2.2"/>
  {:else}<path d="M-29 3l8 -3m4 -6 9 -2M-10 5 3 2 M9 -5l12 -3m-7 12 9 -2m2 -8 5 -1" stroke={k===0?'#c29771':'#b89c7c'} stroke-width="1.8" fill="none"/>{/if}
{/snippet}
{#snippet chunk(k:number,i:number)}
  <g transform="rotate({(i%3-1)*7})" stroke={shade[k]} stroke-width="1.15">
    <path d="M-10 -4 -1 -9 10 -6 10 4 2 9 -9 6Z" fill={shade[k]}/><path d="M-10 -4 -1 -9 10 -6 1 -1Z" fill={flesh[k]}/><path d="M-10 -4 1 -1 2 9 -9 6Z" fill={flesh[k]} fill-opacity=".8"/>
    {#if k===0}<path d="m-6 -4 6 -2m-5 9 1 -4" stroke="#bfaf8e" fill="none"/>{:else if k===1}<path d="m-5 -3 1 .3m7 -2 1 .2m-6 7 1 -.3" stroke="#aa8c85"/>{/if}
  </g>
{/snippet}
{#snippet onion()}
  <path d="M-1 -24q1 7 7 9Q24 -10 23 5q0 15 -18 18l-5 3 -4 -3q-18 -1 -20 -15Q-27 -6 -9 -14q6 -4 5 -10Z" fill="#dfbc79" stroke="#a27b4f"/>
  <path d="M-7 -12Q-21 1 -14 15 M1 -13Q-5 -1 -3 18 M8 -10Q17 2 12 15" fill="none" stroke="#efcf90"/>
{/snippet}
{#snippet onionFace(side:number)}
  <g transform="scale({side} 1)"><path d="M0 -19 Q13 -10 13 3Q13 17 0 23Q-6 11 -4 0Z" fill="#f2e6bd" stroke="#b69b6b"/><path d="M1 -13Q10 1 1 16 M2 -5Q6 1 2 10" fill="none" stroke="#cabb8e" stroke-width="1.4"/></g>
{/snippet}
{#snippet bell(mini=false)}
  <g transform={mini?'scale(1 .60)':''}><path d="M-26 -7Q-29 -18 -16 -18Q-9 -23 -1 -17Q10 -23 18 -15Q30 -13 26 -1Q23 10 11 17Q4 22 -4 18Q-14 17 -21 8Z" fill={mini?'#e26e35':'#c95338'} stroke="#944b32"/>
  <path d="M-22 -7Q-24 -15 -15 -14Q-6 -17 -1 -11Q11 -18 17 -11Q25 -10 22 -2Q19 8 8 14Q1 19 -7 12Q-18 8 -22 -7Z" fill={mini?'#f5964a':'#e5784d'} stroke="#ffb370"/><path d="M-15 -9Q-8 -13 -3 -6L0 6Q-10 6 -15 -9Z M4 -7Q14 -14 17 -6Q18 2 6 8Z" fill="#b7462e" stroke="none"/><path d="M-1 -12 1 -2 4 3" fill="none" stroke="#f6cf93" stroke-width="3"/></g>
{/snippet}
{#snippet leaves()}
  <path d="M0 -7Q17 -18 44 -26L32 -13 57 -19Q47 -7 24 -1L52 -3Q37 6 2 7Z" fill="#52794d" stroke="#395e3f"/>
  <path d="M4 -2Q21 -10 38 -17M5 2Q25 -1 42 -10" fill="none" stroke="#8eaa6b" stroke-width="2"/>
{/snippet}
{#snippet coinFace(r=13)}
  <ellipse rx="4.7" ry={r} fill="#f4d87a" stroke="#bc9145" stroke-width="1.1"/><ellipse rx="2.4" ry={r*.52} fill="#fff0c1" stroke="#e1bc6e" stroke-width=".8"/>
  <path d="m-2 -7 2 1m1 12 1 1" stroke="#b89340" stroke-width=".9"/>
{/snippet}
{#snippet cornCoin(id:string)}<g clip-path="url(#{id}-section)"><use href="#{id}-ear"/></g><g transform="translate(11 0)">{@render coinFace()}</g>{/snippet}
{#snippet scallionRing()}<ellipse rx="5.6" ry="3.7" fill="none" stroke="#629451" stroke-width="2.7"/><path d="M-3.9 -.4q3 -3 7 -.7" stroke="#b4cd86" fill="none" stroke-width="1.25"/>{/snippet}
{#snippet food(kind:Kind,id:string,i:number)}
  {#if kind==='corn'}{@render cornCoin(id)}{:else if kind==='onion'}{@render onionDie()}{:else if kind==='pepper'}<path d="m-4 -1 1 -3 6 .2 1.2 4 -2.6 3.2 -4.8 -.5Z" fill={i%2?'#dd633c':'#eda04b'} stroke="#aa6139" stroke-width="1"/>
  {:else if kind==='leek'}{@render ring()}{:else if kind==='scallion'}{@render scallionRing()}{:else if kind==='mince'}{@render mince(i)}{:else if kind==='cilantro'}{@render herbs(i)}
  {:else}{@render chunk(kind==='cassava'?0:kind==='yautia'?1:kind==='yam'?2:3,i)}{/if}
{/snippet}
{#snippet beef(i:number)}<g transform="rotate({i*11-10})" stroke="#764d35" stroke-width="1.3"><path d="M-13 0q1 -7 8 -9q7 -3 13 2q6 0 7 7q-2 7 -10 8q-8 3 -15 -2Z" fill="#9b6949"/><path d="M-9 -2q6 -4 11 -3m-10 10 13 -5m-3 5 8 -3" fill="none" stroke="#c39b74" stroke-width="1.5"/></g>{/snippet}
{#snippet bone()}<path d="M-8 -2q-1 -6 5 -6q9 -5 14 2q5 7 -3 10q-8 5 -14 0Z" fill="#e6d3ac" stroke="#a28a69" stroke-width="1.6"/><ellipse cx="2" cy="-1" rx="5" ry="3.9" fill="#b29574" stroke="#94795d" stroke-width="1.1"/>{/snippet}
