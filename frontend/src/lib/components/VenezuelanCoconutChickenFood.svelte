<svelte:options namespace="svg" />
<script module lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cube } from './ChickenCouscousFood.svelte';
  import { paste } from './LambBiryaniFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { pan, onion, chicken, gravy, leaf, spice, pitcherLiquid };
  export const sauce='#e6a16e', rich='#d68b53', oil='#d9bb60';
  export const groups=[[96,117],[147,104],[195,119],[140,134]];
  export const offsets=[[-12,-5],[6,-6],[-5,4],[13,3]];
  export const pieces=groups.flatMap(([x,y],g)=>offsets.map(([dx,dy],j)=>({i:4*g+j,g,j,dx,dy,x:x+dx,y:y+dy,a:(j*43+g*29)%80-40})));
  export const large=pieces[15];
  export const leaves=[[97,108,-9],[173,102,22],[187,132,-48],[110,136,35]];
  export const spices=['#fbf2da','#d8aa5d','#e9a323','#a57945','#fcf8ed','#4b4038'];
  export const spicePos=[[-28,0],[11,-4],[-6,4],[25,4],[-12,-5],[38,0]];
  export const arc=(t:number)=>Math.sin(Math.PI*t);
  export const sizeOf=(i:number)=>i===large.i?1.26:.70+.06*(i%3);
</script>

{#snippet pan(amount:number,heat:number,t:number,shimmer=1)}
  {@render burner(146,170,heat)}<Skillet/>
  {#if amount>0}<g transform="translate({mix(159,146,amount)} 120) scale({Math.sqrt(amount)})">
    <ellipse rx="91" ry="28" fill={oil} stroke="#aa8c46" stroke-width="1"/>
    <path d="M-76 -7 Q-59 -18 -31 -19 M15 22 q27 -1 42 -7" fill="none" stroke="#f5dd8f" stroke-width="2.3"/>
    <path d="M-55 2 q13 -5 26 -3 m39 4 q13 -5 26 -3 m-13 -13 q13 -4 23 -4" transform="translate({3*Math.sin(13*t)} {Math.sin(11*t)})" opacity={shimmer*.66} fill="none" stroke="#f7dd98" stroke-width="1.4"/>
  </g>{/if}
{/snippet}

{#snippet onion(soft:number)}
  <g transform="scale(1 {1-.23*soft})" opacity={1-.27*soft}>
    <path d="M-13 4 Q-11 -7 -2 -9 Q7 -11 14 -5 L-10 7Z" fill={soft?'#eddfa7':'#f9efd0'} stroke="#aa9167" stroke-width="1.1"/>
    <path d="M-10 5 Q-8 -3 -2 -5 Q6 -8 12 -5 M-7 4 Q-2 -3 7 -3" stroke="#cfba8c" fill="none" stroke-width="1.05"/>
    <path d="M-11 7 L14 -5 Q6 3 -6 8Z" fill="#dfcb99" stroke="#bca779" stroke-width=".8"/>
  </g>
{/snippet}
{#snippet chicken(i:number,brown:number,coat=0)}
  <g transform="scale({sizeOf(i)})">{@render cube(brown,coat*.36)}
    <path d="M-7 -4 q2 -2 5 -2 m7 5 2 -1 m-14 3 3 2" stroke="#a65e35" opacity={brown*.90} stroke-width="1.7" fill="none"/>
    {#if coat>0}<path d="M-9 2 Q-6 4 -1 5 Q5 5 9 2 l-1 4 -10 2 -7 -4Z" fill={rich} stroke="none" opacity={coat*.82}/>{/if}
  </g>
{/snippet}
{#snippet gravy(amount:number,creamy:number)}
  {#if amount>0}<g transform="translate({mix(148,146,amount)} 120) scale({Math.sqrt(amount)})">
    <ellipse rx={94-3*creamy} ry={30-2*creamy} fill={sauce} stroke="#b67147" stroke-width="1"/>
    <ellipse rx={94-3*creamy} ry={30-2*creamy} fill={rich} opacity={creamy} stroke="none"/>
    <path d="M-79 -6 q12 -8 30 -10 m59 35 q24 1 43 -5 m4 -20 q10 0 16 4" fill="none" stroke="#f7c495" stroke-width={1.6+creamy}/>
  </g>{/if}
{/snippet}
{#snippet leaf(i:number)}<g transform="rotate({leaves[i][2]}) scale(.89)">{@render bay()}</g>{/snippet}
{#snippet spice(i:number)}
  {#if i===1}<g transform="scale(.81 .78)">{@render paste(true)}</g>
  {:else}<g transform="scale({i===0?1:.53})">
    <path d="M-12 2 Q-12 -1 -7 -3 Q-4 -9 0 -7 Q4 -8 8 -4 Q13 -3 13 1 Q8 6 -4 5Z" fill={spices[i]} stroke={i===5?'#44392f':i===2?'#b87e31':i===3?'#896442':'#baaa87'} stroke-width="1"/>
    <path d="M-7 1 l2 -1 m2 -3 2 -.7 m3 4 2 -1 m2 -2 1 .3" fill="none" stroke={i===5?'#8a7b65':i===2?'#ffcd58':i===3?'#c29863':'#fffdf3'} stroke-width="1.6"/>
  </g>{/if}
{/snippet}
{#snippet pitcherLiquid(level:number,angle=0)}
  {@const slope=-Math.tan(angle*Math.PI/180)}
  {@const h=Math.max(34-60*level,-42+37*slope,-31+27*slope)}
  {#if level>0}<path d="M-42 {h-42*slope} L30 {h+30*slope} V550 H-42Z" fill={sauce} stroke="none"/><path d="M-42 {h-42*slope} Q-2 {h-2*slope+4} 30 {h+30*slope}" stroke="#fad3a4" stroke-width="2.3" fill="none"/>{/if}
{/snippet}
