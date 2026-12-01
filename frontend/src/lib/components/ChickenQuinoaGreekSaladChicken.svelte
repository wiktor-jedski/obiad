<svelte:options namespace="svg" />
<script lang="ts">
  import HotGriddle from './CurryKebabs.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fillet, seasonedButter, butterSpot, juices, fillets, griddleSpots, restSpots, sprinkle } from './ChickenQuinoaGreekSaladFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const nest=[[-27,-10,-12],[25,-8,-14],[-30,7,-12],[27,8,-11]];
</script>

{#snippet coat()}
  {@const oil=ease(p,.08,.23)}
  {@const season=ease(p,.29,.45)}
  {@const time=4*part(p,.44,.95)}
  <g transform="translate(160 123) scale(1.19 1.10)">{@render bowl()}
    {#if oil>0}<g opacity={oil*(1-.65*ease(p,.45,.94))}><ellipse rx={57*oil} ry={10*oil} fill="#debd68" stroke="#b69b50" stroke-width="1"/></g>{/if}
  </g>
  {#each nest as pos,i (pos)}
    {@const f=part(time-i)}
    {@const turn=ease(f,.21,.76)}
    {@const x=160+pos[0]+(i%2?-1:1)*12*arc(turn)}
    {@const y=122+pos[1]-19*arc(turn)}
    <g transform="translate({x} {y}) rotate({pos[2]-14*arc(turn)}) scale(1 {1-.78*arc(turn)})">
      {@render fillet(id,0,0,oil*(.22+.78*turn),season)}
    </g>
    {#if f>0 && f<1}<g transform="translate({x-6} {y-24*(1-ease(f,.03,.20))-22*ease(f,.77,.94)}) rotate(-16) scale(.74)" opacity={ease(f,.01,.11)-ease(f,.84,.99)}>{@render tongs(1-ease(f,.05,.22)+ease(f,.76,.89))}</g>{/if}
  {/each}
  <g transform="translate(0 1)">{@render oilBottle(p*1.1)}</g>
  {@render sprinkle(165,65,123,part(p,.25,.46))}
{/snippet}

{#snippet grill()}
  {@const shift=ease(p,.27,.39)}
  {@const sourceX=64-165*shift}
  {@const sourceY=81-32*shift}
  {@const panX=mix(211,146,shift)}
  {@const panY=mix(136,113,shift)}
  {@const panScale=mix(.66,1,shift)}
  {@const transfer=4*part(p,.018,.29)}
  {@const turns=4*part(p,.454,.72)}
  <g transform="translate({panX} {panY}) scale({panScale}) translate(-146 -113)"><HotGriddle step={5} progress={1}/></g>
  {#if shift<1}<g transform="translate({sourceX} {sourceY}) scale(.79 .86)" opacity={1-shift}>{@render bowl()}<ellipse rx="46" ry="9" fill="#d5b66c" stroke="none"/></g>{/if}
  {#each griddleSpots as pos,i (pos)}
    {@const f=part(transfer-i)}
    {@const carry=ease(f,.15,.78)}
    {@const tf=part(turns-i)}
    {@const turn=ease(tf,.2,.73)}
    {@const sx=sourceX+.70*nest[i][0]}
    {@const sy=sourceY+.74*nest[i][1]}
    {@const x=mix(sx,panX+(pos[0]-146)*panScale,carry)}
    {@const y=mix(sy,panY+(pos[1]-113)*panScale,carry)-26*arc(carry)-10*arc(turn)}
    {@const brown=.64*ease(p,.30,.48)+.36*ease(turn,.2,.72)}
    <g transform="translate({x} {y}) rotate({mix(nest[i][2],pos[2],carry)-10*arc(turn)}) scale({mix(.69,panScale,carry)} {mix(.70,panScale,carry)*(1-.84*arc(turn))})">{@render fillet(id,brown,ease(turn,.44,.68),.7,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x-4} {y-16*(1-ease(f,.01,.15))-16*ease(f,.79,.96)}) rotate(-13) scale(.62)" opacity={ease(f,0,.08)-ease(f,.85,1)}>{@render tongs(1-ease(f,0,.15)+ease(f,.78,.9))}</g>{/if}
    {#if tf>0 && tf<1}<g transform="translate({x-5} {y-22*(1-ease(tf,.03,.18))-20*ease(tf,.74,.91)}) rotate({-14-12*arc(turn)}) scale(.72)" opacity={ease(tf,0,.11)-ease(tf,.87,1)}>{@render tongs(1-ease(tf,.02,.20)+ease(tf,.735,.85))}</g>{/if}
  {/each}
  {@const firstSide=ease(p,.30,.34)-ease(p,.45,.48)}
  {@const secondSide=ease(p,.70,.74)-ease(p,.82,.85)}
  {#if firstSide+secondSide>0}<g opacity={firstSide+secondSide}>{@render timer('3–4 min',p<.48?part(p,.30,.45):part(p,.70,.82))}</g>{/if}
  <!-- The thick lobe of the near-right fillet is left of its centre. -->
  <g transform="translate(-12 -7)">{@render thermometer(.68+.32*part(p,.835,.97),'74°C')}</g>
{/snippet}

{#snippet butteredPlate()}
  {@const stage=ease(p,.015,.14)}
  {@const leave=ease(p,.47,.585)}
  {@const panX=mix(146,85,stage)-204*leave}
  {@const panY=mix(113,81,stage)-20*leave}
  {@const panScale=mix(1,.64,stage)}
  {@const px=mix(mix(417,223,stage),160,leave)}
  {@const py=mix(134,126,leave)}
  {@const sz=mix(.88,1.14,leave)}
  {@const time=4*part(p,.14,.483)}
  {@const dots=4*part(p,.59,.848)}
  {@const panJuice=ease(p,.74,.975)}
  <g transform="translate({panX} {panY}) scale({panScale}) translate(-146 -113)"><HotGriddle step={5} progress={1}/></g>
  <g transform="translate({px} {py}) scale({sz} {sz*1.27})">{@render plate()}{@render juices(.88*panJuice)}</g>
  {@const bx=55}
  {@const by=68}
  {#if p>.53 && p<.92}
    <g transform="translate({bx-88*(1-ease(p,.53,.60))-90*ease(p,.852,.92)} {by}) scale(.47)">{@render bowl()}
      {#if dots<4}<g transform="scale({1.68*Math.sqrt(1-dots/4)} {1.38*Math.sqrt(1-dots/4)})">{@render seasonedButter()}</g>{/if}
    </g>
  {/if}
  {#each fillets as i (i)}
    {@const pos=griddleSpots[i]}
    {@const spot=restSpots[i]}
    {@const f=part(time-i)}
    {@const carry=ease(f,.15,.75)}
    {@const x=mix(panX+(pos[0]-146)*panScale,px+spot[0]*sz,carry)}
    {@const y=mix(panY+(pos[1]-113)*panScale,py+spot[1]*sz,carry)-24*arc(carry)}
    {@const df=part(dots-i)}
    {@const add=ease(df,.62,.77)}
    {@const melt=ease(p,.59+(i+.80)*.0645,.90+i*.021)}
    {#if f>0 && f<1}
      {@const slide=ease(f,.02,.15)-ease(f,.75,.94)}
      <g transform="translate({x+7+20*(1-slide)} {y+3-10*(1-slide)}) scale(.70)" opacity={ease(f,.01,.10)-ease(f,.86,.98)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({mix(pos[2],spot[2],carry)}) scale({mix(panScale,sz,carry)})">{@render fillet(id,1,1,.65)}{@render butterSpot(add,melt)}</g>
  {/each}
  {#if dots>0 && dots<4}
    {@const i=Math.min(3,Math.floor(dots))}
    {@const f=dots-i}
    {@const carry=ease(f,.10,.55)-ease(f,.8,.99)}
    {@const x=mix(bx,px+restSpots[i][0]*sz-3,carry)}
    {@const y=mix(by,py+restSpots[i][1]*sz-5,carry)-19*arc(carry)}
    <g transform="translate({x} {y-2}) rotate({-27*ease(f,.55,.72)}) scale(.65)">{@render spoon()}
      {#if f<.76}<g transform="translate(0 -3) scale({.59*(1-ease(f,.61,.76))})">{@render seasonedButter()}</g>{/if}
    </g>
  {/if}
{/snippet}

{#if step===5}{@render coat()}{:else if step===6}{@render grill()}{:else if step===7}{@render butteredPlate()}{/if}
