<svelte:options namespace="svg" />
<script lang="ts">
  import Jointing from './BrownStewChickenPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import RicePrep from './BeefMandiRicePrep.svelte';
  import RicePot from './BeefMandiRicePot.svelte';
  import Prep from './ChickenMandiPrep.svelte';
  import Aromatics from './ChickenMandiAromatics.svelte';
  import Hob from './ChickenMandiHob.svelte';
  import Smoke from './ChickenMandiSmoke.svelte';
  import Serve from './ChickenMandiServe.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { definitions, minutes } from './ChickenMandiFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
  const drained=.48; // Bowl withdrawn; the loaded sieve is still over the drain.
</script>

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if [1,2,9,10,11,16,17,18,19,20,21].includes(step)}{@render definitions(id)}{/if}
  {#if step===1}
    <Jointing step={2} {progress} {id}/>
    <!-- A poultry-marked red edge distinguishes this board from the clean allium board. -->
    <g transform="translate(-5 -55) scale(1.03 1.44)">
      <path d="M37 169 H284 Q292 169 295 164 Q294 173 285 175 H36 Q28 175 27 166 Q29 169 37 169Z" fill="#af4d42" stroke="#79423b" stroke-width="1"/>
      <path d="M34 140 H63 L59 166 H37 Q28 166 29 159Z" fill="#af4d42" stroke="#79423b" stroke-width="1"/>
      <path d="M50 150 Q54 146 56 149 Q59 152 54 155 Q52 156 50 155 L45 158 Q44 161 42 160 Q40 159 42 157 Q40 155 42 154 Q44 153 45 155 L49 152Z" fill="#ffe2c4" stroke="none"/>
    </g>
  {:else if step===2 || step===5}
    <Prep {step} {progress} {id}/>
  {:else if step===3}
    <RicePrep step={11} progress={part(progress,0,.79)}/>
    {#if progress>.76}<g opacity={ease(progress,.76,.82)}>{@render minutes(235,50,'20–30 min',part(progress,.80,.98),.88)}</g>{/if}
  {:else if step===4}
    <OnionPrep action="dice" {progress}/>
  {:else if step>=6 && step<=8}
    <Aromatics {step} {progress}/>
  {:else if (step>=9 && step<=12) || step===16}
    <Hob {step} {progress} {id}/>
  {:else if step===13}
    <RicePrep step={15} progress={drained*progress}/>
  {:else if step===14}
    {@const zoom=ease(progress,.62,.85)}
    {@const hot=ease(progress,.70,.96)}
    {@const k=mix(.60,1,zoom)}
    <g transform="translate({mix(225,160,zoom)} {mix(126,93,zoom)}) scale({k/.60}) translate(-225 -126)">
      <g transform="translate(225 126) scale(.60) translate(-160 -93)">{@render burner(160,180,.21+.79*hot)}</g>
      <mask id="{id}-rice-camera" maskUnits="userSpaceOnUse" x="0" y="0" width="320" height="200">
        <rect width="320" height="200" fill="white" stroke="none"/>
        <rect x="14" y="150" width="140" height="30" fill="black" stroke="none" opacity={zoom}/>
      </mask>
      <g mask="url(#{id}-rice-camera)"><RicePrep step={15} progress={drained+(1-drained)*part(progress,0,.65)}/></g>
      {#if hot>0}<g transform="translate(225 126) scale(.60) translate(-160 -93)">
        {@render bubbles(progress,160,93,85,18,hot)}
        <g opacity={hot} fill="none" stroke="#ffe2a6" stroke-width="2.1">
          {#each [91,118,144,167,196,225] as x,i (x)}
            {@const pulse=(progress*8+.18*i)%1}
            <ellipse cx={x} cy={93+((i*7)%17)-6} rx={2+pulse*5.1} ry={1+pulse*2.7} opacity={1-pulse}/>
          {/each}
        </g><g opacity={hot}>{@render steam(133,74,progress)}{@render steam(189,73,progress+.32)}</g>
      </g>{/if}
    </g>
  {:else if step===15}
    <RicePot step={17} {progress}/>
  {:else if step>=17 && step<=20}
    <Smoke {step} {progress} {id}/>
  {:else if step===21}
    <Serve {progress} {id}/>
  {/if}
</g>
