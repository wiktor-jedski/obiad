<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './SesameCucumberSaladPrep.svelte';
  import ServingBowl from './SesameCucumberSaladBowl.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { basil } from './PorotosGranadosChileanBeanStewFood.svelte';

  let {step, progress}: {step:number; progress:number} = $props();
  const id = $props.id();
  const stacks = [111,229];
  const edges = Array.from({length:12}, (_,i)=>-42+84*i/11);
  const ends = edges.slice(1);
</script>

{#snippet sliceLeaves(x:number, i:number)}
  {@const t = part(progress,i*.5+.015,(i+1)*.5-.025)*10}
  {@const n = Math.min(9,Math.floor(t))}
  {@const phase = t-n}
  {@const done = Math.min(10,Math.floor(t+.45))}
  <g transform="translate({x} 122) scale(1.06 1.15)">
    <defs>
      <clipPath id="{id}-uncut-{i}"><rect x={edges[done]} y="-24" width={42-edges[done]} height="48"/></clipPath>
    </defs>
    {#if done<10}<use href="#{id}-leaves" clip-path="url(#{id}-uncut-{i})"/>{/if}
    {#each ends as right,j (right)}
      {#if j<done || done===10}
        {@const released=ease(t,Math.min(j,9)+.55,Math.min(j,9)+.89)}
        {@const dx=j===10?1.5*released:-1.9*Math.max(0,n+ease(phase,.55,.89)-j)}
        {@const center=(edges[j]+right)/2}
        <clipPath id="{id}-strip-{i}-{j}"><rect x={edges[j]} y="-24" width={right-edges[j]} height="48"/></clipPath>
        <g transform="translate({center+dx} {(j%3-1)*1.1*released}) rotate({(j%3-1)*4*released}) scale({1-.38*released} 1) translate({-center} 0)">
          <use href="#{id}-leaves" clip-path="url(#{id}-strip-{i}-{j})"/>
        </g>
      {/if}
    {/each}
    {#if progress>=i*.5 && progress<(i+1)*.5}
      {@const bladeX=mix(edges[n+1],edges[Math.min(n+2,10)],ease(phase,.83,1))}
      {@const down=ease(phase,.06,.55)-ease(phase,.61,.83)}
      <g opacity={1-ease(progress,(i+1)*.5-.036,(i+1)*.5-.004)}>
        <ChefKnife transform="translate({bladeX} {-24+47*down}) rotate(-106) scale(.67) translate(48 22)"/>
      </g>
    {/if}
  </g>
{/snippet}

<g stroke="#4e503a" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=4}
    <Prep {step} {progress}/>
  {:else if step===6}
    {@render board()}
    <defs><g id="{id}-leaves">{@render basil()}</g></defs>
    {#each stacks as x,i (x)}{@render sliceLeaves(x,i)}{/each}
  {:else if step===5 || step===7 || step===8}
    <ServingBowl {step} {progress}/>
  {/if}
</g>
