<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl,ease,part,mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { skin,femur,torn,centres,plateSites } from './SpanishBeansWithChickenChorizoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const scraps=[[-10,-2],[5,1],[-5,1],[9,-1]];
</script>

{#if step===13}
  {@const discard=ease(p,.897,.998)}
  <g transform="translate(119 121) scale(1.19 1.72)">{@render plate()}</g>
  <g transform="translate({264+6*discard} {135-8*discard}) scale(.53 .68)" opacity={1-discard}>{@render bowl()}</g>
  {#each plateSites as s,i (s)}
    <use href="#{id}-cooked" transform="translate({119+s[0]*1.43} {120+s[1]*1.44}) rotate({(i%2?1:-1)*8}) scale(1.22)"/>
  {/each}
  {#each plateSites as s,i (s)}
    {@const phase=8*part(p,.035,.89)-2*i}
    {@const fromX=119+s[0]*1.43}
    {@const fromY=120+s[1]*1.44}
    {#each [1,0] as layer (layer)}
      {@const t=part(phase-layer)}
      {@const lift=ease(t,.20,.74)}
      {@const x=mix(fromX,264+scraps[i][0]+4*layer,lift)+6*discard}
      {@const y=mix(fromY,134+scraps[i][1]-layer,lift)-40*Math.sin(Math.PI*lift)-8*discard}
      <g transform="translate({x} {y}) rotate({(i%2?1:-1)*8+(layer?15:-23)*lift}) scale({1.22-.50*lift} {1.22-.57*lift})" opacity={1-discard}>{#if layer===0}{@render skin(1)}{:else}{@render femur()}{/if}</g>
      {#if t>0 && t<1}
        {@const open=1-ease(t,.10,.20)+ease(t,.74,.85)}
        <g transform="translate({x+(layer?-13:3)*(1-.4*lift)} {y-29*(1-ease(t,0,.13)+ease(t,.84,1))}) scale(.72)" opacity={ease(t,0,.10)-ease(t,.88,1)}>{@render tongs(open)}</g>
      {/if}
    {/each}
  {/each}
{:else if step===14}
  <g transform="translate(160 122) scale(1.58 2.45)">{@render plate()}</g>
  {#each plateSites as s,i (s)}
    {@const t=part(4*part(p,.025,.97)-i)}
    {@const split=ease(t,.26,.73)}
    {@const x=158+s[0]*1.98}
    {@const y=120+s[1]*1.99}
    <g transform="translate({x} {y}) rotate({i%2?6:-7}) scale(1.32)">
      {#if split===0}<use href="#{id}-cooked"/>{:else}
        {#each centres as cx,j (cx)}
          <g transform="translate({cx+(j-1)*11.5*split} {(j===1?2:-2)*split}) rotate({(j-1)*8*split})">{@render torn(id,j,split)}</g>
        {/each}
      {/if}
      {#if t>0 && t<1}
        {@const drop=ease(t,.01,.25)-ease(t,.75,.98)}
        {#each [-1,1] as dir (dir)}
          <g transform="translate({dir*(12+11.5*split)} {-2-21*(1-drop)-2*split}) scale({dir*.68} .68) rotate(15)" opacity={ease(t,0,.10)-ease(t,.86,1)}>{@render fork()}</g>
        {/each}
      {/if}
    </g>
  {/each}
{/if}
