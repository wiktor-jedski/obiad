<svelte:options namespace="svg" />
<script module lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bit } from './CabbageSoupShchiFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  export { vessel, surface, vegetables, leaves, stirrer, litreKettle, morsel };
  export const tomato='#b94129', blended='#c84b31', creamy='#e98a63', water='#a4cece';
  export const leavesAt=[[-54,-5,-16],[-16,9,24],[20,-8,12],[51,4,-28]];
  const kinds=['potato','carrot','onion','celery','potato','carrot','onion'] as const;
  export const chunks=sites(39).map(s=>({...s,kind:kinds[s.i%kinds.length]}));
  export const tomatoes=sites(13);
  export const grains=sites(16);
  export const redMilk=(milk:number)=>`rgb(${mix(200,233,milk)} ${mix(75,138,milk)} ${mix(49,99,milk)})`;
  export const offset=(level:number)=>16*(1-level);
</script>

<!-- Pot rim is at (160,110); the surface and its floating ingredients share this frame. -->
{#snippet vessel(heat=-1)}
  {#if heat>=0}<g transform="translate(160 181) scale(1.05) translate(-160 -170)">{@render burner(160,170,heat)}</g>{/if}
  <g transform="translate(160 110) scale(1.33) translate(-160 -112)"><SoupVessel fill="#73554a"/></g>
{/snippet}
{#snippet surface(id:string,color:string,level:number)}
  <clipPath id={id}><ellipse cx="160" cy="110" rx="80.6" ry="20.2"/></clipPath>
  <g clip-path="url(#{id})"><g transform="translate(160 {110+offset(level)})">
    <ellipse rx="81.2" ry="20.5" fill={color} stroke="none"/>
    <path d="M-67 -2q8 -5 19 -6 m67 23q18 -.6 29 -5" stroke="#ffdfb4" stroke-width="1.7" fill="none" opacity=".55"/>
  </g></g>
{/snippet}
{#snippet morsel(kind:typeof kinds[number]|'tomato',i:number,soft:number,wet:number)}
  {#if kind==='carrot'}
    <g transform="scale(1 {1-.23*soft})"><path d="M-6 0q1 -6 8 -6l4 4 -4 5 -7 1Z" fill="#eb9348" stroke="#ad6335" stroke-width="1"/><path d="M-4 -.6q2 -3.8 5 -3.6l2 1.3" fill="none" stroke="#ffbd6d" stroke-width="1.25"/></g>
  {:else}{@render bit(kind,i,soft,wet)}{/if}
{/snippet}
{#snippet vegetables(soft:number,wet:number,smooth=0,turn=0,red=1,skip=-1)}
  {#each chunks as s (s.i)}
    {@const dissolved=ease(smooth,.16*s.i/chunks.length,.70+.30*s.i/chunks.length)}
    {@const size=(.88-.18*wet)*(1-dissolved)}
    {#if size>0 && s.i!==skip}<g transform="translate({160+(69*s.x+5*Math.sin(turn)*Math.cos(s.i))*(1-.46*dissolved)} {110+14*s.y+offset(wet)*.24+2*Math.cos(s.i)*Math.sin(turn)}) rotate({s.angle+12*Math.sin(turn)}) scale({size})" opacity={1-.22*wet}>{@render morsel(s.kind,s.i,soft,wet)}</g>{/if}
  {/each}
  {#if red>0 && smooth<1}{#each tomatoes as s (s.i)}
    {#if s.i<red*tomatoes.length}<g transform="translate({160-67*s.y+4*Math.sin(turn+s.i)*Math.sin(turn)} {110+13*s.x+offset(wet)*.24}) rotate({s.angle}) scale({.77*(1-smooth)})">{@render morsel('tomato',s.i,soft,wet)}</g>{/if}
  {/each}{/if}
{/snippet}
{#snippet leaves(level:number)}
  {#each leavesAt as b (b)}<g transform="translate({160+b[0]} {110+b[1]+offset(level)*.22}) rotate({b[2]}) scale(.94)">{@render bay()}</g>{/each}
{/snippet}
{#snippet stirrer(t:number)}
  {#if t>0 && t<1}
    {@const dip=ease(t,0,.10)-ease(t,.86,1)}
    {@const spin=part(t,.10,.86)*4*Math.PI}
    <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+42*Math.cos(spin)+14*(1-dip)} y={111+9*Math.sin(spin)-43*(1-dip)} angle={19+11*Math.cos(spin)}/></g>
  {/if}
{/snippet}
{#snippet litreKettle(amount:number,heat:number,t:number,id:string,tilt=0)}
  {@render kettle(.88*amount,heat,t,id,tilt)}
  <text x="3" y="-6" text-anchor="end" font-family="sans-serif" font-size="12" font-weight="bold" fill="#355558" stroke="none">1 L</text>
{/snippet}
