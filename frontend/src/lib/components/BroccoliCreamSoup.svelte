<svelte:options namespace="svg" />

<script lang="ts">
  import BroccoliPrep from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import StalkPrep from './BroccoliCreamSoupPrep.svelte';
  import Pot from './BroccoliCreamSoupPot.svelte';
  import Serve from './BroccoliCreamSoupServe.svelte';
  import { ease } from './ZucchiniKitchen.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const join = 102+39*ease(progress,.12,.67)}
    <path d="M56 83 V54 Q56 18 84 21 L{join} 23 V32 L84 29 Q65 27 65 54 V83Z" fill="#91a8aa" />
    <BroccoliPrep step={1} {progress} />
  {:else if step>=2 && step<=4}
    <StalkPrep {step} {progress} />
  {:else if step===5 || step===6}
    <g transform={step===5?'translate(-14 0)':undefined}>
      <OnionPrep action={step===5?'peel':'dice'} {progress} />
    </g>
  {:else if step>=7 && step<=13}
    <Pot {step} {progress} />
  {:else if step===14 || step===15}
    <Serve {step} {progress} />
  {/if}
</g>
