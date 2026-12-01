<svelte:options namespace="svg" />
<script lang="ts">
  import OnionPrep from './OnionPrep.svelte';
  import { bowl, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { grains, longGrain } from './CurryRiceWithChickenFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { dryFruit, fruit } from './LambPilafPlovFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const water='#a5d1d1';
</script>

{#snippet soaking(level:number,soak:number)}
  {@render bowl()}
  {#if level>0}<ellipse rx={63*Math.sqrt(level)} ry={13.5*Math.sqrt(level)} fill={water} stroke="none"/>{/if}
  {#each dryFruit as s (s.i)}
    <g transform="translate({54*s.x} {9*s.y-1.6*level}) scale(.83)">{@render fruit(s.plum,s.i,soak)}</g>
  {/each}
  {#if level>0}<ellipse rx={63*Math.sqrt(level)} ry={13.5*Math.sqrt(level)} fill="#a2ccce" fill-opacity={.27*level} stroke="none"/><path d="M-48 -4q10 -4 18 -4m39 16q17 1 32 -4" stroke="#d8e9de" fill="none" stroke-width="1.7" opacity={level}/>{/if}
{/snippet}
{#snippet drips(x:number,y:number,distance:number,flow:number,starch=0)}
  {#each [-21,-7,4,18] as dx,i (dx)}
    {@const f=(p*7+i*.26)%1}
    <path d="M0 -3.4q-3.7 4.7 -1.5 6q3.5 2.4 3.2 -1.4Z" transform="translate({x+dx} {y+distance*f*f})" fill={starch>.5?'#dde1c9':water} stroke="none" opacity={flow*(.83-.22*f)}/>
  {/each}
{/snippet}
{#if step===1}
  {@const fill=part(p,.12,.37)}
  {@const spoonT=part(p,.40,.70)}
  {@const tilt=ease(spoonT,.10,.40)}
  {@const empty=ease(spoonT,.33,.72)}
  {@const tipX=174}
  {@const soak=ease(p,.69,.97)}
  <g transform="translate(148 123) scale(1.17)">{@render soaking(fill,soak)}</g>
  {#if p<.45}<g opacity={1-ease(p,.36,.45)}>{@render cupPour(part(p,.015,.43),157,60,144,122,water,.92,1.04)}</g>{/if}
  {#if p>=.40 && p<.71}
    <g opacity={ease(spoonT,0,.1)-ease(spoonT,.84,1)}>
      <g transform="translate(249 91) rotate(-17)"><path d="M-18 -6L16 -7Q15 8 1 10Q-13 9 -18 -6Z" fill="#edc94d" stroke="#ac8d32" stroke-width="1.6"/><path d="M-15 -5L13 -6Q9 7 0 7Q-9 5 -15 -5Z" fill="#fff1a0" stroke="none"/><path d="M-2 -5l-7 6m8 -6v10m2 -10 6 6" stroke="#d6b754" stroke-width="1.1"/></g>
      <g transform="translate({tipX} 72) rotate({-42*tilt}) scale(.83)">{@render spoon()}{#if empty<1}<ellipse rx={11*(1-empty)} ry={4*(1-empty)} cy="-1.5" fill="#e4c954" stroke="none"/>{/if}</g>
      {@render stream(tipX-7,77,159,122,'#e1c75e',3.3,ease(spoonT,.32,.40)-ease(spoonT,.65,.76))}
    </g>
  {/if}
  {#if p>.66}<g opacity={ease(p,.66,.72)}>{@render timer('≥1 h',soak)}</g>{/if}
{:else if step===2}
  <OnionPrep action="dice" progress={p}/><g transform="translate(265 45) scale(.43)">{@render soaking(1,.55)}</g>
{:else if step===10}
  {@const load=part(p,.06,.82)}
  {@const leave=ease(load,.81,1)}
  {@const flow=ease(load,.20,.31)-ease(load,.68,.78)}
  {@const lift=ease(p,.76,.93)}
  {@const cy=112-11*lift}
  <g transform="translate(166 152) scale(1.01 .81)">{@render bowl()}
    {#if load>.26}<ellipse rx={60*Math.sqrt(ease(load,.26,.88))} ry={12*Math.sqrt(ease(load,.26,.88))} fill="#b9b7a3" stroke="none"/>{/if}
  </g>
  <g transform="translate(166 {cy}) scale(.94)">{@render sieve()}</g>
  {@render drips(166,cy+35,152-cy-35,ease(load,.22,.38)-ease(p,.83,.97))}
  {#if leave<1}<g transform={tipPose(load,139,62,47,71)} opacity={1-leave}>{@render bowl()}
    <ellipse cx={50*ease(load,.23,.7)} rx={63*(1-ease(load,.23,.72))} ry={13*(1-ease(load,.23,.72))} fill="#aabeb6" stroke="none"/>
  </g>{/if}
  {@render stream(139,62,159,cy,'#acc4bf',4.2,flow)}
  {#each dryFruit as s (s.i)}
    <g transform={feedPose(load,139,62,47,s.x,s.y,s.i/18,166+44*s.x,cy+7*s.y)}><g transform="scale(.80)">{@render fruit(s.plum,s.i)}</g></g>
  {/each}
{:else if step===12}
  {@const wash=ease(p,.055,.17)-ease(p,.51,.63)}
  {@const lift=ease(p,.60,.84)}
  {@const x=148+Math.sin(p*29)*6*wash+17*lift}
  {@const y=104-16*lift}
  <g transform="translate(146 150) scale(1.16 .84)">{@render bowl()}
    <ellipse rx={61*ease(p,.12,.58)} ry={12*ease(p,.12,.58)} fill="#bccbc6" stroke="none"/>
  </g>
  {@render drips(x,y+36,150-y-36,ease(p,.13,.24)-ease(p,.82,.97),1-ease(p,.27,.54))}
  <g transform="translate({x} {y})">{@render sieve()}
    <path d="M-50 1q8 -8 19 -8q12 -8 26 -6q18 -4 33 3q16 0 23 10q-10 7 -46 7q-42 1 -55 -6Z" fill="#ede4be" stroke="#baa986" stroke-width="1.1"/>
    {#each grains as s (s.i)}<g transform="translate({46*s.x} {7*s.y-4*(1-s.x*s.x)}) rotate({s.angle}) scale(.82)">{@render longGrain(s.i,0,0)}</g>{/each}
  </g>
  {@render shower(148,39,48,wash)}
{/if}
