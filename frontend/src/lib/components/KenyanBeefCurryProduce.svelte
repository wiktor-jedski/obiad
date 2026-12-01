<svelte:options namespace="svg" />
<script lang="ts">
  import RedOnions from './TandooriChickenPrep.svelte';
  import Tomato from './ShakshukaDice.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const tomatoes=[[100,102],[211,102],[98,144],[210,144]];
  const change=$derived(ease(p,.34,.45));
  const showBoth=$derived(ease(p,.90,.99));
  const cuts=$derived(4*part(p,.44,.91));
</script>

<!-- Work on one board at a time; the dry onion dice never share the tomatoes' juice. -->
<g transform="translate({mix(mix(123,48,change),160,showBoth)} {mix(mix(106,146,change),149,showBoth)}) scale({mix(mix(.86,.34,change),.90,showBoth)}) translate(-160 -120)">
  <RedOnions step={2} progress={part(p,.02,.34)}/>
</g>
<g transform="translate({mix(mix(270,183,change),160,showBoth)} {mix(mix(151,111,change),56,showBoth)}) scale({mix(.34,.88,change)}) translate(-160 -120)">
  {@render board()}
  {#each tomatoes as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.58)"><Tomato kind="tomato" progress={part(cuts-i)} knife={cuts>=i && cuts<i+1 && p>=.44}/></g>
  {/each}
</g>
