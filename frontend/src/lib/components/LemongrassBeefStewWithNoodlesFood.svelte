<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';
  import { meat } from './BeefRendangFood.svelte';
  export { puree, broth, beef };
  const flecks = sites(34);
  export const oil = '#ddba64';
  export const sauce = '#925630';
  // The number and positions stay fixed from loading the pot to lifting the ladle.
  export const pieces = [
    [123,83,-8,.75],[154,82,9,.78],[191,83,-6,.76],[218,92,6,.72],
    [97,94,5,.75],[140,95,-7,.80],[174,94,11,.83],
    [119,103,-7,.78],[160,104,4,1.04],[197,102,-9,.82]
  ] as const;
</script>

{#snippet puree(cooked=0)}
  <path d="M-24 2 Q-25 -3 -20 -6 Q-16 -8 -9 -7 Q-2 -13 7 -9 Q15 -10 19 -5 Q25 -4 25 1 Q26 8 10 9 Q-1 12 -15 8 Q-22 8 -24 2Z" fill={`rgb(${151+12*cooked} ${149-22*cooked} ${77-13*cooked})`} stroke="#797144" stroke-width="1.3"/>
  {#each flecks as s (s.i)}
    <path d="M-1.1 .2l1.5 -.8 1.1 .45" transform="translate({21*s.x} {7.4*s.y}) rotate({s.angle})" stroke={['#64814a','#c4784d','#d5ca92','#b2b677'][s.i%4]} stroke-width="1.15" fill="none"/>
  {/each}
  <path d="M-14 -3q4 -3 8 -2m2 8q5 1 11 -1" stroke="#d7ce91" stroke-width="1.2" fill="none"/>
{/snippet}
{#snippet broth(amount:number,rich:number)}
  {#if amount>0}
    {@const r=Math.sqrt(amount)}
    <g transform="translate(160 {93+1.6*rich}) scale({r*(1-.025*rich)} {r*(1-.12*rich)})">
      <ellipse rx="94.1" ry="23.15" fill={`rgb(${mix(169,146,rich)} ${mix(109,86,rich)} ${mix(63,48,rich)})`} stroke="none"/>
      {#each flecks as s (s.i)}<ellipse cx={88*s.x} cy={21*s.y} rx={.8+s.i%3*.55} ry=".8" fill={s.i%4===0?'#88914e':s.i%3?'#dca456':'#795030'} stroke="none"/>{/each}
      <path d="M-77 -4q5 -3 12 -3m21 19q8 2 14 .7m60 -26q6 -1 12 .2m24 13q6 -.4 11 -2" fill="none" stroke="#e8b97c" stroke-width="1.75"/>
    </g>
  {/if}
{/snippet}
{#snippet beef(brown:number,depth:number)}{@render meat(brown,.54*brown,depth)}{/snippet}
