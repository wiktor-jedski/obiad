<svelte:options namespace="svg" />

<script lang="ts">
  import Porcini from './PierogiWithSauerkrautAndMushroomsWater.svelte';
  import KrautWater from './LazankiWithSauerkrautAndSausageWater.svelte';
  import Shoulder from './BlackBeanMeatStewFeijoadaPrep.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { kraut } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import Prep from './BigosPrep.svelte';
  import Pots from './BigosPots.svelte';
  import Hob from './BigosHob.svelte';
  import Finish from './BigosFinish.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
</script>

<g stroke="#493b2c" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1 || step===2}<Pots {step} {progress} />
  {:else if step===3}<g transform="translate(9 13) scale(.94)"><Porcini step={4} {progress} /></g>
  {:else if step===4 || step===6 || step===8 || step===14 || step===15 || step===18}<Prep {step} {progress} />
  {:else if step===5}
    {#if progress<.59}<KrautWater step={1} progress={part(progress,.19,.59)} />
      {#if progress<.19}
        {@const dip=ease(progress,0,.065)}
        {@const lift=ease(progress,.078,.18)}
        <g transform="translate({mix(109,145,dip)-24*lift} {mix(71,104,dip)-126*lift}) rotate(-7) scale(.83)">{@render spoon()}
          {#if progress>.065}<g transform="scale(.7)" opacity={ease(progress,.065,.08)}>{@render kraut(0,false)}</g>{/if}
        </g>
      {/if}
    {:else}<KrautWater step={2} progress={part(progress,.59,1)} />{/if}
  {:else if step===7 || step===9 || step===10 || step===11}<Pots {step} {progress} />
  {:else if step===12}<Shoulder step={5} {progress} />
  {:else if step===13 || step===16 || step===17 || (step>=19 && step<=21)}<Hob {step} {progress} />
  {:else if step>=22 && step<=24}<Finish {step} {progress} />{/if}
</g>
