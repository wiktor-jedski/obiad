<svelte:options namespace="svg" />
<script module lang="ts">
  import type { Catch } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  export const fish=[[97,119,-8],[131,106,9],[170,110,-12],[200,121,5],[158,133,4],[119,133,-6]];
  export const toppings: {kind:Catch;x:number;y:number;angle:number;closed?:boolean}[]=[
    {kind:'squid',x:85,y:113,angle:-12},{kind:'squid',x:141,y:124,angle:13},
    {kind:'prawn',x:110,y:109,angle:-20},{kind:'prawn',x:186,y:129,angle:10},
    {kind:'clam',x:148,y:103,angle:6},{kind:'clam',x:212,y:121,angle:-16,closed:true},
    {kind:'mussel',x:102,y:130,angle:-17},{kind:'mussel',x:182,y:106,angle:8},{kind:'mussel',x:129,y:142,angle:12,closed:true},
    {kind:'tentacles',x:210,y:109,angle:5}
  ];
</script>
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { codBite, seaBite } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  import { cover, thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  let {step,progress:p,serving=0}:{step:number;progress:number;serving?:number}=$props();
  const id=$props.id();
  const cook=$derived(step<19?0:step===19?ease(p,.19,.46):1);
  const flake=$derived(step<19?0:step===19?ease(p,.596,.643):1);
  const dishing=(batch:number)=>step===26 && serving>batch+.24;
</script>

{#if step===17}
  <g transform="translate({93-91*ease(p,.90,.98)} 58) scale(.81 .81)" opacity={1-ease(p,.90,.98)}>{@render plate()}</g>
{/if}
{#each fish as pos,i (pos)}
  {@const t=step===17?part(p,.035+i*.145,.03+(i+1)*.145):1}
  {@const move=ease(t,.08,.54)}
  {@const press=ease(t,.63,.88)}
  {@const x=mix(58+(i%3)*34,pos[0],move)}
  {@const y=mix(53+Math.floor(i/3)*10,pos[1]-3,move)-17*Math.sin(Math.PI*move)+4*press}
  {#if !(i===1 && dishing(0))}
    <g transform="translate({x} {y}) rotate({pos[2]}) scale({.78+.22*move})">
      <clipPath id="{id}-cod{i}"><rect x="-28" y="-21" width="56" height={44-21*press}/></clipPath>
      <g clip-path="url(#{id}-cod{i})">
        {#if i===4 && flake>0}
          <clipPath id="{id}-loin"><path d="M-25 -22H14L-9 22H-25Z"/></clipPath>
          <clipPath id="{id}-flake"><path d="M14 -22H25V22H-9Z"/></clipPath>
          <g clip-path="url(#{id}-loin)">{@render codBite(i,cook)}</g>
          <g transform="translate({5*flake} {-2*flake})"><g clip-path="url(#{id}-flake)">{@render codBite(i,cook)}</g></g>
        {:else}{@render codBite(i,cook)}{/if}
      </g>
      {#if press>0}<path d="M-12 2q6 1 11 .4t12 -.7" stroke="#d78550" stroke-width="1.7" fill="none" opacity={.8*press}/>{/if}
    </g>
  {/if}
  {#if step===17 && t>0 && t<1}
    {#if t<.58}<g transform="translate({x} {y-8*(1-ease(t,0,.08))-8*ease(t,.53,.58)}) scale(.54)" opacity={ease(t,0,.06)-ease(t,.53,.58)}>{@render tongs(1-ease(t,.012,.08)+ease(t,.52,.57))}</g>
    {:else}<g opacity={ease(t,.58,.64)-ease(t,.90,.99)}><WoodenSpoon x={x+2} y={y-17*(1-ease(t,.58,.66))-20*ease(t,.89,.99)-2} angle={24}/></g>{/if}
  {/if}
{/each}
{#if step>=18}
  {#if step===18}<g transform="translate({161+130*ease(p,.925,.99)} 57) scale(1.05 .83)" opacity={1-ease(p,.925,.99)}>{@render plate()}</g>{/if}
  {#if step===20}<g transform="translate({271+66*(1-ease(p,0,.12))} 70) scale(.48 .67)">{@render bowl()}</g>{/if}
  {#each toppings as a,i (a)}
    {@const t=step===18?part(p,.02+i*.90/toppings.length,.02+(i+1)*.90/toppings.length):1}
    {@const move=ease(t,.16,.82)}
    {@const clean=a.closed?(step>20?1:step===20?part(p,i===5?.12:.49,i===5?.49:.88):0):0}
    {@const lift=ease(clean,.17,.78)}
    {@const x=mix(mix(98+(i%5)*30,a.x,move),264+Number(i===8)*14,lift)}
    {@const y=mix(mix(53+Math.floor(i/5)*10,a.y,move)-16*Math.sin(Math.PI*move),69,lift)-29*Math.sin(Math.PI*lift)}
    {#if !(step>20 && a.closed) && !(i===4 && dishing(0)) && !(i===3 && dishing(1)) && !((i===0 || i===6) && dishing(2))}
      <g transform="translate({x} {y}) rotate({a.angle}) scale({.70+.08*move})">{@render seaBite(a.kind,cook,a.closed?0:cook)}</g>
    {/if}
    {#if (step===18 && t>0 && t<1) || (step===20 && clean>0 && clean<1)}
      {@const u=step===18?t:clean}
      <g transform="translate({x} {y-16*(1-ease(u,0,.16))-19*ease(u,.83,.98)}) scale(.62)" opacity={ease(u,0,.1)-ease(u,.88,1)}>{@render tongs(1-ease(u,.01,.16)+ease(u,.78,.91))}</g>
    {/if}
  {/each}
  {#if step===19}
    {@const on=ease(p,.03,.17)-ease(p,.46,.56)}
    <g transform="translate(146 120) scale(1.06 1.10) translate(-146 -120)">{@render cover(1-on,cook)}</g>
    <g opacity={ease(p,.07,.18)-ease(p,.46,.56)}>{@render clock(262,53,'6–8 min',part(p,.17,.46))}</g>
    {#if p>=.55 && p<.67}
      {@const touch=ease(p,.55,.596)-ease(p,.643,.67)}
      <g transform="translate({160+5*flake} {131-22*(1-touch)-2*flake}) scale(.62)" opacity={ease(p,.55,.565)-ease(p,.65,.67)}>{@render fork()}</g>
    {/if}
    {#if p>=.67 && p<.825}
      {@const probe=part(p,.67,.825)}
      <g transform="translate(153 130) scale(.85) translate(-171 -134)" opacity={1-ease(probe,.83,1)}>{@render thermometer(.67+.33*part(probe,0,.79),'63°C')}</g>
    {:else if p>=.825}
      <g transform="translate(188 122) scale(.85) translate(-171 -134)">{@render thermometer(.67+.33*part(p,.825,.963),'63°C')}</g>
    {/if}
  {/if}
{/if}
