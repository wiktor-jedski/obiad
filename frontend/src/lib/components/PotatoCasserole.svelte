<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import PierogiFilling from './PierogiFilling.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { steam } from './PierogiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cavity, vessel, surface, flakes, portionSide } from './PotatoCasseroleDish.svelte';
  import Prep from './PotatoCasserolePrep.svelte';
  import Assembly from './PotatoCasseroleAssembly.svelte';
  import Cream from './PotatoCasseroleCream.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
</script>

{#snippet ovenBake()}
  {@const inside = ease(p,.04,.29)-ease(p,.88,1)}
  {@const door = 1-ease(p,.29,.43)+ease(p,.77,.88)}
  {@const golden = ease(p,.45,.78)}
  <KitchenOven heat={1} {door} setting="180°C" timing="~60 min">
    <g transform="translate({mix(149,160,inside)} {mix(149,104,inside)}) scale({mix(.96,.75,inside)} {mix(.79,.42,inside)})">
      {@render vessel()}{@render surface(1,golden)}{@render flakes(golden)}
    </g>
  </KitchenOven>
{/snippet}

{#snippet restAndServe()}
  {@const elapsed = part(p,.045,.41)}
  {@const arrange = ease(p,.405,.57)}
  {@const approach = ease(p,.445,.495)}
  {@const cutFar = ease(p,.495,.603)}
  {@const cutNear = ease(p,.603,.711)}
  {@const insert = ease(p,.711,.77)}
  {@const move = ease(p,.77,.925)}
  {@const air = Math.sin(Math.PI*move)}
  {@const retreat = ease(p,.925,1)}
  {@const dx = mix(151,103,arrange)}
  {@const dy = mix(119,88,arrange)}
  {@const size = mix(1.05,.82,arrange)}
  {@const px = mix(dx,167,move)}
  {@const py = mix(dy,133,move)-36*air}
  {@const ps = mix(size,.96,move)}
  {@const tipX = mix(88.8*(1-cutFar)+43.5*cutNear,33,insert)}
  {@const tipY = mix(-10.8+9.8*cutFar+29.4*cutNear,19,insert)}
  <defs>
    <g id="{id}-top">{@render surface(1,1)}{@render flakes(1)}</g>
    <clipPath id="{id}-piece"><path d={cavity} /></clipPath>
    <mask id="{id}-remainder" x="-104" y="-42" width="208" height="84" maskUnits="userSpaceOnUse">
      <rect x="-104" y="-42" width="208" height="84" fill="white" stroke="none" />
      <path d={cavity} fill="black" stroke="none" />
    </mask>
  </defs>
  <g transform="translate({dx} {dy}) scale({size})">
    <g transform="translate(0 41)" stroke="#987551" stroke-linecap="round">
      <path d="M-85 0 Q0 -13 85 0 M-79 7 Q0 -6 79 7" fill="none" stroke-width="6" />
    </g>
    {@render vessel()}
    {#if move===0}
      <use href="#{id}-top" />
      {#if cutFar>0}<path d="M88.8 -10.8 L0 -1" fill="none" stroke="#996939" stroke-width="1.8" pathLength="1" stroke-dasharray="{cutFar} 2" />{/if}
      {#if cutNear>0}<path d="M0 -1 L43.5 28.4" fill="none" stroke="#996939" stroke-width="1.8" pathLength="1" stroke-dasharray="{cutNear} 2" />{/if}
    {:else}
      <use href="#{id}-top" mask="url(#{id}-remainder)" />
      <g clip-path="url(#{id}-piece)">
        <path d="M0 -1 L90 -11 l1 9 L0 9Z" fill="#ebcd91" stroke="#ab8a60" stroke-width="1.3" />
        <path d="M3 3 Q25 -.5 40 -1 M47 -3 l17 -2 17 -1" stroke="#fff0c8" stroke-width="2.3" fill="none" />
        <path d="M20 17 Q32 17 48 10 Q68 4 86 5 Q74 20 52 25 Q39 30 29 24Z" fill="#f1dbab" stroke="#d4b784" stroke-width="1.1" />
        <path d="M41 19 q14 -1 31 -10" stroke="#fff0cb" stroke-width="2" fill="none" />
      </g>
    {/if}
    <g transform="translate(-13 -17)">{@render steam(p,1-.6*elapsed)}</g>
  </g>
  {#if arrange>0}<g transform="translate({mix(230,218,arrange)} {mix(168,157,arrange)}) scale(.98 .88)" opacity={arrange}>{@render plate()}</g>{/if}
  {#if p<.58}<g transform="translate(207 0) scale(.93)" opacity={1-ease(p,.42,.58)}>{@render timer('10–15 min',elapsed)}</g>{/if}
  {#if approach>0 && retreat<1}
    <g transform="translate({px} {py}) scale({ps}) translate({tipX+8*(1-approach)+28*retreat} {tipY-19*(1-approach)-18*retreat}) rotate({mix(24+30*cutNear,-10+7*air,insert)}) scale({mix(.78,.98,insert)} {mix(.48,.98,insert)}) translate(23 -5)" opacity={approach*(1-retreat)}>{@render spatula()}</g>
  {/if}
  {#if move>0}
    <g transform="translate({px} {py}) scale({ps})">
      {@render portionSide()}
      <g clip-path="url(#{id}-piece)"><use href="#{id}-top" /></g>
      <g transform="translate(49 3) scale(.71)">{@render steam(p,.48)}</g>
    </g>
  {/if}
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <KitchenOven heat={ease(p,.13,.86)} setting="180°C" />
  {:else if step===2}
    <PierogiFilling step={1} progress={p} />
  {:else if step>=3 && step<=5}
    <Prep {step} progress={p} />
  {:else if step===6}
    <GarlicPress step={8} progress={p} />
  {:else if (step>=7 && step<=9) || step===11 || step===12}
    <Assembly {step} progress={p} />
  {:else if step===10}
    <Cream progress={p} />
  {:else if step===13}
    {@render ovenBake()}
  {:else if step===14}
    {@render restAndServe()}
  {/if}
</g>
