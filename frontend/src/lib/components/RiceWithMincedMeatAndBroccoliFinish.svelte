<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { kettle, water } from './BeefStewFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { crumbs, sauce, oil, soyPool, meatBit, veggies, riceLayer, portionOfDish, pouringBowl, stir, blackPepper } from './RiceWithMincedMeatAndBroccoliFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const powder = Array.from({length:14},(_,i)=>({x:Math.cos(i*2.4)*Math.sqrt(i+.5),y:Math.sin(i*2.4)*Math.sqrt(i+.5)}));
  const helpings = [
    { x: 41, y: 108, tx: 203, ty: 81 }, { x: 79, y: 109, tx: 227, ty: 88 },
    { x: 43, y: 121, tx: 215, ty: 144 }, { x: 79, y: 121, tx: 241, ty: 151 },
  ];
</script>

{#snippet pan(heat: number)}
  {@render burner(146,169,heat)}<Skillet />
{/snippet}

{#snippet stockPowder(t:number,i:number,dissolve:number)}
  {@const enter = ease(t,0,.24)}
  {@const tip = ease(t,.25,.57)}
  {@const empty = ease(t,.37,.67)}
  {@const away = ease(t,.70,1)}
  {@const x = 130+i*19}
  {#if t>0 && t<1}
    <g transform="translate({x-47*(1-enter)-39*away} {68-9*(1-enter)-4*away}) rotate({-56*tip}) scale(.83)" opacity={enter*(1-away)}>
      {@render spoon()}
      <g transform="scale({1-empty})"><path d="M-12 2 Q-13 -2 -8 -4 Q-4 -9 0 -7 Q7 -10 12 -5 Q15 -2 8 1 Q1 5 -10 5Z" fill="#d5b55d" stroke="#ad9352" stroke-width="1.2" /><path d="m-7 0 2 -1 m6 -3 2 -1 m2 4 2 -1" stroke="#709050" stroke-width="1.7" /></g>
    </g>
  {/if}
  {#each powder as s,j (s)}
    {@const fall = ease(t,.35+j*.016,.60+j*.022)}
    {#if fall>0 && dissolve<1}<ellipse cx={mix(x-5,x+s.x*4,fall)} cy={mix(68,118+s.y*2,fall*fall)} rx="2.0" ry="1.35" fill={j%5===1?'#789354':'#d6b45e'} stroke="none" opacity={1-dissolve} />{/if}
  {/each}
{/snippet}

{#snippet addRiceAndStock()}
  {@const rice = part(p,0,.31)}
  {@const stock = part(p,.30,.62)*2}
  {@const pour = part(p,.61,.97)}
  {@const swell = ease(pour,.24,.82)}
  {@const tilt = ease(pour,.04,.32)-ease(pour,.82,1)}
  {@const lipX = 217-30*tilt}
  {@const lipY = 37+25*tilt}
  {@render pan(.63)}{@render oil(.57*2**.68,1,p)}
  {@render pouringBowl(rice)}
  {@render riceLayer(rice,0,swell,0)}{@render veggies(1,1)}
  {@render stockPowder(part(stock,0,1),0,swell)}{@render stockPowder(part(stock,1,2),1,swell)}
  {#if pour>0 && pour<1}
    {@render stream(lipX,lipY,177,119,water,5.1,ease(pour,.20,.29)-ease(pour,.77,.85))}
    <g transform="translate({lipX} {lipY}) rotate({-43*tilt}) scale(.56) translate(66 42)" opacity={ease(pour,0,.08)-ease(pour,.89,1)}>
      {@render kettle(.86*(1-swell),.85,p,`${id}-pour`,tilt)}
    </g>
  {/if}
  <g transform="translate(175 90)">{@render steam(p,.6*swell)}</g>
{/snippet}

{#snippet returnedMeat(t:number,fold:number)}
  {@const tilt = ease(t,.03,.35)}
  {@const a = 34*tilt*Math.PI/180}
  {@const amount = ease(t,.24,.92)}
  {@const gone = ease(t,.87,1)}
  {#if t<1}
    <g transform="translate({114-45*gone} {67-45*gone}) rotate({34*tilt}) scale(.67) translate(-65 0)" opacity={1-gone}>
      {@render bowl()}{@render soyPool(20*tilt,-2,61,13,1-amount)}
    </g>
    {@render stream(114,67,133,118,sauce,4.6,ease(t,.28,.41)-ease(t,.81,.92))}
  {/if}
  <g opacity={1-fold}>{@render soyPool(133,118,39,13,amount)}</g>
  {#each crumbs as s (s.i)}
    {@const tiltSlide = ease(t,.12+s.i*.009,.31+s.i*.009)}
    {@const drop = ease(t,.31+s.i*.009,.48+s.i*.010)}
    {@const dx = (s.x*50-65)*(1-tiltSlide)}
    {@const dy = (-4+s.y*8)*(1-tiltSlide)}
    {@const startX = 114+.67*(dx*Math.cos(a)-dy*Math.sin(a))}
    {@const startY = 67+.67*(dx*Math.sin(a)+dy*Math.cos(a))}
    {@const landedX = mix(133+37*s.x,146+81*s.x,fold)}
    {@const landedY = mix(117+10*s.y,119+23*s.y,fold)}
    <g transform="translate({mix(startX,landedX,drop)+5*Math.sin(3*Math.PI*fold)*Math.cos(s.i)} {mix(startY,landedY,drop*drop)-4*Math.sin(Math.PI*fold)*(1+s.y)}) rotate({s.angle+34*tilt*(1-drop)+fold*s.y*15}) scale({mix(.62,.85,drop)})">{@render meatBit(s.i,1,1)}</g>
  {/each}
{/snippet}

{#snippet mixed(pepper: number)}
  {@render riceLayer(1,1,0,1)}{@render veggies(1,1)}{@render returnedMeat(1,1)}
  {#if pepper>0}{@render blackPepper(pepper,155,0)}{/if}
{/snippet}

{#snippet taste()}
  {@const taste = part(p,.02,.48)}
  {@const dip = ease(taste,.04,.40)}
  {@const lift = ease(taste,.44,.93)}
  {@const season = part(p,.46,.91)}
  {@render pan(.30)}{@render mixed(0)}
  <!-- The salt is available but stays upright: the cook decides after tasting. -->
  <g transform="translate(274 145) rotate(178) scale(.72) translate(-100 -43)">{@render shaker(100,false,0)}</g>
  {#if taste<1}
    <g transform="translate({mix(188,152,dip)+42*lift} {mix(56,117,dip)-58*lift}) rotate({8-13*lift}) scale(.94)" opacity={1-ease(taste,.82,1)}>
      {@render spoon()}
      {#if dip>.97}<g transform="translate(-1 -2) scale(.42)">{@render portionOfDish(1)}</g>{/if}
    </g>
  {/if}
  {@render blackPepper(season,155,0)}
  <g transform="translate(149 88)">{@render steam(p,.50)}</g>
{/snippet}

{#snippet serve()}
  {@const open = ease(p,.01,.18)}
  {@const scoops = part(p,.16,.94)*4}
  <g transform="translate(61 114) scale(.54) translate(-146 -120)">
    {@render pan(0)}
    <mask id="{id}-remaining" maskUnits="userSpaceOnUse" x="48" y="84" width="198" height="70">
      <rect x="48" y="84" width="198" height="70" fill="white" stroke="none" />
      {#each helpings as h,i (h)}
        {@const scooped = ease(scoops,i+.12,i+.28)}
        <ellipse cx={146+(h.x-61)/.54} cy={120+(h.y-114)/.54} rx={68*scooped} ry={31*scooped} fill="black" stroke="none" />
      {/each}
    </mask>
    <g mask="url(#{id}-remaining)">{@render mixed(1)}</g>
  </g>
  <g transform="translate(216 86) scale(.98 1.03)">{@render plate()}</g>
  <g transform="translate(229 148) scale(1.09 1.17)">{@render plate()}</g>
  {#each helpings as h,i (h)}
    {@const t = part(scoops,i,i+1)}
    {@const fly = ease(t,.18,.77)}
    {@const set = ease(t,.72,.83)}
    {@const x = mix(h.x,h.tx,fly)}
    {@const y = mix(h.y,h.ty,fly)-24*Math.sin(Math.PI*fly)}
    {#if t>0 && t<1}
      {@const approach = 1-ease(t,0,.18)}
      {@const leave = ease(t,.82,1)}
      <g transform="translate({x+17*approach+14*leave} {y+3-15*approach-8*leave}) rotate({-10-14*set}) scale({mix(.88,1.05,fly)})" opacity={1-leave}>{@render spoon()}</g>
    {/if}
    {#if t>.12}<g transform="translate({x} {y-2*set}) rotate({-6+sineTurn(fly,i)}) scale({mix(.58,.93,fly)})" opacity={ease(t,.12,.22)}>{@render portionOfDish(i)}</g>{/if}
  {/each}
  <g transform="translate(61 114) scale(.54) translate(-146 -120)">{@render cover(open,.6*(1-open))}</g>
  {#if scoops>.75}<g transform="translate(217 67)">{@render steam(p,.62*ease(scoops,.75,1.05))}</g>{/if}
  {#if scoops>2.75}<g transform="translate(227 129)">{@render steam(p,.82*ease(scoops,2.75,3.05))}</g>{/if}
{/snippet}

<script module lang="ts">
  function sineTurn(fly: number,i:number) { return 7*Math.sin(Math.PI*fly)+(i%2?12:2)*fly; }
</script>

{#if step===13}
  {@const heat = ease(p,.09,.91)}
  <g transform="translate(164 106) scale(1.22)">
    <path d="M-51 44 Q-25 37 41 41 Q51 42 51 49 L50 54 Q1 65 -52 54Z" fill="#434e52" />
    <path d="M47 54 q21 12 46 3" fill="none" stroke="#7c8784" stroke-width="3.2" /><circle cx="33" cy="50" r="2.4" fill={heat>.04?'#e98d43':'#777c78'} />
    {@render kettle(.86,heat,p,`${id}-boil`)}
    <text x="5" y="-6" text-anchor="end" font-size="10" font-family="sans-serif" font-weight="bold" fill="#33575a" stroke="none">750 ml</text>
  </g>
{:else if step===14}
  {@render addRiceAndStock()}
{:else if step===15}
  {@const lid = 1-ease(p,.02,.20)+ease(p,.70,.80)}
  {@const absorb = ease(p,.24,.89)}
  {@const turn = part(p,.78,.98)}
  {@render pan(.43)}
  {@render riceLayer(1,absorb,1-absorb,0,Math.sin(turn*4*Math.PI))}
  {@render veggies(1,1,Math.sin(turn*4*Math.PI))}
  {@render bubbles(p,146,119,82,21,(1-absorb)*.65)}
  {@render cover(lid,(1-lid)*ease(p,.14,.48))}{@render stir(turn)}
  {#if p>.14}<g opacity={ease(p,.14,.24)}>{@render timer('12 min',part(p,.19,.91))}</g>{/if}
  <g transform="translate(165 {lid>.9?88:69})">{@render steam(p,.55)}</g>
{:else if step===16}
  {@const pour = part(p,0,.57)}
  {@const fold = part(p,.48,.98)}
  {@render pan(.34)}
  {@render riceLayer(1,1,0,fold,Math.sin(3*Math.PI*fold))}{@render veggies(1,1,Math.sin(3*Math.PI*fold))}
  {@render returnedMeat(pour,fold)}{@render stir(fold,true)}
  <g transform="translate(151 88)">{@render steam(p,.48)}</g>
{:else if step===17}
  {@render taste()}
{:else if step===18}
  {@const off = ease(p,.02,.22)}
  {@const close = ease(p,.09,.33)}
  {@render pan(.30*(1-off))}{@render mixed(1)}
  {@render cover(1-close,close*(.3+.5*ease(p,.33,.79)))}
  {#if close>.12}<g opacity={ease(close,.12,.9)}>{@render timer('5–10 min',part(p,.33,.97))}</g>{/if}
  <g transform="translate(173 71)">{@render steam(p,.46-.30*ease(p,.38,.96))}</g>
{:else if step===19}
  {@render serve()}
{/if}
