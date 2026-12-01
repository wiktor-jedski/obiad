<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { stirring, bubbles } from './ChiliConCarneFood.svelte';
  import { paste } from './OssobucoFood.svelte';
  import { tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { aromatics, fish, fishTin, fishInPan, fishDefs, tomato, olivesInPan, pilchards } from './PilchardPuttanescaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const contacts = pilchards.flatMap(([x,y,angle]) => [-8,8].map(edge=>[
    x+edge*Math.cos(angle*Math.PI/180), y+edge*Math.sin(angle*Math.PI/180)
  ]));
</script>

{#snippet feeder(t: number,x: number)}
  {#if t<1}<g transform={tipPose(t,x,68,41,67)}>{@render plate()}</g>{/if}
{/snippet}

{#snippet sauteOil(spread: number)}
  <g transform="translate(153 115) scale({1+.28*spread} {1+spread}) translate(-153 -115)" opacity={1-.68*spread}>{@render pistoOil(1)}</g>
{/snippet}

{#snippet friedPaste(blend: number)}
  {#if blend>0}
    <g transform="translate({139+7*blend} 119) scale({.15+.85*blend})" opacity={blend}>
      <path d="M-79 0 Q-73 -14 -42 -14 Q-28 -19 -5 -15 Q19 -23 40 -16 Q66 -16 78 -7 Q82 -1 68 3 Q57 3 51 9 Q37 16 15 13 Q-8 21 -30 16 Q-54 15 -65 9 Q-81 9 -79 0Z" fill="#b65231" stroke="#974229" stroke-width="1.5" />
      <path d="M-69 -2q10 -7 25 -7m60 -4q16 -4 30 1m-56 22q13 2 24 -1m31 -2 9 -3" fill="none" stroke="#e68a48" stroke-width="2.2" />
    </g>
  {/if}
{/snippet}

{#snippet saute()}
  {@const feed = part(p,0,.49)}
  {@const stir = part(p,.40,.96)}
  {@const soft = ease(p,.47,.94)}
  {@render sauteOil(soft)}{@render feeder(feed,115)}
  {@render aromatics(feed,soft,stir,0)}
  {@render bubbles(p,.40*soft)}{@render stirring(stir)}
  {#if soft>0}<g opacity={soft}>{@render timer('3–4 min',soft)}<g transform="translate(168 100)">{@render steam(p,.63)}</g></g>{/if}
{/snippet}

{#snippet cookPaste()}
  {@const dip = ease(p,.025,.18)}
  {@const tip = ease(p,.18,.28)}
  {@const drop = part(p,.235,.355)}
  {@const leave = ease(p,.30,.43)}
  {@const stir = part(p,.355,.92)}
  {@const blend = ease(p,.40,.84)}
  {@render sauteOil(1)}{@render friedPaste(blend)}{@render aromatics(1,1,stir,blend)}
  {#if leave<1}<g transform="translate({107+36*dip+28*leave} {52+15*dip-39*leave}) rotate({-43*tip}) scale(.94)" opacity={1-leave}>{@render spoon()}
    {#if drop===0}<g transform="translate(-1 -4) scale(.66 .72)">{@render paste()}</g>{/if}
  </g>{/if}
  {#if drop>0 && blend<1}<g transform="translate({141-2*drop} {mix(65,119,drop*drop)}) scale({.66+.48*blend} {.72-.44*blend})" opacity={1-blend}>{@render paste()}</g>{/if}
  {@render stirring(stir)}
  <g transform="translate(171 98)">{@render steam(p,.6)}</g>
  {#if blend>0}<g opacity={blend}>{@render timer('1 min',part(p,.40,.94))}</g>{/if}
{/snippet}

{#snippet pourPilchards()}
  {@const tilt = ease(p,.05,.255)-ease(p,.79,.92)}
  {@const empty = ease(p,.245,.77)}
  {@const pooled = ease(p,.29,.80)}
  {@const leave = ease(p,.82,.98)}
  {@render sauteOil(1)}{@render friedPaste(1)}{@render aromatics(1,1,0,1)}
  {@render tomato(pooled)}
  {@render stream('M133 66 Q143 89 137 120',.24,.81,p,'#aa4030',10)}
  {@render stream('M133 66 Q143 89 137 120',.25,.78,p,'#d66542',4.4)}
  <clipPath id="{id}-mouth"><rect x="40" y="64" width="205" height="99" /></clipPath>
  {#each pilchards as loc,i (loc)}
    {@const release = .305+.135*i}
    {@const fly = ease(p,release,release+.19)}
    {#if fly>0}<g clip-path="url(#{id}-mouth)"><g transform="translate({mix(133,loc[0],fly)} {mix(49,loc[1],fly)}) rotate({mix(65,loc[2],fly)})">{@render fish()}</g></g>{/if}
  {/each}
  {#if leave<1}
    <g transform="translate({133-99*leave} {66-51*leave}) rotate({112*tilt}) scale(1.05) translate(-19 0)" opacity={1-leave}>
      {@render fishTin(1-empty)}
    </g>
  {/if}
  <g transform="translate(177 98)">{@render steam(p,.63)}</g>
{/snippet}

{#snippet breakFish()}
  {@const time = part(p,.07,.92)*contacts.length}
  {@const k = Math.min(contacts.length-1,Math.floor(time))}
  {@const f = time-k}
  {@const transit = ease(f,.76,1)}
  {@const press = ease(f,.04,.5)-ease(f,.55,.77)}
  {@const next = contacts[Math.min(contacts.length-1,k+1)]}
  {@const exit = ease(p,.92,.99)}
  {@render tomato(1)}{@render bubbles(p,.53)}
  {@render fishInPan(id,time)}
  {#if exit<1}<g opacity={1-exit}><WoodenSpoon
    x={mix(contacts[k][0],next[0],transit)+21*exit}
    y={mix(contacts[k][1],next[1],transit)-28+24*press-23*exit-15*(1-ease(p,.005,.07))}
    angle={13+17*(1-press)}
  /></g>{/if}
  <g transform="translate(181 98)">{@render steam(p,.75)}</g>
{/snippet}

{#snippet addOlives()}
  {@const feed = part(p,.01,.46)}
  {@const stir = part(p,.35,.74)}
  {@const simmer = ease(p,.70,.94)}
  {@render tomato(1)}{@render bubbles(p,.46+.32*simmer)}{@render fishInPan(id,6,stir)}
  {@render feeder(feed,121)}{@render olivesInPan(feed,stir)}{@render stirring(stir)}
  <g transform="translate(173 98)">{@render steam(p,.67+.2*simmer)}</g>
{/snippet}

{@render burner(146,169,.8)}<Skillet metalHandle />
{#if step>=10}{@render fishDefs(id)}{/if}
{#if step===7}{@render saute()}
{:else if step===8}{@render cookPaste()}
{:else if step===9}{@render pourPilchards()}
{:else if step===10}{@render breakFish()}
{:else if step===11}{@render addOlives()}{/if}
