<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { plate, steam } from './BreadOmeletteFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { grated } from './FrenchOnionSoupFood.svelte';
  import { spoon, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { panBed, vegetable, ramekin, frond, cheese, butterPath } from './FennelDauphinoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cups=[93,227];
  const scoopSites=[[89,49],[127,49],[89,61],[127,61]];
  const y=129;
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const servings=[0,1,2,3];
  const boundaries=[-.9,13,26,39,51.2];
  const herbEnds=[[-21,-1,-18],[-7,5,21],[5,-5,-26],[22,2,16]];
</script>

{#snippet butterDishes()}
  {@const time=part(p,.035,.94)*2}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.0,.08)}
  {@const carry=ease(f,.10,.26)}
  {@const paint=part(f,.26,.83)}
  {@const leave=ease(f,.85,1)}
  {@const index=Math.min(butterPath.length-2,Math.floor(paint*(butterPath.length-1)))}
  {@const frac=paint*(butterPath.length-1)-index}
  {@const bx=cups[n]+mix(butterPath[index][0],butterPath[index+1][0],frac)}
  {@const by=y+mix(butterPath[index][1],butterPath[index+1][1],frac)}
  <g transform="translate(157 66) scale(.40 .56)">{@render plate()}</g>
  <g transform="translate(157 63) scale({.79-.09*(n+dip)})">{@render butter()}</g>
  {#each cups as x,i (x)}<g transform="translate({x} {y})">{@render ramekin(part(time-i,.26,.83),0,0)}</g>{/each}
  {#if p<.985}
    <g transform="translate({mix(mix(157,bx,carry),157,leave)} {mix(mix(50+12*dip,by-3,carry)-17*arc(carry),50,leave)-14*arc(leave)}) rotate({-22+17*Math.sin(paint*6*Math.PI)}) scale(.73)" opacity={1-ease(p,.94,.985)}>
      {@render brushHead()}
      {#if dip>0}<path d="M-11 3 l5 1 4 -1 4 2 6 -1" stroke="#ffe49a" stroke-width="3.5" fill="none" opacity={dip*(1-.82*paint)*(1-leave)}/>{/if}
    </g>
  {/if}
{/snippet}

{#snippet divide()}
  {@const time=4*part(p,.025,.955)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.02,.14)}
  {@const load=ease(f,.14,.23)}
  {@const carry=ease(f,.24,.53)}
  {@const tip=ease(f,.52,.62)-ease(f,.77,.85)}
  {@const empty=part(f,.605,.765)}
  {@const back=ease(f,.805,1)}
  {@const dest=cups[n%2]}
  {@const [sx,sy]=scoopSites[n]}
  {@const lx=mix(mix(sx,dest+7,carry),scoopSites[Math.min(n+1,3)][0],back)}
  {@const ly=mix(mix(38+(sy-38)*dip,y-38,carry)-26*arc(carry),38,back)-21*arc(back)}
  <g transform="translate(108 55) scale(.56) translate(-146 -120)"><Skillet/><g transform="translate(146 120)">{@render panBed(1,1,1,0,1-(n+load)/4)}</g></g>
  {#each cups as x,i (x)}
    {@const amount=(part(time-i,.66,.84)+part(time-i-2,.66,.84))/2}
    <g transform="translate({x} {y})">{@render ramekin(1,amount,0)}</g>
  {/each}
  {#if empty>0 && empty<1}
    {@const flow=arc(empty)}
    <path d="M{lx-7} {ly+2} Q{dest-3} {ly+10} {dest} {y-2}" fill="none" stroke="#ceba97" stroke-width={5.5*flow}/>
    <path d="M{lx-7} {ly+2} Q{dest-3} {ly+10} {dest} {y-2}" fill="none" stroke="#f6e5c4" stroke-width={3.8*flow}/>
  {/if}
  {#if p<.99}
    <g transform="translate({lx} {ly}) rotate({-23-30*tip}) scale(.93) translate(11 1)" opacity={1-ease(p,.955,.99)}>
      <KitchenLadle full={load*(1-empty)} liquid="#f4e3bf"/>
    </g>
  {/if}
  {#each [0,1,0] as kind,i (i)}
    {@const drop=part(f,.605+.044*i,.726+.044*i)}
    {#if load>0 && drop<1}
      <g transform="translate({mix(lx-4+i*3-5*tip,dest+(i-1)*11,drop)} {mix(ly-4-i, y-2+(i%2)*3,drop*drop)}) rotate({-10+i*13-28*tip+39*drop}) scale({.39+(i%2)*.08})" opacity={load}>{@render vegetable(kind)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet parmesan()}
  {@const time=2*part(p,.026,.95)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const load=ease(f,.09,.16)}
  {@const carry=ease(f,.18,.38)}
  {@const back=ease(f,.85,1)}
  {@const dose=part(f,.38,.76)}
  {@const x=mix(mix(157,cups[n]+6*Math.sin(5*Math.PI*dose),carry),157,back)}
  {@const sy=mix(mix(46+7*ease(f,0,.09),y-37,carry)-17*arc(carry),46,back)-16*arc(back)}
  <g transform="translate(157 57) scale(.46)">
    {@render bowl()}
    {#each cheese as s (s.i)}
      {#if s.i<cheese.length*(1-(n+load)/2)}<g transform="translate({s.x*46} {s.y*9-4}) rotate({s.a}) scale(1.7)">{@render grated(s.i)}</g>{/if}
    {/each}
  </g>
  {#each cups as cx,i (cx)}<g transform="translate({cx} {y})">{@render ramekin(1,1,part(time-i,.49,.87))}</g>{/each}
  {#if p<.99}
    <g transform="translate({x} {sy}) rotate({-21*ease(f,.36,.46)+12*Math.sin(dose*6*Math.PI)}) scale(.8)" opacity={1-ease(p,.95,.99)}>
      {@render spoon()}
      {#each cheese as s (s.i)}{#if s.i>=dose*cheese.length && s.i<load*cheese.length}<g transform="translate({s.x*10} {s.y*4-2}) rotate({s.a}) scale(.61)">{@render grated(s.i)}</g>{/if}{/each}
    </g>
  {/if}
  {#each cheese as s (s.i)}
    {@const launch=.38+.38*s.i/cheese.length}
    {@const fall=part(f,launch,launch+.11)}
    {#if fall>0 && fall<1}<g transform="translate({mix(cups[n]+6*Math.sin(5*Math.PI*s.i/cheese.length)+4*s.x,cups[n]+40*s.x,fall)} {mix(y-37,y+s.y*13.4-1,fall*fall)}) rotate({s.a+80*(1-fall)}) scale(.78)">{@render grated(s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet bake()}
  {@const inside=ease(p,.025,.22)-ease(p,.63,.77)}
  {@const door=1-ease(p,.22,.295)+ease(p,.55,.63)}
  {@const gold=ease(p,.32,.56)}
  {@const scale=mix(1,.70,inside)}
  {@const base=mix(165,119,inside)}
  {@const test=ease(p,.78,.825)}
  {@const insert=ease(p,.828,.897)-ease(p,.927,.977)}
  <KitchenOven heat={1} {door} setting="180°C" timing="40 min">
    <g transform="translate(160 {base}) scale({scale})">
      <g transform="translate(0 1) scale(1 .41) translate(-157 -111)">{@render tray()}</g>
      {#each [-60,60] as x (x)}<g transform="translate({x} -31) scale(.83)">{@render ramekin(1,1,1,gold)}</g>{/each}
    </g>
  </KitchenOven>
  {#if test>0}
    <clipPath id="{id}-test"><rect x="0" y="0" width="320" height="133"/></clipPath>
    {#if insert>.35}<path d="M94 133 q4 1 8 0" stroke="#ac7944" fill="none" stroke-width="1.5"/>{/if}
    <g clip-path="url(#{id}-test)" opacity={test*(1-ease(p,.977,1))}>
      <ChefKnife transform="translate({103-5*insert+6*(1-test)} {123+26*insert-19*(1-test)}) rotate(-80) scale(.72) translate(48 22)"/>
    </g>
  {/if}
{/snippet}

<!-- Pivot at the origin. Both cutting edges meet on the frond 21 units below it. -->
{#snippet shears(open:number)}
  {#each [-1,1] as side (side)}
    <g transform="rotate({side*(5+19*open)})" stroke-width="1.5">
      <path d="M-1 -16 L4 -16 L3 1 Q4 15 0 29 Q-2 17 -2 1Z" fill="#b7c8c8" stroke="#52676b"/>
      <path d="M1 -13 Q-8 -16 -7 -28 Q-7 -40 0 -41 Q8 -41 9 -30 Q11 -18 3 -13Z M1 -18 Q6 -20 5 -29 Q5 -35 1 -36 Q-3 -36 -3 -28 Q-3 -21 1 -18Z" fill="#759493" fill-rule="evenodd" stroke="#435f61"/>
    </g>
  {/each}
  <circle r="3" fill="#d1d8cc" stroke="#596e71" stroke-width="1.3"/>
{/snippet}

{#snippet garnish()}
  {@const time=part(p,.035,.96)*2}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  <g transform="translate(161 62) scale(.43 .65)">{@render plate()}</g>
  {#each cups as cx (cx)}
    <g transform="translate({cx} {y+43}) scale(.77 .79)">{@render plate()}</g>
    <g transform="translate({cx} {y})">{@render ramekin(1,1,1,1)}</g>
    <g transform="translate({cx+8} {y-11}) scale(.75)" opacity=".55">{@render steam(p)}</g>
  {/each}
  {#each cups as cx,i (cx)}
    {@const a=ease(time-i,0,.22)}
    {@const ox=mix(143+i*2,cx-22,a)}
    {@const oy=mix(60+i*2,y-46,a)-17*arc(a)}
    {@const size=mix(.69,.90,a)}
    {@const tilt=(i===0?-14:5)*(1-a)}
    {#each servings as k (k)}
      {@const right=boundaries[k+1]}
      {@const left=boundaries[k]}
      {@const mid=(left+right)/2}
      {@const start=.34+.19*Math.min(2,3-k)}
      {@const fall=part(time-i,start,start+.18)}
      {@const target=herbEnds[k]}
      <clipPath id="{id}-herb-{i}-{k}"><rect x={left} y="-22" width={right-left} height="45"/></clipPath>
      <g transform="translate({mix(ox,cx+target[0],fall)} {mix(oy,y+target[1],fall*fall)}) rotate({mix(tilt,target[2],fall)}) scale({mix(size,.76,fall)} {mix(size,.55,fall)}) translate({-mid*fall} 0)">
        <g clip-path="url(#{id}-herb-{i}-{k})">{@render frond()}</g>
      </g>
    {/each}
  {/each}
  {#if f>.18 && f<.91}
    {@const pass=part(f,.245,.815)*3}
    {@const k=Math.min(2,Math.floor(pass))}
    {@const phase=pass-k}
    {@const close=ease(phase,.12,.50)-ease(phase,.54,.79)}
    {@const x=cups[n]-22+.90*(39-13*k-13*(k<2?ease(phase,.79,1):0))}
    {@const yTip=y-46-1.6}
    <g transform="translate({x+8*(1-ease(f,.18,.245))} {yTip-18.9-10*(1-ease(f,.18,.245))}) scale(.90)" opacity={ease(f,.18,.245)-ease(f,.815,.91)}>{@render shears(1-close)}</g>
  {/if}
{/snippet}

{#if step===9}{@render butterDishes()}
{:else if step===10}{@render divide()}
{:else if step===11}{@render parmesan()}
{:else if step===12}{@render bake()}
{:else if step===13}{@render garnish()}{/if}
