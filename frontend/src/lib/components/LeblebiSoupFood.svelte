<svelte:options namespace="svg" />
<script module lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix } from './ZucchiniKitchen.svelte';

  export { base, chickpea, bed, lid, garlicPaste };
  export const beans = sites(28);
  export const dice = sites(26);
  export const stock = '#e3b764';
  export const water = '#a4d5da';
  export const broth = (spice:number) => `rgb(${mix(227,201,spice)} ${mix(183,125,spice)} ${mix(100,59,spice)})`;
</script>

{#snippet chickpea(hydrated = 1)}
  <g transform="scale({.74+.26*hydrated} {.67+.33*hydrated})">
    {@render pea()}
    {#if hydrated<1}<path d="M-3.8 -.1 q2 1.7 2.3 3.1 M.9 -2.7 l-.7 1.8" fill="none" stroke="#b08b58" stroke-width=".8" opacity={1-hydrated}/>{/if}
  </g>
{/snippet}

{#snippet base(heat:number, level:number, spice=0, reduced=0)}
  {@render burner(160,180,heat)}
  {@render pot('#897561')}
  {#if level<1}<g transform="translate(160 93)">{@render oil(1-level)}</g>{/if}
  {#if level>0}
    {@const r = Math.sqrt(level)}
    <ellipse cx={mix(186,160,r)} cy={93+reduced} rx={(94-1.6*reduced)*r} ry={(23.1-1.2*reduced)*r} fill={broth(spice)} stroke="none"/>
    <path d="M80 91q8 -3 15 -3m43 23q13 2 24 0m47 -26q9 .2 15 3" fill="none" stroke="#fae3b5" stroke-width="1.7" opacity={.76*level}/>
  {/if}
{/snippet}

{#snippet bed(t:number, swirl=0, reduced=0, exclude=-1)}
  {#each beans as b (b.i)}
    {#if b.i!==exclude}
      {@const c = Math.cos(swirl)}
      {@const s = Math.sin(swirl)}
      <g transform="translate({160+80*(b.x*c-b.y*s)} {93+reduced+16*(b.y*c+b.x*s)+.6*Math.sin(t*12+b.i)}) rotate({b.angle+swirl*29}) scale({.96+.12*reduced})">
        {@render chickpea()}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet lid(lift:number, fog:number)}
  <g transform="translate(160 {93+64*lift}) scale(1.02 .78) translate(-146 -120)">{@render cover(lift,fog)}</g>
{/snippet}

{#snippet garlicPaste()}
  <path d="M-16 2q-3 -4 3 -6q3 -6 9 -5q4 -4 9 0q6 -1 8 4q6 3 2 6q-6 6 -17 5q-8 1 -14 -4Z" fill="#d5b16b" stroke="#997444" stroke-width="1.4"/>
  <path d="M-10 -.3q4 -4 11 -3m-6 6q7 1 13 -2" fill="none" stroke="#f1d99c" stroke-width="1.4"/>
  <path d="m-5 -3 1 -.4m5 5 1 .3m7 -6 .6 .5" stroke="#8f6539" stroke-width="1.2"/>
{/snippet}
