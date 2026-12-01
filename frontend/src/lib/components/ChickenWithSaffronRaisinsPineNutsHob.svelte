<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oilBottle, cover, steam } from './ChickenCouscousTools.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { crystals, mill } from './IrishStewFood.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  import { hob, gravy, stock, joint, cuts, onPlate, seasoning, restingPlate, bits, base, simmer, legPan } from './ChickenWithSaffronRaisinsPineNutsFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const pi=Math.PI;
</script>

{#snippet panPiece(i:number,braised=0)}
  <g transform="translate({cuts[i][0]} {cuts[i][1]}) rotate({cuts[i][2]}) scale(.83)">{@render joint(id,i,1,braised,1)}</g>
{/snippet}
{#snippet heldPiece(i:number)}
  <g transform="translate({onPlate[i][0]} {onPlate[i][1]}) rotate({onPlate[i][2]}) scale(.53)">{@render joint(id,i,1,0,1)}</g>
{/snippet}
{#snippet transfer(i:number,f:number,out:boolean)}
  {@const lift=ease(f,.17,.80)}
  {@const grip=ease(f,.015,.15)-ease(f,.81,.97)}
  {@const n=out?lift:1-lift}
  {@const x=mix(cuts[i][0],onPlate[i][0],n)}
  {@const y=mix(cuts[i][1],onPlate[i][1],n)-24*Math.sin(pi*lift)}
  <g transform="translate({x} {y}) rotate({cuts[i][2]+8*Math.sin(pi*lift)}) scale({mix(.83,.53,n)})">{@render joint(id,i,1,0,1)}</g>
  {#if grip>0}<g transform="translate({x-3} {y-2-11*(1-grip)}) rotate(-18) scale(.60)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>{/if}
{/snippet}
{#snippet stir(t:number)}
  {@const dip=ease(t,0,.12)-ease(t,.86,1)}
  {@const theta=ease(t,.1,.89)*pi*2}
  {#if dip>0}<g opacity={Math.min(1,dip*2)}><WoodenSpoon x={146+53*Math.cos(theta)} y={119+14*Math.sin(theta)-26*(1-dip)} angle={27+14*Math.sin(theta)}/></g>{/if}
{/snippet}
{#snippet finished(reduction:number,glaze:number)}
  {@render legPan(id,.26,reduction,glaze)}
  {@render panPiece(4,glaze*.82)}{@render panPiece(5,glaze*.82)}
{/snippet}

{#if step===3}
  {@const heat=ease(p,.02,.37)}
  {@const t=.30*part(p,.40,.96)}
  {@render hob(heat,0,0)}
  {@const spread=ease(t,.061,.205)}
  {#if spread>0}<g transform="translate({mix(159,146,spread)} 120) scale({Math.sqrt(spread)})">{@render oil(.73)}</g>{/if}
  {#if p>=.35}<g opacity={ease(p,.35,.4)}>{@render oilBottle(t)}</g>{/if}
{:else if step===4}
  {@const flips=6*part(p,.17,.45)}
  {@const away=6*part(p,.62,.97)}
  {@const second=part(p,.44,.60)}
  {@render hob(1,.73-.37*ease(p,0,.62),.82*ease(p,.08,.56))}
  {#if p>=.53}<g transform="translate({218+120*(1-ease(p,.53,.62))} 49) scale(.80 1.0)">{@render restingPlate(.84*ease(p,.68,.96))}</g>{/if}
  {#each cuts as c,i (c)}
    {#if p<.62}
      {@const f=flips-i}
      {@const turn=ease(f,.16,.80)}
      {@const up=Math.sin(pi*turn)}
      {@const grip=ease(f,.01,.16)-ease(f,.80,.99)}
      <g transform="translate({c[0]} {c[1]-11*up}) rotate({c[2]+9*up}) scale(.83 {.83*(1-.88*up)})">{@render joint(id,i,.17*ease(p,0,.15)+.71*ease(turn,.41,.62)+.12*second,0,turn)}</g>
      {#if grip>0}<g transform="translate({c[0]-3} {c[1]-11*up-2-13*(1-grip)}) rotate(-16) scale(.6)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>{/if}
    {:else}{@render transfer(i,away-i,true)}{/if}
  {/each}
  {#if p<.61}{@render clock(59,42,'5 min',p<.45?part(p,0,.17):second)}{/if}
{:else if step===5 || step===6}
  {@const onion=step===5}
  {@const turn=part(p,onion?.49:.65,.96)}
  {@const revolution=ease(turn,.1,.89)}
  {@render hob(onion?1-.44*ease(p,0,.16):.56,.36,.82)}
  {@render bits('onion',onion?part(p,.12,.52):1,revolution,onion?revolution:1)}
  {#if !onion}
    {@render bits('garlic',part(p,.01,.32),revolution,ease(p,.65,.95))}
    {#if p>=.32}<g opacity={ease(p,.32,.35)}>{@render bits('saffron',part(p,.35,.66),revolution)}</g>{/if}
  {/if}
  {@render stir(turn)}
  {#if turn>0}<g class:range-time={!onion}>{@render clock(54,41,onion?'3 min':'3–4 min',turn)}</g>{/if}
{:else if step===7}
  {@const pouring=part(p,.01,.45)}
  {@const wet=ease(pouring,.34,.81)}
  {@const reduce=ease(p,.47,.94)}
  {@render hob(.51,.36,.82)}{@render gravy(wet*(1-.43*reduce),.28+.72*reduce,mix(157,146,wet))}{@render base()}
  {@render simmer(p,wet*(.50-.30*reduce))}
  {@render pourCup(pouring,169,61,157,120,'#cb9144',1,.84)}
  {#if p>.45}<g class="range-time">{@render clock(56,44,'3–5 min',reduce)}</g><g opacity={.75*ease(p,.45,.56)}>{@render steam(170,93,p)}</g>{/if}
{:else if step===8}
  {@const move=4*part(p,.025,.38)}
  {@const exit=ease(p,.38,.48)}
  {@const pour=part(p,.42,.65)}
  {@const wet=ease(pour,.34,.81)}
  {@render hob(.50,.36,.78)}{@render stock(wet,0)}{@render base()}
  {#if exit<1}<g transform="translate({143*exit} {-16*exit})"><g transform="translate(218 49) scale(.8 1)">{@render restingPlate(.84)}</g>{@render heldPiece(4)}{@render heldPiece(5)}</g>{/if}
  {#if p>=.64}<g opacity={ease(p,.64,.656)}>{@render bits('thyme',part(p,.654,.81))}</g>{/if}
  {#if p>=.805}<g opacity={ease(p,.805,.82)}>{@render bits('raisin',part(p,.82,.99))}</g>{/if}
  {#each cuts as c,i (c)}{#if i<4}{@render transfer(i,move-i,false)}{/if}{/each}
  {#if p>=.42}<g opacity={ease(p,.42,.436)}>{@render pourCup(pour,169,61,157,120,'#e1ba76',1,.84)}</g>{/if}
{:else if step===9}
  {@const coverDown=ease(p,.07,.39)}
  {@const cook=ease(p,.39,.96)}
  {@render legPan(id,.5-.25*ease(p,.01,.32),.13*cook,.64*cook)}{@render simmer(p,.19)}
  {@render cover(1-coverDown,.84*cook)}
  {#if coverDown>.96}{@render clock(57,42,'20 min',cook)}<g opacity={.74*cook}>{@render steam(224,105,p)}</g>{/if}
{:else if step===12}
  {@const lid=ease(p,.015,.24)}
  {@const enter=ease(p,.13,.26)}
  {@const move=2*part(p,.26,.61)}
  {@const tilt=ease(p,.62,.75)-ease(p,.87,.96)}
  {@const drain=ease(p,.71,.879)}
  {@const out=ease(p,.89,.99)}
  {@const tip=-27*tilt}
  {@const rad=tip*pi/180}
  {@const lipX=218-86*.8*Math.cos(rad)}
  {@const lipY=49-86*.8*Math.sin(rad)}
  {@render legPan(id,.25,.13,.64)}{@render simmer(p,.19)}
  {#if lid<1}{@render cover(lid,.84*(1-lid))}{/if}
  {#if enter>0 && out<1}<g transform="translate({(1-enter+out)*133} {-18*(1-enter+out)})">
    <g transform="translate(218 49) rotate({tip}) scale(.8 1)">{@render restingPlate(.84*(1-drain),ease(p,.63,.74))}</g>
    {#if enter<1}{@render heldPiece(4)}{@render heldPiece(5)}{/if}
  </g>{/if}
  {#if enter>=1}{#each [4,5] as i (i)}{@render transfer(i,move-(i-4),false)}{/each}{/if}
  {#if p>.72 && p<.89}
    {@const head=part(p,.72,.75)}
    {@const tail=part(p,.856,.89)}
    <path d="M{mix(lipX,155,tail)} {mix(lipY,123,tail)} L{mix(lipX,155,head)} {mix(lipY,123,head)}" stroke="#b57c42" stroke-width="3.7" fill="none"/>
    {#if head===1}<ellipse cx="155" cy="123" rx={3+7*part(p,.75,.89)} ry="2.3" fill="none" stroke="#ebbc70" stroke-width="1.3"/>{/if}
  {/if}
{:else if step===13}
  {@const cook=ease(p,.03,.96)}
  {@render finished(.13+.87*cook,.64+.36*cook)}{@render simmer(p,.34-.11*cook)}
  {@render steam(182,94,p)}{@render clock(55,43,'10 min',cook)}
{:else if step===14}
  {@render finished(1,1)}{@render simmer(p,.15)}
  {@render crystals(part(p,.01,.48),106,58,120,56,false,seasoning)}{@render mill(part(p,.48,.96),202,68,120,55,seasoning)}
{/if}

<style>
  .range-time :global(rect) { width: 68px; }
  .range-time :global(text) { transform: translateX(6px); }
</style>
