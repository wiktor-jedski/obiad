<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate, sheet } from './PierogiFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { beans, bakingBean, paper, weights, tart, tin, tinFront, shell, piercings } from './FlamicheFood.svelte';
  import KitchenOven from './KitchenOven.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#if step===7}
  {@const lower=ease(p,.08,.56)}
  {@const fit=ease(p,.45,.91)}
  <g transform="translate(160 118)">
    {@render tin()}
    {#if fit<1}<g transform="translate(0 {-57*(1-lower)-3}) scale({1-.14*fit} {1-.12*fit}) translate(-160 -120)" opacity={1-fit}>{@render sheet()}</g>{/if}
    {#if fit>0}<g transform="translate(0 {-6*(1-fit)}) scale({1+.09*(1-fit)} {1+.10*(1-fit)})" opacity={fit}>{@render shell(0,0,0)}</g>{/if}
    {@render tinFront()}
  </g>
{:else if step===8}
  {@const n=piercings.length}
  {@const beat=part(p,.035,.94)*n}
  {@const i=Math.min(n-1,Math.floor(beat))}
  {@const f=beat-i}
  {@const down=ease(f,.04,.47)-ease(f,.55,.80)}
  {@const a=piercings[i]}
  {@const b=piercings[Math.min(n-1,i+1)]}
  {@const travel=ease(f,.79,1)}
  <g transform="translate(160 118)">
    {@render tart(0,0,i+Number(f>=.47))}
    {#if p<.98}<g transform="translate({mix(a[0],b[0],travel)} {mix(a[1],b[1],travel)-25*(1-down)-22*ease(p,.94,.98)}) rotate(-16) scale(.77)" opacity={1-ease(p,.94,.98)}>{@render fork()}</g>{/if}
  </g>
{:else if step===9}
  {@const push=ease(p,.06,.52)}
  {@const close=ease(p,.54,.73)}
  <defs>
    <g id="{id}-fridge">{@render fridge()}</g>
    <clipPath id="{id}-body"><rect width="280" height="196" /></clipPath>
    <clipPath id="{id}-door"><rect x="280" y="58" width="36" height="133" /></clipPath>
  </defs>
  <g clip-path="url(#{id}-body)"><use href="#{id}-fridge" /></g>
  {#if close<.25}<g transform="translate(280 0) scale({1-4*close} 1) translate(-280 0)" clip-path="url(#{id}-door)"><use href="#{id}-fridge" /></g>{/if}
  <g transform="translate({mix(94,217,push)} {mix(132,118,push)-19*Math.sin(Math.PI*push)}) scale({mix(.86,.43,push)})">{@render tart(0,0)}</g>
  {#if close>.25}<g transform="translate(278 0) scale({(close-.25)/.75} 1)"><rect x="-119" y="60" width="120" height="115" rx="4" fill="#d5ded2" /><rect x="-109" y="68" width="25" height="4" rx="2" fill="#778d8d" stroke-width="1" /></g>{/if}
  {#if close>0}<g opacity={Math.min(1,2*close)}>{@render clock(91,104,'20 min',part(p,.72,.96))}</g>{/if}
{:else if step===16}
  {@const lower=ease(p,.04,.40)}
  {@const pour=part(p,.44,.94)}
  {@const cupIn=ease(p,.35,.47)}
  {@const cupOut=ease(p,.84,.97)}
  <g transform="translate(155 127)">
    {@render tart(0,0)}
    <g transform="translate({-12*(1-lower)} {-65*(1-lower)}) scale({.89+.19*(1-lower)} {.88-.33*(1-lower)}) rotate({-4*(1-lower)})">{@render paper()}</g>
  </g>
  {#if cupIn>0 && cupOut<1}
    <g transform="translate({244+71*(1-cupIn)+61*cupOut} {54-13*cupOut}) rotate({-32*ease(pour,.03,.24)}) scale(.54)" opacity={cupIn*(1-cupOut)}>
      {@render bowl()}
      {#each beans as s (s.i)}
        {#if pour<.07+.009*s.i}<g transform="translate({52*s.x} {9*s.y-3}) rotate({s.angle})">{@render bakingBean(s.i)}</g>{/if}
      {/each}
    </g>
  {/if}
  {#each beans as s (s.i)}
    {@const at=.07+.009*s.i}
    {@const drop=part(pour,at,at+.28)}
    {#if pour>=at}<g transform="translate({mix(215,155+67.64*s.x,drop)} {mix(71,124.36+17.6*s.y,drop*drop)-7*Math.sin(Math.PI*drop)}) rotate({s.angle-80*(1-drop)}) scale({.59+.30*drop})">{@render bakingBean(s.i)}</g>{/if}
  {/each}
{:else if step===18}
  {@const unload=ease(p,.15,.39)}
  {@const lift=ease(p,.44,.68)}
  {@const away=ease(p,.65,.95)}
  {#if unload<1}<g opacity={1-unload}><KitchenOven heat={1} door={1} setting="200°C" timing="15–20 min">
    {#if unload===0}<g transform="translate(160 96) scale(.61)">{@render tart(.56,0)}<g transform="scale(.89 .88)">{@render paper()}{@render weights()}</g></g>{/if}
  </KitchenOven></g>{/if}
  {#if away>0}<g transform="translate(60 78) scale(.84 .94)" opacity={away}>{@render plate()}</g>{/if}
  {#if unload>0}<g transform="translate({160+35*away} {mix(96,123,unload)+7*away}) scale({mix(.61,1,unload)-.08*away})">
    {@render tart(.56,0)}
    <g transform="translate({-147*away} {-67*lift+7*away}) rotate({-4*away}) scale({.89*(1-.44*away)} {.88*(1-.44*away)})">
      {@render paper()}{@render weights()}
    </g>
  </g>{/if}
{/if}
