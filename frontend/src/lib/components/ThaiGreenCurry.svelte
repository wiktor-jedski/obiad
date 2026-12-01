<svelte:options namespace="svg" />
<script lang="ts">
  import PotatoChunks from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import TrimAndHalveBeans from './TahiniLentilsBeans.svelte';
  import ChopGarlic from './ChickenParmentierPrep.svelte';
  import DiceChicken from './ChickenCouscousPrep.svelte';
  import HeatWok from './PattayaWok.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { limeLeaf } from './BeefRendangFood.svelte';
  import { board, part, ease } from './ZucchiniKitchen.svelte';
  import Blanch from './ThaiGreenCurryBlanch.svelte';
  import Curry from './ThaiGreenCurryWok.svelte';
  import Serve from './ThaiGreenCurryServe.svelte';
  let {step, progress}: {step:number; progress:number} = $props();
  const id = $props.id();
  const edges = [-14,-8.5,-5.5,-2.5,.5,3.5,6.5,9,14];
  const centers = [106,214];
</script>

{#snippet shredLimeLeaves()}
  {@const t = 7*part(progress,.035,.94)}
  {@const k = Math.min(6,Math.floor(t))}
  {@const f = t-k}
  {@const sweep = part(f,.05,.74)}
  {@const back = ease(f,.77,1)}
  {@render board()}
  <defs><g id="{id}-makrut">{@render limeLeaf()}</g></defs>
  {#each centers as x (x)}
    <!-- Finish the incision across each double leaf before opening a gap. -->
    {@const hit = .05+.69*(x+43-62)/200}
    {@const count = Math.max(0,Math.min(7,Math.floor(t+1-hit)))}
    <g transform="translate({x} 131) scale(1.34)">
      {#each edges.slice(0,count+1) as top,j (top)}
        {@const bottom = j<count ? edges[j+1] : edges[8]}
        {@const release = ease(t,Math.min(j,6)+hit,Math.min(j,6)+hit+.14)}
        <clipPath id="{id}-strip-{x}-{j}"><rect x="-34" y={top} width="68" height={bottom-top}/></clipPath>
        <g transform="translate({(j%3-1)*3*release} {-3.4*(7-j)*release})"><use href="#{id}-makrut" clip-path="url(#{id}-strip-{x}-{j})"/></g>
      {/each}
    </g>
  {/each}
  {#if progress<.99}<g opacity={1-ease(progress,.94,.99)}>
    <ChefKnife transform="translate({62+200*(sweep-back)} {131+1.34*edges[k+1]-19*Math.sin(Math.PI*back)}) scale(-.42 .42) translate(48 22)"/>
  </g>{/if}
{/snippet}

<g stroke="#352e29" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<PotatoChunks step={2} {progress}/>
  {:else if step===2}<TrimAndHalveBeans {progress}/>
  {:else if step===3}<ChopGarlic step={8} {progress}/>
  {:else if step===4}{@render shredLimeLeaves()}
  {:else if step===5}<DiceChicken step={3} {progress}/>
  {:else if step>=6 && step<=8}<Blanch {step} {progress}/>
  {:else if step===9}
    <HeatWok step={6} {progress}/>
    <g transform="translate(144 120)" opacity={ease(progress,.53,.88)} fill="none" stroke="#ffdf92" stroke-width="1.6">
      <path d="M-48 2 q{7+2*Math.sin(progress*22)} -4 15 -2 m23 -4 q8 -1 14 1 m7 8 q7 0 13 -2"/>
    </g>
  {:else if step>=10 && step<=19}<Curry {step} {progress}/>
  {:else if step===20}<Serve {progress}/>{/if}
</g>
