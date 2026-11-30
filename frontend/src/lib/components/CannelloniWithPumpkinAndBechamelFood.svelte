<svelte:options namespace="svg" />

<script module lang="ts">
  import { cheeseStrand } from './StuffedPeppersWithMincedMeatAndZucchiniFood.svelte';
  import { topping } from './RadishPieFood.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export { puree, tube, scatterBit };
  export const cream='#f7eacb';
  export const pasta=Array.from({length:9},(_,i)=>({i,x:i<7?(i-3)*20:(i-7)*21+1,y:i<7?0:-7}));
  // Keep the toppings in place from sprinkling to baking.
  export const sprinkles=pasta.flatMap(t=>Array.from({length:6},(_,j)=>{
    const y=-15+5.25*j+(t.i%2)*1.25;
    return {i:t.i*6+j,tube:t.i,x:mix(-5,5,(y+18)/35)+((j*7+t.i*5)%11)-5,y,angle:(t.i*11+j*37)%95-40};
  }));
</script>

{#snippet puree()}
  <path d="M-15 2Q-17 -2 -12 -5Q-10 -9 -5 -8Q0 -13 5 -10Q8 -8 6 -6Q13 -6 15 -2Q19 3 12 5Q-2 10 -15 2Z" fill="#df8338" stroke="#b45b2a" stroke-width="1.2" />
  <path d="M-10 0Q-7 -4 0 -4T6 -8M0 4Q7 4 11 1" fill="none" stroke="#ffb663" stroke-width="1.5" />
{/snippet}

{#snippet tube(fill:number)}
  <path d="M-15 -18Q-15 -22 -7 -23Q1 -24 3 -19L15 15Q17 21 8 22Q0 23 -3 19Z" fill="#f0c46b" stroke="#ac783d" stroke-width="1.35" />
  <path d="M-13 -18q7 -3 14 -1M-10 -16l10 28M-4 -14l11 26" stroke="#ffe49e" fill="none" stroke-width="1.5" />
  <ellipse cx="6.1" cy="17.4" rx="9.2" ry="4.7" fill="#8f5a2e" stroke="#f1cc7d" stroke-width="1.6" />
  {#if fill>0}
    <ellipse cx="6.1" cy={18.2-.7*fill} rx={8.45*Math.sqrt(fill)} ry={3.65*fill} fill="#de8139" stroke="#b2602e" stroke-width=".65" />
    <path d="M1.5 18q3.5 -2.7 7 -1.5" opacity={fill} fill="none" stroke="#ffb767" stroke-width="1.2" />
  {/if}
{/snippet}

{#snippet scatterBit(i:number, herb:boolean,bake=0)}
  {#if herb}<g transform="scale(.62)">{@render topping('parsley',i)}</g>
  {:else if bake<1}<g opacity={1-bake} transform="scale(.91 .98)">{@render cheeseStrand()}</g>{/if}
{/snippet}
