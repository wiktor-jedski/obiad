<svelte:options namespace="svg" />
<script module lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './RisottoPot.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { onionShred } from './VietnameseStyleCaramelPorkFood.svelte';
  import { sliver } from './GambasAlAjilloPot.svelte';
  import { mix, part } from './ZucchiniKitchen.svelte';
  export { fish, pan, hob, platter, aromatic, soyTrace, shimmer };
  export const scores = [[-26,-9,8,17],[-6,-9,8,16],[13,-6,6,11]];
  export const onBoard = [[105,96],[217,96],[217,125],[105,125],[105,153],[217,153]];
  export const inPan = [[133,101],[157,120],[134,139]];
  export const onPlate = [[-48,-22],[49,-21],[-50,0],[50,1],[-46,22],[51,22]];
  export const plateSize = .93;
  const shape='M-47 -2 Q-47 -12 -36 -15 C-14 -20 9 -11 24 -7 Q37 -3 48 -5 Q45 2 37 6 C17 11 -3 14 -22 13 Q-44 13 -47 5Z';
  const scales=[[-36,-9],[-27,-10],[-18,-9],[-8,-7],[2,-5],[12,-3],[22,0],[32,0],[-36,-3],[-27,-4],[-18,-3],[-8,-1],[2,1],[12,3],[-32,3],[-23,3],[-13,4],[-3,5]];
  export const grains=[[-37,-6],[-29,3],[-18,-7],[-8,4],[2,-3],[13,3],[23,-2],[31,2]];
</script>

{#snippet fish(skin:boolean,gold=0,cooked=0,slits=0,salt=0,pepper=0,wet=0)}
  <path d={shape} transform="translate(0 3)" fill={skin?`hsl(35 43% ${79+13*cooked}%)`:`hsl(${mix(181,35,gold)} ${mix(12,56,gold)}% ${mix(47,44,gold)}%)`} stroke="#645b4c" stroke-width="1.6"/>
  {#if skin}
    <path d={shape} fill={gold?'#bf914c':'#91a7a5'} stroke={gold?'#7c5c37':'#586d70'} stroke-width="1.55"/>
    <path d="M-44 -4Q-44 -11 -34 -13C-15 -17 5 -10 23 -6Q33 -3 44 -4Q21 1 -2 -5Q-25 -14 -44 -4Z" fill={gold?'#966b3e':'#586f74'} stroke="none"/>
    <path d="M-44 5Q-27 12 -5 9Q14 7 28 4Q13 11 -12 12Q-33 13 -44 8Z" fill={gold?'#e1ba76':'#c6d1bc'} stroke="none"/>
    <g fill="none" stroke={gold?'#ecce8a':'#d0dcd2'} stroke-width="1.5">
      {#each scales as a (a)}<path d="M{a[0]} {a[1]}q2.8 3.8 6.6 .8"/>{/each}
    </g>
    {#each scores as s,i (s)}
      {@const f=part(slits-i)}
      {#if f>0}<path d="M{s[0]} {s[1]}l{s[2]*f} {s[3]*f}" stroke={gold?'#785535':'#4c6465'} stroke-width="3.4"/><path d="M{s[0]+1} {s[1]+.3}l{s[2]*f} {s[3]*f}" stroke="#f4e3c2" stroke-width="1.35"/>{/if}
    {/each}
  {:else}
    <path d={shape} fill={`hsl(${mix(22,41,cooked)} ${mix(28,49,cooked)}% ${mix(77,90,cooked)}%)`} stroke="#a48e7c" stroke-width="1.45"/>
    <path d="M-43 0 Q-25 -4 -7 -1T36 0" fill="none" stroke={cooked>.8?'#d8c6a9':'#c9998c'} stroke-width="2.35"/>
    <path d="M-37 -11q5 4 15 7l-6 10m8 -19q4 5 12 9l-7 12m13 -20q3 5 11 8l-8 9m15 -15q2 3 8 6l-7 6" fill="none" stroke={cooked>.7?'#fff9e6':'#efdbca'} stroke-width="2"/>
  {/if}
  {#each grains as a,i (a)}
    {#if salt>i/8}<path d="M{a[0]} {a[1]}l1.5 -.65" stroke="#fff8df" stroke-width="1.9"/>{/if}
    {#if pepper>i/8}<ellipse cx={a[0]+2} cy={a[1]+2} rx="1.1" ry=".82" fill="#564936" stroke="none"/>{/if}
  {/each}
  {#if wet>0}<g opacity={wet} fill="#bedbe0" stroke="#74949e" stroke-width=".8"><path d="M-29 -6q-5 5 -.8 6q5 0 .8 -6Z M-1 0q-4 4 -.6 5q4 0 .6 -5Z M20 -3q-3 3 -.4 4q3 .2 .4 -4Z"/></g>{/if}
{/snippet}

{#snippet hob(lit:boolean)}<g transform="translate(146 170) scale(1.13 .8)">{@render burner(lit)}</g>{/snippet}
{#snippet pan(oil:number)}
  <Skillet metalHandle={true}/>
  {#if oil>0}<g transform="translate(146 120) scale({Math.sqrt(oil)})"><ellipse rx="88" ry="27" fill="#ad9654" fill-opacity=".76" stroke="#ab985f" stroke-width="1.1"/><path d="M-76 -4q6 -8 32 -12m77 36q22 -3 32 -9" fill="none" stroke="#e1ca82" stroke-width="1.8"/></g>{/if}
{/snippet}
{#snippet shimmer(p:number,heat:number)}
  <g fill="none" stroke="#ebd58f" stroke-width="1.5" opacity={heat}>
    {#each [[-61,-6],[29,-16],[-26,18],[49,8]] as a,i (a)}<path transform="translate({146+a[0]} {120+a[1]})" d="M-6 0q3 {-2+Math.sin(22*p+i)} 7 -.7t7 -.5"/>{/each}
  </g>
{/snippet}
{#snippet platter()}<g transform="scale(1.54 2.26)">{@render plate()}</g>{/snippet}
{#snippet aromatic(kind:number,i:number,gold=0)}
  {#if kind===0}<path d="M-13 -.8l22 -2.3 3.4 1.4 -1 1.7L-11 2.5l-2.6 -1.6Z" fill={`hsl(${46-11*gold} 77% ${76-18*gold}%)`} stroke={gold>.55?'#a56b36':'#b39653'} stroke-width=".95"/><path d="M-10 -.1l19 -1.6" stroke="#f7da93" stroke-width=".9"/>
  {:else if kind===1}<g transform="rotate(78) scale(.51 .64)">{@render sliver(gold)}</g>
  {:else if kind===2}<path d="M-14 3Q-7 -4 .6 -2T14 -4Q9 2 1 .6T-13 5Z" fill={gold>.5?'#b8422f':'#e35139'} stroke={gold>.5?'#843b25':'#a43828'} stroke-width=".95"/><path d="M-9 .7q4 -3.1 8 -2.2" fill="none" stroke="#f78d59" stroke-width="1"/>
  {:else}{@render onionShred(i)}{/if}
{/snippet}
{#snippet soyTrace(amount:number)}
  {#if amount>0}<path d="M-33 -5q9 6 18 2t17 1t20 2q6 -1 10 -2" fill="none" stroke="#714125" stroke-width="3.5" pathLength="1" stroke-dasharray="{amount} 2"/><path d="M-31 -5q8 4 15 2" fill="none" stroke="#d29756" stroke-width="1" pathLength="1" stroke-dasharray="{Math.min(1,3*amount)} 2"/>{/if}
{/snippet}
