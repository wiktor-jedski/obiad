<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SalmonFillet from './SalmonFillet.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';
  import { board, sieve, bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { grain, mound, paddle, coin, stick } from './SushiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const dots=Array.from({length:35},(_,i)=>i);
  const clumps=[[-42,2],[-25,-5],[-5,3],[15,-4],[36,2]];
</script>

{#snippet shallow()}
  <g transform="translate(156 128) scale(1.47 .76)">{@render bowl()}</g>
{/snippet}
{#snippet cup(x:number,y:number,tip:number,level:number,color:string,size=.82)}
  <g transform="translate({x} {y}) rotate({-61*tip}) scale({size}) translate(27 25)">{@render measuringCup(level,color)}</g>
{/snippet}
{#snippet cucumber()}
  <path d="M-43 0 Q-44 -9 -34 -11 Q-22 -13 8 -11 L33 -10 Q43 -9 43 0 Q44 8 33 11 Q9 13 -17 12 L-36 11 Q-44 10 -43 0Z" fill="#52814e" stroke="#375d3e" stroke-width="1.7"/><path d="M-37 -5 Q-11 -10 28 -6 m-53 12 37 1" stroke="#91af70" stroke-width="2.2" fill="none"/><path d="m-28 0 2 -1 m13 -3 2 0 m6 7 3 -1 m15 -3 2 -1 m14 -2 2 0" stroke="#bdd092" stroke-width="1.3"/>
{/snippet}
{#snippet cabinet(temperature=false)}
  <clipPath id="{id}-cabinet"><path d="M151 8 H283 V58 H275 V174 H283 V191 H151Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  {#if temperature}<rect x="170" y="27" width="40" height="18" rx="3" fill="#394d4a" stroke="#8ea29b"/><text x="190" y="40" fill="#daeee1" stroke="none" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif">4°C</text>{/if}
{/snippet}
{#snippet door(close:number)}
  {@const span=34-149*close}
  {@const depth=12*(1-close)+8*Math.sin(close*Math.PI)}
  <g transform="matrix({span/115} {depth/115} 0 1 276 60)">
    {#if span>0}
      <rect width="115" height="112" rx="3" fill="#dbe6db" stroke="#687e79"/><rect x="10" y="6" width="91" height="98" fill="#b8cec1" stroke="#9db1a7"/><path d="M14 43 h82 v8 H14Z M14 79 h82 v8 H14Z" fill="#e5eee0" stroke="#96afa3"/>
    {:else}
      <path d="M0 0 H115 V112 H0Z M8 8 V101 H91 V8Z" fill="#ccdad3" fill-rule="evenodd" stroke="#687e79"/>
      <rect x="8" y="8" width="83" height="93" fill="#b5d5d2" fill-opacity=".15" stroke="#9bb5b0"/>
      <path d="M74 14 L61 32 M79 20 L70 33" fill="none" stroke="#f0faf4" stroke-width="2"/>
      <rect x="100" y="15" width="5" height="28" rx="2" fill="#798f88" stroke="none"/>
    {/if}
  </g>
{/snippet}

{#if step===1}
  {@const flow=ease(p,.02,.15)-.38*ease(p,.86,.98)}
  {@const clear=ease(p,.2,.79)}
  {@const shift=6*Math.sin(p*18)*flow}
  <ellipse cx="145" cy="161" rx="98" ry="17" fill="#b4c6c3" stroke="#728f91"/><ellipse cx="145" cy="161" rx="84" ry="11" fill="#8da8a8" stroke="#ccded7"/><ellipse cx="145" cy="161" rx="15" ry="5" fill="#6c8788"/><path d="M136 160 h18 m-15 3 h12" stroke="#b4cac2"/>
  {#each [-19,-8,3,14] as dx,i (dx)}
    {@const f=(p*7+i*.23)%1}
    <path d="M{143+shift+dx} 132 q{2+dx*.05} 12 {3+dx*.11} 20" fill="none" stroke={clear>.75?'#aed6df':'#e0e0cb'} opacity={flow*(1-.45*clear)} stroke-width={3.6-1.6*clear}/>
    <ellipse cx={145+dx+shift} cy={145+14*f} rx="1.8" ry="2.9" fill="#cde1de" stroke="none" opacity={flow*(1-f)}/>
  {/each}
  <g transform="translate({145+shift} 99)">{@render sieve()}{@render mound(0,-1,50,8)}</g>
  {@render shower(148,35,51,flow)}
{:else if step===2}
  {@const tip=ease(p,.015,.13)-ease(p,.31,.44)}
  {@const pour=ease(p,.1,.33)}
  {@const heat=ease(p,.31,.58)-ease(p,.85,.98)}
  {@const absorb=ease(p,.52,.9)}
  {@render burner(154,169,heat)}<g transform="translate(-6 0)"><SoupVessel fill="#d5d9bb"/></g>
  {@render mound(154,112,54+5*absorb,10+4*absorb)}
  <ellipse cx="154" cy="112" rx="59" ry="14" fill="#a8ceca" stroke="none" opacity={pour*(1-absorb)*.77}/>
  {@render bubbles(p,154,112,46,9,heat*.65)}
  {#if p<.48}<g opacity={1-ease(p,.36,.48)}>{@render cup(124,49,tip,1-pour,'#aacdcc',.7)}</g>{/if}
  {@render stream(124,49,143,109,'#afd4d6',4.2,ease(p,.09,.13)-ease(p,.29,.34))}
  <g transform="translate(249 98) rotate(6)"><path d="M-20 -32 L19 -32 L22 31 L-21 31Z" fill="#c79b75" stroke="#816449"/><path d="M-20 -27 L19 -27 M-21 26 h41" stroke="#a07a57"/><rect x="-16" y="-21" width="32" height="41" rx="2" fill="#f8eed3" stroke="none"/><g transform="translate(0 -10) scale(1 .8)">{@render grain()}<g transform="translate(-5 4) rotate(70)">{@render grain()}</g><g transform="translate(5 4) rotate(-60)">{@render grain()}</g></g><path d="M-11 0 q-5 6 0 7 q5 0 0 -7Z M-4 3 h13 M-3 13 H9" fill="#90b2ad" stroke="#77928b" stroke-width="1.2"/><circle cx="-10" cy="14" r="3.3" fill="none" stroke="#9b876e" stroke-width="1.1"/><path d="M-10 11.4 v2.6 l1.8 1" fill="none" stroke="#9b876e" stroke-width="1.1"/></g>
  <g opacity={ease(p,.42,.67)}>{@render steam(150,90,p)}</g>
{:else if step===3}
  {@const fill=ease(p,.03,.22)}
  {@const sugar=part(p,.24,.49)}
  {@const melt=ease(p,.46,.69)}
  {@const cool=ease(p,.68,.94)}
  {@const x=116+100*cool}
  {@render burner(116-41*cool,164,.35*(1-cool))}
  <g transform="translate({x} {109-9*Math.sin(cool*Math.PI)}) scale(.98) translate(-160 -112)"><SoupVessel fill="#8f8271"/><ellipse cx="160" cy="112" rx={57*fill} ry={13.7*fill} fill="#ecdbac" stroke="none"/>
    {#each dots as i (i)}
      {@const f=part(sugar,i/70,i/70+.49)}
      {#if f>0 && melt<1}<circle cx={mix(161+(i%7-3)*1.3,161+Math.sin(i*2.39)*25,f)} cy={mix(69,111+(i%4-1.5)*1.8,f*f)} r={1.6*(1-melt)} fill="#fff9e3" stroke="#c6b998" stroke-width=".45"/>{/if}
    {/each}
  </g>
  {#if p<.27}<g opacity={1-ease(p,.21,.27)}>{@render cup(104,51,ease(p,0,.068),1-fill,'#e6d39e',.70)}</g>{/if}
  {@render stream(104,51,113,106,'#e3cf9d',3.8,ease(p,.025,.06)-ease(p,.18,.23))}
  {#if p>.2 && p<.56}<g transform="translate(118 66) rotate({-22*ease(p,.22,.33)}) scale(.71)" opacity={ease(p,.2,.24)-ease(p,.49,.56)}>{@render spoon()}<ellipse rx={13*(1-sugar)} ry={4*(1-sugar)} fill="#fff9df" stroke="#cfc5a6" stroke-width="1"/></g>{/if}
  <g opacity={(ease(p,.36,.52)-ease(p,.72,.91))*.6}>{@render steam(x,84,p)}</g>
{:else if step===4}
  {@const transfer=ease(p,.07,.39)}
  {@const spread=ease(p,.38,.77)}
  {@render shallow()}
  {#if p<.45}<g transform="translate(108 {59-19*ease(p,.35,.45)}) rotate({31*ease(p,.015,.12)}) scale(.61) translate(-222 -112)" opacity={1-ease(p,.35,.45)}><SoupVessel fill="#9c8b73"/></g>{/if}
  {#each clumps as pos,i (pos)}
    {@const a=ease(transfer,i*.08,.59+i*.08)}
    <g transform="translate({mix(75+i*5,156+pos[0]*(.4+1.12*spread),a)} {mix(54+i*.5,126+pos[1]*.45,a*a)}) scale({mix(.49,1,a)})">{@render mound(0,0,20+4*spread,11-3*spread)}</g>
  {/each}
  <g opacity={1-ease(p,.48,.96)}>{@render steam(mix(85,150,transfer),mix(45,99,transfer),p)}</g>
  {#if p>.31 && p<.87}<g transform="translate({100+118*spread} {114-19*(1-ease(p,.31,.4))-22*ease(p,.75,.86)}) rotate(38) scale(.83)" opacity={ease(p,.31,.36)-ease(p,.80,.87)}>{@render paddle()}</g>{/if}
{:else if step===5}
  {@const pour=ease(p,.075,.34)}
  {@const fold=part(p,.36,.94)*3}
  {@const cycle=Math.min(2,Math.floor(fold))}
  {@const f=fold-cycle}
  {@const down=ease(f,.04,.32)-ease(f,.72,.93)}
  {@const scoop=ease(f,.34,.7)}
  {@render shallow()}
  {#each clumps as pos,i (pos)}
    {@const n=Math.min(2,Math.floor(i*.57))}
    {@const move=cycle===n?Math.sin(scoop*Math.PI):0}
    {@render mound(156+pos[0]*1.52+6*move,126+pos[1]*.45-7*move,24,8+move*2)}
  {/each}
  <g opacity={pour*(1-ease(p,.39,.87))*.72} fill="#ddc591" stroke="none"><ellipse cx="132" cy="122" rx={37*pour} ry="3.8"/><ellipse cx="165" cy="126" rx={13*pour} ry="2.5"/></g>
  {#if p<.4}<g opacity={1-ease(p,.34,.4)}>{@render cup(125,55,ease(p,.02,.1),1-pour,'#e2cb98',.76)}</g>{/if}
  {@render stream(125,55,132,121,'#e9d8a6',3.8,ease(p,.07,.11)-ease(p,.30,.35))}
  {#if p>.33 && p<.99}<g transform="translate({109+cycle*40+24*scoop} {103+20*down-10*Math.sin(scoop*Math.PI)}) rotate({22+46*scoop}) scale({.30+.54*scoop} .84)" opacity={ease(p,.33,.38)-ease(p,.93,.99)}>{@render paddle()}</g>{/if}
{:else if step===6}
  {@const stir=ease(p,.49,.73)}
  {@const store=ease(p,.71,.86)}
  {@const cabinetX=180*(1-ease(p,.63,.79))}
  <g transform="translate({cabinetX} 0)">{@render cabinet()}</g>
  <g transform="translate({mix(132,218,store)} {mix(128,115,store)-11*Math.sin(store*Math.PI)}) scale({mix(1,.57,store)})">
    <g transform="scale(1 .78)">{@render bowl()}</g><ellipse rx="56" ry="9" fill={stir>.5?'#ebd1a0':'#f3dfb2'} stroke="#cbaf81" stroke-width="1.4"/>
    <path d="M-36 1 Q-26 -11 -9 -5 Q3 -10 20 -3 Q36 -8 44 2 Q24 9 2 6 T-36 1Z" fill="#fff0c8" stroke="#dac295" stroke-width="1.4" opacity={1-stir}/>
    <ellipse cx="-10" rx={19*ease(p,.10,.26)*(1-stir)} ry="3.2" fill="#e6d5aa" stroke="none"/>
    <path d="M9 -2 q13 -5 22 -1 q5 6 -16 6 q-22 0 -6 -5Z" fill="#624331" stroke="none" opacity={ease(p,.32,.45)*(1-stir)}/>
    {#if p>.43 && p<.79}<WoodenSpoon x={-2+25*Math.cos(stir*12.566)} y={2+5*Math.sin(stir*12.566)-25*(1-ease(p,.44,.51))-38*ease(p,.71,.79)} angle={24+9*Math.sin(stir*12.566)}/>{/if}
  </g>
  {#each ['#e7d8b0','#593b2d'] as c,i (c)}
    {@const start=.01+.22*i}
    {@const f=part(p,start,start+.24)}
    {#if p>=start && f<1}<g transform="translate({121+i*25} {76+6*ease(f,0,.16)}) rotate({-36*ease(f,.12,.43)}) scale(.78)" opacity={1-ease(f,.74,1)}>{@render spoon()}<ellipse rx={12*(1-ease(f,.23,.70))} ry="3.7" fill={c} stroke="none"/></g>{@render stream(120+i*25,81,121+i*25,125,c,3,ease(f,.23,.31)-ease(f,.62,.73))}{/if}
  {/each}
  <g transform="translate({cabinetX} 0)">{@render door(ease(p,.87,.99))}</g>
{:else if step===7}
  {@const wash=ease(p,.005,.055)-ease(p,.18,.26)}
  {@const stripCut=part(p,.28,.59)*4}
  {@const discCut=part(p,.61,.96)*7}
  {@const strips=Math.min(4,Math.floor(stripCut+.46))}
  {@const discs=Math.min(7,Math.floor(discCut+.47))}
  {@render board()}
  <!-- Two alternatives: lengthwise slivers, then thin transverse rounds. Both start as a continuous cucumber. -->
  <defs><g id="{id}-cuke">{@render cucumber()}</g></defs>
  <g transform="translate(102 116)">
    {#if strips<4}
      <clipPath id="{id}-long-remainder"><rect x="-46" y={-13+strips*5.2} width="92" height={26-strips*5.2}/></clipPath>
      <use href="#{id}-cuke" clip-path="url(#{id}-long-remainder)"/>
    {/if}
    {#each [0,1,2,3,4] as i (i)}
      {#if i<strips || strips===4}
      {@const done=i===4?ease(stripCut,3.54,3.88):ease(stripCut,i+.54,i+.88)}
      {@const shift=i===4?0:-3.3*(Math.max(0,Math.floor(stripCut)-i)+((Math.floor(stripCut)>=i)?ease(stripCut%1,.54,.88):0))}
      {@const y=-13+i*5.2}
      <clipPath id="{id}-stick-{i}"><rect x="-46" {y} width="92" height="5.21"/></clipPath>
      <g transform="translate(0 {shift})"><use href="#{id}-cuke" clip-path="url(#{id}-stick-{i})"/>
        {#if done>0}<g transform="translate(-40 {y+2.6}) scale(1 .64)" opacity={done}>{@render stick(80)}</g>{/if}
      </g>
      {/if}
    {/each}
    {#if p>.26 && p<.62}
      {@const n=Math.min(3,Math.floor(stripCut))}
      {@const f=stripCut-n}
      {@const press=ease(f,.06,.54)-ease(f,.59,.9)}
      <g opacity={ease(p,.26,.29)-ease(p,.58,.62)}><ChefKnife transform="translate({-44-3*press} {-13+(n+1)*5.2-20*(1-press)}) rotate(-15) scale(1.13) translate(48 22)"/></g>
    {/if}
  </g>
  <g transform="translate(208 132) scale(.86 .98)">
    {#if discs<7}
      <clipPath id="{id}-round-remainder"><rect x="-44" y="-16" width={88-11*discs} height="32"/></clipPath>
      <use href="#{id}-cuke" clip-path="url(#{id}-round-remainder)"/>
    {/if}
    {#each [0,1,2,3,4,5,6,7] as i (i)}
      {@const j=7-i}
      {#if j<discs || discs===7}
      {@const start=-44+i*11}
      {@const show=i===0?ease(discCut,6.53,6.89):ease(discCut,j+.53,j+.89)}
      {@const spread=i===0?0:4.7*(Math.max(0,Math.floor(discCut)-j)+(Math.floor(discCut)>=j?ease(discCut%1,.53,.89):0))}
      <clipPath id="{id}-disc-{i}"><rect x={start} y="-16" width="11.01" height="32"/></clipPath>
      <g transform="translate({spread} 0)"><use href="#{id}-cuke" clip-path="url(#{id}-disc-{i})"/>{#if show>0}<g transform="translate({start+6} -.3) scale({.31*show} .89)">{@render coin()}</g>{/if}</g>
      {/if}
    {/each}
    {#if p>.6 && p<.985}
      {@const n=Math.min(6,Math.floor(discCut))}
      {@const f=discCut-n}
      <g opacity={ease(p,.6,.62)-ease(p,.955,.985)}><ChefKnife transform="translate({33-n*11-11*ease(f,.84,1)} {-19+34*(ease(f,.07,.53)-ease(f,.58,.85))}) rotate(-105) scale(.59) translate(48 22)"/></g>
    {/if}
  </g>
  {#if p<.28}<g opacity={1-ease(p,.23,.28)}>{@render shower(96+119*ease(p,.055,.20),46,56+15*ease(p,.055,.20),wash)}</g>{/if}
{:else if step===8}
  {@const lid=ease(p,.04,.29)}
  {@const store=ease(p,.32,.76)}
  {@render cabinet(true)}
  <g transform="translate({mix(79,217,store)} {mix(140,126,store)-16*Math.sin(store*Math.PI)}) scale({mix(.92,.56,store)})">
    <path d="M-59 -6 L-47 15 Q0 25 48 15 L59 -6Z" fill="#9eb4af" stroke="#657d77"/><ellipse cy="-6" rx="59" ry="14" fill="#d6e0d3" stroke="#7c9992"/>
    <g transform="translate(-13 -6) scale(.94)"><SalmonFillet cooked/></g><g transform="translate(32 -8) rotate(-18) scale(.75)"><PadThaiBite kind="prawn"/></g>
    <g transform="translate(0 {-34*(1-lid)})"><path d="M-59 -6 Q-55 -22 -39 -25 Q4 -31 39 -24 Q53 -22 60 -8 Q59 -1 39 2 Q-2 8 -44 1Z" fill="#d3e6e3" fill-opacity=".32" stroke="#a4c5c6" stroke-width="1.7"/><path d="M-47 -14 q8 -8 23 -8 m17 -2 17 1" stroke="#e6f4f1" fill="none" stroke-width="2"/></g>
  </g>
  {@render door(ease(p,.78,.97))}
{/if}
