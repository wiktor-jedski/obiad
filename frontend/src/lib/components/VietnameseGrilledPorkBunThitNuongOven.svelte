<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { mix, ease, part } from './ZucchiniKitchen.svelte';
  import { pork, eggRoll, trayPork, trayRolls } from './VietnameseGrilledPorkBunThitNuongFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const ovenPose=(near:number)=>`translate(160 ${mix(115,153,near)}) scale(${mix(.72,.96,near)} ${mix(.26,.86,near)}) translate(-160 -111)`;
</script>

{#snippet meatTray(baked:number,firstSide:number,secondSide:number,turns:number,load=1,juices=0)}
  {@render tray()}
  {#each trayPork as pos,i (pos)}
    {@const flip=part(turns-i)}
    {@const lift=Math.sin(flip*Math.PI)}
    {@const lowering=i===7?1-load:0}
    {@const x=pos[0]+16*lowering}
    {@const y=pos[1]-38*lowering-13*lift}
    {#if juices>0}<ellipse cx={pos[0]-1} cy={pos[1]+4} rx={mix(15,22,juices)} ry={mix(4,8.5,juices)} opacity={.52*juices} fill="#b27e4c" stroke="none"/>{/if}
    <g transform="translate({x} {y}) rotate({pos[2]-14*lift}) scale(1 {(.98-.025*(i%3))*Math.cos(flip*Math.PI)})">{@render pork(i,1,baked,flip<=.5?firstSide:secondSide)}</g>
    {#if i===7 && load<1}<g transform="translate({x+1} {y-16*ease(load,.7,1)}) scale(.59)" opacity={1-ease(load,.73,.98)}>{@render tongs(ease(load,.63,.83))}</g>{/if}
  {/each}
{/snippet}
{#snippet bake()}
  {@const load=ease(p,.025,.165)}
  {@const trayIn=ease(p,.175,.365)}
  {@const door=1-ease(p,.37,.50)}
  {@const baked=ease(p,.48,.945)}
  <KitchenOven heat={.73+.27*baked} {door} setting="190°C" timing="10–15 min">
    {#snippet children()}<g transform={ovenPose(1-trayIn)}>{@render meatTray(baked,0,0,0,load)}</g>{/snippet}
  </KitchenOven>
{/snippet}
{#snippet broil()}
  {@const first=ease(p,.015,.19)}
  {@const open=ease(p,.16,.22)-ease(p,.614,.67)+ease(p,.77,.825)}
  {@const near=ease(p,.22,.275)-ease(p,.56,.61)+ease(p,.826,.894)}
  {@const turns=8*part(p,.277,.56)}
  {@const i=Math.min(7,Math.floor(turns))}
  {@const f=turns-i}
  {@const second=ease(p,.65,.79)}
  {@const target=trayPork[i]}
  {@const following=trayPork[Math.min(7,i+1)]}
  <KitchenOven heat={1-.41*near} door={open} setting="Broil">
    {#snippet children()}
      <g transform={ovenPose(near)}>
        {@render meatTray(1,first,second*.97,turns,1,.25*first+.15*second)}
        {#if p>=.268 && p<.57}
          {@const contact=ease(p,.268,.286)-ease(p,.55,.57)}
          <g transform="translate({mix(target[0],following[0],ease(f,.81,1))} {mix(target[1],following[1],ease(f,.81,1))-13*Math.sin(Math.PI*f)-21*(1-contact)}) scale(.60)" opacity={contact}>{@render tongs(1-ease(f,.04,.22)+ease(f,.70,.9))}</g>
        {/if}
      </g>
    {/snippet}
  </KitchenOven>
  <!-- Probe tip (171,134) meets the centre of the thicker slice after the tray clears the oven. -->
  {#if p>.885}<g transform="translate(12 29)">{@render thermometer(.68+.32*part(p,.887,.975),'63°C')}</g>{/if}
{/snippet}
{#snippet rest()}
  {@const settle=ease(p,.035,.28)}
  {@const rest=part(p,.28,.96)}
  {@const cx=160}
  {@const cy=mix(153,119,settle)-7*Math.sin(Math.PI*settle)}
  {#if settle<1}<g transform="translate(0 {-76*settle})" opacity={1-settle}><KitchenOven door={1} heat={0} setting=""/></g>{/if}
  <g transform="translate({cx} {cy+26}) scale(1.82 1.6)" opacity={settle}>{@render hotPad()}</g>
  <g transform="translate({cx} {cy}) scale({.96+.11*settle} {.86+.32*settle}) translate(-160 -111)">{@render meatTray(1,1,.97,8,1,.40+.54*rest)}</g>
  <g opacity={1-.92*rest}>{@render steam(170,cy-24,p)}</g>
  {#if settle>.52}<g transform="translate(11 4)" opacity={ease(settle,.52,1)}>{@render timer('≥ 3 min',rest)}</g>{/if}
{/snippet}
{#snippet rollBox()}
  <g transform="translate(38 60) rotate(-8)">
    <path d="M-24 -23l8 -6h44v55l-8 7h-44Z" fill="#d5b48a" stroke="#907657"/>
    <path d="M-24 -23h44v56h-44Z" fill="#f2dfb6" stroke="#9f8868"/>
    <path d="M-24 -23h44v15h-44Z" fill="#9a5743" stroke="none"/>
    <g transform="translate(-2 -2) rotate(-18) scale(.37 .51)">{@render eggRoll()}</g>
    <rect x="-16" y="13" width="17" height="12" rx="1" stroke="#796e54" fill="none" stroke-width="1.3"/>
    <path d="M-14 16h13m-11 5h9 m8 -6h10m-10 4h8m-8 4h9" stroke="#796e54" fill="none" stroke-width="1.15"/>
  </g>
{/snippet}
{#snippet heatRolls()}
  {@const insert=ease(p,.12,.32)}
  {@const heat=ease(p,.39,.78)}
  {@const door=1-ease(p,.32,.44)+ease(p,.77,.86)}
  {@const near=1-insert+ease(p,.86,.968)}
  <KitchenOven heat={.37+.63*heat} {door} setting="">
    {#snippet children()}
      <g transform={ovenPose(near)}>{@render tray()}
        {#each trayRolls as r (r)}<g transform="translate({r[0]} {r[1]}) rotate({r[2]}) scale(.87 .86)">{@render eggRoll(heat)}</g>{/each}
      </g>
    {/snippet}
  </KitchenOven>
  {#if p<.40}<g opacity={1-ease(p,.22,.40)}>{@render rollBox()}</g>{/if}
  {#if heat>0 && near>0}<g opacity={near*heat*.88}>{@render steam(160,131,p)}</g>{/if}
{/snippet}
{#if step===5}{@render bake()}{:else if step===6}{@render broil()}{:else if step===7}{@render rest()}{:else if step===10}{@render heatRolls()}{/if}
