<svelte:options namespace="svg" />
<script lang="ts">
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { filmSheet } from './BeefWellingtonFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { portion, places, closed, tin } from './JamaicanBeefPattiesFood.svelte';
  import KitchenOven from './KitchenOven.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const portions=$derived(step===5);
  const wrap=$derived(portions?ease(p,.025,.40):0);
  const lift=$derived(ease(p,portions?.43:.055,portions?.77:.52));
  const close=$derived(ease(p,portions?.76:.52,portions?.91:.71));
  const pan=$derived(portions?0:ease(p,.53,.88));
</script>
<defs>
  <g id="{id}-fridge">{@render fridge()}</g>
  <clipPath id="{id}-cabinet"><rect x="155" y="10" width="125" height="175"/></clipPath>
  <clipPath id="{id}-door"><rect x="280" y="49" width="40" height="143"/></clipPath>
</defs>
<g transform="translate({-98*pan} {25*pan}) scale({1-.30*pan})">
  <use href="#{id}-fridge" clip-path="url(#{id}-cabinet)"/>
  {#if close<.25}<g transform="translate(280 0) scale({1-close*4} 1) translate(-280 0)"><use href="#{id}-fridge" clip-path="url(#{id}-door)"/></g>{/if}
  <g transform="translate({mix(95,218,lift)} {mix(140,126,lift)-20*Math.sin(lift*Math.PI)}) scale({mix(.78,.385,lift)} {mix(.79,.34,lift)}) translate(-160 -112)">
    {@render tin(!portions)}
    {#each places as s (s.i)}<g transform="translate({s.x} {s.y}) scale({portions?.83:.28} {portions?.83:.39})">{#if portions}{@render portion()}{:else}{@render closed()}{/if}</g>{/each}
    {#if wrap>0}<g transform="translate(158 {111-53*(1-wrap)}) scale({1.17+.07*wrap} {.91-.13*wrap})" opacity={Math.min(1,wrap*5)*.81}>{@render filmSheet()}</g>
      <path d="M55 79 Q67 73 79 77 L250 77 Q258 79 258 85 L277 140 Q277 148 267 149 L43 149 Q35 148 39 139Z" fill="#d5e7e4" fill-opacity=".12" stroke="#9db7ba" stroke-width="2.2" opacity={ease(wrap,.76,1)}/>
    {/if}
  </g>
  {#if close>.25}<g transform="translate(278 0) scale({(close-.25)/.75} 1)"><rect x="-119" y="60" width="120" height="115" rx="4" fill="#d5ded2"/><rect x="-109" y="68" width="25" height="4" rx="2" fill="#778d8d" stroke-width="1"/></g>{/if}
</g>
{#if portions && p>.84}<g opacity={ease(p,.84,.93)}>{@render clock(77,99,'30 min',part(p,.87,.99))}</g>
{:else if !portions && p>.82}<g class="preheat" transform="translate(67 33) scale(.89)" opacity={ease(p,.82,.96)}><KitchenOven setting="175°C" heat={ease(p,.82,.98)}/></g>{/if}

<style>
  .preheat :global(text) { font-size: 16px; }
</style>
