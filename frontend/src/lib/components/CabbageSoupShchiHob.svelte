<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { vessel, bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, part, mix, spoon, bowl } from './ZucchiniKitchen.svelte';
  import { bay, lid, stream } from './OssobucoFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bit, layer, liquid, pieces, greens, xAt, yAt, color, potatoToTest, type Vegetable } from './CabbageSoupShchiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=['onion'] as const;
  const potatoes=['potato'] as const;
  const tomatoes=['tomato'] as const;
  const leafX=197, leafY=88;
  const tested=pieces.potato[potatoToTest];
</script>

{#snippet pan(heat:number,broth:number,red:number)}
  <g transform="translate(160 93)">{@render vessel(heat)}{#if broth<1}{@render butterPool(1,0)}{/if}{@render liquid(broth,red)}</g>
{/snippet}
{#snippet vegetables(veg:readonly Vegetable[],soft:number,wet:number,turn=0)}
  <g transform="translate(160 93)">{#each veg as k (k)}{@render layer(k,soft,wet,turn)}{/each}</g>
{/snippet}
{#snippet brothBase(heat:number,spuds:boolean,tomato:number,skip=-1,potatoSoft=1)}
  {@render pan(heat,1,tomato)}{@render vegetables(onions,1,1)}{@render vegetables(greens,1,1)}
  {#if spuds}<g transform="translate(160 93)">{@render layer('potato',potatoSoft,1,0,skip)}</g>{/if}
  {#if tomato>0}{@render vegetables(tomatoes,tomato,1)}{/if}
{/snippet}
{#snippet leafAt(x:number,y:number,angle=0)}
  <g transform="translate({x} {y}) rotate({angle})">{@render bay()}</g>
{/snippet}
{#snippet boiling(t:number,heat:number,steamLevel:number)}
  <g transform="translate(160 93)">{@render bubbling(t,heat)}{@render vapour(t,steamLevel)}</g>
{/snippet}
{#snippet covered(amount:number,t:number)}
  {#if amount>0}
    <g transform="translate({160+53*(1-amount)} {93-155*(1-amount)}) rotate({-17*(1-amount)})">{@render lid()}</g>
    {#if amount>.98}<g transform="translate(76 88) rotate(-17) scale(.7)">{@render steam(t,.55)}</g>{/if}
  {/if}
{/snippet}

<!-- The plate pivots at its lip; each ingredient slides there before falling. -->
{#snippet tipIn(kinds:readonly Vegetable[],t:number,soft:number,wet:number,turn=0)}
  {@const rim=kinds.length>1 ? 62 : 46}
  {@const lipX=144}
  {@const lipY=57}
  {#if t<1}<g transform={tipPose(t,lipX,lipY,rim,67)}>{@render plate()}</g>{/if}
  {#each kinds as kind,g (kind)}
    {#each pieces[kind] as s (s.i)}
      {@const sx=kinds.length===1 ? s.x : (g-1)*.62+s.x*.36}
      {@const targetX=160+xAt(s,turn)}
      {@const targetY=93+yAt(s,kind,soft,wet,turn)}
      <g transform={feedPose(t,lipX,lipY,rim,sx,s.y*.83,.72*(1-sx)/2+.28*s.i/(pieces[kind].length-1),targetX,targetY)}>
        <g transform="rotate({s.angle*.48+turn*9})">{@render bit(kind,s.i,soft,wet)}</g>
      </g>
    {/each}
  {/each}
{/snippet}
{#snippet stir(t:number,turns:number)}
  {@const inPan=ease(t,0,.085)-ease(t,.89,1)}
  {@const a=Math.PI*2*turns*part(t,.085,.89)}
  {#if inPan>0}<g opacity={inPan}><WoodenSpoon x={160+58*Math.sin(a)} y={93+11*Math.cos(a)-33*(1-inPan)} angle={15+20*Math.sin(a)}/></g>{/if}
{/snippet}

{#snippet stock(t:number)}
  {@const poured=ease(t,.22,.79)}
  {@const tip=ease(t,.045,.22)-ease(t,.81,.97)}
  {@const h=mix(-25,118,poured)}
  {@const slope=(h+43)/37*tip}
  {@const y=19+49*tip}
  {@const out=ease(t,.85,1)}
  <clipPath id="{id}-jug"><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z"/></clipPath>
  {@render stream(175,y,168,92,color(0),7.3,ease(t,.215,.28)-ease(t,.76,.83))}
  <g transform="translate({175+49*out} {y-33*out}) rotate({-Math.atan(slope)*180/Math.PI}) scale(.69) translate(37 43)" opacity={ease(t,0,.05)-out}>
    {@render jug(0,0,0)}
    {#if poured<1}<g clip-path="url(#{id}-jug)"><path d="M-47 {h-47*slope} L37 {h+37*slope} V355 H-47Z" fill={color(0)} stroke="none"/><path d="M-47 {h-47*slope} L37 {h+37*slope}" stroke="#ffe0a2" stroke-width="2"/></g>{/if}
    <path d="M14 -25 h9 m-7 11 h6 m-10 11 h9 m-8 12 h6" fill="none" stroke="#eeeedd" stroke-width="2"/>
  </g>
  <g opacity={ease(t,0,.06)-out}>
    <rect x="101" y="24" width="53" height="21" rx="7" fill="#fff3d8" stroke="#997e55" stroke-width="1.3"/>
    <text x="127.5" y="38.5" text-anchor="middle" font-size="12" font-family="system-ui,sans-serif" font-weight="bold" fill="#554634" stroke="none">8 cups</text>
  </g>
{/snippet}

{#snippet tomatoBoil(t:number,canned:boolean)}
  {@const feed=part(t,.02,.66)}
  {@const tint=ease(feed,.35,.92)*(canned?.94:.67)}
  {@const heat=ease(t,.32,.71)}
  {@const boil=ease(t,.64,.94)}
  {@render pan(.32+.68*heat,1,tint)}{@render vegetables(onions,1,1)}{@render vegetables(greens,1,1)}{@render vegetables(potatoes,1,1)}
  {#if canned}
    {@const tip=ease(feed,.04,.30)-ease(feed,.81,1)}
    {@const leave=ease(feed,.85,1)}
    {#if feed<1}<g transform="translate({144-54*leave} {48-39*leave}) rotate({112*tip}) scale(.94) translate(-19 0)" opacity={1-leave}>{@render openedCan('tomato',1-ease(feed,.29,.80))}</g>{/if}
    {@render stream(144,48,156,94,'#ce6948',7,ease(feed,.25,.33)-ease(feed,.74,.83))}
    {#each pieces.tomato as s (s.i)}
      {@const at=.30+.37*s.i/(pieces.tomato.length-1)}
      {@const fall=part(feed,at,at+.18)}
      {#if feed>at}<g transform="translate({mix(145,160+xAt(s,0),fall)} {mix(49,93+yAt(s,'tomato',0,1,0),fall*fall)}) rotate({s.angle*.48+64*(1-fall)})">{@render bit('tomato',s.i,0,1)}</g>{/if}
    {/each}
  {:else}{@render tipIn(tomatoes,feed,0,1)}{/if}
  {@render leafAt(leafX,leafY)}{@render boiling(t,.10*(1-heat)+boil,.31+.64*boil)}
{/snippet}

{#if step===7 || step===8}
  {@const onion=step===7}
  {@const feed=part(p,.015,onion?.40:.43)}
  {@const cook=ease(p,.34,.92)}
  {@const st=part(p,.36,.95)}
  {@const turn=Math.sin(6*Math.PI*part(st,.085,.89))*cook}
  {@render pan(.80,0,0)}
  {#if !onion}{@render vegetables(onions,1,0,turn)}{/if}
  {@render tipIn(onion?onions:greens,feed,cook,0,turn)}
  {@render boiling(p,.04+.08*cook,.12+.38*cook)}{@render stir(st,3)}
  {#if !onion && p>.40}<g opacity={ease(p,.40,.48)}>{@render clock(59,42,'3 min',cook)}</g>{/if}
{:else if step===9}
  {@const add=part(p,.21,.76)}
  {@const level=ease(add,.22,.79)}
  {@const drop=part(p,.11,.235)}
  {@const off=ease(p,.18,.28)}
  {@const boil=ease(p,.71,.96)}
  {@render pan(.80+.2*ease(p,.49,.70),level,0)}{@render vegetables(onions,1,level)}{@render vegetables(greens,1,level)}
  {#if off<1}<g transform="translate({160+63*off} {42-28*off}) rotate({-38*ease(p,.045,.14)}) scale(.9)" opacity={1-off}>{@render spoon()}</g>{/if}
  {@render leafAt(mix(160,leafX,drop),mix(40,leafY,drop*drop),13*(1-drop))}
  {#if add>0 && add<1}{@render stock(add)}{/if}
  {@render boiling(p,.08+boil*.92,.28+.69*boil)}
{:else if step===10 || step===12}
  {@const potato=step===12}
  {@const reduce=ease(p,.06,.33)}
  {@const uncover=potato?ease(p,.65,.76):0}
  {@const cover=ease(p,.035,.28)-uncover}
  {@const elapsed=part(p,.29,potato?.65:.95)}
  {@const test=potato?part(p,.74,.98):0}
  {@const dip=ease(test,.08,.28)}
  {@const lift=ease(test,.32,.55)-ease(test,.63,.79)}
  {@const exit=ease(test,.81,.99)}
  {@const x=160+xAt(tested,0)}
  {@const y=93+yAt(tested,'potato',1,1,0)}
  {@render brothBase(1-.68*reduce,potato,0,potato?potatoToTest:-1,elapsed)}
  {#if potato}<g transform="translate({x} {y-17*lift}) rotate({tested.angle*.48})">{@render bit('potato',potatoToTest,elapsed,1)}</g>{/if}
  {@render leafAt(leafX,leafY)}{@render boiling(p,1-.80*reduce,.85-.53*reduce)}{@render covered(cover,p)}
  {#if p>.245}<g opacity={ease(p,.245,.31)}>{@render clock(55,39,potato?'10 min':'15 min',elapsed)}</g>{/if}
  {#if potato && test>0 && exit<1}<g transform="translate({x+16*(1-dip)+11*exit} {y-30*(1-dip)-17*lift-33*exit+2*dip}) scale(.82)" opacity={ease(test,0,.13)-exit}>{@render fork()}</g>{/if}
{:else if step===11}
  {@const feed=part(p,.19,.68)}
  {@const heat=ease(p,.45,.69)}
  {@const boil=ease(p,.66,.94)}
  {@render brothBase(.32+.68*heat,false,0)}
  {#if p>=.14}<g opacity={ease(p,.14,.19)}>{@render tipIn(potatoes,feed,0,1)}</g>{/if}
  {@render leafAt(leafX,leafY)}{@render boiling(p,.18*(1-heat)+boil,.4+.58*boil)}{@render covered(1-ease(p,.015,.19),p)}
{:else if step===13}
  <!-- Separate pots show the fresh and canned options, rather than adding tomatoes twice. -->
  {@const split=ease(p,0,.11)-ease(p,.82,.97)}
  {@const t=part(p,.11,.94)}
  <g transform="translate({160-79*split} {93+22*split}) scale({1-.47*split}) translate(-160 -93)">{@render tomatoBoil(t,false)}</g>
  {#if split>0}
    <g transform="translate({mix(400,242,split)} 115) scale(.53) translate(-160 -93)">{@render tomatoBoil(t,true)}</g>
    <g opacity={split}>
      <rect x="143" y="73" width="34" height="21" rx="10" fill="#fff3d8" stroke="#997e55" stroke-width="1.3"/>
      <text x="160" y="87.5" text-anchor="middle" font-size="13" font-weight="bold" font-family="system-ui,sans-serif" fill="#554634" stroke="none">or</text>
    </g>
  {/if}
{:else if step===14}
  {@const lower=ease(p,.025,.31)}
  {@const elapsed=part(p,.28,.96)}
  {@const red=.67+.33*elapsed}
  {@render pan(1-.68*lower,1,red)}{@render vegetables(onions,1,1)}{@render vegetables(greens,1,1)}{@render vegetables(potatoes,1,1)}{@render vegetables(tomatoes,elapsed,1)}
  {@render leafAt(leafX,leafY)}{@render boiling(p,1-.79*lower,.96-.5*lower)}
  {#if lower>0}<g opacity={lower}>{@render clock(55,39,'5 min',elapsed)}</g>{/if}
{:else if step===15}
  {@const dip=ease(p,.02,.15)}
  {@const scoop=ease(p,.14,.20)}
  {@const lift=ease(p,.2,.39)}
  {@render brothBase(.32,true,1)}{@render leafAt(leafX,leafY)}{@render boiling(p,.17,.50)}
  {#if p<.40}<g transform="translate({mix(139,73,lift)} {mix(61,94,dip)-108*lift}) rotate({-8-10*lift}) scale(.91)">
    {@render spoon()}
    {#if scoop>0}<ellipse rx={12*scoop} ry={5.5*scoop} transform="rotate(-20)" fill={color(1)} stroke="none"/><g opacity={scoop} transform="rotate(-21) scale(.52)">{@render bit('cabbage',3,1,1)}</g>{/if}
  </g>{/if}
  {#if p>=.39}{@render seasoning(part(p,.39,.69),'salt',135,93,35)}{/if}
  {#if p>=.68}{@render seasoning(part(p,.68,.98),'pepper',184,94,34)}{/if}
{:else if step===16}
  {@const reach=ease(p,.055,.23)}
  {@const close=ease(p,.23,.32)}
  {@const move=ease(p,.34,.72)}
  {@const release=part(p,.70,.82)}
  {@const leave=ease(p,.80,.98)}
  {@const x=mix(leafX,264,move)}
  {@const y=mix(leafY,48,move)-13*Math.sin(Math.PI*move)}
  {@render brothBase(.32,true,1)}{@render seasoning(1,'salt',135,93,35)}{@render seasoning(1,'pepper',184,94,34)}{@render boiling(p,.17,.51)}
  <g transform="translate(265 57) scale(.49)">
    {@render bowl()}
    <path d="M-39 1 q9 -11 17 -4 t17 -2 q7 -7 15 -2 M-25 5 q8 -8 17 -3 t18 -1" fill="none" stroke="#ad8054" stroke-width="4.3"/>
    <path d="M-19 -3 q9 -10 19 -3 t18 0 q8 -7 15 -4" fill="none" stroke="#d38441" stroke-width="4.3"/>
  </g>
  {@render leafAt(x,y+9*release*release,20*move)}
  {#if leave<1}<g transform="translate({x-20*(1-reach)+17*leave} {y-34*(1-reach)-28*leave}) rotate(4) scale(.65)" opacity={ease(p,0,.075)-leave}>{@render tongs(1-close+ease(p,.7,.83))}</g>{/if}
{/if}
