<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, onionDie, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { oilBottle, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { powderSpoon as seasoning } from './FlamicheFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { onionSites, onions, crumbles, stirring } from './ChiliConCarneFood.svelte';
  import { scallion } from './SichuanEggplantFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import BeefPan from './ChiliConCarnePan.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const beef=sites(39), flecks=sites(34), greens=sites(23);
  const boilSites=sites(10);
  const turn=$derived(step===9?part(p,.40,.96):step===10?part(p,.44,.77):step===12?part(p,.47,.97):step===13?part(p,.25,.78):step===15?part(p,.32,.96):0);
  const addWater=$derived(step===13 ? .51*ease(p,.084,.269)+.49*ease(p,.399,.583) : step>13 ? 1:0);
  const reduce=$derived(step===14?ease(p,.19,.95):step>14?1:0);
  const move=$derived(step===16?ease(p,.035,.56):0);
  const cool=$derived(step===16?ease(p,.32,.96):0);
</script>

{#snippet herb(i:number)}
  <path d="M-3.5 1 q.3 -3.2 4.7 -3 Q1 -.2 -1.5 .8 L3 -.3" fill="#7f8a4c" stroke="#5d713d" stroke-width=".8"/>
{/snippet}
{#snippet ketchup()}
  <path d="M-13 1 C-15 -4 -6 -3 -5 -7 Q-2 -10 -1 -6 Q1 -5 5 -5 Q12 -6 15 0 Q17 5 5 6 Q-9 7 -13 1Z" fill="#bb432c" stroke="#913b2a" stroke-width="1.2"/><path d="M-7 0 q3 -4 7 -3" fill="none" stroke="#e87b50" stroke-width="1.5"/>
{/snippet}
{#snippet dollop(t:number,x:number,y:number,kind:'garlic'|'ketchup',spread:number)}
  {@const tilt=ease(t,.06,.34)}
  {@const fall=ease(t,.31,.52)}
  {@const leave=ease(t,.55,.98)}
  {#if t>0 && leave<1}<g transform="translate({x+29*leave} {y-54-29*leave}) rotate({-46*tilt}) scale(.83)" opacity={1-leave}>{@render spoon()}</g>{/if}
  {#if t>0 && spread<1}<g transform="translate({x-3-7*tilt+spread*(kind==='garlic'?-9:9)} {y-57+57*fall*fall}) rotate({-18*tilt*(1-fall)}) scale({.73+.48*spread} {.75-.38*spread})" opacity={1-spread}>
    {#if kind==='garlic'}{@render garlicMash()}{:else}{@render ketchup()}{/if}
  </g>{/if}
{/snippet}
{#snippet aromatics(t:number,stir:number)}
  {#each flecks as s (s.i)}
    {@const garlic=s.i%3===0}
    {@const thyme=s.i%3===1}
    {@const start=thyme?.36:garlic?.215:.09}
    {@const hit=ease(t,start+s.i*.002,start+.12+s.i*.002)}
    {@const spread=ease(stir,.0,.93)}
    {@const x=thyme?178:garlic?143:117}
    {#if hit>0}<g transform="translate({mix(x+11*s.x,146+76*s.x,spread)} {mix(120+4*s.y-(thyme?48*(1-hit*hit):0),120+22*s.y,spread)}) rotate({s.angle+50*spread})" opacity={hit*(1-.22*spread)}>
      {#if thyme}{@render herb(s.i)}{:else if garlic}<path d="m-2 -1 3 -1 2 1 -2 2 -3 -.5Z" fill="#edda9c" stroke="#bfab78" stroke-width=".66"/>{:else}<ellipse rx="1.5" ry="1.1" fill="#ba522f" stroke="none"/>{/if}
    </g>{/if}
  {/each}
{/snippet}
{#snippet scallions(t:number,stir:number)}
  {@const arrive=ease(t,0,.12)}
  {@const tip=ease(t,.12,.43)}
  {@const out=ease(t,.77,.99)}
  {@const lip=154-77*(1-arrive)-94*out}
  {#if step===15 && out<1}<g transform="translate({lip} {73-22*out}) rotate({39*tip}) scale(.52) translate(-70 0)">{@render bowl()}</g>{/if}
  {#each greens as s (s.i)}
    {@const fall=ease(t,.23+s.i*.014,.46+s.i*.014)}
    {@const slide=ease(t,.11+s.i*.014,.23+s.i*.014)}
    {@const dx=(-32+s.x*18)*(1-slide)}
    {@const spread=ease(stir,.08,.91)}
    {@const push=6*Math.sin(stir*9+s.i)*Math.sin(stir*Math.PI)}
    <g transform="translate({mix(lip+dx*.84,mix(155+17*s.x,146+77*s.x,spread)+push,fall)} {mix(73-22*out+dx*.56*tip+s.y*3,120+mix(6,21,spread)*s.y+push*.44,fall*fall)}) rotate({s.angle+28*tip}) scale({.75-.13*spread})">{@render scallion(s.i,spread)}</g>
  {/each}
{/snippet}

{#if step===6}
  {@const stir=part(p,.40,.83)}
  {@const aside=ease(p,.84,.99)}
  <g transform="translate({-53*aside} {3*aside})">
    <g transform="translate(161 128)">{@render bowl()}</g>
    {#each beef as s (s.i)}
      {@const a=.33*Math.sin(stir*12)*Math.sin(stir*Math.PI)}
      <g transform="translate({160+56*(s.x*Math.cos(a)-s.y*Math.sin(a))} {121+13*(s.x*Math.sin(a)+s.y*Math.cos(a))-5*(1-s.x*s.x)}) rotate({s.angle+18*a}) scale(.92)">{@render mince(0)}<path d="M-6 0 q0 -4 3 -3 l5 4 q3 2 5 -1" fill="none" stroke="#e89b90" stroke-width="1.7"/></g>
    {/each}
    {#each ['#99643f','#443b32'] as c,i (c)}
      {@const t=part(p,.01+i*.18,.24+i*.18)}
      {#if p>=.01+i*.18 && t<1}{@render seasoning(t,141+i*35,117,c)}{/if}
      {#each flecks as s (s.i)}
        {@const drop=ease(t,.29+.009*s.i,.42+.009*s.i)}
        {#if drop>0}<ellipse cx={mix(141+i*35+9*s.x,160+55*(i?s.x:-s.x),stir)} cy={mix(117+3*s.y,120+12*(i?s.y:-s.y),stir)} rx={i?1.15:1.55} ry=".95" fill={c} stroke="none" opacity={drop}/>{/if}
      {/each}
    {/each}
    {#if stir>0 && stir<1}<g opacity={ease(stir,0,.09)-ease(stir,.89,1)}><WoodenSpoon x={160+33*Math.cos(stir*13)} y={122+7*Math.sin(stir*13)} angle={26+14*Math.cos(stir*13)}/></g>{/if}
  </g>
{:else if step===11}
  <BeefPan step={3} progress={part(p,0,.79)}/>
  <g opacity={1-ease(p,.11,.44)}>{@render aromatics(1,1)}</g>
  {#if p>.76}<g transform="translate(5.6 1)">{@render thermometer(.66+.34*part(p,.76,.98),'71°C')}</g>{/if}
{:else if step>=9 && step<=16}
  {@const slick=step===9?ease(p,.028,.13):1}
  {#if step===16}<g transform="translate(0 {-8*(1-move)})">{@render counterBase(move,.27*(1-ease(move,.10,.65)))}</g>
  {:else}{@render burner(146,169,step===14?.9-.63*ease(p,.03,.24):step===15?.27:step===13?.63+.27*ease(p,.59,.9):step===9?.82*ease(p,0,.12):.77)}{/if}
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-10*Math.sin(Math.PI*move)})">
    <Skillet metalHandle/>
    <ellipse cx={mix(159,146,slick)} cy="120" rx={88*Math.sqrt(slick)} ry={24*Math.sqrt(slick)} fill="#d5b661" stroke="none" opacity={step<=10?.55:.14}/>
    {#if step===9}
      {@const t=part(p,.2,.96)}
      {@const leave=ease(t,.40,.55)}
      {@const soft=ease(t,.39,.94)}
      {#if p>=.18 && leave<1}<g transform="translate({81-115*leave} {65-28*leave}) rotate({20*ease(t,.01,.23)}) scale(.58)" opacity={ease(p,.18,.23)}>{@render plate()}</g>{/if}
      {#each onionSites as s (s.i)}
        {@const fall=ease(t,.041+.008*s.i,.19+.008*s.i)}
        {@const sway=5*Math.sin(turn*11+s.i)*Math.sin(turn*Math.PI)}
        {#if p>=.18}<g transform="translate({mix(81+26*s.x,146+79*s.x+sway,fall)} {mix(62+6*s.y+s.x*6*ease(t,0,.23),120+22*s.y+sway*.4,fall*fall)}) rotate({s.angle+26*soft}) scale({.90-.19*soft} {.9-.31*soft})" opacity={ease(p,.18,.23)*(1-.38*soft)}>{@render onionDie()}</g>{/if}
      {/each}
      {@render oilBottle(part(p,0,.55))}{@render stirring(turn)}
    {:else if step===10}
      {@render onions()}{@render aromatics(p,turn)}
      {#if p<.24}{@render seasoning(part(p,0,.24),118,119,'#bb512c')}{/if}
      {@render dollop(part(p,.14,.40),152,120,'garlic',ease(turn,0,.82))}
      {#if p>.29 && p<.58}<g transform="translate({178+42*ease(p,.46,.58)} {74-27*ease(p,.46,.58)}) rotate({-36*ease(p,.29,.40)}) scale(.70)" opacity={1-ease(p,.46,.58)}>{@render spoon()}
        <g opacity={1-ease(p,.36,.53)}>{#each [-7,-2,3,7] as x,i (x)}<g transform="translate({x} {-3+i%2})">{@render herb(i)}</g>{/each}</g>
      </g>{/if}
      {@render stirring(turn)}
      {#if p>.5 && p<.83}<g opacity={ease(p,.5,.56)-ease(p,.76,.83)}>{@render clock(59,60,'1 min',part(p,.54,.76))}</g>{/if}
      {#if p>.77}{@render seasoning(part(p,.77,.99),168,119,'#fff6df')}{/if}
    {:else}
      {@const broth=addWater*(1-reduce)}
      {@const coated=step===12?ease(turn,.02,.88):1}
      {#if addWater>0}<ellipse cx="146" cy={121+2*reduce} rx={mix(76,92,broth)*Math.sqrt(addWater)} ry={mix(19,29,broth)*Math.sqrt(addWater)} fill={`hsl(${26-6*reduce} ${43+3*reduce}% ${49-18*reduce}%)`} stroke="#91603e" stroke-width="1.3"/>{/if}
      {@render onions()}{@render crumbles(turn,coated)}
      {#if broth>0}<ellipse cx="146" cy="121" rx={91*Math.sqrt(broth)} ry={27*Math.sqrt(broth)} fill="#c68c5d" opacity={broth*.46} stroke="none"/>
        <path d="M68 116 q12 -6 26 -6 M91 135 q18 7 28 5 M187 106 q13 -2 24 3 M188 135 q15 1 27 -6" stroke="#ecc296" stroke-width="1.9" opacity={broth} fill="none"/>{/if}
      {#if step===12}
        {@render dollop(part(p,.01,.29),130,117,'ketchup',coated)}{@render dollop(part(p,.22,.49),169,124,'ketchup',coated)}
        {#if p>.56 && p<.88}{@render seasoning(part(p,.56,.88),150,121,'#fff6df')}{/if}
      {:else if step===13}
        {#each [0,.315] as start (start)}
          {#if p>=start && p<start+.31}{@render cupPour(part(p,start,start+.31),177,119,'#a8cdd5',1,59)}{/if}
        {/each}
      {:else if step>=15}{@render scallions(step===15?part(p,0,.63):1,step===15?turn:1)}{/if}
      {#if step===13 || step===14}
        {@const boil=step===13?ease(p,.72,.95):1-.62*ease(p,.03,.24)-.30*reduce}
        {#each boilSites as s (s.i)}
          {@const wave=(p*4+.37*s.i)%1}
          <g transform="translate({146+77*s.x} {120+22*s.y}) scale({boil*(.65+.65*wave)})" opacity={boil*(1-wave*.64)}>
            <path d="M-5 0 q0 -6 5 -6 q5 0 5 6 q-4 3 -10 0Z" fill="#d79e6b" stroke="#f6ce93" stroke-width="1.4"/>
            <path d="M-3 -2 q.2 -1.6 2 -2" stroke="#ffe3ad" stroke-width="1.4" fill="none"/>
          </g>
        {/each}
      {/if}
      {#if step===15 && turn>0 && turn<1}
        {@const phase=turn*3-Math.min(2,Math.floor(turn*3))}
        {@const tuck=ease(phase,.06,.57)-ease(phase,.68,.99)}
        <g opacity={ease(turn,0,.07)-ease(turn,.94,1)}><WoodenSpoon x={100+88*tuck} y={128-19*tuck-9*Math.sin(phase*Math.PI)} angle={15+33*tuck}/></g>
      {:else}{@render stirring(turn)}{/if}
    {/if}
    <g opacity={(step===9?.42*ease(p,.49,.93):step===13?.49+.39*ease(p,.72,.95):step===14?.88-.38*reduce:.50)*(1-cool)}>{@render steam(141,95,p)}</g>
  </g></g>
{/if}
