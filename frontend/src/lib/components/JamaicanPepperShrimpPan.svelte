<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cover, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { pourCup, vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { shrimp, stockPan, aromatic, thyme, brothColor, shells, herbs, bits, stirAt } from './JamaicanPepperShrimpFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const garlicPlate={x:111,y:61,r:67,s:.59}, onionPlate={x:185,y:61,r:-67,s:.65};
  const marinatingBowl={x:119,y:81,r:71,s:.78}, thymePlate={x:202,y:59,r:-67,s:.52};
  const salt=Array.from({length:13},(_,i)=>i);
</script>

{#snippet aromatics(turn:number,soft=1)}
  {#each bits as b (b.i)}
    {@const pos=stirAt(146+81*b.x,120+23*b.y,turn)}
    <g transform="translate({pos.x} {pos.y}) rotate({b.angle+360*turn})">{@render aromatic(b.i,soft)}</g>
  {/each}
{/snippet}

{#snippet prawns(cook:number,turn:number)}
  {#each shells as s (s)}
    {@const pos=stirAt(s[0],s[1],turn)}
    <g transform="translate({pos.x} {pos.y}) rotate({s[2]+19*Math.sin(turn*2*Math.PI)}) scale(.65)">{@render shrimp(cook,1)}</g>
  {/each}
  {#each herbs as h (h)}
    {@const pos=stirAt(h[0],h[1],turn)}
    <g transform="translate({pos.x} {pos.y}) rotate({h[2]+44*Math.sin(turn*2*Math.PI)}) scale(.85)">{@render thyme(cook)}</g>
  {/each}
{/snippet}

{#snippet stir(t:number)}
  {@const lower=ease(t,0,.16)-ease(t,.81,1)}
  {@const a=ease(t,.16,.82)*2*Math.PI}
  {#if t>0 && t<1}<g opacity={Math.min(1,lower*3)}><WoodenSpoon x={146+44*Math.cos(a)+14*(1-lower)} y={122+12*Math.sin(a)-38*(1-lower)} angle={22+8*Math.cos(a)} /></g>{/if}
{/snippet}

{#snippet simmerStock()}
  {@const dose=part(p,.035,.56)}
  {@const warm=ease(p,.53,.88)}
  {@render stockPan(ease(dose,.33,.79),0,p,warm)}
  {#if dose<1}{@render pourCup(dose,146,58,146,120,brothColor(0),.75,1.04)}{/if}
  {#if warm>0}<g opacity={.55*warm}>{@render steam(141,94,p)}</g>{/if}
{/snippet}

{#snippet soften()}
  {@const turn=part(p,.43,.84)}
  {@const orbit=ease(turn,.16,.82)}
  {@const soft=ease(p,.5,.95)}
  {@render stockPan(1,0,p,1)}
  <g opacity=".45">{@render steam(163,92,p)}</g>
  {#each [onionPlate,garlicPlate] as vial,j (vial)}
    {@const t=part(p,j?.16:0,j?.61:.47)}
    {#if t<1}<g transform={tipped(t,vial)} opacity={1-ease(t,.8,1)}>{@render plate()}</g>{/if}
    {#each bits as b (b.i)}
      {#if (b.i%3===0)===(j===1)}
        {@const orbitPos=stirAt(146+81*b.x,120+23*b.y,orbit)}
        {@const pos=transfer(t,vial,46*b.x,11*b.y,orbitPos.x,orbitPos.y,b.i)}
        <g transform="translate({pos.x} {pos.y}) rotate({b.angle+pos.turn+360*orbit}) scale({mix(vial.s,1,pos.fall)})">{@render aromatic(b.i,soft)}</g>
      {/if}
    {/each}
  {/each}
  {@render stir(turn)}
  {#if p>.58}<g opacity={ease(p,.58,.67)}>{@render timer('2 min',part(p,.6,.98))}</g>{/if}
{/snippet}

{#snippet spread()}
  {@const load=part(p,.015,.70)}
  {@const herbLoad=part(p,.52,.97)}
  {@render stockPan(1,ease(load,.42,.90),p,1)}{@render aromatics(0)}
  {#if load<1}<g transform={tipped(load,marinatingBowl)} opacity={1-ease(load,.84,1)}>{@render bowl()}</g>{/if}
  {#if herbLoad<1}<g transform={tipped(herbLoad,thymePlate)} opacity={1-ease(herbLoad,.80,1)}>{@render plate()}</g>{/if}
  {#each shells as s,i (s)}
    {@const pos=transfer(load,marinatingBowl,(s[0]-146)*.88,(s[1]-120)*.68,s[0],s[1],i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s[2]+pos.turn}) scale({mix(.49,.65,pos.fall)})">{@render shrimp(0,1)}</g>
  {/each}
  {#each herbs as h,i (h)}
    {@const pos=transfer(herbLoad,thymePlate,[-24,14,0][i],[-5,1,7][i],h[0],h[1],i)}
    <g transform="translate({pos.x} {pos.y}) rotate({h[2]+pos.turn}) scale({mix(.55,.85,pos.fall)})">{@render thyme(0)}</g>
  {/each}
{/snippet}

{#snippet coveredCook()}
  {@const cooked=ease(p,.17,.82)}
  {@const lid=1-ease(p,.015,.15)+ease(p,.34,.43)-ease(p,.52,.60)+ease(p,.74,.84)}
  {@const st=part(p,.392,.555)}
  {@const orbit=ease(st,.16,.82)}
  {@render stockPan(1-.12*cooked,1,p,1)}{@render aromatics(orbit)}{@render prawns(cooked,orbit)}
  <g opacity={.50*lid}>{@render steam(125,94,p)}</g>
  {@render stir(st)}{@render cover(lid,(1-lid)*ease(p,.15,.3))}
  {#if p>.14}<g opacity={ease(p,.14,.21)}>{@render timer('5–7 min',part(p,.16,.83))}</g>{/if}
  <!-- The final probe tip is at (145,114), in the thick back of the middle prawn. -->
  <g transform="translate(-26 -20)">{@render thermometer(part(p,.765,.992),'63°C')}</g>
{/snippet}

{#snippet vinegarDose(t:number,x:number)}
  {@const enter=ease(t,0,.28)}
  {@const tilt=ease(t,.28,.48)-ease(t,.73,.9)}
  {@const exit=ease(t,.76,1)}
  {@const sx=x+47*(1-enter)+36*exit}
  {@const sy=65-17*(1-enter)-24*exit}
  {@const head=part(t,.45,.55)}
  {@const tail=part(t,.64,.74)}
  {#if t<1}<g transform="translate({sx} {sy}) rotate({-46*tilt}) scale(.85)" opacity={1-exit}>
    {@render spoon()}<ellipse rx={10*(1-ease(t,.43,.70))} ry={3.5*(1-ease(t,.43,.70))} fill="#deeee3" stroke="#9dbfbd" stroke-width=".8" />
  </g>{/if}
  {#if head>tail}<path d="M{x-7} 72 q-4 11 -3 47" fill="none" stroke="#d7e9dd" opacity=".94" stroke-width="2.9" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
  {#if head===1 && tail<1}<ellipse cx={x-10} cy="119" rx={3+7*tail} ry={1+2*tail} fill="none" stroke="#e9dbc1" stroke-width="1.25" />{/if}
{/snippet}

{#snippet vinegar()}
  {@const st=part(p,.48,.84)}
  {@const orbit=ease(st,.16,.82)}
  {@render stockPan(.88+.04*ease(p,.12,.51)-.04*ease(p,.7,1),1,p,1)}
  {@render aromatics(orbit)}{@render prawns(1,orbit)}
  <g opacity=".5">{@render steam(114,95,p)}</g>
  <g transform="translate(270 53) scale(.71)">{@render vinegarFlask()}</g>
  {@render vinegarDose(part(p,.01,.28),129)}
  {#if p>.266}<g opacity={ease(p,.266,.3)}>{@render vinegarDose(part(p,.28,.56),162)}</g>{/if}
  {@render stir(st)}
  {#if p>.60}<g opacity={ease(p,.60,.69)}>{@render timer('1 min',part(p,.62,.97))}</g>{/if}
{/snippet}

{#snippet taste()}
  {@const dip=ease(p,.04,.22)}
  {@const lift=ease(p,.26,.525)}
  {@const sx=119-25*(1-dip)-59*lift}
  {@const sy=111-54*(1-dip)-127*lift}
  {@const fill=ease(p,.205,.28)}
  {@const shake=part(p,.59,.9)}
  {@render stockPan(.88,1,p,1)}{@render aromatics(0)}{@render prawns(1,0)}
  <g opacity=".45">{@render steam(159,96,p)}</g>
  {#if lift<1}<g transform="translate({sx} {sy}) rotate(-6) scale(.84)" opacity={1-ease(lift,.89,1)}>
    {@render spoon()}<ellipse rx={11*fill} ry={4.6*fill} transform="rotate(-20)" fill={brothColor(1)} stroke="none" />
  </g>{/if}
  {#if p>.515}<g opacity={ease(p,.515,.59)-ease(p,.92,1)}>{@render shaker(170,false,shake)}</g>{/if}
  {#each salt as i (i)}
    {@const start=.598+i*.019}
    {@const f=part(p,start,start+.11)}
    {@const beat=part(start,.59,.9)}
    {#if f>0 && f<1}<path d="m-1 -.9 1.7 -.55 .6 1.6 -1.5 .8Z" transform="translate({170+5*Math.sin(beat*7*Math.PI)+(i%2?4:-3)+(i%5-2)*f} {mix(64+3*Math.sin(beat*9*Math.PI),119+(i%3)*1.5,f*f)})" fill="#fff7de" stroke="none" />{/if}
  {/each}
{/snippet}

{#if step===4}{@render simmerStock()}{:else if step===5}{@render soften()}{:else if step===6}{@render spread()}{:else if step===7}{@render coveredCook()}{:else if step===8}{@render vinegar()}{:else if step===9}{@render taste()}{/if}
