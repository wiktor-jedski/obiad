<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Skillet from './Skillet.svelte';
  import PaellaCatch from './PaellaCatch.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { finishedSauce } from './FishStewWithRouilleHob.svelte';
  import { portions, mussels, leaves, mainBite, checkedBite, thymeLeaf, lid } from './FishStewWithRouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const dish={x:148,y:81,r:67,s:.81}, shellDish={x:149,y:78,r:67,s:.76}, herbDish={x:158,y:57,r:67,s:.55};
  const start=[[-50,-6],[-37,-7],[-44,5],[-30,4],[-8,-7],[6,-8],[0,6],[32,-7],[47,-6],[37,6]];
  const cooked=$derived(step===21?0:step===22?ease(p,.32,.94):1);
</script>

{@render burner(146,174,step===21?.27+.42*ease(p,0,.16):step===22?.82-.48*ease(p,.26,.46):.35)}<Skillet/>
{@render finishedSauce(1)}
{#if step===21}
  {@const t=part(p,.12,.57)}
  {#if t<1}<g transform={tipped(t,dish)} opacity={1-ease(t,.83,1)}>{@render plate()}</g>{/if}
{/if}
{#if step===24}
  <g transform="translate(270 64) scale(.43 .49)">{@render bowl()}</g>
  <g transform="translate(171 65) scale(.79 .77)" opacity={ease(p,.45,.53)-ease(p,.94,.99)}>{@render plate()}</g>
{/if}
{#each portions as v,i (v)}
  {@const load=step===21?part(p,.12,.57):1}
  {@const fold=step===21?part(p,.54,.91):0}
  {@const nudge=Math.sin(Math.PI*fold)**2*Math.sin(fold*2*Math.PI+(i%3)*.65)}
  {@const xy=transfer(load,dish,start[i][0],start[i][1],v.x+9*nudge,v.y-5*nudge,i)}
  {@const flaked=step===24?ease(p,.36,.48):Number(step>24)}
  {@const test=step===24 && i===9?ease(p,.50,.61)-ease(p,.90,.98):0}
  {@const cut=step===24?ease(p,.70,.76):Number(step>24)}
  {@const x=mix(xy.x,170,test)}
  {@const y=mix(xy.y,60,test)-10*Math.sin(Math.PI*test)}
  <g transform="translate({x} {y}) rotate({xy.turn+6*nudge}) scale({mix(.65,1,xy.fall)+test*.70})">
    {#if step>=24}{@render checkedBite(i,id,i===5?flaked:cut,test)}{:else}{@render mainBite(i,cooked)}{/if}
  </g>
  {#if step===24 && i===5 && p>.26 && p<.53}
    {@const reach=ease(p,.26,.36)-ease(p,.47,.53)}
    <g transform="translate({v.x+2+8*flaked} {v.y-2-29*(1-reach)-3*flaked}) scale(.79)" opacity={Math.min(1,reach*4)}>{@render fork()}</g>
  {:else if step===24 && i===9 && ((p>.47 && p<.63)||(p>.87 && p<1))}
    {@const reach=p<.63?ease(p,.47,.50)-ease(p,.61,.63):ease(p,.87,.90)-ease(p,.98,1)}
    <g transform="translate({x} {y-5-13*(1-reach)}) scale(.63)" opacity={reach}>{@render tongs(.08+.45*(1-reach))}</g>
  {:else if step===24 && i===9 && p>=.63 && p<=.83}
    {@const down=ease(p,.63,.70)-ease(p,.76,.83)}
    <g opacity={ease(p,.63,.65)-ease(p,.81,.83)}><ChefKnife transform="translate(163 {48+15*down}) rotate({-45-35*down}) scale(.43) translate(48 22)"/></g>
  {/if}
{/each}
{#if step===21}
  {@const t=part(p,.52,.96)}
  {@const dip=ease(t,0,.10)-ease(t,.90,1)}
  <g opacity={dip}><WoodenSpoon x={192-86*ease(t,.09,.43)+78*ease(t,.52,.85)} y={122+7*Math.sin(t*4*Math.PI)-35*(1-dip)} angle={28-26*Math.sin(t*2*Math.PI)}/></g>
{/if}
{#if step>=23}
  {@const load=step===23?part(p,.14,.48):1}
  {#if step===23 && load<1}<g transform={tipped(load,shellDish)} opacity={ease(p,.10,.14)-ease(load,.82,1)}>{@render plate()}</g>{/if}
  {#each mussels as v,i (v)}
    {@const bad=i===2}
    {@const aside=step===24 && bad?ease(p,.08,.23):0}
    {@const open=bad?0:step===23?ease(p,.60+i*.012,.83+i*.008):1}
    {@const xy=transfer(load,shellDish,(i%3-1)*35,(Math.floor(i/3)-.5)*15,v[0],v[1],i)}
    {@const x=mix(xy.x,268,aside)}
    {@const y=mix(xy.y,63,aside)-32*Math.sin(Math.PI*aside)}
    {#if !bad || step<25}<g transform="translate({x} {y}) rotate({v[2]+xy.turn+20*aside}) scale({.73-.11*aside})" opacity={step===23?ease(p,.10,.14):1}><PaellaCatch kind="mussel" {open}/></g>{/if}
    {#if step===24 && bad && p<.28}
      {@const reach=ease(p,0,.08)-ease(p,.23,.28)}
      <g transform="translate({x} {y-2-17*(1-reach)}) rotate(-6) scale(.62)" opacity={reach}>{@render tongs(.07+.56*(1-reach))}</g>
    {/if}
  {/each}
{/if}
{#if step===22}
  {@const on=ease(p,.28,.45)}
  {@render bubbles(p,146,120,75,18,(.12+.85*ease(p,.05,.22))*(1-.66*on))}
  {@render lid(1-on,cooked)}<g opacity={on}>{@render clock(263,50,'3 min',part(p,.44,.95))}</g>
{:else if step===23}
  {@const on=1-ease(p,0,.14)+ease(p,.47,.60)-ease(p,.865,.98)}
  {@render bubbles(p,146,120,75,18,.48)}{@render lid(1-on,1)}
  <g opacity={ease(p,.54,.64)}>{@render clock(263,50,'2 min',part(p,.59,.88))}</g>
{:else if step===25}
  {@const t=part(p,.045,.93)}
  {#if t<1}<g transform={tipped(t,herbDish)} opacity={1-ease(t,.82,1)}>{@render plate()}</g>{/if}
  {#each leaves as v (v.i)}
    {@const xy=transfer(t,herbDish,42*v.x,11*v.y,146+81*v.x,120+23*v.y,v.i)}
    <g transform="translate({xy.x} {xy.y}) rotate({xy.turn+58*xy.fall})">{@render thymeLeaf(v.i)}</g>
  {/each}
{/if}
<g opacity={step===21?.6*ease(p,0,.16):.39}>{@render steam(141,90,p)}</g>
