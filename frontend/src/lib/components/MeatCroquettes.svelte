<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './MeatCroquettesPrep.svelte';
  import Stock from './MeatCroquettesStock.svelte';
  import Filling from './MeatCroquettesFilling.svelte';
  import Crepes from './MeatCroquettesCrepes.svelte';
  import Coating from './MushroomCroquettes.svelte';
  import Wrap from './CabbageCroquetteWrap.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { grain, mince } from './MeatCroquettesFood.svelte';
  import { roll } from './MushroomCroquetteFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet skin()}
  <g transform="scale(.94 1.77)"><ThinPancake brown={.75}/></g>
  {#if step===30 && progress<.35}<g clip-path="url(#{id}-flaps)"><g transform="translate(0 21)">{@render spreadMeat()}</g></g>{/if}
{/snippet}
{#snippet spreadMeat()}<g transform="translate(0 -17) scale(1.13 1.85)">{@render mince(1)}
  {#each grain.slice(0,14) as g (g.i)}<circle cx={g.x*50} cy={g.y*11} r="1" fill="#4d4234" stroke="none"/>{/each}
</g>{/snippet}
{#snippet filling()}
  <g clip-path={step===30?`url(#${id}-middle)`:undefined}>{@render spreadMeat()}</g>
{/snippet}
{#snippet parcel()}{@render roll()}{/snippet}
<g stroke="#493d32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || (step>=5 && step<=8) || step===14 || step===15}
    <Prep {step} {progress}/>
  {:else if (step>=2 && step<=4) || (step>=9 && step<=13)}
    <Stock {step} {progress}/>
  {:else if (step>=16 && step<=19) || step===28}
    <Filling {step} {progress}/>
  {:else if (step>=20 && step<=27) || step===31}
    <Crepes {step} {progress}/>
  {:else if step===29}
    {@const lower=ease(progress,.04,.32)}
    {@const release=ease(progress,.28,.40)}
    {@const smooth=ease(progress,.42,.90)}
    {@const out=ease(progress,.39,.53)}
    {@render board()}
    <g transform="translate(160 115)">{@render skin()}
      {#if release>0}<g transform="translate(0 {mix(2,21,smooth)}) scale({release*(.29+.71*smooth)} {.63+.37*smooth})">{@render filling()}</g>{/if}
      {#each [0,1,2] as i (i)}{@const stroke=part(progress,.44+i*.12,.61+i*.12)}{#if stroke>0 && stroke<1}<path d="M{-17+i*7} {-8+i*7} q12 -4 {12+12*stroke} 1" stroke="#d7b084" stroke-width="2.4" fill="none" opacity={Math.sin(Math.PI*stroke)}/>{/if}{/each}
    </g>
    {#if out<1}<g transform="translate({mix(94,159,lower)+56*out} {mix(55,117,lower)-39*out}) rotate({-17*lower}) scale(.85)" opacity={1-out}>{@render spoon()}
      {#if release<1}<g transform="translate(0 -3) scale({.32*(1-release)} {.5*(1-release)})">{@render mince(1)}</g>{/if}
    </g>{/if}
  {:else if step===30}
    {@const folds=part(progress,0,.49)}
    <clipPath id="{id}-middle"><rect x="-38" y="-62" width="76" height="124"/></clipPath>
    <clipPath id="{id}-flaps">
      {#if ease(folds,.06,.52)<.5}<rect x="-94" y="-62" width="56" height="124"/>{/if}
      {#if ease(folds,.45,.94)<.5}<rect x="38" y="-62" width="56" height="124"/>{/if}
    </clipPath>
    <Wrap stage={progress<.49?2:3} progress={progress<.49?part(progress,0,.49):part(progress,.49,1)} {skin} {filling} {parcel}/>
  {:else if step>=32 && step<=34}
    <Coating step={step-13} {progress}/>
  {:else if step===35}
    {@const serve=ease(progress,.04,.61)}
    {@const retreat=ease(progress,.60,.77)}
    {@const cup=ease(progress,.60,.96)}
    <g transform="translate(144 133) scale(1.19 1.26)">{@render plate()}</g>
    <g transform="translate(129 116) rotate(-13) scale(.96)">{@render roll(1,1,1)}</g>
    <g transform="translate({mix(197,156,serve)} {mix(66,136,serve)-15*Math.sin(Math.PI*serve)}) rotate({mix(5,-13,serve)}) scale(.96)">{@render roll(1,1,1)}</g>
    {#if retreat<1}<g transform="translate({mix(205,164,serve)+62*retreat} {mix(63,132,serve)-15*Math.sin(Math.PI*serve)-39*retreat}) scale(.72)" opacity={1-retreat}>{@render tongs(retreat)}</g>{/if}
    <g transform="translate({mix(360,251,cup)} {mix(103,95,cup)})">
      <ellipse cx="0" cy="21" rx="33" ry="8" fill="#cbd8d0" stroke="#819a96"/>
      <path d="M20 -11 Q42 -18 36 -1 Q32 9 20 9 L21 3 Q29 4 31 -4 Q32 -8 23 -6Z" fill="#e2e8d9" stroke="#829490"/>
      <path d="M-23 -14 L-20 9 Q-17 20 0 20 Q17 20 20 8 L23 -14Z" fill="#e1e9dd" stroke="#81948e"/>
      <ellipse cy="-14" rx="23" ry="6.5" fill="#faf8e6" stroke="#91a39a"/><ellipse cy="-13.6" rx="20.1" ry="4.7" fill="#9c2940" stroke="#781e36" stroke-width=".9"/>
      <path d="M-14 -14 q6 -3 13 -2 M-17 -3 q1 10 5 13" stroke="#f3dfc5" fill="none" stroke-width="1.7"/>
      <g transform="translate(0 -20) scale(.66)">{@render steam(progress,.8)}</g>
    </g>
    <g transform="translate(128 99) scale(.76)">{@render steam(progress,.7)}</g>
  {/if}
</g>
