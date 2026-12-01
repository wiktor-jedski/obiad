<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, measuringCup, panToCounter } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { oil } from './ChineseTomatoEggStirFryFood.svelte';
  import { bite, spoon } from './StuffedPepperFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { chopped, paste } from './ChickenCouscousFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, onionDie, part } from './ZucchiniKitchen.svelte';
  import { juice } from './StuffedLambTomatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const alliums=sites(35), lamb=sites(45), rice=sites(50), reds=sites(23), season=sites(18), herbs=sites(37), bubbles=sites(23);
  const panOff=$derived(step===12?ease(p,.04,.57):Number(step===14));
  const cool=$derived(step===12?ease(p,.4,.97):Number(step===14));
  const browning=$derived(step===9?ease(p,.56,.95):Number(step>9));
  const soften=$derived(step===8?ease(p,.56,.96):1);
  const soak=$derived(step===11?ease(p,.29,.97):Number(step>11));
  const stir=$derived(step===8?part(p,.5,.95):step===9?part(p,.55,.95):step===10?part(p,.76,.98):step===14?part(p,.50,.96):0);
  const heat=$derived(step===8?.37*ease(p,0,.19):step===9?.37+.60*ease(p,.45,.61):step===10?.97:step===11?.97-.58*ease(p,.24,.41):.39*(1-ease(p,0,.22)));
  const stock=$derived(step===10?ease(p,.503,.596):Number(step>10));
  const wet=$derived(stock*(1-soak));
  const turn=$derived(stir*Math.PI*4);
  const powder=$derived(step===9?part(p,.24,.42):1);
  const puree=$derived(step===9?part(p,.41,.58):1);
  const tomato=$derived(step===10?part(p,.025,.244):1);
  const cereal=$derived(step===10?part(p,.25,.462):1);
  const herbGroup=(i:number)=>i<21?0:i<31?1:2;
  function shift(i:number,amp:number) { return amp*Math.sin(stir*Math.PI)*Math.sin(turn+i*.63); }
</script>

{#snippet dish(x:number,y:number,scale:number,phase:number,isPlate=false)}
  {@const leave=ease(phase,.72,1)}
  {#if leave<1}<g transform="translate({x-83*leave} {y-24*leave}) rotate({18*ease(phase,.02,.47)}) scale({scale})" opacity={1-leave}>{#if isPlate}{@render plate()}{:else}{@render bowl()}{/if}</g>{/if}
{/snippet}
{#snippet spoonful(t:number,x:number,cinnamon:boolean)}
  {@const tip=ease(t,.05,.35)}
  {@const leave=ease(t,.64,.98)}
  {#if t>0 && leave<1}<g transform="translate({x+32*leave} {58-33*leave}) rotate({37*tip}) scale(.72)" opacity={ease(t,0,.09)-leave}>
    {@render spoon()}
    {#if !cinnamon}<g transform="translate(-1 {-2+6*ease(t,.25,.48)}) scale({1-ease(t,.24,.51)})">{@render paste()}</g>{/if}
  </g>{/if}
{/snippet}
{#snippet stockJug(t:number)}
  {@const pour=part(t,.22,.73)}
  {@const flow=ease(t,.14,.25)-ease(t,.69,.78)}
  {@const out=ease(t,.77,1)}
  {#if t>0 && out<1}
    <g transform="translate({168+55*out} {63-37*out}) rotate({-58*(ease(t,.03,.19)-out)}) scale(.78) translate(27 25)" opacity={ease(t,0,.08)-out}>{@render measuringCup(1-pour,'#d7ad60')}</g>
    {#if flow>0}<path d="M168 63 Q161 76 161 {63+56*flow}" fill="none" stroke="#d7ac62" stroke-width={5.5*flow}/>{/if}
  {/if}
{/snippet}

{#if step===12 || step===14}{@render counterBase(panOff,step===14?0:heat)}{:else}{@render burner(146,177,heat)}{/if}
<g transform="{panToCounter(panOff)} translate({146*panOff} {-4*Math.sin(panOff*Math.PI)})">
  <Skillet metalHandle />
  {#if step===8}{@render oil(ease(p,.045,.147)*(1-.70*soften))}{:else}<ellipse cx="146" cy="120" rx="86" ry="25" fill="#d5b86b" opacity=".15" stroke="none"/>{/if}
  {#if step===8}
    {@render oilBottle(.31*part(p,0,.205))}
    {#if p>=.205}{@render dish(79,57,.58,part(p,.205,.48),true)}{/if}
  {/if}
  {#if step>9}
    {@const juiceLevel=step===10?ease(tomato,.20,.71):1}
    {#if juiceLevel>0 && soak<1}{@render juice(146,120,(67+19*wet)*Math.sqrt(juiceLevel*(1-soak)),(18+8*wet)*Math.sqrt(juiceLevel*(1-soak)))}{/if}
    {#if wet>0}<ellipse cx="146" cy="120" rx={90*Math.sqrt(wet)} ry={28*Math.sqrt(wet)} fill="#ce8d55" stroke="#c4854d" stroke-width="1.3"/>{/if}
  {/if}
  {#each alliums as s (s.i)}
    {@const drop=step===8?ease(p,.238+.0025*s.i,.36+.0025*s.i):1}
    {#if step!==8 || p>=.205}<g transform="translate({mix(79+29*s.x,146+80*s.x+shift(s.i,7),drop)} {mix(56+6*s.y,120+22*s.y+shift(s.i+4,2),drop*drop)}) rotate({s.angle+12*soften}) scale({.78-.15*soften} {.84-.23*soften})" opacity={1-.31*soften}>{#if s.i<25}{@render onionDie()}{:else}{@render bite('garlic')}{/if}</g>{/if}
  {/each}
  {#if step>=9}
    {#if step===9}{@render dish(73,57,.63,part(p,.015,.33),true)}{/if}
    {#each lamb as s (s.i)}
      {@const pile=s.i%4}
      {@const drop=step===9?ease(p,.039+.002*s.i,.155+.002*s.i):1}
      {@const crumble=step===9?ease(p,.51+.06*pile,.69+.061*pile):1}
      {@const dx=mix((pile-1.5)*26+9*s.x,78*s.x,crumble)}
      {@const dy=mix((pile%2-.5)*8+6*s.y,23*s.y,crumble)}
      <g transform="translate({mix(73+(pile-1.5)*13+7*s.x,146+dx+shift(s.i,7),drop)} {mix(57+(pile%2-.5)*4+4*s.y,119+dy+shift(s.i+3,2),drop*drop)}) rotate({s.angle+16*crumble}) scale(.88)">
        {@render mince(browning)}
        {#if s.i%3!==0}<path d="M-5 1 q2 3 6 .8 m2 -.6 2 -.8" fill="none" stroke="#ad5135" stroke-width="1.7" opacity={.8*browning}/>{/if}
      </g>
    {/each}
    {#if step===9}
      {@render spoonful(powder,137,true)}{@render spoonful(puree,179,false)}
      {#each season as s (s.i)}
        {@const drop=ease(powder,.12+.013*s.i,.52+.014*s.i)}
        {#if powder>0}<circle cx={mix(137+5*s.x,141+mix(12,65,browning)*s.x,drop)} cy={mix(56+2*s.y,121+mix(4,17,browning)*s.y,drop*drop)} r={1.3-.35*browning} fill="#9f6138" stroke="#77482b" stroke-width=".45" opacity={1-.55*browning}/>{/if}
      {/each}
      {#if puree>.24}
        {@const drop=ease(puree,.24,.57)}
        {#each [-1,1] as side (side)}<g transform="translate({mix(178,168+12*side,drop)+shift(side,18)} {mix(59,121+2*side,drop*drop)}) scale({.8+.55*browning} {.81-.48*browning})" opacity={1-.62*browning}>{@render paste()}</g>{/each}
      {/if}
    {/if}
  {/if}
  {#if step>=10}
    {#if step===10 && tomato<1}
      {@render dish(81,50,.51,tomato)}
      {#if tomato<.8}{@render juice(81,50,27*(1-ease(tomato,.04,.7)),5*(1-ease(tomato,.04,.7)))}{/if}
      {@const flow=ease(tomato,.12,.26)-ease(tomato,.61,.73)}
      {#if flow>0}<path d="M110 57 Q122 79 131 {58+60*flow}" stroke="#dd8261" fill="none" stroke-width={4*flow}/>{/if}
    {/if}
    {#each reds as s (s.i)}
      {@const drop=ease(tomato,.03+.013*s.i,.42+.014*s.i)}
      <g transform="translate({mix(83+25*s.x,145+75*s.x+shift(s.i,8),drop)} {mix(48+4*s.y,119+21*s.y+shift(s.i+6,3),drop*drop)}) rotate({s.angle}) scale(.68)">{@render bite('tomato')}</g>
    {/each}
    {#if step===10 && cereal>0 && cereal<1}{@render dish(98,49,.46,cereal)}{/if}
    {#if step>10 || cereal>0}
      {#each rice as s (s.i)}
        {@const drop=ease(cereal,.04+.0062*s.i,.46+.0068*s.i)}
        <g transform="translate({mix(98+24*s.x,146+mix(53,78,Math.max(soak,step===10?ease(stir,0,.9):1))*s.x+shift(s.i+2,9),drop)} {mix(47+5*s.y,119+mix(15,24,step===10?ease(stir,0,.9):1)*s.y+shift(s.i,3),drop*drop)}) rotate({s.angle+6*soak}) scale({.75+.21*soak})">{@render longGrain(s.i,soak,.38*soak)}</g>
      {/each}
    {/if}
    {#if step===10}
      {@render stockJug(part(p,.458,.64))}
      {#each [false,true] as pepper,j (pepper)}
        {@const t=part(p,.63+j*.07,.76+j*.07)}
        {#if t>0 && t<1}<g opacity={ease(t,0,.12)-ease(t,.84,1)}>{@render shaker(124+48*j,pepper,t)}</g>{/if}
        {#each season as s (s.i)}
          {@const fall=part(t,.09+.025*s.i,.48+.024*s.i)}
          {#if fall>0}<circle cx={124+48*j+mix(4,20,fall)*s.x+shift(s.i,8)*fall} cy={mix(65,118+14*s.y,fall*fall)} r="1.15" fill={pepper?'#504131':'#f3e7d0'} stroke="none"/>{/if}
        {/each}
      {/each}
    {/if}
    {#if step===11}
      {#each bubbles as s (s.i)}
        {@const burst=(p*mix(6,3,soak)+s.i*.283)%1}
        {@const bubbling=(ease(p,.01,.23)-.73*ease(p,.29,.55))*(1-ease(p,.72,.98))}
        {#if burst<.83}<ellipse cx={146+83*s.x} cy={120+24*s.y-1.5*burst} rx={burst*(2.5+3*bubbling)} ry={burst*(1.3+2*bubbling)} fill="#e6b287" stroke="#f5cb92" stroke-width="1.2" opacity={bubbling}/>{/if}
      {/each}
    {/if}
  {/if}
  {#if step===14}
    {#each [0,1,2] as g (g)}{@render dish(62+68*g,48,.37,part(p,.02+.12*g,.27+.12*g))}{/each}
    {#each herbs as s (s.i)}
      {@const g=herbGroup(s.i)}
      {@const drop=ease(p,.04+.12*g+.002*(s.i%11),.195+.12*g+.002*(s.i%11))}
      {@const fold=ease(stir,.04,.90)}
      <g transform="translate({mix(62+68*g+17*s.x,146+mix((g-1)*32+s.x*12,74*s.x,fold)+shift(s.i,9),drop)} {mix(46+4*s.y,119+mix(6,22,fold)*s.y+shift(s.i+2,2),drop*drop)}) rotate({s.angle+fold*33}) scale(.69)">
        {#if g===0}<path d="M-5 2 l6 -4 m-3 2 -1 -3 m3 1 4 -1 M1 3 l4 -2" fill="none" stroke="#568447" stroke-width="1.4"/>
        {:else if g===1}{@render chopped()}
        {:else}<path d="M-5 1 l2 -4 5 1 2 3 -6 2Z" fill="#699c68" stroke="#3d754c" stroke-width=".8"/>{/if}
      </g>
    {/each}
  {/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.07)-ease(stir,.93,1)}><WoodenSpoon x={146+53*Math.sin(turn)} y={117+13*Math.cos(turn)-28*(1-ease(stir,0,.12))-28*ease(stir,.89,1)} angle={31+17*Math.sin(turn)}/></g>{/if}
  {#if step>=8 && step<=12}<g opacity={step===8?.46*soften:step===12?.8*(1-.92*cool):step===11?.61+.30*Math.sin(Math.PI*soak):.49}>{@render steam(141,91,p)}</g>{/if}
</g>
{#if step===8 && p>.48}<g opacity={ease(p,.48,.56)}>{@render timer('10 min',soften)}</g>{:else if step===11 && p>.25}<g opacity={ease(p,.25,.35)}>{@render timer('15 min',soak)}</g>{/if}
