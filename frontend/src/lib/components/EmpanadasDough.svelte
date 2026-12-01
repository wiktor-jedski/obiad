<svelte:options namespace="svg" />

<script lang="ts">
  import PierogiDough, { dough, roller } from './PierogiDough.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate, flour, sheet } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { filmSheet, filmWrap } from './BeefWellingtonFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const crumbs = sites(66);
  const pats = [-33, 2, 33];
  const sand = ['#e7c984','#fae6ac','#d9ba80','#f3dea0'];
</script>

{#snippet crumb(i: number)}
  <path d="m-3 -.5 1 -2.1 2.4 -.8 2.3 1.5 .4 2.3 -2 1.1 -3.2 -.3Z" fill={sand[i%4]} stroke="#bca272" stroke-width=".65" />
{/snippet}

{#snippet bed(t: number, gather = 0)}
  <g transform="translate(160 123) scale({1-.49*gather} {1-.30*gather})" opacity={1-gather}>
    <path d="M-58 5 Q-54 -3 -46 -4 Q-39 -11 -31 -10 Q-20 -17 -14 -15 Q-4 -21 5 -19 Q20 -17 22 -13 Q36 -15 45 -6 Q56 -5 61 4 Q54 13 27 13 Q-22 19 -58 5Z" fill="#ecd59f" stroke="#c5ac80" opacity={t} />
    {#each crumbs as s (s.i)}
      {@const appear=ease(t,.66*(1+s.x)/2,.30+.66*(1+s.x)/2)}
      <g transform="translate({57*s.x} {13*s.y-5*(1-Math.abs(s.x))}) rotate({s.angle}) scale({.72+(s.i%4)*.13})" opacity={appear}>{@render crumb(s.i)}</g>
    {/each}
  </g>
{/snippet}

{#if step === 2}
  <!-- The pats are lifted with flour, rubbed flatter, then shed coarse crumbs back into the same bowl. -->
  <PierogiDough step={8} progress={1} />
  {@const leave=ease(p,.23,.39)}
  {#if leave<1}<g transform="translate({76-110*leave} {66-21*leave}) rotate({16*ease(p,0,.14)}) scale(.57)">{@render plate()}</g>{/if}
  {@render bed(ease(p,.31,.94))}
  {#each pats as dx,i (dx)}
    {@const drop=ease(p,.045+i*.048,.185+i*.048)}
    {@const rub=part(p,.29+i*.172,.58+i*.174)}
    {@const lift=ease(rub,0,.25)-ease(rub,.67,.95)}
    {@const crush=ease(rub,.26,.75)}
    {@const cx=mix(59+i*16,160+dx,drop)+8*Math.sin(18*rub)*lift}
    {@const cy=mix(61+i*2,121+(i%2)*2,drop*drop)-19*lift}
    {#if crush<1}<g transform="translate({cx} {cy}) rotate({i*13-16+20*Math.sin(18*rub)*lift}) scale({(.62+.42*crush)*(1-crush)} {(.66-.40*crush)*(1-crush)})">{@render butter()}</g>{/if}
    {#each [-9,-5,-1,3,7,10] as n,j (n)}
      {@const fall=ease(rub,.31+j*.045,.68+j*.056)}
      {#if rub>.31+j*.045}
        <g transform="translate({mix(cx+n*.21,160+dx+n,fall)} {mix(cy,125+(j%3)*3,fall*fall)}) rotate({n*6}) scale({.7+.23*fall})">{@render crumb(i+j)}</g>
      {/if}
    {/each}
  {/each}
{:else if step === 3}
  {@const vinegar=ease(p,.06,.17)}
  {@const hydrating=ease(p,.31,.77)}
  {@const gather=ease(p,.39,.93)}
  {@const stir=part(p,.27,.93)}
  {@const angle=stir*15}
  <g transform="translate(160 129)">{@render bowl()}</g>
  {@render bed(1,gather)}
  {#if hydrating>0}<ellipse cx="174" cy="122" rx={19*hydrating} ry={5*hydrating} fill="#aba98b" stroke="none" opacity={.55*(1-gather)} />{/if}
  {#if gather>0}<g transform="translate({160+3*Math.sin(angle)*(1-gather)} 125) scale({.91*Math.sqrt(gather)} {.78*Math.sqrt(gather)})">{@render dough(1-.8*gather,.22*Math.sin(angle)**2*(1-gather))}</g>{/if}
  {@render cupPour(part(p,.19,.82),184,122,'#a6ccd1',.84,59)}
  <!-- A separate spoonful of vinegar joins the measured water before it is tipped in. -->
  {#if p<.24}
    {@const out=ease(p,.155,.235)}
    <g transform="translate({207+45*out} {39-27*out}) rotate({-37*vinegar}) scale(.72)" opacity={1-out}>
      {@render spoon()}<ellipse rx={10*(1-vinegar)} ry={3.5*(1-vinegar)} transform="rotate(-20)" fill="#dec889" stroke="none" />
    </g>
    {#if p>.059 && p<.18}<path d="M200 44 Q198 52 202 65" fill="none" stroke="#dec889" stroke-width={3*(ease(p,.059,.084)-ease(p,.149,.18))} />{/if}
  {/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.09)-ease(stir,.9,1)}><WoodenSpoon x={149+30*Math.cos(angle)*(1-.4*gather)} y={124+7*Math.sin(angle)-6*gather} angle={-26+8*Math.cos(angle)} /></g>{/if}
{:else if step === 4}
  {@const wrap=ease(p,.035,.43)}
  {@const lift=ease(p,.45,.77)}
  {@const close=ease(p,.75,.91)}
  <defs>
    <g id="{id}-fridge">{@render fridge()}</g>
    <clipPath id="{id}-body"><rect width="280" height="196" /></clipPath>
    <clipPath id="{id}-door"><rect x="280" y="58" width="36" height="133" /></clipPath>
  </defs>
  <g clip-path="url(#{id}-body)"><use href="#{id}-fridge" /></g>
  {#if close<.25}<g transform="translate(280 0) scale({1-4*close} 1) translate(-280 0)" clip-path="url(#{id}-door)"><use href="#{id}-fridge" /></g>{/if}
  <g transform="translate({mix(83,218,lift)} {mix(142,127,lift)-16*Math.sin(Math.PI*lift)}) scale({mix(.94,.49,lift)})">
    {#if wrap<1}<g transform="translate(0 {8-7*wrap}) scale({.70-.22*wrap} {.67-.36*wrap})" opacity={1-ease(wrap,.6,1)}>{@render filmSheet()}</g>{/if}
    <g transform="scale(1 .81)">{@render dough(.2)}</g>
    {#if wrap>0}<g transform="translate(0 {1+11*(1-wrap)}) scale(.69 {.3+.49*wrap})" opacity={wrap}>{@render filmWrap(ease(wrap,.56,1))}</g>{/if}
  </g>
  {#if close>.25}
    <g transform="translate(278 0) scale({(close-.25)/.75} 1)">
      <rect x="-119" y="60" width="120" height="115" rx="4" fill="#d5ded2" />
      <rect x="-109" y="68" width="25" height="4" rx="2" fill="#778d8d" stroke-width="1" />
    </g>
  {/if}
  {#if p>.85}<g opacity={ease(p,.85,.93)} transform="translate(77 110) scale(1.22) translate(-77 -110)">{@render clock(77,110,'30 min',part(p,.89,.99))}</g>{/if}
{:else if step === 14}
  {@const run=part(p,.14,.87)}
  {@const spread=ease(run,0,1)}
  {@const flatten=ease(run,0,.42)}
  {@const wave=Math.cos(run*4*Math.PI)}
  {@render board()}{@render flour()}
  <g transform="translate(160 120) scale({mix(.40,1,spread)} {mix(.53,1,spread)}) translate(-160 -120)" opacity={flatten}>{@render sheet()}</g>
  {#if flatten<1}<g transform="translate(160 123) scale({.94+.34*spread} {.81-.18*spread})" opacity={1-flatten}>{@render dough(.2)}</g>{/if}
  <g transform="translate(160 {120-wave*(11+12*spread)-19*(1-ease(p,0,.14))-36*ease(p,.87,.99)}) rotate(-5) scale(.93)" opacity={1-ease(p,.91,.99)}>{@render roller()}</g>
{/if}
