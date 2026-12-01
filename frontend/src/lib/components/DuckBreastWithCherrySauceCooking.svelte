<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import { burner, bowl } from './KitchenWok.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { breasts, panBreasts, breast, fat } from './DuckBreastWithCherrySauceFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const traySpots=[{x:105,y:112},{x:209,y:117}];
</script>

{#snippet sear()}
  {@const turn=step===6}
  {@const cooked=turn?1:ease(p,.47,.95)}
  {@const flesh=turn?ease(p,.54,.93):0}
  {@const leave=turn?1:ease(p,.46,.58)}
  {@render burner(turn?.87:1)}<Skillet />
  {@render fat(cooked*.9+flesh*.1)}
  {#if leave<1}<g transform="translate({74-6*leave} {48-4*leave}) scale(.5) translate(-155 -120)" opacity={1-leave}>{@render board()}</g>{/if}
  {#each panBreasts as b,i (b)}
    {@const from=breasts[i]}
    {@const t=turn?part(p,.035+.215*i,.275+.215*i):part(p,.025+.202*i,.252+.202*i)}
    {@const transport=turn?1:ease(t,.18,.79)}
    {@const flip=turn?ease(t,.18,.78):0}
    {@const lift=turn?23*Math.sin(Math.PI*flip):17*Math.sin(Math.PI*transport)}
    {@const x=mix(74+.5*(from.x-155),b.x,transport)}
    {@const y=mix(48+.5*(from.y-120),b.y,transport)-lift}
    {@const size=mix(.5,.8,transport)}
    <g transform="translate({x} {y}) scale({size} {size*(.15+.85*Math.abs(Math.cos(Math.PI*flip)))})">
      {@render breast(flip>=.5,10,cooked,flesh,1,1)}
    </g>
    {#if t>0 && t<1}
      {@const grip=ease(t,.015,.15)-ease(t,.84,.99)}
      <g transform="translate({x+6} {y-2-22*(1-grip)}) rotate({turn?14-24*flip:36-22*transport}) scale(.68)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>
    {/if}
    {#if cooked>0}
      <g transform="translate({b.x} {b.y})" fill="none" stroke="#fae4a0" opacity={cooked} stroke-width="1.25">
        {#each [-27,-8,17,29] as dx,j (dx)}
          {@const phase=(p*4+j*.22)%1}
          <ellipse cx={dx} cy={13+3*Math.sin(j)} rx={1.5+2.6*phase} ry={.8+1.3*phase} opacity={Math.sin(Math.PI*phase)} />
        {/each}
      </g>
    {/if}
  {/each}
  <g opacity={.63*cooked}>{@render steam(141,88,p)}</g>
  {#if (turn && p>.44) || (!turn && p>.47)}
    <g opacity={ease(p,turn?.44:.47,turn?.55:.59)}>{@render clock(65,49,turn?'2–3 min':'≈5 min',part(p,.52,.97))}</g>
  {/if}
{/snippet}

{#snippet roast()}
  {@const enter=ease(p,.005,.14)}
  {@const shut=ease(p,.14,.23)}
  {@const open=ease(p,.44,.53)}
  {@const take=ease(p,.53,.645)}
  {@const ovenY=-198*take}
  {@const cx=160}
  {@const cy=mix(158,116,enter)+mix(0,8,take)}
  {@const sx=mix(.90,.73,enter)+.27*take}
  {@const sy=mix(.72,.38,enter)+.62*take}
  {@const roast=ease(p,.24,.46)}
  <g transform="translate(0 {ovenY})">
    <KitchenOven setting="80°C" timing="45–50 min" heat={1} door={1-shut+open}>
      <g transform="translate({cx} {cy-ovenY}) scale({sx} {sy}) translate(-160 -112)">
        {@render tray()}
        {#each traySpots as b,i (b)}<g transform="translate({b.x} {b.y}) scale(.92)">{@render breast(true,10,.89+.11*roast,.87+.13*roast,1,1)}</g>{/each}
      </g>
    </KitchenOven>
  </g>
  {#each traySpots as b,i (b)}
    {@const probe=part(p,i===0?.648:.827,i===0?.824:.997)}
    {@const insert=ease(probe,0,.37)}
    {@const withdraw=i===0?ease(probe,.7,1):0}
    {#if probe>0 && withdraw<1}
      <g transform="translate({b.x-14-171+22*withdraw} {cy+b.y-112-134-32*withdraw})" opacity={1-withdraw}>
        {@render thermometer(.68+insert*.2,'74°C')}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet decant()}
  {@const tilt=ease(p,.12,.32)-ease(p,.74,.92)}
  {@const poured=ease(p,.34,.72)}
  {@const setup=ease(p,0,.18)}
  {@const x=59}
  {@const y=108}
  {@const f=part(p,.30,.39)}
  {@const tail=part(p,.70,.78)}
  <g transform="translate(56 150) scale(1.13)">{@render bowl('#d0a259',poured)}</g>
  <g transform="translate({x} {y}) rotate({-17*tilt}) scale(.82) translate(-43 -120)">
    <Skillet /><g transform="translate({145-27*tilt} 120) scale({1-.16*tilt} 1) translate(-145 -120)">{@render fat(1-.70*poured)}</g>
    {#if tilt>0}<path d="M124 121 Q89 134 65 130 L45 122" pathLength="1" stroke-dasharray="{tilt} 2" opacity={tilt*(1-ease(p,.68,.78))} fill="none" stroke="#d5af6c" stroke-width="4.7" />{/if}
  </g>
  {#if f>tail}<path d="M59 109 Q54 120 54 150" pathLength="1" stroke-dasharray="{f-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#d5ac65" stroke-width="4.6" />{/if}
  <g transform="translate({8+9*(1-setup)} -5) scale(.43)" opacity={setup}>
    <KitchenOven heat={1} setting="80°C" timing="45–50 min">
      <g transform="translate(160 115) scale(.72 .34) translate(-160 -112)">{@render tray()}{#each traySpots as b (b)}<g transform="translate({b.x} {b.y}) scale(.89)">{@render breast(true,10,1,1,1,1)}</g>{/each}</g>
    </KitchenOven>
  </g>
{/snippet}

{#if step===5 || step===6}{@render sear()}
{:else if step===7}{@render roast()}
{:else if step===8}{@render decant()}{/if}
