<svelte:options namespace="svg" />
<script lang="ts">
  import Gohan from './JapaneseGohanRice.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { counterBase, panToCounter, fork } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles,cupPour } from './OssobucoFood.svelte';
  import { sieve, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { zest } from './ChilliPrawnLinguineFood.svelte';
  import { rice,grains,flecks } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet lid(up:number)}
  {#if up<1}<g transform="translate({26*up} {-82*up}) rotate({10*up}) scale(.688 .65) translate(-146 -120)" opacity={1-ease(up,.62,1)}>{@render cover(0,.84)}</g>{/if}
{/snippet}
{#if step===1}<Gohan step={2} progress={p}/>
{:else if step===2}
  {@const load=part(p,.035,.32)}
  {@const tip=ease(load,0,.24)}
  {@const tilt=32*tip*Math.PI/180}
  {@const water=part(p,.31,.60)}
  {@const level=ease(water,.23,.8)}
  {@const boil=ease(p,.75,.93)}
  {@render counterBase(0,ease(p,.47,.77))}
  <g transform="translate(146 115)">{@render saucepan(id,0,'')}</g>
  {#if p<.34}<g transform="translate(135 77) rotate({32*tip}) scale(.8) translate(-61 0)" opacity={1-ease(p,.28,.34)}>{@render sieve()}</g>{/if}
  {#each grains as s (s.i)}
    {@const at=.06+s.i*.0045}
    {@const slide=ease(load,at,at+.27)}
    {@const fall=part(load,at+.27,at+.63)}
    {@const dx=(-48+38*s.x)*(1-slide)}
    {@const dy=5*s.y*(1-slide)}
    <g transform="translate({mix(135+dx*Math.cos(tilt)-dy*Math.sin(tilt),146+s.x*52,fall)} {mix(77+dx*Math.sin(tilt)+dy*Math.cos(tilt),115+s.y*10,fall*fall)}) rotate({s.angle}) scale(.78)">{@render longGrain(s.i,0,0)}</g>
  {/each}
  {#if level>0}<ellipse cx="146" cy="115" rx={59*Math.sqrt(level)} ry={14*level} fill="#abcfd1" opacity=".59" stroke="none"/>{/if}
  {#if p>=.31 && water<1}<g opacity={ease(water,0,.09)-ease(water,.88,1)}>{@render cupPour(water,169,68,159,115,'#a5cfd7',.93,.79)}</g>{/if}
  {@render season('salt',part(p,.58,.76),156,115)}
  {@render bubbles(p,146,115,53,11,boil)}<g opacity={boil}>{@render steam(141,98,p)}</g>
{:else if step===3}<Gohan step={4} progress={p}/>
{:else if step===4}
  {@const move=ease(p,.06,.43)}
  {@render counterBase(move,.33*(1-ease(p,.01,.14)))}
  <g transform={panToCounter(move)}><g transform="translate({146+146*move} {115-16*Math.sin(move*Math.PI)})">
    {@render saucepan(id,0,'')}{@render rice(1,0,0)}{@render lid(0)}
  </g></g>
  {#if p>.38}<g opacity={ease(p,.38,.48)}>{@render timer('≥10 min',part(p,.45,.96))}</g>{/if}
{:else if step===19}
  {@const open=ease(p,.01,.15)}
  {@const fluff=3*part(p,.12,.43)}
  {@const k=Math.min(2,Math.floor(fluff))}
  {@const f=fluff-k}
  {@const lift=Math.sin(part(f,.32,.82)*Math.PI)}
  {@const drag=ease(f,.23,.73)}
  {@const butterIn=ease(p,.55,.64)}
  {@const addZest=part(p,.43,.57)}
  {@const stir=part(p,.66,.94)}
  {@const turn=stir*Math.PI*4}
  {@const melt=ease(stir,.1,.76)}
  <g transform="translate(152 116)">{@render saucepan(id,0,'')}{@render rice(1,fluff/3,0)}</g>
  {#if fluff>0 && fluff<3}<g transform="translate({115+k*25+18*drag} {111-13*lift}) rotate({-14*lift})">
    {#if lift>0}<g transform="translate(-5 0) scale({.16+.05*lift})" opacity={lift}>{@render rice(1,1,0)}</g>{/if}{@render fork()}
  </g>{/if}
  <g transform="translate(152 116)">{@render lid(open)}</g>
  {#if p>.41 && addZest<1}<g transform="translate(114 62) rotate({32*ease(addZest,0,.2)}) scale(.48) translate(-71 0)" opacity={ease(p,.41,.43)-ease(addZest,.88,1)}>{@render bowl()}</g>{/if}
  {#if p>.41}{#each flecks as s (s.i)}
    {@const slide=ease(addZest,s.i*.023,.29+s.i*.023)}
    {@const fall=part(addZest,.29+s.i*.023,.62+s.i*.023)}
    <g transform="translate({mix(114-30*(1-slide)+14*s.x*(1-slide),mix(136+9*s.x,152+45*s.x,melt),fall)} {mix(62-11*(1-slide)+3*s.y,mix(110+3*s.y,111+10*s.y,melt),fall*fall)}) rotate({s.angle+turn*9}) scale(.8)">{@render zest(s.i)}</g>
  {/each}{/if}
  {#if p>.53 && melt<1}<g transform="translate({174+7*butterIn-13*melt} {mix(65,111,butterIn*butterIn)}) scale({.78*(1-melt)})" opacity={ease(p,.53,.55)}>{@render butter()}</g>{/if}
  {#if p>.53 && p<.665}<g transform="translate({174+26*ease(p,.55,.64)} {68-9*ease(p,.55,.64)}) rotate({-41*butterIn}) scale(.8)" opacity={ease(p,.53,.55)-ease(p,.63,.665)}>{@render spoon()}</g>{/if}
  {#if stir>0 && stir<1}<g transform="translate({152+37*Math.sin(turn)} {110+6*Math.cos(turn)-27*(1-ease(stir,0,.12)+ease(stir,.87,1))}) rotate({9*Math.cos(turn)})" opacity={ease(stir,0,.07)-ease(stir,.94,1)}>{@render spoon()}</g>{/if}
{/if}
