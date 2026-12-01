<svelte:options namespace="svg" />

<script lang="ts">
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { timer } from './PadThai.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { marinadeDish, sauceDish, slurryDish, beef, sirloin, soy, oyster, stock, sherry, water, slurry } from './BeefAndBroccoliStirFryFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const pours = [
    {color:oyster,x:143,from:0,to:.22,thick:true},
    {color:sherry,x:162,from:.20,to:.37,thick:false},
    {color:soy,x:171,from:.35,to:.52,thick:false}
  ];
</script>

{#snippet mixWithSpoon(t:number, x:number, y:number, width:number)}
  {@const dip=ease(t,0,.13)-ease(t,.86,1)}
  {@const a=part(t,.13,.86)*Math.PI*4}
  {#if t>0 && t<1}
    <g transform="translate({x+width*Math.cos(a)+14*(1-dip)} {y+5*Math.sin(a)-33*(1-dip)}) rotate({-6+8*Math.sin(a)}) scale(.83)" opacity={dip}>{@render spoon()}</g>
  {/if}
{/snippet}

{#if step===2}
  {@const first=part(p,0,.21)}
  {@const second=part(p,.19,.38)}
  {@const starch=part(p,.35,.55)}
  {@const pepper=part(p,.52,.71)}
  {@const turn=part(p,.675,.975)}
  {@const blend=ease(turn,.1,.84)}
  <g transform="translate(161 119)">{@render marinadeDish(.53*ease(first,.28,.76)+.47*ease(second,.28,.76))}</g>
  {#if first<1}{@render spoonPour(first,145,119,soy,false)}{/if}
  {#if p>=.19 && second<1}{@render spoonPour(second,177,119,sherry,false)}{/if}
  {#if p>=.35 && blend<1}<g opacity={1-blend}>{@render powder(starch,151,119,'#f3eddb')}</g>{/if}
  {#if p>=.52}<g transform="translate({-8*blend} 0)" opacity={1-.58*blend}>{@render powder(pepper,177,118,'#37302c',true)}</g>{/if}
  {#if turn>0 && turn<.93}<path d="M169 115 q-21 -2 -32 3 q-10 5 18 7 q21 1 32 -5" fill="none" stroke="#d5b188" stroke-width="2.3" pathLength="1" stroke-dasharray="{blend} 2" opacity={1-blend} />{/if}
  {@render mixWithSpoon(turn,161,118,35)}
{:else if step===3}
  {@const load=part(p,.025,.42)}
  {@const fold=part(p,.40,.73)}
  {@const a=part(fold,.09,.86)*4*Math.PI}
  {@const coat=ease(fold,.1,.88)}
  <g transform="translate(161 119)">{@render marinadeDish(1)}</g>
  {#if load<1}<g transform={tipPose(load,128,63,45,67)}>{@render plate()}</g>{/if}
  {#each beef as s,i (s)}
    {@const sx=s[0]/75}
    {@const sy=s[1]/16}
    {@const angle=a*(1+.02*(i%3))}
    {@const x=161+49*(sx*Math.cos(angle)-sy*.65*Math.sin(angle))}
    {@const y=117+10*(sy*Math.cos(angle)+sx*Math.sin(angle))-4*Math.max(0,Math.sin(angle))*coat}
    <g transform="{feedPose(load,128,63,45,sx,sy,i/(beef.length-1),x,y)} rotate({s[2]+Math.sin(a+i)*Math.sin(fold*Math.PI)*18}) scale(.82)">{@render sirloin(0,.8*coat)}</g>
  {/each}
  {@render mixWithSpoon(fold,161,116,38)}
  {#if p>=.72}<g opacity={ease(p,.72,.77)}>{@render timer('10 min',part(p,.76,.98))}</g>{/if}
{:else if step===4}
  {@const addStock=part(p,.49,.69)}
  {@const stir=part(p,.68,.886)}
  {@const blend=ease(stir,.1,.86)}
  {@const aside=ease(p,.897,.988)}
  {@const level=.28*ease(p,.05,.16)+.07*ease(p,.25,.33)+.15*ease(p,.395,.47)+.50*ease(addStock,.24,.8)}
  <g transform="translate({160+67*aside} {115-16*aside}) scale(1.13)">
    {@render sauceDish(level,blend)}
    {#if addStock>0 && blend<1}<path d="M-24 0 q8 -4 23 -4 t26 5 q-11 5 -33 3" fill="none" stroke={stock} stroke-width="3.2" opacity={ease(addStock,.24,.8)*(1-blend)} />{/if}
  </g>
  {#each pours as item (item.color)}
    {#if p>=item.from && p<item.to}{@render spoonPour(part(p,item.from,item.to),item.x,115,item.color,item.thick)}{/if}
  {/each}
  {#if p>=.49 && addStock<1}<g opacity={1-ease(addStock,.86,1)}>{@render cupPour(addStock,174,70,169,114,stock,.56,.84)}</g>{/if}
  {@render mixWithSpoon(stir,160,114,30)}
{:else if step===7}
  {@const addWater=part(p,0,.31)}
  {@const starch=part(p,.28,.58)}
  {@const stir=part(p,.57,.97)}
  {@const smooth=ease(stir,.11,.86)}
  <g transform="translate(160 123) scale(1.42)">{@render slurryDish(ease(addWater,.28,.76),smooth)}</g>
  {#if addWater<1}{@render spoonPour(addWater,158,123,water,false)}{/if}
  {#if p>=.28 && smooth<1}<g opacity={1-smooth}>{@render powder(starch,160,122,slurry)}</g>{/if}
  {#if stir>0 && smooth<1}
    <path d="M143 119 q-13 4 2 7 q23 5 39 -2 q8 -5 -12 -6" stroke="#f9f7e9" fill="none" stroke-width="2.7" pathLength="1" stroke-dasharray="{smooth} 2" opacity={1-smooth} />
  {/if}
  {@render mixWithSpoon(stir,160,122,28)}
{/if}
