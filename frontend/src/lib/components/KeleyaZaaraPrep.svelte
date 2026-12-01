<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import Parsley from './ShopskaSalad.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { reserveSites } from './KeleyaZaaraFood.svelte';
  let { progress:p }: { progress:number } = $props();
  const columns = [119,132,146,159,173,184];
  const bits = [0,1,2,3,4,5];
  const chop = $derived(part(p,0,.37));
  const scrape = $derived(ease(p,.405,.56));
  const tip = $derived(ease(p,.54,.60));
  const shift = $derived(ease(p,.60,.71));
</script>

<!-- First work on the onion board. It stays in view, with the garnish dish,
     while the camera moves across to the separate parsley board. -->
<g transform="translate({mix(160,63,shift)} {mix(124,140,shift)}) scale({mix(1,.44,shift)}) translate(-160 -124)">
  <!-- Keep the cutting scenes mounted so their clip IDs survive the loop. -->
  <g display={chop === 1 ? 'none' : 'inline'}><OnionPrep action="dice" progress={chop}/></g>
  {#if chop === 1}{@render board()}{/if}
  <g transform="translate(247 119) scale(.43)">{@render bowl()}</g>
  {#if chop === 1}
    {@const retreat=ease(p,.58,.635)}
    <!-- The knife's flat side scoops just the last two columns. The rest
         remain at their final positions from OnionPrep's dice action. -->
    {#if retreat<1}<g opacity={1-retreat}><ChefKnife transform="translate({mix(180,249,scrape)+24*retreat} {mix(153,123,scrape)-23*Math.sin(Math.PI*scrape)-26*retreat}) rotate({-6-12*tip}) scale(.57)"/></g>{/if}
    {#each columns as x,i (x)}
      {#each bits as j (j)}
        {@const at=reserveSites[(i%2)*6+j]}
        {@const dx=x-15+(j%2)*3}
        {@const dy=123+Math.floor(j/2)*8+(j%2?7:-2)}
        {@const lift=i>=4?scrape:0}
        <g transform="translate({mix(dx,247+at.x*23,lift)} {mix(dy,112+at.y*4,lift)-23*Math.sin(Math.PI*lift)+(i>=4?6*tip:0)}) rotate({j%2?21:-14}) scale({1-.26*lift})">{@render onionDie()}</g>
      {/each}
    {/each}
  {/if}
</g>
<g display={shift === 0 ? 'none' : 'inline'} transform="translate({mix(430,220,shift)} 118) scale(.73) translate(-160 -123)">
  <Parsley step={7} progress={part(p,.70,.99)} />
</g>
