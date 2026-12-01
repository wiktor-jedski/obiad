<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { cutletDefs, porkCuts } from './JapaneseKatsudonFood.svelte';
  import PattayaFriedRice from './PattayaFriedRice.svelte';
  import Chives from './JapaneseKatsudonChives.svelte';
  import Sauce from './JapaneseKatsudonSauce.svelte';
  import Pan from './JapaneseKatsudonPan.svelte';
  import Serve from './JapaneseKatsudonServe.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const halves = [78, 186];
  const edges = [-2, 12, 24, 36, 48, 60, 76];
  const bands = edges.slice(0, -1);
  const cuts = bands.length - 1;
</script>

{#snippet knife(x:number, time:number, high:number, low:number, opacity:number)}
  {@const phase = time % 1}
  {@const down = ease(phase,.035,.52)-ease(phase,.6,.87)}
  <g {opacity}><ChefKnife transform="translate({x} {mix(high,low,down)}) rotate(-106) scale(.63) translate(48 22)" /></g>
{/snippet}

{#snippet onions(time:number)}
  {@render board()}
  <defs><g id="{id}-onion">{@render onionHalf()}</g></defs>
  {#each halves as x,h (x)}
    {@const t = Math.max(0,Math.min(cuts,time-h*cuts))}
    {@const done = Math.min(cuts,Math.floor(t+.48))}
    <g transform="translate({x} 137)">
      {#each bands as left,i (left)}
        {#if i<=done}
          {@const detached = i<done}
          {@const right = detached ? edges[i+1] : 76}
          {@const gap = detached ? 5.8*(Math.floor(t)-i+ease(t%1,.52,.8)) : 0}
          <clipPath id="{id}-onion-{h}-{i}"><rect x={left} y="-51" width={right-left} height="61" /></clipPath>
          <g transform="translate({-gap} 0)"><use href="#{id}-onion" clip-path="url(#{id}-onion-{h}-{i})" /></g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if time<2*cuts}
    {@const n = Math.floor(time)}
    {@const next = Math.min(2*cuts-1,n+1)}
    {@const x = halves[Math.floor(n/cuts)]+edges[1+n%cuts]}
    {@const nx = halves[Math.floor(next/cuts)]+edges[1+next%cuts]}
    {@render knife(mix(x,nx,ease(time%1,.87,1)),time,88,143,1-ease(time,2*cuts-.24,2*cuts))}
  {/if}
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const next = ease(progress, .395, .495)}
    {@const both = ease(progress, .88, .985)}
    {@const scale = mix(.94, .53, both)}
    {@const pork = porkCuts.length*part(progress,.505,.875)}
    {@const cut = Math.min(porkCuts.length-1,Math.floor(pork))}
    {@const edge = mix(porkCuts[cut],porkCuts[Math.min(cut+1,porkCuts.length-1)],ease(pork%1,.87,1))}
    <g transform="translate(160 {mix(124,120,both)}) scale({scale}) translate({-160-312*next+156*both} -120)">
      {@render onions(2*cuts*part(progress,.015,.39))}
      <g transform="translate(312 0)">
        {@render board()}{@render cutletDefs(id,pork)}
        <g transform="translate(165 122) scale(1.95 1.53)"><use href="#{id}-cutlet" /></g>
        {@render knife(165+1.95*edge,pork,84,158,1-ease(pork,porkCuts.length-.24,porkCuts.length))}
      </g>
    </g>
  {:else if step === 2}<Chives {progress} />
  {:else if step === 3}<PattayaFriedRice step={11} {progress} />
  {:else if step === 6}<Sauce {progress} />
  {:else if step >= 4 && step <= 10}<Pan {step} {progress} />
  {:else if step >= 11 && step <= 13}<Serve {step} {progress} />{/if}
</g>
