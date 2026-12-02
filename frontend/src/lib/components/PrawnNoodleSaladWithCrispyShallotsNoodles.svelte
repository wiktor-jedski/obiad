<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { tap, drips, liquid } from './KoshariFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { peeledPrawn } from './FishStewWithRouilleFood.svelte';
  import { food, saladBowl, nests, prawns } from './PrawnNoodleSaladWithCrispyShallotsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const pi=Math.PI;
</script>

{#snippet rinse()}
  {@const pour=part(p,.035,.53)}
  {@const rinse=ease(p,.53,.60)-ease(p,.865,.94)}
  {@render basin()}{@render tap(171,26,70,0)}
  <g transform="translate(168 111) scale(-1 .87)">{@render sieve()}</g>
  {#if pour<1}<g transform={tipPose(pour,132,64,48,71)}>
    {@render saladBowl()}{@render liquid(0,0,64,14,1-ease(pour,.20,.63))}
  </g>{/if}
  {@render stream(132,64,152,109,'#95c9d3',5.5,ease(pour,.17,.26)-ease(pour,.69,.79))}
  {#each nests as b,i (b.key)}
    {@const arrived=ease(pour,.24+.36*i/6,.43+.36*i/6)}
    <g transform="{feedPose(pour,132,64,48,b.x/67,b.y/17,i/6,168+b.x*.58,109+b.y*.42)} rotate({b.angle+18*(1-arrived)*ease(pour,.04,.22)}) scale({b.size*(.53+.10*arrived)})">{@render food(b)}</g>
  {/each}
  {#if rinse>0}{@render tap(171,26,70,rinse)}
    <g opacity={rinse}><path d="M161 109l-4 -5m15 6 4 -5m-8 1 1 -4" stroke="#d5efea" fill="none" stroke-width="2"/></g>
  {/if}
  {@render drips(168,144,p,.68*ease(pour,.22,.46)*(1-ease(p,.88,1)))}
{/snippet}
{#snippet drain()}
  {@const shaking=part(p,.025,.42)}
  {@const wobble=Math.sin(8*pi*shaking)*(ease(shaking,0,.1)-ease(shaking,.91,1))}
  {@const move=ease(p,.42,.59)}
  {@const pour=part(p,.59,.961)}
  {@const angle=24*ease(pour,.06,.27)}
  {@const rad=angle*pi/180}
  {@const leave=ease(pour,.81,1)}
  {@const k=mix(1,.79,move)}
  {@const x=mix(168,102,move)+9*wobble}
  {@const y=mix(111,82,move)-3*Math.abs(wobble)-13*Math.sin(pi*move)}
  {@const rim=60*k}
  {@const lipX=x+rim}
  {@const bowlX=166}
  {#if move<1}<g opacity={1-move}>{@render basin()}{@render tap(171,26,70,0)}</g>{/if}
  {#if move>0}<g opacity={move} transform="translate({bowlX} 128) scale(1.45 .99)">{@render saladBowl()}</g>{/if}
  {#if leave<1}<g opacity={1-leave} transform="translate({lipX} {y-5*leave}) rotate({angle}) translate({-rim} 0) scale({-k} {.87*k})">{@render sieve()}</g>{/if}
  {#each nests as b,i (b.key)}
    {@const release=.24+.36*i/6}
    {@const slip=ease(pour,release-.17,release)}
    {@const fall=part(pour,release,release+.19)}
    {@const dx=(-rim+b.x*.58*k)*(1-slip)}
    {@const dy=(b.y*.42-2)*k*(1-slip)}
    {@const sx=lipX+dx*Math.cos(rad)-dy*Math.sin(rad)}
    {@const sy=y+dx*Math.sin(rad)+dy*Math.cos(rad)}
    <g transform="translate({mix(sx,bowlX+b.x,fall)} {mix(sy,124+b.y,fall*fall)}) rotate({b.angle+angle*(1-fall)}) scale({b.size*mix(.63*k,1,fall)})">{@render food(b)}</g>
  {/each}
  {@render drips(x,y+33,p,(.82-.68*shaking)*(1-ease(p,.37,.45)))}
{/snippet}

{#snippet prawnsToCool()}
  {@const cooked=ease(p,.045,.36)}
  {@const probe=ease(p,.34,.47)}
  {@const retract=ease(p,.53,.61)}
  {@const stage=ease(p,.59,.715)}
  {@const pour=part(p,.71,.88)}
  {@const leave=ease(p,.878,.96)}
  {@const cool=ease(p,.86,.98)}
  {@const k=mix(1,.68,stage)}
  {@const cx=mix(164,115,stage)}
  {@const cy=mix(118,93,stage)}
  {@const low=99*k}
  {@const tilt=18*ease(pour,.06,.27)}
  {@const a=tilt*pi/180}
  {@const px=214-54*leave}
  {@const py=132}
  {@const target=prawns[5]}
  {#if stage<1}<g opacity={1-stage}>{@render burner(164,168,.76*(1-stage))}</g>{/if}
  {#if stage>0}<g opacity={stage} transform="translate({px} {py}) scale({.92+.40*leave} {1.02+.47*leave})">{@render plate()}</g>{/if}
  {#if leave<1}<g opacity={1-leave} transform="translate({cx+low} {cy-5*leave}) rotate({tilt}) translate({-low} 0) scale({-k} {k}) translate(-146 -120)"><Skillet/></g>{/if}
  {#each prawns as b,i (b.key)}
    {@const release=.24+.36*i/(prawns.length-1)}
    {@const slip=ease(pour,release-.18,release)}
    {@const fall=part(pour,release,release+.20)}
    {@const dx=(-low+b.x*k)*(1-slip)}
    {@const dy=b.y*1.35*k*(1-slip)}
    {@const x=cx+low+dx*Math.cos(a)-dy*Math.sin(a)}
    {@const y=cy+dx*Math.sin(a)+dy*Math.cos(a)}
    <g transform="translate({mix(x,px+b.x*(.8+.32*leave),fall)} {mix(y,py-2+b.y*(.95+.38*leave),fall*fall)}) rotate({b.angle+tilt*(1-fall)}) scale({mix(.65*k,.57+.14*leave,fall)})">{@render peeledPrawn(cooked)}</g>
  {/each}
  {#if probe>0 && retract<1}<g transform="translate({cx+target.x-5.8} {cy+target.y*1.35-3.5}) scale(.9) translate(-171 -134)" opacity={1-retract}>{@render thermometer(.68+.23*probe,'63°C')}</g>{/if}
  {#if stage<1}<g opacity={.8*cooked*(1-stage)}>{@render steam(cx,90,p)}</g>{/if}
  {#if pour>.5 && cool<1}<g opacity={.70*ease(pour,.50,.82)*(1-cool)}>{@render steam(px,110,p)}</g>{/if}
{/snippet}

{#if step===10}{@render rinse()}
{:else if step===11}{@render drain()}
{:else if step===12}{@render prawnsToCool()}{/if}
