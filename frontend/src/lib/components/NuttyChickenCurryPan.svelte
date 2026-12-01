<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import AddSauce from './NuttyChickenCurrySauce.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { tipped, transfer as tipFood, type Lip } from './KungPoPrawnsFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { chicken, greens, topping, red, chickenBite, leaf, paste, sauce, slice } from './NuttyChickenCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const greenDish:Lip={x:125,y:65,r:85,s:.53}, redDish:Lip={x:174,y:69,r:-85,s:.54};
  const load=$derived(step===7?part(p,0,.32):1);
  const brown=$derived(step===7?ease(p,.31,.94):1);
  const pasteMix=$derived(step===8?ease(p,.38,.84):+(step>8));
  const stock=$derived(step===9?ease(p,.45,.57):+(step>9));
  const yoghurt=$derived(step===9?ease(p,.64,.755):+(step>9));
  const creamy=$derived(step===9?ease(p,.75,.96):+(step>9));
  const thick=$derived(step===10?ease(p,.14,.81):+(step>10));
  const stir=$derived(step===7?part(p,.28,.92):step===8?part(p,.32,.94):step===9?part(p,.735,.98):step===11?part(p,.37,.97):0);
  const phase=$derived(part(stir,.11,.86)*Math.PI*4);
  const motion=$derived(Math.sin(phase)*.52);
  const active=$derived(ease(stir,0,.11)-ease(stir,.86,1));
  const tumble=$derived(step===11?ease(p,.39,.91):+(step>11));
</script>

{#snippet plateful(t:number,dish:Lip)}
  {@const leave=ease(t,.83,1)}
  {#if leave<1}<g transform="translate({-136*Math.sign(dish.r)*leave} {-19*leave})" opacity={1-leave}><g transform={tipped(t,dish)}>{@render plate()}</g></g>{/if}
{/snippet}
{#snippet pasteIn()}
  {@const t=part(p,.025,.38)}
  {@const tip=ease(t,0,.38)}
  {@const slide=ease(t,.31,.52)}
  {@const fall=part(t,.52,.76)}
  {@const leave=ease(t,.76,1)}
  {@const a=tip*57*Math.PI/180}
  {#if leave<1}<g transform="translate({131-143*leave} {69-19*leave}) rotate({57*tip}) scale(.50) translate(-71 0)">{@render bowl()}</g>{/if}
  {#if pasteMix<1}<g transform="translate({mix(131-34*(1-slide)*Math.cos(a),139,fall)+7*Math.sin(phase)*pasteMix} {mix(69-34*(1-slide)*Math.sin(a),119,fall*fall)}) rotate({16*tip*(1-fall)}) scale({.94+.5*pasteMix} {.84-.55*pasteMix})" opacity={1-pasteMix}>{@render paste()}</g>{/if}
{/snippet}

{@render burner(146,169,step<10?.77:step===10?mix(.77,.39,ease(p,.02,.22)):.39)}<Skillet/>
{@render oil(.57,1,p)}
{#if stock>0}<g transform="translate({mix(141,146,stock)} 120)">{@render sauce(.80*stock+.20*yoghurt,creamy,thick)}</g>{/if}
{#if load<1}{@render feeder(load)}{/if}
{#each chicken as s (s.i)}
  {@const u=(s.x-146)/88}
  {@const v=(s.y-120)/26}
  {@const a=motion*(.76+(s.i%3)*.10)}
  {@const x=146+88*(u*Math.cos(a)-v*Math.sin(a))}
  {@const y=120+26*(v*Math.cos(a)+u*Math.sin(a))}
  <g transform={transfer(load,s.i,chicken.length,x,y,s.angle+20*motion,s.k)}>
    {@render chickenBite(brown,pasteMix)}
    {#if pasteMix>0}<g transform="translate(1 1)" opacity={pasteMix*(1-.59*stock)} stroke="none"><path d="m-6 -3 3 -2 2 1 -2 2Z" fill="#8b593b"/><path d="m2 1 4 -2 1 1 -1 2Z" fill="#718146"/></g>{/if}
  </g>
{/each}
{#if step===8}{@render pasteIn()}{/if}
{#if step===9}<AddSauce progress={p}/>{/if}
{#if step>=10}{@render bubbles(p,146,119,82,24,step===10?.43+.39*ease(p,.01,.25):.57)}{/if}
{#if step>=11}
  {@const t=step===11?part(p,.015,.43):1}
  {#if step===11}{@render plateful(t,greenDish)}{/if}
  {#each greens as s (s.i)}
    {@const pose=tipFood(t,greenDish,62*s.x,12*s.y,146+79*(s.x*Math.cos(motion)-s.y*Math.sin(motion)),120+23*(s.y*Math.cos(motion)+s.x*Math.sin(motion)),s.i)}
    <g transform="translate({pose.x} {pose.y}) rotate({s.angle+pose.turn+24*motion}) scale({mix(.38,.57,pose.fall)})" opacity={1-.27*tumble}>{@render leaf(tumble)}</g>
  {/each}
{/if}
{#if step===12}
  {@const herbs=part(p,0,.48)}
  {@const chilli=part(p,.45,.97)}
  {@render plateful(herbs,greenDish)}
  {#if p>=.41}<g opacity={ease(p,.41,.45)}>{@render plateful(chilli,redDish)}</g>{/if}
  {#each topping as s (s.i)}
    {@const pos=tipFood(herbs,greenDish,s.x*59,s.y*13,146+75*s.x,117+22*s.y,s.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s.angle+pos.turn}) scale({mix(.40,.64,pos.fall)})">{@render leaf()}</g>
  {/each}
  {#if p>=.41}{#each red as s (s.i)}
    {@const pos=tipFood(chilli,redDish,(s.i%5-2)*22,(Math.floor(s.i/5)-.5)*12,145+75*s.y,120-21*s.x,s.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s.angle*.50+pos.turn}) scale({mix(.55,.88,pos.fall)})" opacity={ease(p,.41,.45)}>{@render slice()}</g>
  {/each}{/if}
{/if}
{#if active>0}<g opacity={active}><WoodenSpoon x={146+55*Math.cos(phase)+13*(1-active)} y={120+15*Math.sin(phase)-25*(1-active)} angle={22+13*Math.cos(phase)}/></g>{/if}
{#if step===7 || step===8 || step===10}
  {@const clock=step===10?part(p,.04,.81):step===8?part(p,.31,.96):part(p,.28,.96)}
  <g transform={step===10?'translate(6 6) scale(.91)':'translate(218 4) scale(.92)'} opacity={step===10?1:ease(p,.22,.33)}>{@render timer(step===10?'10 min':'1 min',clock)}</g>
{/if}
{#if step>=7}<g opacity={.55*brown}>{@render steam(141,94,p)}</g>{/if}
{#if step===10}{@render thermometer(p,'74°C')}{/if}
