<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { pot, jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { simmerBubbles } from './ThaiGreenCurryFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl as smallBowl } from './KitchenWok.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { amounts, portions, ingredient, surface, jug, curryPaste, basilColor, coconutColor, stockColor, type Kind } from './ThaiGreenChickenSoupFood.svelte';
  let {step,progress:p,background=false}:{step:number;progress:number;background?:boolean}=$props();
  const id=$props.id();
  const pasteSpots=[[-23,-3],[9,-4],[-6,5],[21,4]];
  const oil=$derived(step===5?ease(p,.064,.207):1);
  const fry=$derived(step===5?ease(p,.56,.94):1);
  const cook=$derived(step===6?ease(p,.44,.93):Number(step>6));
  const milkT=$derived(step===7?part(p,.19,.405):Number(step>7));
  const stockT=$derived(step===7?part(p,.399,.584):Number(step>7));
  const milk=$derived(ease(milkT,.26,.7)), stock=$derived(ease(stockT,.33,.79));
  const pasteT=$derived(step===7?part(p,.005,.195):Number(step>7));
  const fishT=$derived(step===7?part(p,.713,.88):0);
  const herbT=$derived(step===14?part(p,.005,.367):0);
  const stir=$derived(step===5?part(p,.565,.93):step===6?part(p,.45,.93):step===7?part(p,.857,.99):step===14?part(p,.605,.908):0);
  const turning=$derived(2*Math.PI*stir);
  const basil=$derived(step===14?ease(stir,.02,.94):0);
  const simmer=$derived(step===8 && !background?ease(p,.09,.43):step>=8?.83:step===7?.13*stock:0);
  const soft=$derived(step===11?(background?.77:ease(p,.08,.72)):Number(step>11));
  const lipX=149,lipY=61,rim=44;
  function added(kind:Kind){
    switch(kind){
      case 'onion':return step===5?part(p,.236,.562):1;
      case 'meat':case 'garlic':return step===6?part(p,.012,.458):Number(step>6);
      case 'leaf':return step===7?part(p,.571,.722):Number(step>7);
      case 'top':case 'bean':return step===10?part(p,0,.49):Number(step>10);
      case 'shoot':return step===10?part(p,.472,.972):Number(step>10);
      case 'white':return step===14?part(p,.35,.612):0;
    }
  }
  function entry(kind:Kind){
    if(step===5 && kind==='onion')return ease(p,.227,.252);
    if(step===7 && kind==='leaf')return ease(p,.56,.58);
    if(step===10 && kind==='shoot')return ease(p,.47,.498);
    if(step===14 && kind==='white')return ease(p,.345,.368);
    return Number(kind==='onion' || (step>=6 && (kind==='meat'||kind==='garlic')) || (step>=7 && kind==='leaf') || (step>=10 && (kind==='top'||kind==='bean'||kind==='shoot')) || (step===14 && kind==='white'));
  }
</script>

{#snippet dish(t:number,alpha=1)}
  {#if t<1 && alpha>0}<g transform={tipPose(t,lipX,lipY,rim,71)} opacity={alpha*(1-ease(t,.83,.98))}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet bambooTin(t:number)}
  {@const leave=ease(t,.80,1)}
  <g transform="translate({lipX+64*leave} {lipY-24*leave}) rotate({-113*ease(t,.045,.30)}) scale(1.02) translate(18 0)" opacity={entry('shoot')*(1-leave)}>
    {@render tin('bamboo',1-ease(t,.23,.77))}
    {#if t<.69}<g transform="translate(0 -1.5) scale({.73*(1-ease(t,.27,.68))} .56)">{@render ingredient('shoot',2)}</g>{/if}
  </g>
{/snippet}

{#snippet toppings()}
  {#each portions as v (v.key)}
    {@const show=entry(v.kind)}
    {#if show>0}
      {@const t=added(v.kind)}
      {@const order=v.i/(amounts[v.kind].length-1)}
      {@const beanCook=v.kind==='bean'?soft:fry}
      {@const dx=v.x*Math.cos(turning)-4.5*v.y*Math.sin(turning)}
      {@const dy=v.y*Math.cos(turning)+v.x*Math.sin(turning)/4.5}
      {@const bob=1.05*simmer*Math.sin(Math.PI*2*p*3+v.i)*Math.sin(Math.PI*p)}
      {@const canned=v.kind==='shoot' && step===10 && t<1}
      {@const fall=canned?part(t,.265+.38*order,.455+.38*order):1}
      {@const pose=canned?`translate(${mix(lipX,160+dx,fall)} ${mix(lipY,110+dy+bob,fall*fall)})`:t<1?feedPose(t,lipX,lipY,rim,v.x/70,v.y/16,order,160+dx,110+dy+bob):`translate(${160+dx} ${110+dy+bob})`}
      {@const opacity=show*(canned?ease(fall,0,.16):1)*(1-(v.kind==='onion'?.70:v.kind==='garlic'?.34:.04)*milk)}
      <g transform={pose} opacity={opacity}><g transform="rotate({v.angle+18*Math.sin(turning)})">{@render ingredient(v.kind,v.i,cook,beanCook)}</g></g>
    {/if}
  {/each}
{/snippet}

{#snippet paste(t:number)}
  {@const fade=1-ease(milkT,.3,.78)}
  {#if fade>0}
    {#if t<1}{@render dish(t)}{/if}
    {#each pasteSpots as pt,i (pt)}
      <g transform={feedPose(t,lipX,lipY,rim,pt[0]/37,pt[1]/8,i/3,160+pt[0],110+pt[1])} opacity={fade}>
        <g transform="rotate({i*21-25}) scale(1.05 .88)">{@render curryPaste()}</g>
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet milkPour(t:number)}
  {@const tip=ease(t,.03,.20)-ease(t,.70,.85)}
  {@const leave=ease(t,.75,.98)}
  {@render jet(t,.21,.66,176,55,164,111,coconutColor,7)}
  <g transform="translate({176+50*leave} {55-20*leave}) rotate({-107*tip}) scale(.98) translate(18 0)" opacity={ease(t,0,.07)-leave}>{@render tin('coconut',1-ease(t,.21,.71))}</g>
{/snippet}

{#snippet fish(t:number)}
  {@const clock=2*t}
  {@const k=Math.min(1,Math.floor(clock))}
  {@const f=clock-k}
  {@const carry=ease(f,.08,.43)-ease(f,.81,.99)}
  {@const tip=ease(f,.45,.60)-ease(f,.73,.85)}
  {@const empty=ease(f,.55,.72)}
  {@const x=mix(85,163+11*k,carry)}
  {@const y=65-15*Math.sin(Math.PI*carry)}
  {#if t<1}<g opacity={ease(t,0,.055)-ease(t,.94,1)}>
    <g transform="translate(85 67)">{@render smallBowl('#915c36',1-.41*(k+empty))}
      <path d="M-9 10l-5 -3 .7 6.5 4 -1q5.5 4 14 -.4l2 -2q-7 -5 -15.7 -.1Z" fill="#e2d9b2" stroke="#53736c" stroke-width=".8"/><circle cx="2.5" cy="10.8" r=".8" fill="#51736b" stroke="none"/>
    </g>
    <g transform="translate({x} {y}) rotate({-44*tip}) scale(.79)">{@render spoon()}<ellipse rx={10*(1-empty)} ry={4.5*(1-empty)} cy="-1.6" transform="rotate(-20)" fill="#985930" stroke="none"/></g>
    {@render jet(f,.52,.70,x-4,y+2,159+11*k,110,'#965831',3.3)}
  </g>{/if}
  {#each [0,1] as i (i)}<ellipse cx={159+11*i} cy="110" rx={7*ease(clock-i,.6,.77)} ry={2.2*ease(clock-i,.6,.77)} fill="#a16f41" opacity={.75*(1-ease(stir,.01,.77))} stroke="none"/>{/each}
{/snippet}

{#snippet basilPour(t:number)}
  {@const drain=ease(t,.267,.666)}
  {@const tilt=(59.4*ease(t,.03,.267)+22.6*drain)*(1-ease(t,.73,.89))}
  {@const leave=ease(t,.80,.99)}
  {@const y=32+25*tilt/82}
  {@const slope=.58/.66*Math.tan(tilt*Math.PI/180)}
  <!-- The surface reaches the spout's inner bend; paste then runs down its lip. -->
  {@const level=Math.max(6.5+2*slope,-32+28*slope)}
  {#if t<1}<g transform="translate({172+68*leave} {y-17*leave}) rotate({-tilt}) scale(.58 .66) translate(40 45)" opacity={1-leave}>
    {@render jug(id+'-pour',drain===1?34:level,drain===1?0:slope,basilColor)}
    {#if drain>0 && drain<1}<path d="M-28 -32 -37 -43 -40 -45" fill="none" stroke={basilColor} stroke-width="6" opacity={ease(t,.267,.30)-ease(t,.63,.666)}/>{/if}
  </g>{/if}
  {@render jet(t,.267,.666,173,y-1,162,109,basilColor,6.1)}
  {#if drain>0 && basil<1}<g opacity={1-basil} transform="translate(161 109) scale({Math.sqrt(drain)})"><path d="M-21 0q1 -4 11 -3 8 -4 17 -.7 14 -1 16 3.3 -2 5 -19 4.2 -20 2 -25 -3.8Z" fill={basilColor} stroke="#769c60" stroke-width="1"/></g>{/if}
{/snippet}

{@render burner(160,182,step===5?.78*ease(p,.012,.18):step>=8?.5:.72)}
{@render pot('#897765')}
{#if oil>0 && milk<1}<g transform="translate(159 111) scale({Math.sqrt(oil)})" opacity={1-milk}>
  <path d="M-63 -.3Q-65 -7 -41 -10q15 -5 38 -2 36 -4 59 5 15 7 -3 13 -25 6 -51 5 -35 3 -60 -5Z" fill="#d5b368" stroke="#ead193" stroke-width="1.7"/>
  <path d="M-51 -2q6 -4 18 -4 M4 8q18 1 32 -2" fill="none" stroke="#fae0a0" stroke-width="1.55"/>
</g>{/if}
{@render surface(milk,stock,basil)}
{#if step===7}{@render paste(pasteT)}{/if}
{#if step===14}{@render basilPour(herbT)}{/if}
{#if step===5}{@render dish(added('onion'),entry('onion'))}
{:else if step===6}{@render dish(added('meat'))}
{:else if step===7}{@render dish(added('leaf'),entry('leaf'))}
{:else if step===10}{@render dish(added('bean'))}{@render bambooTin(added('shoot'))}
{:else if step===14}{@render dish(added('white'),entry('white'))}{/if}
{@render toppings()}
{#if step===5}<g transform="translate(0 -9)">{@render oilBottle(.32*part(p,0,.238))}</g>
{:else if step===7}
  {#if milkT>0 && milkT<1}{@render milkPour(milkT)}{/if}
  {#if stockT>0 && stockT<1}<g opacity={ease(stockT,0,.065)}>{@render pour(stockT,179,56,110,stockColor,1.04)}</g>{/if}
  {#if fishT>0}{@render fish(fishT)}{/if}
{/if}
{#if stir>0 && stir<1}
  {@const reach=ease(stir,0,.12)-ease(stir,.87,1)}
  {@const rot=2*Math.PI*stir}
  {@render swirl(stir,step===14?'#658f51':step===7?'#eee8b7':'#ead799',.65*Math.sin(Math.PI*stir))}
  <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={160+41*Math.sin(rot)+15*(1-reach)} y={110-8*Math.cos(rot)-33*(1-reach)} angle={21+21*Math.sin(rot)}/></g>
{/if}
{#if simmer>0}
  <g transform="translate(160 110) scale(.86 .86)">{@render simmerBubbles(p,simmer)}</g>
  <g opacity={.58*simmer}><g transform="translate(-12 0)">{@render steam(141,84,p)}</g>{@render steam(191,85,p+.3)}</g>
{/if}
{#if !background}
  {#if step===5 && p>.55}<g opacity={ease(p,.55,.60)}>{@render timer('3 min',fry)}</g>
  {:else if step===8 && p>.28}<g opacity={ease(p,.28,.40)}>{@render timer('12 min',part(p,.38,.96))}</g>
  {:else if step===11}
    {@render timer('4–6 min',part(p,.02,.75))}
    <!-- Probe tip finishes in the visibly largest, front-right piece of thigh. -->
    <g transform="translate(14 -15)">{@render thermometer(p,'74°C')}</g>
  {/if}
{/if}
