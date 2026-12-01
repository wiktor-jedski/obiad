<svelte:options namespace="svg" />
<script module lang="ts">
  import { cube } from './BeefStewFood.svelte';
  import { beef, sizeOf } from './BeefMechadoFood.svelte';
  import { masala } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { ring } from './ChickenHandiFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  export { beefPiece, sauce, meat, glaze, plated, garnish, stock };
  export const broth='#bf985f';
  export const servingLevel=.56;
  export const toppings=sites(18);
  const flecks=sites(32);
  export const beefX=(i:number,spin:number)=>160+(beef[i][0]-160)*Math.cos(spin)-(beef[i][1]-93)*4*Math.sin(spin);
  export const beefY=(i:number,spin:number)=>93+(beef[i][0]-160)*.25*Math.sin(spin)+(beef[i][1]-93)*Math.cos(spin);
</script>

{#snippet beefPiece(cooked:number,coat=0,depth=0)}
  <!-- Keep the sirloin outline from cutting through service. Poaching turns the
       muscle taupe rather than giving it the dark crust of a pan-seared cube. -->
  <svg x="-17" y="-14" width="34" height={33-17*depth} overflow="hidden">
    <g class="beef" transform="translate(17 14)" style:--top={`rgb(${mix(176,164,coat)} ${mix(145,87,coat)} ${mix(116,56,coat)})`} style:--side={`rgb(${mix(143,123,coat)} ${mix(111,62,coat)} ${mix(93,39,coat)})`}>
      {@render cube(cooked,.12*cooked)}
      {#if coat>0}<g opacity={coat}><path d="M-12 -4q5 -5 10 -5l12 2 -6 3 -6 .3 -3 3 -1.5 -1z" fill="#b95a31" stroke="none"/><path d="M-8 -4l5 -2m7 4 3 -1" stroke="#eb9c55" stroke-width="1.3"/></g>{/if}
    </g>
  </svg>
{/snippet}

{#snippet stock(amount:number,tilt=0)}
  {#if amount>0}
    {@const radius=Math.sqrt(amount)}
    <g transform="translate({63*(1-radius)*tilt} 0) scale({radius})" stroke="none">
      <ellipse rx="63" ry="13.6" fill={broth}/>
      <path d="M-50 -2q9 -5 20 -4 M18 7q9 0 15 -2" fill="none" stroke="#f2d394" opacity={amount} stroke-width="1.8"/>
    </g>
  {/if}
{/snippet}

{#snippet sauce(amount:number,spice:number,level:number,rich:number)}
  {#if amount>0}
    <g transform="translate(160 {98-5*level}) scale({.87+.13*level} {.64+.23*level})">
      {@render masala(amount,spice,rich)}
      {#if level>0}
        <ellipse rx="91" ry="24.3" fill={`rgb(${mix(188,151,rich)} ${mix(103,69,rich)} ${mix(53,38,rich)})`} opacity={.88*level} stroke="none"/>
        <g opacity={level} stroke="none">{#each flecks as s (s.i)}<ellipse cx={85*s.x} cy={22*s.y} rx={1.8+.8*(s.i%3)} ry=".95" fill={s.i%3?'#d18a4d':'#975339'}/>{/each}</g>
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet meat(coat:number,level:number,spin=0)}
  {#each beef as xy,i (xy)}
    <g transform="translate({beefX(i,spin)} {beefY(i,spin)+2.5*(1-level)}) rotate({(i%3-1)*8+9*Math.sin(spin)}) scale({sizeOf(i)})">{@render beefPiece(1,coat,level)}</g>
  {/each}
{/snippet}

{#snippet glaze(level:number,rich:number)}
  {#if level>0}
    <ellipse cx="160" cy={98-5*level} rx={80+12*level} ry={17+5*level} fill={rich>.5?'#9e4b2b':'#be6c38'} opacity={.76*level*level} stroke="none"/>
    <path d="M84 94q7 -4 15 -4m44 15q8 2 17 0m47 -15q8 -1 13 1" fill="none" stroke="#e7a666" stroke-width="1.7" opacity={.8*level}/>
  {/if}
{/snippet}

{#snippet garnish(i:number)}
  {#if i%2===0}<g transform="scale(1.13 .82)">{@render ring(i/2)}</g>
  {:else}<g transform="scale(.25 .27) rotate(-17)">{@render sprig()}</g>{/if}
{/snippet}

{#snippet plated(withGarnish:boolean)}
  <!-- All of the portion, including the garnish, uses the same surface coordinates. -->
  {@render sauce(1,1,servingLevel,1)}{@render meat(1,servingLevel)}{@render glaze(servingLevel,1)}
  {#if withGarnish}{#each toppings as s (s.i)}<g transform="translate({160+67*s.x} {92+14*s.y}) rotate({s.angle})">{@render garnish(s.i)}</g>{/each}{/if}
{/snippet}

<style>
  .beef :global([fill='#ad6b42']) {fill:var(--top)}
  .beef :global([fill='#804a34']) {fill:var(--side)}
  .beef :global([stroke='#5d392a']) {stroke:#805e49}
  .beef :global([stroke='#dc9a66']) {stroke:#d2aa84}
</style>
