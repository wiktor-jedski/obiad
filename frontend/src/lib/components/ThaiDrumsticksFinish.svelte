<svelte:options namespace="svg" />
<script module lang="ts">
  // The far edge of the foil is narrower than its near edge.
  const trayX=[78,127,176,225,74,129,184,239];
</script>
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { defs } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { legs, leg, dippingBowl, linedTray } from './ThaiDrumsticksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet trayFood(roast:number)}
  {@render linedTray()}
  {#each legs as l (l.i)}<g transform="translate({trayX[l.i]} {l.y}) rotate({l.a}) scale(.54)">{@render leg(id,2,1,1,roast,true)}</g>{/each}
{/snippet}
{#snippet arrange()}
  {@const set=ease(p,.02,.17)}
  {@const t=8*part(p,.18,.96)}
  {@const by=mix(85,33,set)}
  {@const bs=mix(1,.48,set)}
  <g transform="translate(160 {by}) scale({bs}) translate(-160 -85)">{@render dippingBowl(1-.48*t/8)}</g>
  <g transform="translate(0 {172*(1-set)})">{@render linedTray()}</g>
  {#each legs as l (l.i)}
    {@const f=t-l.i}
    {@const move=ease(f,.17,.80)}
    {@const x=mix(160+(l.bx-160)*bs,trayX[l.i],move)}
    {@const y=mix(by+(l.by-85)*bs,l.y,move)-24*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({mix(l.ba,l.a,move)}) scale({mix(.44*bs,.54,move)})">{@render leg(id,2,1,0,0,true)}</g>
    {#if f>0 && f<1}
      {@const grab=ease(f,0,.17)-ease(f,.8,.99)}
      <g transform="translate({x-3-3*move} {y-16*(1-grab)}) rotate({20-30*move}) scale(.55)" opacity={Math.min(1,grab*5)}>{@render tongs(1-grab)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet spoonOver()}
  {@const t=4*part(p,.035,.925)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const reach=ease(f,.18,.36)-ease(f,.82,.98)}
  {@const front=ease(f,.51,.63)}
  {@const amount=(ease(f,.085,.18)-.45*ease(f,.36,.49)-.55*ease(f,.65,.79))}
  {@const toX=mix(trayX[k],trayX[k+4],front)-10}
  {@const toY=mix(legs[k].y,legs[k+4].y,front)-22}
  {@const x=mix(160,toX,reach)}
  {@const y=mix(33,toY,reach)-12*Math.sin(reach*Math.PI)}
  {@const contact=ease(p,.015,.05)-ease(p,.925,.975)}
  <g transform="translate(160 {33-102*ease(p,.925,.99)}) scale(.48) translate(-160 -85)">{@render dippingBowl(Math.max(0,.52-.13*(k+ease(f,.085,.18))))}</g>
  {@render linedTray()}
  {#each legs as l (l.i)}
    {@const place=t-l.i%4}
    {@const add=l.i<4?ease(place,.395,.5):ease(place,.68,.80)}
    <g transform="translate({trayX[l.i]} {l.y}) rotate({l.a}) scale(.54)">{@render leg(id,2,1,add,0,true)}</g>
  {/each}
  {#if contact>0}
    {@const tip=ease(f,.33,.41)-ease(f,.48,.54)+ease(f,.62,.68)-ease(f,.79,.84)}
    <g transform="translate({x} {y-18*(1-contact)}) rotate({33-20*reach-44*tip}) scale(.68)" opacity={Math.min(1,contact*4)}>
      {@render spoon()}
      {#if amount>0}<g transform="rotate(-20) scale({Math.sqrt(amount)})"><ellipse rx="12" ry="5.6" fill="#c0532c" stroke="#9f4425" stroke-width=".9"/><path d="M-7 -1q3-2 6-2m4 3 2-1" fill="none" stroke="#f1a355" stroke-width="1.5"/></g>{/if}
    </g>
    {#each [0,1] as row (row)}
      {@const start=row?.65:.365}
      {@const flow=ease(f,start,start+.033)-ease(f,start+.11,start+.15)}
      {#if flow>0}<path d="M{x-1} {y+5}q-1 6 0 {15*ease(f,start,start+.031)}" stroke="#be4f2a" fill="none" stroke-width={3.15*flow}/>{/if}
    {/each}
  {/if}
{/snippet}
{#snippet roastAndProbe()}
  {@const enter=ease(p,.025,.13)}
  {@const insert=ease(p,.14,.25)}
  {@const close=ease(p,.25,.34)}
  {@const brown=ease(p,.35,.60)}
  {@const open=ease(p,.60,.69)}
  {@const withdraw=ease(p,.69,.79)}
  {@const leave=ease(p,.76,.85)}
  {@const rack=insert-withdraw}
  {@const ox=340*(1-enter+leave)}
  {@const y=113+28*(enter-leave)-34*rack}
  {@const sx=1-.12*(enter-leave)-.23*rack}
  {@const sy=1-.31*(enter-leave)-.31*rack}
  <g transform="translate({ox} 0)"><KitchenOven setting="200°C" timing="35–40 min" heat={1} door={1-close+open}>
    <g transform="translate({160-ox} {y}) scale({sx} {sy}) translate(-160 -113)">{@render trayFood(brown)}</g>
  </KitchenOven></g>
  {#if open>0}<g opacity={open*.8}>{@render steam(111,y-21,p)}{@render steam(206,y-17,p+.22)}</g>{/if}
  <!-- The thick lobe of the third near drumstick is left of the bone, on the near side. -->
  <g transform="translate(3 5)">{@render thermometer(.65+.35*part(p,.84,.97),'74°C')}</g>
{/snippet}
{#snippet pack()}
  {@const set=ease(p,.02,.15)}
  {@const collect=8*part(p,.15,.75)}
  {@const away=ease(p,.75,.87)}
  {@const lid=ease(p,.77,.97)}
  {@const trayY=mix(113,44,set)-118*away}
  {@const traySize=mix(1,.59,set)}
  <g transform="translate(0 {150*(1-set)})" stroke="#557e84">
    <path d="M74 89Q75 84 83 84H237Q244 84 246 90L258 137Q258 144 250 145H71Q62 144 63 137Z" fill="#b5d3d5"/>
    <path d="M81 91H240L249 134H71Z" fill="#e1ece6" stroke="#83a6a7"/>
  </g>
  <g transform="translate(160 {trayY}) scale({traySize}) translate(-160 -113)">{@render linedTray()}</g>
  {#each legs as l (l.i)}
    {@const f=collect-l.i}
    {@const lift=ease(f,.14,.79)}
    {@const tx=94+(l.i%4)*40}
    {@const ty=103+Math.floor(l.i/4)*24}
    {@const x=mix(160+(trayX[l.i]-160)*traySize,tx,lift)}
    {@const y=mix(trayY+(l.y-113)*traySize,ty+3,lift)-21*Math.sin(Math.PI*lift)}
    {#if f>0 && f<1}
      {@const grab=ease(f,.01,.14)-ease(f,.79,.99)}
      <g transform="translate({x+23*(1-grab)} {y+3}) rotate({10*lift}) scale(.57)" opacity={Math.min(1,grab*5)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({mix(l.a,-10,lift)}) scale({mix(.54*traySize,.42,lift)})">{@render leg(id,2,1,1,1,true)}</g>
  {/each}
  <g transform="translate(0 {150*(1-set)})" stroke="#557e84">
    <path d="M63 137Q62 144 71 145H250Q258 144 258 137L253 156Q252 162 245 163H76Q69 162 68 156Z" fill="#aacacd"/>
    <path d="M71 145H249" fill="none" stroke="#d8e9e6" stroke-width="2.2"/>
  </g>
  {#if lid>0}<g transform="translate({165*(1-lid)} {-63*(1-lid)})" stroke="#397f7d" opacity={Math.min(1,lid*6)}>
    <path d="M72 87Q73 81 81 81H239Q246 81 248 87L261 136Q263 145 252 148H68Q57 146 60 136Z" fill="#c7e4dc" fill-opacity=".54" stroke-width="4"/>
    <path d="M81 88H239L251 136H68Z" fill="none" stroke="#9bc4bc"/>
    <path d="M66 142Q68 145 74 145H248Q254 145 258 141L257 147Q254 151 248 151H72Q65 151 63 147Z" fill="#68aba3"/>
    <path d="M135 145H185L182 153H138Z" fill="#4a8f88"/>
  </g>{/if}
{/snippet}

{@render defs(id)}
{#if step===10}{@render arrange()}{:else if step===11}{@render spoonOver()}{:else if step===12}{@render roastAndProbe()}{:else if step===13}{@render pack()}{/if}
