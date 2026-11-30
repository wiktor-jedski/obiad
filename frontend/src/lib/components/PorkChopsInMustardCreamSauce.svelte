<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './PorkChopsInMustardCreamSaucePrep.svelte';
  import Sauce from './PorkChopsInMustardCreamSauceBaking.svelte';
  import Cabbage from './PorkChopsInMustardCreamSauceCabbage.svelte';
  import Potatoes from './PorkChopsInMustardCreamSaucePotatoes.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { chop, onions, casserole, glaze, bakedSauce, cabbageMash } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';

  let {step, progress}: {step: number; progress: number} = $props();
  const id=$props.id();
</script>

{#snippet serve(t: number)}
  {@const lift=ease(t,.06,.29)}
  {@const spatulaOut=ease(t,.29,.39)}
  {@const scoop=ease(t,.36,.44)}
  {@const potatoes=ease(t,.43,.65)}
  {@const spoonOut=ease(t,.65,.73)}
  {@const dip=ease(t,.67,.73)}
  {@const ladle=ease(t,.73,.85)}
  {@const tip=ease(t,.84,.9)}
  {@const drain=ease(t,.86,.93)}
  {@const away=ease(t,.94,1)}
  {@const clear=ease(t,.94,1)}
  {@const x=mix(127.1,126,lift)}
  {@const y=mix(70.6,146,lift)-21*Math.sin(Math.PI*lift)}
  {@const mx=mix(241,209,potatoes)}
  {@const my=mix(62,144,potatoes)-15*Math.sin(Math.PI*potatoes)}
  {@const lx=mix(123,135,ladle)+20*away}
  {@const ly=mix(70,94,ladle)-16*(1-dip)-18*Math.sin(Math.PI*ladle)-23*away}
  <g transform="translate(93 {64-55*clear}) scale(.55) translate(-160 -123)" opacity={1-clear}>{@render casserole(id,1,1,5)}</g>
  <g transform="translate(241 {64-55*clear}) scale(.64 .61)" opacity={1-clear}>
    {@render bowl()}<g transform="scale({1.55-.42*scoop} {.95-.34*scoop})">{@render cabbageMash(1)}</g>
  </g>
  <g transform="translate(161 148) scale(1.75 1.65)">{@render plate()}</g>
  {#if drain>0}
    <g transform="translate({mix(135,123,drain)} 148) scale({drain})"><path d="M-48 1 Q-53 -6 -37 -10 Q-22 -13 -14 -9 Q7 -14 27 -8 Q46 -5 48 3 Q42 12 23 10 Q7 15 -12 11 Q-38 13 -48 1Z" fill={bakedSauce} stroke="#bb9d69" stroke-width="1.2" /></g>
  {/if}
  {#if spatulaOut<1}
    <g transform="translate({x+6+34*spatulaOut} {y+1+2*spatulaOut}) scale({mix(.49,.85,lift)})" opacity={ease(t,0,.045)-spatulaOut}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) scale({mix(.4235,1.14,lift)} {mix(.3355,1.02,lift)})">
    {@render chop(1,1)}{@render glaze(1)}<g opacity=".55">{@render onions(5,1)}</g>
    <path d="M3 -6 q8 -4 15 -1 l10 2 q-5 5 -10 3 q-5 -2 -6 3 q-3 3 -5 -1Z" fill={bakedSauce} stroke="none" opacity={drain} />
  </g>
  {#if t>.33 && spoonOut<1}
    <g transform="translate({mx+5+28*spoonOut} {my+2-21*(1-scoop)-18*spoonOut}) scale(.91)" opacity={ease(t,.33,.37)-spoonOut}>{@render spoon()}</g>
  {/if}
  {#if scoop>0}<g transform="translate({mx} {my}) scale({mix(.52,.92,potatoes)*scoop} {mix(.53,1.02,potatoes)*scoop})">{@render cabbageMash(1)}</g>{/if}
  {#if t>.65 && away<1}
    <g transform="translate({lx} {ly}) rotate({41*tip}) scale(.85)" opacity={ease(t,.65,.69)-away}><KitchenLadle full={dip*(1-drain)} liquid={bakedSauce} /></g>
  {/if}
  {#if t>.86 && t<.95}
    {@const front=part(t,.86,.89)}
    {@const tail=part(t,.922,.95)}
    <path d="M135 94 Q140 109 137 142" fill="none" stroke={bakedSauce} stroke-width="4.8" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} />
  {/if}
{/snippet}

<g stroke="#493c30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=6}<Prep {step} {progress} />
  {:else if step>=7 && step<=11}<Sauce {step} {progress} />
  {:else if (step>=12 && step<=14) || (step>=21 && step<=23)}<Potatoes {step} {progress} />
  {:else if step>=15 && step<=20}<Cabbage {step} {progress} />
  {:else if step===24}{@render serve(progress)}{/if}
</g>
