<svelte:options namespace="svg" />
<script lang="ts">
  import PacketNoodles from './ThaiStyleFishBrothWithGreensPrep.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { drips } from './KoshariFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pot, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const sides=[-1,1];
</script>

{#if step===8}
  <g class="vermicelli"><PacketNoodles step={2} progress={p}/></g>
{:else if step===9}
  {@const lift=ease(p,.02,.22)}
  {@const load=part(p,.22,.635)}
  {@const leave=ease(load,.81,1)}
  {@const cool=ease(p,.64,.965)}
  {@const rim=mix(78,48,lift)}
  {@const lipX=mix(238,136,lift)}
  {@const lipY=mix(110,65,lift)}
  {@const turn=ease(load,.04,.24)}
  <g opacity={lift}>{@render basin()}</g>
  {#if lift<1}<g opacity={1-lift}>{@render burner(160,182,.76)}</g>{/if}
  <g transform="translate(175 112) scale(1.2 .89)" opacity={lift}>{@render colander()}</g>
  {#if load<1}
    {@const water=1-ease(load,.17,.68)}
    <g transform="translate({lipX-48*leave} {lipY-24*leave}) rotate({35*turn}) translate({-rim} 0) scale({rim/78}) translate(-160 -110)" opacity={1-leave}>
      {@render pot('#94897d')}
      {#if water>0}<ellipse cx={160+28*(1-water)} cy="110" rx={77.3*Math.sqrt(water)} ry={19.5*Math.sqrt(water)} fill="#97c4c7" stroke="none"/>{/if}
    </g>
    {@render jet(load,.17,.64,lipX,lipY,161,111,'#9ccdd3',6)}
  {/if}
  {#each sides as s,j (s)}
    {@const arrive=ease(load,.24+.36*j,.43+.36*j)}
    <g class="fine" transform="{feedPose(load,lipX,lipY,rim,s*28/(78*.76),s*1.5/(78*.22),j,175+25*s,112+1.5*s)} rotate({s*6+28*turn*(1-arrive)}) scale({mix(.92*rim/78,.83,arrive)} {mix(.76*rim/78,.76,arrive)})"><NoodleNest/></g>
  {/each}
  {@render drips(175,151,p,ease(load,.26,.56)-ease(p,.61,.89))}
  <g opacity={.76*(1-cool)}>{@render steam(mix(200,175,lift),mix(88,94,lift),p)}</g>
{/if}

<style>
  .vermicelli :global(.brown-noodles path:nth-child(odd)), .fine :global(path:nth-child(odd)) { stroke: #b7ad92; stroke-width: 3.5; }
  .vermicelli :global(.brown-noodles path:nth-child(even)), .fine :global(path:nth-child(even)) { stroke: #fff6db; stroke-width: 2.2; }
</style>
