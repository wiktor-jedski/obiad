<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import Carrots from './MoroccanCarrotSoupCarrots.svelte';
  import Roast from './MoroccanCarrotSoupRoast.svelte';
  import Puree from './MoroccanCarrotSoupPuree.svelte';
  import Finish from './MoroccanCarrotSoupFinish.svelte';
  let { step, progress }: { step: number; progress: number } = $props();
  const id=$props.id();
  const halves=[80,185], cuts=[-2,12,25,38,51,64,76];
</script>

{#snippet sliceOnion()}
  {@const time=10*part(progress,.04,.94)}
  {@const stroke=Math.min(9,Math.floor(time))}
  {@const f=time-stroke}
  {@const down=ease(f,.04,.55)-ease(f,.63,.85)}
  {@const site=(n:number)=>halves[Math.floor(n/5)]+cuts[n%5+1]}
  {@render board()}
  <defs><g id="{id}-half">{@render onionHalf()}</g></defs>
  {#each halves as x,h (x)}
    {@const count=Math.max(0,Math.min(5,Math.floor(time+.45)-h*5))}
    <g transform="translate({x} 135)">
      {#if count<5}
        <clipPath id="{id}-rest{h}"><rect x={cuts[count]} y="-52" width="82" height="62"/></clipPath>
        <use href="#{id}-half" clip-path="url(#{id}-rest{h})"/>
      {/if}
      {#each cuts.slice(1) as right,i (right)}
        {#if i<count || count===5}
          {@const contact=h*5+Math.min(i,4)+.55}
          {@const turn=ease(time,contact,contact+.38)}
          {@const mid=(cuts[i]+right)/2}
          {@const dx=(-15+3*i)*turn}
          <g transform="translate({dx} 0)">
            {#if turn<1}
              <clipPath id="{id}-cut{h}-{i}"><rect x={cuts[i]} y="-52" width={right-cuts[i]} height="62"/></clipPath>
              <use href="#{id}-half" clip-path="url(#{id}-cut{h}-{i})" opacity={1-turn}/>
            {/if}
            <g transform="translate({mid} {-8+(i%2?10:-7)*turn}) rotate({-59+8*(i%3)}) scale({.88+.34*Math.sin(mid*Math.PI/76)})" opacity={turn}>
              {@render onion(i,0,0)}
            </g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if progress<1}<g opacity={1-ease(progress,.94,1)}><ChefKnife transform="translate({mix(site(stroke),site(Math.min(9,stroke+1)),ease(f,.85,1))} {84+54*down}) rotate(-98) scale(.54) translate(48 22)"/></g>{/if}
{/snippet}

<g stroke="#503b2e" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<KitchenOven setting="180°C" heat={ease(progress,.04,.94)}/>
  {:else if step === 2}<Carrots {progress}/>
  {:else if step === 3}{@render sliceOnion()}
  {:else if step >= 4 && step <= 7}<Roast {step} {progress}/>
  {:else if step === 8 || step === 9}<Puree {step} {progress}/>
  {:else if step >= 10 && step <= 14}<Finish {step} {progress}/>{/if}
</g>
