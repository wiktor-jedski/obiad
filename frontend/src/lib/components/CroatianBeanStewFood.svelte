<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shallotFace, piece } from './ChickenParmentierFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  export { morsel, contents, broth };
  const kinds=['bean','tomato','bean','shallot','chorizo','tomato','bean','garlic','shallot','bean','parsley','chorizo','bean','tomato','parsley','garlic'] as const;
  export const largest=11;
  export const food=sites(56).map(s=>({...s,kind:kinds[s.i%kinds.length],size:s.i===largest?1.18:.78+(s.i%3)*.035})).sort((a,b)=>a.y-b.y);
  export type Bite=typeof food[number];
  export const veg=food.filter(s=>s.kind!=='bean' && s.kind!=='chorizo');
  export const beans=food.filter(s=>s.kind==='bean');
  export const sausage=food.filter(s=>s.kind==='chorizo');
  export const color='#b96039';
</script>

{#snippet morsel(s:Bite,soft=1,cooked=1)}
  {#if s.kind==='bean'}<g transform="scale(.90 .80)">{@render bean(s.i)}</g>
  {:else if s.kind==='chorizo'}
    <!-- A thick piece of split sausage, with paprika casing, a cut face and flecks of fat. -->
    <path d="M-10 2Q-10 -5 -4 -7L2 -9Q8 -10 12 -5L13 -1L8 4L-3 7Z" fill={`hsl(${12-3*cooked} 54% ${45-10*cooked}%)`} stroke="#753b2b" stroke-width="1.15"/>
    <path d="M-10 2Q-10 -4 -5 -6Q.5 -8 4 -3L6 .5L-3 7Z" fill={`hsl(17 ${59-11*cooked}% ${59-9*cooked}%)`} stroke="#873e2d" stroke-width="1"/>
    <path d="m-6 -2 1.7 -.6m2.8 2.8 1.7 .5m-6 2 1.4 1m5 -8 2 1" stroke="#f2c99a" stroke-width="1.55"/>
    <path d="m5 -6 3.5 2" stroke="#dc855b" stroke-width="1.2"/>
  {:else if s.kind==='tomato'}<g transform="scale(.91 {1-.30*soft})">{@render chunk('tomato',0,soft)}</g>
  {:else if s.kind==='shallot'}<g transform="scale(.51 {.64-.22*soft})">{@render shallotFace(soft)}</g>
  {:else if s.kind==='garlic'}<g transform="scale(.90)">{@render piece('garlic')}</g>
  {:else}<g transform="scale(1.13)">{@render herbs(s.i)}</g>{/if}
{/snippet}

{#snippet broth(amount:number,cooked=1)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)})">
      <ellipse rx="81" ry="18.7" fill={color} stroke="none"/>
      <ellipse rx="81" ry="18.7" fill="#d49160" opacity={.55*(1-cooked)} stroke="none"/>
      <path d="M-73 1q5 -3 13 -4m33 16q11 2 17 1m24 -27 13 1m29 16 11 -3" fill="none" stroke="#e49a60" stroke-width="1.4"/>
    </g>
  {/if}
{/snippet}

{#snippet contents(cooked=1,angle=0,skip=-1)}
  {@render broth(1,cooked)}
  {#each food as s (s.i)}
    {#if s.i!==skip}
      <g transform="translate({72*(s.x*Math.cos(angle)-s.y*Math.sin(angle))} {14*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}) rotate({s.angle*.59+8*Math.sin(angle)}) scale({s.size})">{@render morsel(s,1,cooked)}</g>
    {/if}
  {/each}
{/snippet}
