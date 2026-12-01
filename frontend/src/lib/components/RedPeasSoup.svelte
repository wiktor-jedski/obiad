<svelte:options namespace="svg" />
<script lang="ts">
  import Beans from './RedPeasSoupBeans.svelte';
  import Prep from './RedPeasSoupPrep.svelte';
  import Hob from './RedPeasSoupHob.svelte';
  import Dough from './RedPeasSoupDough.svelte';
  import Serve from './RedPeasSoupServe.svelte';
  import Storage, { fridge } from './BreadOmeletteLeftovers.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { finalSoup } from './RedPeasSoupFood.svelte';
  import { ease,mix } from './ZucchiniKitchen.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet tub(lid:number)}
  <!-- Keep the shared shallow tub and snap-on lid in the camera window, not the other recipe's storage times. -->
  <svg x="-57" y="-49" width="114" height="80" viewBox="18 108 114 80" overflow="hidden">
    <Storage step={6} progress={.245*lid}>
      {#snippet leftovers()}<g transform="scale(.55 .70)">{@render finalSoup(1)}</g>{/snippet}
    </Storage>
  </svg>
{/snippet}
{#snippet leftovers()}
  {@const cold=ease(progress,.16,.53)}
  {@const frozen=ease(progress,.51,.89)}
  {@const close=ease(progress,.88,.99)}
  {@const fridgeClose=ease(progress,.54,.75)}
  <clipPath id="{id}-cabinet"><path d="M0 0H320V58H277V185H320V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <rect x="160" y="17" width="117" height="40" rx="4" fill="#d5e8e4" stroke="#8aa4a7"/>
  <path d="M163 18l7 6h97l7 -6m-104 6v26l-7 6h111l-7 -6V24Z" fill="#b2cfce" stroke="#9db9b9" stroke-width="1.3"/>
  <g transform="translate(248 33)">{@render snowflake()}</g>
  <g transform="translate({mix(75,215,cold)} {mix(157,124,cold)-13*Math.sin(Math.PI*cold)}) scale({mix(1,.61,cold)})">{@render tub(ease(progress,.02,.17))}</g>
  <g transform="translate({mix(57,213,frozen)} {mix(91,41,frozen)-14*Math.sin(Math.PI*frozen)}) scale({mix(.78,.48,frozen)})">{@render tub(ease(progress,.32,.49))}</g>
  <g transform="matrix({mix(.29,-1,fridgeClose)} {mix(.10,0,fridgeClose)} 0 1 276 60)">
    <rect width="115" height="112" rx="4" fill="#bedbd6" fill-opacity=".29" stroke="#879e9c" stroke-width="3"/>
    <rect x="4" y="4" width="107" height="104" rx="3" fill="none" stroke="#d7e6df" stroke-width="5"/>
    <path d="m18 27 12 -14m-8 22 17 -20" stroke="#eaf3e9" stroke-width="2.4"/>
    <path d="M104 21v23" stroke="#748c8b" stroke-width="5"/>
  </g>
  <g transform="matrix({mix(.25,-1,close)} {mix(.14,0,close)} 0 1 277 16)">
    <rect x="0" y="0" width="117" height="41" rx="5" fill="#b9cecc" stroke="#788f8e"/>
    <path d="M79 30h25" stroke="#819696" stroke-width="3"/>
  </g>
  <g transform="translate(248 35)" opacity={close}>{@render snowflake()}</g>
{/snippet}

<g fill="none" stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Beans {step} {progress}/>
  {:else if (step>=4 && step<=7) || step===13}<Prep {step} {progress}/>
  {:else if (step>=8 && step<=12) || step===14 || step===18 || step===19}<Hob {step} {progress}/>
  {:else if step>=15 && step<=17}<Dough {step} {progress}/>
  {:else if step===20}<Serve {progress}/>
  {:else if step===21}{@render leftovers()}{/if}
</g>
