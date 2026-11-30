<svelte:options namespace="svg" />

<script lang="ts">
  import Peppers from './PaprikaCreamPorkStewPeppers.svelte';
  import Prep from './PaprikaCreamPorkStewPrep.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, cover } from './ChickenCouscousTools.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { pot } from './AjiFood.svelte';
  import { strip } from './MejadraKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { softButter, butter, pepperRibbon, potatoCube, porkCube } from './PaprikaCreamPorkStewFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const meat = [[-53,-10],[-24,-16],[11,-17],[45,-12],[-66,4],[-28,2],[5,0],[61,3],[-37,17],[0,17],[36,14]];
  const turnedPieces = [1,6,9,7];
  const onion = [[-44,-15],[-9,-11],[37,-14],[-60,0],[-13,3],[30,3],[59,8],[-44,11],[13,16]];
  const reds = [[-48,-13],[1,-10],[47,-8],[-59,6],[-8,4],[32,5],[-19,18]];
  const potatoes = [[-49,-11],[-23,-17],[8,-17],[38,-14],[-58,2],[-29,-2],[0,-3],[26,1],[54,2],[-37,10],[-8,11],[22,12]];
  const grains = Array.from({length:29},(_,i)=>({x:Math.cos(i*2.4)*Math.sqrt((i+.5)/29), y:Math.sin(i*2.4)*Math.sqrt((i+.5)/29)}));
  const sauce = '#dda477';
  function transit(t: number,i: number) { return ease(t,.06+i*.022,.59+i*.022); }
  function liquid(c: number) { return `rgb(${mix(165,224,c)} ${mix(112,173,c)} ${mix(73,132,c)})`; }
</script>

{#snippet pan(heat: number)}
  {@render burner(146,169,heat)}<Skillet />
{/snippet}
{#snippet sidePot(heat: number)}
  {@render burner(160,177,heat)}{@render pot('#776d60',false)}
{/snippet}
{#snippet prepBowl(t: number,x: number,y: number,rawPork = false)}
  {@const leave = ease(t,.84,1)}
  {#if leave<1}<g transform="translate({x-48*leave} {y-26*leave}) rotate({-5+11*ease(t,.1,.76)}) scale(.57 .52)" opacity={1-leave}>
    {#if rawPork}
      <ellipse rx="74" ry="27" fill="#d78d82" stroke="#965d57" />
      <ellipse rx="63" ry="18" fill="#f3ddd1" stroke="#ad7469" />
    {:else}{@render bowl()}{/if}
  </g>{/if}
{/snippet}
{#snippet meatPieces(load = 1, sear = 1, stir = 0, cream = 0, served = 0)}
  {#each meat as xy,i (xy)}
    {@const drop = transit(load,i)}
    {@const slot = turnedPieces.indexOf(i)}
    {@const turn = slot<0 ? ease(sear,.03+(i%4)*.13,.53+(i%4)*.13) : ease(sear*4-slot,.23,.7)}
    {@const flip = slot<0 ? 0 : Math.sin(Math.PI*turn)}
    {@const size = (.73+.16*drop)*(i===5 || i===6 || i===9 ? 1-served : 1)}
    {@const sway = Math.sin(Math.PI*2*stir)*Math.sin(Math.PI*stir)}
    {@const x = mix(63+xy[0]*.39,146+xy[0]+7*sway,drop)}
    {@const y = mix(53+xy[1]*.45,118+xy[1]+4*sway*Math.cos(i),drop)-17*Math.sin(Math.PI*drop)-10*flip}
    <g transform="translate({x} {y}) rotate({i%3*9-8+12*flip}) scale({size} {size*(1-.55*flip)})">{@render porkCube(turn,cream)}</g>
  {/each}
{/snippet}
{#snippet onionPieces(load = 1, wilt = 1, stir = 0, served = 0)}
  {#each onion as xy,i (xy)}
    {@const fall = transit(load,i)}
    {@const wave = Math.sin(stir*Math.PI*2+i*.2)*Math.sin(stir*Math.PI)}
    <g transform="translate({mix(62+xy[0]*.37,146+xy[0]+9*wave,fall)} {mix(53+xy[1]*.45,119+xy[1]+3*wave,fall)-16*Math.sin(fall*Math.PI)}) rotate({i%4*17-24+13*wave}) scale({(.69+.17*fall)*(i===4 ? 1-served : 1)})">{@render strip(i,wilt*.24)}</g>
  {/each}
{/snippet}
{#snippet pepperPieces(load: number,stir: number,served = 0)}
  {#each reds as xy,i (xy)}
    {@const drop = transit(load,i)}
    {@const wave = Math.sin(2*Math.PI*stir+i*.25)*Math.sin(stir*Math.PI)}
    <g transform="translate({mix(63+xy[0]*.38,146+xy[0]+7*wave,drop)} {mix(51+xy[1]*.5,118+xy[1]+3*wave,drop)-17*Math.sin(drop*Math.PI)}) rotate({i%3*22-24+8*wave}) scale({.82*(i===1 || i===4 ? 1-served : 1)})">{@render pepperRibbon(i)}</g>
  {/each}
{/snippet}
{#snippet potatoPieces(load = 1,cook = 1,dust = 0,stir = 0)}
  {#each potatoes as xy,i (xy)}
    {@const drop = transit(load,i)}
    {@const wave = Math.sin(stir*Math.PI*2+i*.2)*Math.sin(stir*Math.PI)}
    <g transform="translate({mix(63+xy[0]*.39,160+xy[0]+7*wave,drop)} {mix(51+xy[1]*.43,113+xy[1]+3*wave,drop)-22*Math.sin(drop*Math.PI)}) rotate({-7+i%3*6+14*wave}) scale(.91)">
      {@render potatoCube(cook,ease(dust,.18+i*.033,.48+i*.033))}
    </g>
  {/each}
{/snippet}
{#snippet sauceBed(level: number,cream = 0)}
  {#if level>0}<ellipse cx={mix(172,146,level)} cy="120" rx={93*level} ry={30*level} fill={liquid(cream)} stroke="none" />{/if}
{/snippet}
{#snippet stirring(t: number,x: number,y: number)}
  {@const wave = Math.sin(t*Math.PI*3)}
  {#if t>0 && t<1}<g opacity={Math.min(1,t*18,(1-t)*18)}>
    <WoodenSpoon x={x+49*wave} y={y+9*Math.cos(t*Math.PI*3)-28*(1-ease(t,0,.1)+ease(t,.91,1))} angle={33+19*wave} />
  </g>{/if}
{/snippet}
{#snippet sprinkle(t: number,kind: 'salt'|'pepper'|'paprika',cx: number,cy: number,rx: number,ry: number)}
  {@const spice = kind==='paprika'}
  {@const shade = spice ? '#b65330' : kind==='pepper' ? '#4f4438' : '#fff1cb'}
  {#each grains as pos,i (pos)}
    {@const start = .12+i*.015}
    {@const fall = part(t,start,start+.24)}
    {#if t>start}
      <circle cx={mix(cx-36+72*(start-.12)/.42,cx+rx*pos.x,fall)} cy={mix(cy-57,cy+ry*pos.y,fall*fall)} r={spice ? 1.65 : 1.13} fill={shade} stroke="none" />
    {/if}
  {/each}
  {#if t>0 && t<1}
    {@const reach = ease(t,.03,.13)-ease(t,.77,.95)}
    {@const x = cx-36+72*part(t,.12,.54)}
    <g transform="translate(0 {-31*(1-reach)})" opacity={reach}>
      {#if spice}<g transform="translate({x} {cy-55}) rotate({8+11*Math.sin(t*35)}) scale(.76)">
        {@render spoon()}<path d="M-13 0 Q-10 -8 -4 -7 Q3 -12 12 -5 Q6 0 -7 3Z" fill="#be5834" stroke="#97492f" opacity={1-ease(t,.14,.56)} />
      </g>{:else}<g transform="translate(0 {cy-119})">{@render shaker(x,kind==='pepper',t)}</g>{/if}
    </g>
  {/if}
{/snippet}
{#snippet seasoned(strength = 1)}
  <g opacity={strength}>
    {@render sprinkle(1,'salt',146,119,76,23)}
    {@render sprinkle(1,'pepper',151,121,73,21)}
    {@render sprinkle(1,'paprika',143,118,76,23)}
  </g>
{/snippet}
{#snippet vapour(x: number,y: number,t: number,amount: number)}
  <g transform="translate({x} {y})">{@render steam(t,amount)}</g>
{/snippet}
{#snippet potatoBase()}
  <ellipse cx="160" cy="116" rx="77" ry="15.5" fill="#d7b465" stroke="none" />
{/snippet}
{#snippet potatoLid(lift: number,fog: number)}
  <g transform="translate(160 115) scale(.86 .58) translate(-146 -120)">{@render cover(lift,fog)}</g>
{/snippet}
{#snippet platedPork()}
  <g transform="translate(-12 6) rotate(14) scale(.91)">{@render pepperRibbon(0)}</g>
  <g transform="translate(15 2) rotate(-17) scale(.88)">{@render pepperRibbon(1)}</g>
  <g transform="translate(2 -9) rotate(-24) scale(.78)">{@render strip(2,.25)}</g>
  <g transform="translate(-23 -5) rotate(-8)">{@render porkCube(1,1)}</g>
  <g transform="translate(13 -6) rotate(7)">{@render porkCube(1,1)}</g>
  <g transform="translate(-3 8) rotate(-4)">{@render porkCube(1,1)}</g>
{/snippet}
{#snippet platedPotatoes()}
  {#each [[-14,-4],[7,-6],[22,4],[-7,8]] as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) rotate({i%2 ? 11 : -11}) scale(.82)">{@render potatoCube(1,1)}</g>{/each}
{/snippet}

<g stroke="#493e33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=6}<Peppers {step} progress={p} />
  {:else if (step>=7 && step<=12) || step===16}<Prep {step} progress={p} />
  {:else if step===13}
    {@const load = part(p,.23,.61)}
    {@const brown = part(p,.55,.99)}
    {@render pan(.94)}
    <ellipse cx="159" cy="121" rx={56*ease(p,.07,.22)} ry={14*ease(p,.07,.22)} fill="#d8af58" fill-opacity=".8" stroke="none" />
    {@render prepBowl(load,63,54,true)}{@render meatPieces(load,brown)}{@render oilBottle(p)}
    {#if brown>0 && brown<1}
      {@const n = Math.min(3,Math.floor(brown*4))}
      {@const touch = brown*4-n}
      {@const xy = meat[turnedPieces[n]]}
      {@const reach = ease(touch,.02,.23)-ease(touch,.72,.99)}
      <g transform="translate({146+xy[0]} {118+xy[1]-25*(1-reach)-10*Math.sin(Math.PI*ease(touch,.23,.7))}) scale(.77)" opacity={Math.min(1,touch*14,(1-touch)*14)}>{@render tongs(1-reach)}</g>
    {/if}
  {:else if step===14}
    {@const drop = part(p,.015,.59)}
    {@const fry = part(p,.46,.99)}
    {@render pan(.94)}<ellipse cx="159" cy="121" rx="56" ry="14" fill="#bd9850" stroke="none" />
    {@render meatPieces(1,1,fry)}{@render prepBowl(drop,63,54)}{@render onionPieces(drop,fry,fry)}
    {@render stirring(fry,146,120)}{@render vapour(138,100,p,fry*.5)}
  {:else if step===15}
    {@const pour = part(p,0,.43)}
    {@const close = ease(p,.4,.59)}
    {@render pan(1-.65*close)}{@render sauceBed(ease(pour,.24,.68))}
    {@render meatPieces()}{@render onionPieces()}{@render bubbles(p,146,121,74,19,.58*close)}
    {@render cupPour(pour,176,120,'#bf904e',1,63)}
    {@render cover(1-close,ease(p,.6,.94))}
    {#if p>.5}<g opacity={ease(p,.5,.61)}>{@render timer('30–40 min',part(p,.59,.98))}</g>{/if}
  {:else if step===17}
    {@const melt = ease(p,.15,.4)}
    {@const drop = part(p,.39,.73)}
    {@const season = part(p,.72,.99)}
    {@render sidePot(.72)}
    <g opacity={melt}>{@render potatoBase()}</g>
    {#if melt<1}{#each [-1,1] as side,i (side)}
      {@const fall = ease(p,.015+i*.055,.13+i*.055)}
      <g transform="translate({160+side*20} {mix(61,115,fall)}) scale({.9*(1-melt)} {.83*(1-melt)})">{@render butter()}</g>
    {/each}{/if}
    {@render prepBowl(drop,63,54)}{@render potatoPieces(drop,0)}
    {@render sprinkle(season,'salt',160,114,64,14)}
  {:else if step===18}
    {@const lift = 1-ease(p,.01,.16)+ease(p,.34,.45)-ease(p,.68,.78)}
    {@const stir = part(p,.43,.69)}
    {@render sidePot(.72)}{@render potatoBase()}{@render potatoPieces(1,ease(p,.16,.91),0,stir)}
    {@render sprinkle(1,'salt',160,114,64,14)}{@render stirring(stir,160,113)}
    {@render vapour(154,103,p,.44*ease(p,.2,.39)*lift)}
    {@render potatoLid(lift,ease(p,.14,.36))}{@render timer('20 min',part(p,.14,.96))}
  {:else if step===19}
    {@const lift = ease(p,.015,.22)}
    {@const season = part(p,.22,.97)}
    {@render sidePot(.68)}{@render potatoBase()}{@render potatoPieces(1,1,season)}
    {@render sprinkle(1,'salt',160,114,64,14)}{@render potatoLid(lift,.9)}
    {@render sprinkle(season,'paprika',160,114,64,14)}{@render vapour(126,103,p,.45*lift)}
  {:else if step===20}
    {@const lift = ease(p,.015,.18)}
    {@const pour = part(p,.17,.48)}
    {@const stir = part(p,.38,.76)}
    {@const cream = ease(p,.37,.73)}
    {@const pool = ease(pour,.19,.68)*(1-cream)}
    {@render pan(.67)}{@render sauceBed(1,cream)}
    {#if pool>0}<g transform="translate(171 120) scale({pool})">
      <path d="M-37 0 Q-33 -9 -19 -8 Q-12 -12 2 -9 Q14 -10 23 -5 Q41 -4 33 4 Q26 11 7 9 Q-5 14 -20 9 Q-38 8 -37 0Z" fill="#fff1cd" stroke="none" />
    </g>{/if}
    {@render meatPieces(1,1,stir,cream)}{@render onionPieces(1,1,stir)}
    {#if cream>0 && cream<1}<path d="M98 123 q24 11 43 2 t45 -3 q18 -2 17 -8" fill="none" stroke="#f4d8b3" stroke-width={5*Math.sin(Math.PI*cream)} />{/if}
    {@render bubbles(p,146,121,74,20,.62*lift)}{@render cover(lift,.82)}
    {#if lift>.8 && pour<1}<g opacity={ease(p,.15,.2)}>{@render cupPour(pour,171,120,'#faedcd',1,59)}</g>{/if}
    {@render stirring(stir,146,120)}{@render vapour(124,99,p,.64*lift)}
    {#if p>.71}<g opacity={ease(p,.71,.79)}>{@render timer('5 min',part(p,.75,.98))}</g>{/if}
  {:else if step===21}
    {@render pan(.63)}{@render sauceBed(1,1)}{@render meatPieces(1,1,0,1)}{@render onionPieces()}
    {@render sprinkle(part(p,0,.33),'salt',146,119,76,23)}
    {@render sprinkle(part(p,.33,.66),'pepper',151,121,73,21)}
    {@render sprinkle(part(p,.66,1),'paprika',143,118,76,23)}
    {@render bubbles(p,146,121,74,20,.38)}
  {:else if step===22}
    {@const add = ease(p,.09,.3)}
    {@const load = part(p,.29,.62)}
    {@const stir = part(p,.52,.97)}
    {@const melt = ease(p,.51,.91)}
    {@render pan(.55)}{@render sauceBed(1,1)}
    {@render meatPieces(1,1,stir,1)}{@render onionPieces(1,1,stir)}{@render seasoned(1-.66*melt)}
    {#if add<1}<g transform="translate({mix(234,171,add)} {mix(67,117,add)-21*Math.sin(add*Math.PI)+4}) rotate({-8+31*add}) scale(.95)">{@render spoon()}</g>{/if}
    {#if melt>0}<ellipse cx="169" cy="118" rx={29*melt} ry={7*melt} fill="#eac47f" stroke="none" opacity={.8*(1-melt)} />{/if}
    {#if melt<1}<g transform="translate({mix(234,171,add)+7*Math.sin(stir*Math.PI*2)} {mix(67,117,add)-21*Math.sin(add*Math.PI)}) scale({.64*(1-melt)} {.81*(1-melt)})">{@render softButter()}</g>{/if}
    {@render prepBowl(load,63,54)}{@render pepperPieces(load,stir)}
    {@render stirring(stir,146,120)}{@render vapour(144,99,p,.52)}
  {:else if step===23}
    {@const ladleIn = ease(p,.03,.12)}
    {@const full = ease(p,.12,.17)}
    {@const carry = ease(p,.17,.39)}
    {@const empty = ease(p,.39,.49)}
    {@const leave = ease(p,.49,.59)}
    {@const scoop = ease(p,.53,.64)}
    {@const lifted = ease(p,.64,.66)}
    {@const across = ease(p,.66,.84)}
    {@const release = ease(p,.85,.96)}
    {@const lx = mix(91,124,carry)}
    {@const ly = mix(74,126,carry)-6*(1-ladleIn)-27*Math.sin(carry*Math.PI)-39*leave}
    {@const sx = mix(229,200,across)}
    {@const sy = mix(71,129,across)-24*(1-scoop)-24*Math.sin(across*Math.PI)-33*ease(p,.94,1)}
    <g transform="translate(91 72) scale(.54 .53) translate(-146 -120)">
      <Skillet />{@render sauceBed(1,1)}{@render meatPieces(1,1,0,1,full)}{@render onionPieces(1,1,0,full)}{@render seasoned(.34)}{@render pepperPieces(1,0,full)}
    </g>
    <g transform="translate(231 72) scale(.56 .62) translate(-160 -116)">
      {@render pot('#c8a05a',false)}
      {#each potatoes as xy,i (xy)}
        <g transform="translate({160+xy[0]} {113+xy[1]}) rotate({-7+i%3*6}) scale({.91*(i===5 || i===6 || i===10 ? 1-lifted : 1)})">{@render potatoCube(1,1)}</g>
      {/each}
    </g>
    <g transform="translate(160 151) scale(1.48 1.43)">{@render plate()}</g>
    {#if empty>0}<g transform="translate({112+12*empty} 150) scale({empty})">
      <path d="M-50 1 Q-53 -8 -38 -12 Q-24 -20 -10 -17 Q3 -21 19 -15 Q38 -14 48 -6 Q57 3 44 12 Q31 17 10 16 Q-4 19 -23 14 Q-45 13 -50 1Z" fill={sauce} stroke="#b58560" stroke-width="1.3" />
    </g>{/if}
    {#if p<.59}<g transform="translate({lx} {ly}) rotate({29*empty}) scale(1.24) translate(11 1)" opacity={1-leave}><KitchenLadle full={full*(1-empty)} liquid={sauce} /></g>{/if}
    {#if full>0}<g transform="translate({lx} {mix(ly-4*(1-empty),147,empty)}) scale({(.29+.78*empty)*full})">{@render platedPork()}</g>{/if}
    {#if empty>0 && empty<1}<path d="M{lx-9} {ly+5} q-7 12 -3 {150-ly-5}" fill="none" stroke={sauce} stroke-width={5*Math.sin(empty*Math.PI)} />{/if}
    {#if p>.51 && p<1}<g transform="translate({sx} {sy}) rotate({12+20*release}) scale(1.03)" opacity={ease(p,.51,.57)-ease(p,.95,1)}>{@render spoon()}</g>{/if}
    {#if lifted>0}<g transform="translate({sx} {mix(sy-4,148,release)}) scale({(.4+.56*release)*lifted})">{@render platedPotatoes()}</g>{/if}
    {@render vapour(127,136,p,.6*empty)}
  {/if}
</g>
