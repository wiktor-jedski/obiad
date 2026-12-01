<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { pot, swirl, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { timer } from './PadThai.svelte';
  import { stalk } from './BeefRendangFood.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { tin, bite } from './SamlarKariKhmerRedCurryFood.svelte';
  import { paste, bubbles } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { chunks, chunk, milk, stock, reserve, liquid } from './ThaiPumpkinSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const strands=sites(25);
  const pasteSites=[[-26,0],[-7,-6],[13,3],[32,-2]];
  const oil=$derived(step===9?ease(p,.04,.16):1);
  const load=$derived(step===9?part(p,.19,.54):1);
  const cook=$derived(step===9?ease(p,.54,.91):1);
  const stir=$derived(step===9?ease(p,.52,.92):step===10?ease(p,.43,.93):0);
  const orbit=$derived(stir*Math.PI*4);
  const pasteMix=$derived(step<10?0:step===10?ease(p,.46,.88):1);
  const pumpkin=$derived(step===11?part(p,.012,.34):Number(step>11));
  const saved=$derived(step===11?ease(p,.389,.476):Number(step>11));
  const cream=$derived(step===11?ease(p,.592,.707):Number(step>11));
  const vegStock=$derived(step===11?part(p,.747,.99):Number(step>11));
  const diluted=$derived(ease(vegStock,.30,.75));
  const brothColor=$derived(`rgb(${mix(238,216,diluted)} ${mix(186,144,diluted)} ${mix(139,80,diluted)})`);
  const simmer=$derived(step===12?ease(p,.055,.38):step===13?1:step===14?1-ease(p,0,.33):0);
  const grasp=$derived(step===13?ease(p,.12,.27):0);
  const carry=$derived(step===13?ease(p,.30,.76):0);
  const stemX=$derived(160+91*carry+5*Math.sin(orbit));
  const stemY=$derived(111-51*carry-31*Math.sin(carry*Math.PI)+2*(Math.cos(orbit)-1));
  const pullback=$derived(step===14?ease(p,.015,.34):0);
  const travel=$derived(step===14?ease(p,.14,.56):0);
  const size=$derived(mix(1,.66,pullback));
  const burnerX=$derived(160+76*pullback);
  const cx=$derived(burnerX-155*travel);
  const cy=$derived(110+12*pullback-13*Math.sin(travel*Math.PI));
</script>

{#snippet aromatics()}
  {#if step===9 && load<1}<g transform={tipPose(load,156,61,56,67)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {#each strands as s (s.i)}
    {@const dx=59*(s.x*Math.cos(orbit)-s.y*Math.sin(orbit))}
    {@const dy=12*(s.y*Math.cos(orbit)+s.x*Math.sin(orbit))}
    <g transform={feedPose(load,156,61,56,s.x,s.y,s.i/25,160+dx,110+dy)}>
      <g transform="rotate({s.angle*.50+9*Math.sin(orbit)}) scale(.79)" opacity={1-.33*cook-.27*cream}>
        {#if s.i<14}{@render onion(s.i,cook,.18*cook+.27*pasteMix)}{:else}{@render bite('ginger',s.i,cook,pasteMix)}{/if}
      </g>
    </g>
  {/each}
{/snippet}
{#snippet restOfStem()}
  {#if step<=13}
    {#if step===9}
      <g transform={feedPose(load,156,61,56,.02,-.44,.45,stemX,stemY)}><g transform="rotate({-6+3*Math.sin(orbit)}) scale(.60 .57)">{@render stalk(1)}</g></g>
    {:else}<g transform="translate({stemX} {stemY}) rotate({-6-4*carry+3*Math.sin(orbit)}) scale(.60 .57)">{@render stalk(1)}</g>{/if}
  {/if}
{/snippet}
{#snippet pieces()}
  {#if step>=11}
    {#if pumpkin<1}<g transform={tipPose(pumpkin,155,64,62,116)} opacity={1-ease(pumpkin,.81,1)}><g transform="translate(-158 -111)">{@render tray()}</g></g>{/if}
    {#each chunks as c (c.i)}
      <g transform={feedPose(pumpkin,155,64,62,c.tx/91,c.ty/16,c.i/12,160+c.sx,110+c.sy)}><g transform="rotate({c.a}) scale(.83 {.83-.15*cream})">{@render chunk(c.i,1,1)}</g></g>
    {/each}
  {/if}
{/snippet}
{#snippet stirSpoon()}
  {@const at=step===9?.495:.395}
  {@const reach=ease(p,at,at+.07)-ease(p,.92,.99)}
  {#if reach>0}
    <g opacity={Math.min(1,2*reach)}><WoodenSpoon x={160+42*Math.sin(orbit)+18*(1-reach)} y={113-8*Math.cos(orbit)-34*(1-reach)} angle={26+18*Math.sin(orbit)}/></g>
  {/if}
    <g opacity={ease(p,at+.08,at+.14)}>{@render timer(step===9?'8–10 min':'1 min',stir)}</g>
  <g opacity={.35*cook*ease(p,at+.08,at+.19)}>{@render steam(133,94,p)}</g>
{/snippet}
{#snippet addPaste()}
  {#each pasteSites as xy,i (xy)}
    {@const t=part(p,.008+i*.096,.104+i*.096)}
    {@const slide=ease(t,.08,.28)}
    {@const fall=part(t,.29,.72)}
    {@const leave=ease(t,.73,.99)}
    {@const x=160+xy[0]}
    {@const y=55+9*slide}
    {#if p>=.008+i*.096 && t<1}<g transform="translate({x+26*leave} {y-23*leave}) rotate({-37*slide}) scale(.81)" opacity={1-leave}>{@render spoon()}</g>{/if}
    {#if p>=.008+i*.096 && pasteMix<1}<g transform="translate({x+8*Math.sin(orbit)} {mix(y-3,110+xy[1],fall*fall)}) scale({.59+.24*pasteMix} {.56-.31*pasteMix})" opacity={1-pasteMix}>{@render paste()}</g>{/if}
  {/each}
{/snippet}
{#snippet liquids()}
  {@const enter=ease(p,.31,.375)}
  {@const move=ease(p,.485,.568)}
  {@const out=ease(p,.716,.767)}
  {@const x=mix(269,171,move)}
  {@const y=mix(82,56,move)}
  {@const tilt=ease(p,.35,.386)-ease(p,.469,.505)+ease(p,.54,.583)-ease(p,.712,.748)}
  {#if p>.31 && out<1}<g transform="translate({x+36*(1-enter+out)} {y-20*out}) rotate({-99*tilt}) scale(.78) translate(18 0)" opacity={enter-out}>{@render tin('coconut',1-.12*saved-.88*cream)}</g>{/if}
  {@render jet(part(p,.380,.480),0,.90,269,82,273,143+.69*(19-38*.62*saved),milk,3.8)}
  {@render jet(part(p,.582,.716),0,.91,171,56,164,111,milk,6.6)}
  {#if p>.745 && vegStock<1}<g opacity={ease(vegStock,0,.08)}>{@render pour(vegStock,177,57,110,stock,.91)}</g>{/if}
{/snippet}

<!-- The pot, its actual liquid and every solid travel as one unit to the trivet. -->
<g transform="translate({burnerX} {mix(183,167,pullback)}) scale({size})">{@render burner(0,0,step===14?.38*(1-ease(p,.01,.16)):.53)}</g>
{#if step===14 && pullback>0}<g transform="translate({mix(-50,81,pullback)} 166) scale(.71)" opacity={pullback}>{@render hotPad()}</g>{/if}
{#if step===13}<g transform="translate(251 61) scale(.78 .60)">{@render plate()}</g>{/if}
{#if step===11 || step===12 || step===13}
  <g transform="translate(274 143) scale(.69)" opacity={step===11?ease(p,.295,.355):1}>{@render reserve(.62*saved)}</g>
{/if}
<g transform="translate({cx} {cy}) scale({size}) translate(-160 -110)">
  {@render pot('#837363')}
  <g transform="translate(160 110)">
    <ellipse rx={68*Math.sqrt(oil)} ry={13*Math.sqrt(oil)} fill="#d5b568" stroke="none"/>
    {#if pasteMix>0}{@render liquid(pasteMix*.92,'#ae5334')}{/if}
    {#if cream>0}{@render liquid((.79+.21*diluted)*cream,brothColor)}{/if}
  </g>
  {#if step===10 && pasteMix>0}{@render swirl(stir,'#e69054',Math.sin(pasteMix*Math.PI)*.91)}{/if}
  {#if step===11 && cream>0}{@render swirl(.5*cream+.4*diluted,milk,.87*cream*(1-diluted))}{/if}
  {@render aromatics()}
  {@render pieces()}
  {@render restOfStem()}
  {#if step===13}
    {@const open=1-grasp+ease(p,.76,.87)}
    {@const lift=1-grasp+ease(p,.81,.97)}
    {#if p<.975}<g transform="translate({stemX+10*lift} {stemY-46*lift}) rotate(18) scale(.73)" opacity={1-ease(p,.85,.975)}>{@render tongs(open)}</g>{/if}
  {/if}
  {#if step===9}<g transform="translate(0 -10)">{@render oilBottle(.30*part(p,0,.19))}</g>{@render stirSpoon()}
  {:else if step===10}{@render addPaste()}{@render stirSpoon()}
  {:else if step===11}{@render liquids()}{/if}
  {#if step>=12}
    {@render bubbles(p,160,110,63,12,simmer*.85)}
    {@const hot=step===14?1-ease(p,.21,.94):step===13?.55:simmer*.65}
    <g opacity={hot}>{@render steam(120,94,p)}{@render steam(184,87,p+.2)}</g>
  {/if}
</g>
{#if step===12}<g opacity={ease(p,.26,.40)}>{@render timer('5 min',part(p,.36,.95))}</g>{/if}
