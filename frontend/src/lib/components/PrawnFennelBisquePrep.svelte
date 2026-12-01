<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Cut from './PrawnFennelBisqueCut.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { shell, meat, frond } from './PrawnFennelBisqueFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const soupSites=[[118,104,11],[178,118,-13],[134,142,8]];
  const garnishSites=[[68,103,-5],[130,99,10],[190,100,-10],[245,103,7],[79,140,10],[142,137,-13],[202,139,8],[255,144,-5]];
</script>

{#snippet plateCover(x:number,y:number,k:number,h:number,closed:number)}
  {#if closed>0}<g transform="translate({x} {y-24*(1-closed)}) scale({k} {h})" opacity={closed}>
    <path d="M-65 0 Q-60 -25 -44 -29 Q0 -42 44 -29 Q60 -25 65 0 Q54 19 0 20 Q-54 19 -65 0Z" fill="#c6e5e9" fill-opacity=".26" stroke="#719697" stroke-width="2.1"/>
    <path d="M-54 -12 Q-50 -23 -40 -25 M-31 -28 Q-22 -31 -15 -31" fill="none" stroke="#ebf6f1" stroke-width="2.2"/>
  </g>{/if}
{/snippet}

{#snippet peel(garnish:boolean)}
  {@const batch=garnish?garnishSites:soupSites}
  {@const n=batch.length}
  {@const run=part(p,.035,garnish?.955:.70)*n}
  {@const active=Math.min(n-1,Math.floor(run))}
  {@const chill=garnish?0:ease(p,.79,.976)}
  {@const shellX=garnish?108:72}
  {@const shellY=garnish?54:69}
  {@const size=garnish?.69:.96}
  {#if !garnish && chill>0}<g transform="translate({155*(1-chill)} 0)" opacity={chill}>{@render fridge()}</g>{/if}
  {#if garnish}{@render board()}{:else}
    <g transform="translate({mix(148,217,chill)} {mix(127,126,chill)-10*Math.sin(chill*Math.PI)}) scale({mix(1.09,.61,chill)} {mix(1.7,.67,chill)})">{@render plate()}</g>
  {/if}
  <g transform="translate({shellX-3*chill} {shellY+57*chill}) scale({garnish?.56:.69} .60)">{@render bowl()}</g>
  {#each batch as s,i (s)}
    {@const f=part(run-i)}
    {@const peel=ease(f,.22,.71)}
    {@const sx=mix(s[0],shellX-17+(i%3)*15,peel)-3*chill}
    {@const sy=mix(s[1],shellY-2+Math.floor(i/3)*3,peel)-25*Math.sin(peel*Math.PI)+57*chill}
    {@const scale=mix(size,.44,peel)}
    {@const rotation=mix(s[2],-15+(i%4)*19,peel)}
    {@const dx=mix(s[0],217+(s[0]-144)*.44,chill)}
    {@const dy=mix(s[1],125+(s[1]-122)*.36,chill)-10*Math.sin(chill*Math.PI)}
    <g transform="translate({dx} {dy}) rotate({s[2]}) scale({mix(size,.45,chill)})">{@render meat(0,garnish)}</g>
    <g transform="translate({sx} {sy}) rotate({rotation}) scale({scale})">{@render shell(0,!garnish)}</g>
    {#if i===active && f>0 && f<1}
      {@const take=ease(f,0,.19)}
      {@const release=ease(f,.73,.96)}
      {@const angle=rotation*Math.PI/180}
      <g transform="translate({sx+scale*(-22*Math.cos(angle)+7*Math.sin(angle))+13*(1-take)+8*release} {sy+scale*(-22*Math.sin(angle)-7*Math.cos(angle))-19*(1-take)-25*release}) scale({size*.61})" opacity={Math.min(1,take*4)*(1-release)}>{@render tongs(1-take+release)}</g>
    {/if}
  {/each}
  {#if !garnish}{@render plateCover(mix(148,217,chill),mix(127,126,chill)-10*Math.sin(chill*Math.PI),mix(1.09,.61,chill),mix(1.7,.67,chill),ease(p,.71,.79))}{/if}
{/snippet}

{#snippet vegetables()}
  {@const pan1=ease(p,.33,.41)}
  {@const pan2=ease(p,.59,.65)}
  {@const wide=ease(p,.91,.995)}
  {@const focusX=mix(mix(81,239,pan1),158,pan2)}
  {@const focusY=mix(72,141,pan2)}
  {@const zoom=mix(1.52,1,wide)}
  {@const detach=ease(p,.047,.097)}
  <g transform="translate(160 105) scale({zoom}) translate({-mix(focusX,160,wide)} {-mix(focusY,102,wide)})">
    <g transform="translate(80 70) scale(.55) translate(-160 -117)" opacity={1-pan1+wide}>
      {@render board()}
      <g transform="translate(229 52) scale(.56 .53)">{@render plate()}</g>
      <g transform="translate(155 123) scale(1.45)"><Cut kind="fennel" progress={part(p,.096,.337)}/></g>
      <g transform="translate({mix(208,206,detach)} {mix(91,52,detach)-9*Math.sin(detach*Math.PI)}) rotate({-17+13*detach}) scale(.98)">{@render frond()}</g>
      {#if p<.1}{@const down=ease(p,.007,.047)-ease(p,.053,.095)}<g opacity={1-ease(p,.064,.1)}><ChefKnife transform="translate(209 {72+22*down}) rotate(-98) scale(.48) translate(48 22)"/></g>{/if}
    </g>
    <g transform="translate(241 70) scale(.55) translate(-160 -117)" opacity={pan1-pan2+wide}><OnionPrep action="dice" progress={part(p,.39,.61)}/></g>
    <g transform="translate(158 148) scale(.62) translate(-160 -124)" opacity={pan2}>
      {@render board()}
      {#each [0,1] as i (i)}<g transform="translate(100 {104+i*40}) scale(.97)"><Cut kind="carrot" progress={part(p,.635+.133*i,.775+.133*i)}/></g>{/each}
    </g>
  </g>
{/snippet}

{#snippet chilledChop()}
  {@const counter=ease(p,.015,.19)}
  {@const returnTrip=ease(p,.765,.977)}
  {@const reach=counter-returnTrip}
  {@const shelf=1-reach}
  {@const toBoard=ease(p,.19,.28)}
  {@const offBoard=ease(p,.69,.76)}
  {@const onBoard=toBoard-offBoard}
  {@const trayX=mix(217,222,reach)}
  {@const trayY=mix(126,161,reach)}
  {@const k=mix(.61,.91,reach)}
  <g transform="translate({173*reach} 0)">{@render fridge()}</g>
  {#if reach>0}<g transform="translate({-292*shelf} 1) scale(.93 .91)" opacity={reach}>{@render board()}</g>{/if}
  <g transform="translate({trayX} {trayY}) scale({k} {mix(.67,.75,reach)})">{@render plate()}</g>
  {#each soupSites as s,i (s)}
    {@const x=mix(trayX+(s[0]-144)*mix(.44,.67,reach),84+i*69,onBoard)}
    {@const y=mix(trayY+(s[1]-122)*.36,i===1?116:127,onBoard)-13*Math.sin(onBoard*Math.PI)}
    <g transform="translate({x} {y}) rotate({s[2]*(1-onBoard)}) scale({mix(mix(.45,.55,reach),1.22,onBoard)})"><Cut kind="prawn" progress={part(p,.28+.132*i,.412+.132*i)}/></g>
  {/each}
  {@render plateCover(trayX,trayY,k,mix(.67,.75,reach),1-ease(p,.12,.19)+ease(p,.76,.82))}
{/snippet}

{#if step===1 || step===16}{@render peel(step===16)}{:else if step===2}{@render vegetables()}{:else if step===8}{@render chilledChop()}{/if}
