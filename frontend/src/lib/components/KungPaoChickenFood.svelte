<svelte:options namespace="svg" />
<script module lang="ts">
  import { cube } from './ChickenCouscousFood.svelte';
  import { morsel } from './ChickenInChineseStyleWithPeanutsFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export { glass, chickenBit, vegBit, coating, chestnut };
  export const marinade = '#ab7150';
  export const meat = [ [-46,-4],[-28,-11],[-7,-9],[16,-11],[40,-6],[55,2],[-54,6],[-34,8],[-14,3],[8,7],[30,4],[22,14] ];
  export const aromatics = sites(44).map(s => ({ ...s, kind: (['onion','garlic','chestnut','peanut'] as const)[s.i%4] }));
  export type Aromatic = typeof aromatics[number]['kind'];
  export const nutShape = 'M-19 -5 Q-17 -12 -7 -12 Q-2 -10 3 -12 Q13 -15 19 -6 Q24 3 17 10 Q10 15 -2 14 Q-15 14 -19 7 Q-22 2 -19 -5Z';
</script>

<!-- Sidewall and surface stay visible separately in the glass marinating bowl. -->
{#snippet glass(amount:number)}
  <path d="M-69 0 Q-63 35 -28 48 Q0 55 28 48 Q62 36 69 0Z" fill="#bbdadd" fill-opacity=".58" stroke="#6e9194" />
  {#if amount>0}
    {@const h=17*amount}
    {@const r=29+30*amount}
    <path d="M{-r} {42-h} Q0 {56-h} {r} {42-h} Q48 42 23 48 Q0 54 -23 48 Q-47 42 {-r} {42-h}Z" fill={marinade} fill-opacity=".77" stroke="none" />
    <ellipse cy={42-h} rx={r} ry={3+7*amount} fill="#b67c56" stroke="#997050" stroke-width="1" />
  {/if}
  <ellipse rx="69" ry="17" fill="#d5e9e5" fill-opacity=".13" stroke="#8aa6a5" stroke-width="3.5" />
  <path d="M-61 -7 Q-36 -18 -7 -16 M-55 14 Q-49 28 -39 31 M-28 41 l8 3" fill="none" stroke="#edf6ea" stroke-width="2.7" />
{/snippet}

{#snippet chickenBit(i:number,cooked:number,glaze:number)}
  <g transform="scale({i===11?1.22:i===3?.79:1})">
    {@render cube(cooked,glaze)}
    {#if glaze>0}<path d="M-6 -4 q2 -2 5 -2 m4 4 3 -1" fill="none" stroke="#ffd5ab" stroke-width="1.5" opacity={glaze} />{/if}
  </g>
{/snippet}

{#snippet coating(level:number,spiced:number,thick=0)}
  {#if level>0}
    <g transform="translate(146 120) scale({Math.sqrt(level)})">
      <ellipse rx={89-14*thick} ry={26-5*thick} fill={`rgb(${mix(171,141,spiced)-27*thick} ${mix(113,64,spiced)-16*thick} ${mix(80,39,spiced)-9*thick})`} stroke="#734d38" stroke-width="1.4" />
      <path d="M-64 -7 q17 -10 40 -9 M34 13 q14 1 24 -4" stroke="#f1b78a" fill="none" stroke-width={1.35+thick} opacity=".8"/>
    </g>
  {/if}
{/snippet}

{#snippet chestnut(skin:boolean)}
  <g stroke-width="1.35">
    <path d={nutShape} fill={skin?'#634338':'#f6e8c8'} stroke={skin?'#42332d':'#b09d7c'} />
    {#if skin}
      <path d="M-18 2 Q-6 7 15 1 M-16 7 Q-5 12 12 8 M-13 -6 Q-5 -3 8 -6" stroke="#92674e" fill="none" />
      <path d="M-5 -10 Q-7 -16 -2 -19 Q1 -15 4 -14 l1 4Z" fill="#93694d" stroke="#49372b" />
    {:else}
      <path d="M-15 -3 Q-12 -8 -7 -8 M-9 10 q9 3 18 -1" stroke="#fff9e6" fill="none" stroke-width="2.5" />
    {/if}
  </g>
{/snippet}

{#snippet vegBit(kind:Aromatic,i:number)}
  {#if kind==='onion'}{@render ring(i)}
  {:else if kind==='peanut'}{@render morsel('nut',i,0,0,0)}
  {:else if kind==='garlic'}
    <path d="m-3 -1 2 -2 3 .3 1.6 2.5 -1 2.2 -4 .6Z" fill="#f2e3b4" stroke="#ad925f" stroke-width=".8" />
  {:else}
    <path d="M-8 -3 Q-5 -8 1 -7 L8 -3 L6 3 Q2 7 -5 5 L-8 2Z" fill="#f3e8cd" stroke="#ad9873" stroke-width="1.1"/>
    <path d="M-8 -3 L-1 0 L8 -3 M-1 0 l-1 4" fill="none" stroke="#d5c3a2" stroke-width="1"/>
  {/if}
{/snippet}
