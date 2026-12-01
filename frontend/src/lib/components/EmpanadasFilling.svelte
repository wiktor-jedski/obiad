<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { eggBit } from './MushroomCroquetteFood.svelte';
  import { onions, crumbles } from './ChiliConCarneFood.svelte';
  import Skillet from './Skillet.svelte';
  export { spoonful, filledPan };
  const eggs = sites(24), olives = sites(11), spice = sites(19);
  const colors=['#aa7943','#bf5030','#fff3d4','#443c36'];
  const utensils=[106,145,176,203];
</script>

<script lang="ts">
  import { bowl, spoon, onionDie, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { onionSites, stirring } from './ChiliConCarneFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const move=$derived(step===10?0:step===11?ease(p,.04,.56):1);
  const cool=$derived(step===10?0:step===11?ease(p,.3,.96):1);
  const focus=$derived(step===12?ease(p,0,.2):0);
  const turn=$derived(step===10?part(p,.61,.97):step===12?part(p,.55,.98):0);
</script>

{#snippet greenOlive()}
  <g stroke-width="1.05" transform="rotate(-36)">
    <path d="M-6 0 Q-6 -8 0 -9 Q7 -9 7 0 Q6 8 1 8 Q-5 8 -6 0Z" fill="#929d4a" stroke="#596139" />
    <ellipse cx=".8" cy="-4.1" rx="3.4" ry="2.5" fill="#59653b" stroke="#c2c581" />
    <path d="M-3.4 -1.6 Q-4 .5 -2.6 3.2" fill="none" stroke="#c8cc83" />
  </g>
{/snippet}

{#snippet spoonful()}
  <path d="M-16 2 Q-18 -3 -12 -5 Q-11 -9 -6 -8 Q0 -13 5 -10 Q13 -11 13 -5 Q21 -1 16 4 Q11 9 2 7 Q-9 10 -16 2Z" fill="#986b49" stroke="#714c35" stroke-width="1.15" />
  <g transform="translate(-9 -3) scale(.67)">{@render mince(1)}</g>
  <g transform="translate(1 1) scale(.71)">{@render eggBit(0)}</g>
  <g transform="translate(7 -4) scale(.63)">{@render greenOlive()}</g>
  <path d="m-9 1 2 -.8 m7 -7 2 .3 m8 9 2 -.7" stroke="#ce9970" stroke-width="1.1" fill="none" />
{/snippet}

{#snippet extras()}
  {#each eggs as s (s.i)}<g transform="translate({146+74*s.x} {120+23*s.y}) rotate({s.angle}) scale(.78)">{@render eggBit(s.i)}</g>{/each}
  {#each olives as s (s.i)}<g transform="translate({146-70*s.y} {120+18*s.x}) rotate({s.angle}) scale(.83)">{@render greenOlive()}</g>{/each}
{/snippet}

{#snippet filledPan(amount:number)}
  <Skillet metalHandle />
  <g transform="translate(146 120) scale({.73+.27*amount} {.55+.45*amount}) translate(-146 -120)">
    {@render onions()}{@render crumbles(0,.39)}{@render extras()}
  </g>
{/snippet}

{#snippet spices()}
  {#each utensils as ux,k (ux)}
    {@const t=step===10?part(p,[.005,.148,.302,.412][k],[.25,.39,.51,.63][k]):1}
    {@const tilt=ease(t,.06,.36)}
    {@const leave=ease(t,.72,.98)}
    {@const mixed=step===10?ease(turn,.04,.91):1}
    {#if step===10 && t>0 && leave<1}
      <g opacity={ease(t,0,.055)*(1-leave)}>
        {#if k<2}
          <g transform="translate({ux-32*leave} {64-27*leave}) rotate({-41*tilt}) scale(.81)">
            {@render spoon()}
            <path d="M-12 0 Q-10 -4 -6 -5 Q-1 -9 5 -8 Q10 -8 11 -4 Q1 3 -12 0Z" fill={colors[k]} stroke="#95683e" stroke-width="1" opacity={1-ease(t,.2,.7)} />
          </g>
        {:else}{@render shaker(ux,k===3,t)}{/if}
      </g>
    {/if}
    {#each spice as s (s.i)}
      {@const fall=part(t,.2+.014*s.i,.38+.017*s.i)}
      {@const drift=5*Math.sin(turn*Math.PI)*Math.cos(14*turn+s.i)}
      {#if fall>0}<ellipse cx={mix(ux+(k<2?-6:2)+s.x*3,mix(ux+16*s.x,146+(k%2?1:-1)*77*s.y,mixed)+drift,fall)} cy={mix(66+s.y,120+mix(6*s.y,21*s.x,mixed),fall*fall)} rx={k<2?1.9:1.35} ry={k<2?1.25:1.05} opacity={1-.58*mixed} fill={colors[k]} stroke={k===2?'#b4a07c':'none'} stroke-width=".45" />{/if}
    {/each}
  {/each}
{/snippet}

{#snippet foldIns()}
  {#each [false,true] as olive (olive)}
    {@const t=olive?part(p,.3,.62):part(p,.11,.44)}
    {@const side=olive?-1:1}
    {@const lip=olive?198:103}
    {@const enter=ease(t,0,.15)}
    {@const leave=ease(t,.79,1)}
    {@const tip=side*33*ease(t,.14,.41)}
    {@const sx=lip-side*94*(1-enter)-side*93*leave}
    {@const sy=69-33*(1-enter)-25*leave}
    {@const rad=tip*Math.PI/180}
    {#if t>0 && leave<1}<g transform="translate({sx} {sy}) rotate({tip}) scale(.49) translate({-side*70} 0)">{@render bowl()}</g>{/if}
    {#each (olive?olives:eggs) as s (s.i)}
      {@const start=.25+.34*s.i/(olive?11:24)}
      {@const slide=ease(t,start-.1,start)}
      {@const fall=ease(t,start,start+.18)}
      {@const dx=(-side*33+21*s.x)*(1-slide)}
      {@const dy=(-3+4*s.y)*(1-slide)}
      {@const mixed=ease(turn,.07,.87)}
      {@const j=4*Math.sin(turn*Math.PI)*Math.sin(11*turn+s.i)}
      {@const tx=mix(lip+side*12+21*s.x,146+(olive?-70*s.y:74*s.x),mixed)+j}
      {@const ty=mix(119+7*s.y,120+(olive?18*s.x:23*s.y),mixed)+j*.34}
      {#if t>0}<g transform="translate({mix(sx+dx*Math.cos(rad)-dy*Math.sin(rad),tx,fall)} {mix(sy+dx*Math.sin(rad)+dy*Math.cos(rad),ty,fall*fall)}) rotate({s.angle+tip*(1-fall)}) scale({olive?.83:.78})">{#if olive}{@render greenOlive()}{:else}{@render eggBit(s.i)}{/if}</g>{/if}
    {/each}
  {/each}
  {#if turn>0 && turn<1}
    {@const phase=turn*3-Math.min(2,Math.floor(turn*3))}
    {@const tuck=ease(phase,.04,.58)-ease(phase,.65,.99)}
    <g opacity={ease(turn,0,.06)-ease(turn,.91,1)}><WoodenSpoon x={104+83*tuck} y={128-19*tuck-9*Math.sin(phase*Math.PI)} angle={15+29*tuck} /></g>
  {/if}
{/snippet}

{#if step===8}
  {@const tip=ease(p,.01,.25)}
  {@const away=ease(p,.44,.60)}
  {@const stir=part(p,.32,.94)}
  {@const soft=ease(p,.43,.91)}
  {@render burner(146,169,.77)}<Skillet metalHandle />
  {#if away<1}<g transform="translate({75-87*away} {64-19*away}) rotate({19*tip}) scale(.55)">{@render plate()}</g>{/if}
  {#each onionSites as s (s.i)}
    {@const fall=ease(p,.033+.009*s.i,.18+.009*s.i)}
    {@const push=Math.sin(stir*Math.PI*4+s.i*.8)*Math.sin(stir*Math.PI)}
    <g transform="translate({mix(75+27*s.x,146+79*s.x+5*push,fall)} {mix(62+7*s.y+8*s.x*tip,120+22*s.y+2*push,fall*fall)}) rotate({s.angle+26*soft}) scale({.89-.18*soft} {.9-.31*soft})" opacity={1-.38*soft}>{@render onionDie()}</g>
  {/each}
  {@render stirring(stir)}
  <g opacity={soft*.38}>{@render steam(141,95,p)}</g>
{:else}
<!-- Skillet, aromatics and mince move as one; the hob and counter trivet stay put. -->
<g transform="translate({-35*focus} {-20*focus}) scale({1+.14*focus})">
  <g transform="translate(0 {-8*(1-move)})">{@render counterBase(move,.76*(1-ease(move,.17,.74)))}</g>
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-10*Math.sin(Math.PI*move)})">
    <Skillet metalHandle /><ellipse cx="146" cy="120" rx="90" ry="25" fill="#d5aa42" stroke="none" opacity=".15" />
    {@render onions()}{@render crumbles(turn,step===10?.39*ease(turn,.06,.9):.39)}
    {@render spices()}
    {#if cool<1}<g opacity={.5*(1-cool)}>{@render steam(141,95,p)}</g>{/if}
    {#if step===10}{@render stirring(turn)}{:else if step===12}{@render foldIns()}{/if}
  </g></g>
</g>
{/if}
