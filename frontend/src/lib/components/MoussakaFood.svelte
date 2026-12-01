<svelte:options namespace="svg" />
<script module lang="ts">
  import { whole } from './RatatouilleFood.svelte';
  import { flesh } from './GrilledEggplantWithCoconutMilkFood.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  export { aubergine, disc, eggBowl };
  export const marks=[[-29,-5],[-10,0],[6,-8],[16,5],[34,-8],[39,7]];
  // Cross-sections run from the bulbous end to the narrow neck. The calyx is set aside.
  export const cuts=[
    {edge:43,y:0,r:17,bx:251,by:125,px:207,py:120},
    {edge:32,y:0,r:20,bx:203,by:125,px:154,py:121},
    {edge:21,y:0,r:19,bx:154,by:125,px:106,py:120},
    {edge:10,y:-1,r:16.5,bx:103,by:125,px:181,py:104},
    {edge:-1,y:-2,r:13.5,bx:57,by:126,px:132,py:103},
    {edge:-12,y:-3,r:11,bx:85,by:154,px:97,py:106},
    {edge:-23,y:-4,r:9,bx:137,by:154,px:187,py:136},
    {edge:-34,y:-4,r:8,bx:185,by:154,px:139,py:138},
    {edge:-43,y:-5,r:6,bx:231,by:154,px:102,py:133}
  ];
  export const topping='#f6e5b3';
</script>

{#snippet aubergine(soft:number, holes:number)}
  <g transform="translate(0 {3*soft}) scale(1 {1-.23*soft})">
    {@render whole('eggplant')}
    {#if soft>0}<g opacity={soft}>
      <path d={flesh} fill="#685363" opacity=".55" stroke="none"/>
      <path d="M-30 -8q10 -4 17 -.7t19 -3 M-14 3q10 -3 20 2t20 2 M15 -6q9 -5 16 -3t12 -3 M27 13q7 -2 14 -1" fill="none" stroke="#54434f" stroke-width="1.3"/>
      <path d="M-27 -8q8 -3 15 0 M10 5q8 3 14 2 M20 -8q5 -2 10 -1" fill="none" stroke="#9b8191" stroke-width="1.1"/>
    </g>{/if}
    {#each marks as xy,i (xy)}
      {#if holes>i}<g transform="translate({xy[0]} {xy[1]}) rotate(19)" opacity={Math.min(1,holes-i)}>
        {#each [-3.6,-1.2,1.2,3.6] as dx (dx)}<ellipse cx={dx} rx=".67" ry="1.14" fill="#372d39" stroke="none"/>{/each}
      </g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet disc(i:number)}
  <g stroke-width="1.8" stroke="#68505b">
    <path d="M-18 0Q-16 -8 -3 -9Q8 -11 17 -4Q21 2 15 7Q5 14 -9 10Q-18 8 -18 0Z" fill="#705264"/>
    <path d="M-18 -2Q-17 -9 -6 -11Q8 -14 17 -7Q23 0 15 5Q4 11 -9 7Q-18 5 -18 -2Z" fill={i%2?'#e4d7a4':'#e9dcb0'}/>
    <path d="M-13 -2q1 -4 6 -5 M3 4q6 -.3 9 -3" fill="none" stroke="#c5ac78" stroke-width="1.15"/>
    <path d="m-6 -3 1.2 1.3 m2.5 -4 .6 1.5 m3.4 -1.5 -.2 1.9 m3.1 .2 -1.1 1.5 m3 .7 -1.6 1 m-9.5 1 .8 1.1" fill="none" stroke="#ac9162" stroke-width="1.4"/>
  </g>
{/snippet}

<!-- Same green bowl as the single-egg whipping scene. -->
{#snippet eggBowl(level:number, mixed:number, seasoned=false)}
  {@render bowl()}
  {#if level>0}
    {@const radius=Math.sqrt(level)}
    <g transform="translate({26*(1-radius)} 0) scale({radius})">
    <ellipse rx="24.7" ry="5.1" fill="#edbc4f" stroke="none"/>
    <ellipse rx="25.6" ry="5.6" fill={topping} stroke="none" opacity={mixed}/>
    <path d="M-19 .3q3 -2 8 -2.2 M6 2.8q6 -.4 9 -1.4" fill="none" stroke="#fff2cd" stroke-width=".8" opacity={mixed}/>
    {#if seasoned}<g transform="scale(.426)">{@render seasoning(1,'pepper',0,0,35)}</g>{/if}
  </g>{/if}
{/snippet}
