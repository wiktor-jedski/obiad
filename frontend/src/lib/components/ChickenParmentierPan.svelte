<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { vessel, bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { paste, cupPour, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ragout, veg, garlic, tomatoes, additions, piece } from './ChickenParmentierFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const stir=$derived(step===10?part(p,.40,.96):step===11?part(p,.43,.96):step===13?part(p,.58,.77):step===17?part(p,.55,.77):0);
  const spin=$derived(stir*Math.PI*2);
  const soft=$derived(step===10?ease(p,.42,.90):1);
  const vegIn=$derived(step===10?part(p,.01,.46):1);
  const garlicIn=$derived(step===10?0:step===11?part(p,.02,.49):1);
  const wine=$derived(step===12?part(p,.01,.60):1);
  const puree=$derived(step===13?part(p,.00,.20):1);
  const can=$derived(step===13?part(p,.18,.43):1);
  const stock=$derived(step===13?part(p,.40,.64):1);
  const sauce=$derived(step<13?0:Math.min(1,.72*ease(can,.30,.80)+.28*ease(stock,.22,.77)));
  const reduce=$derived(step===13?ease(p,.76,.98):step===17?1:0);
  const dx=(x:number,y:number)=>81*(x*Math.cos(spin)-y*Math.sin(spin));
  const dy=(x:number,y:number)=>16*(y*Math.cos(spin)+x*Math.sin(spin));
  const groups=['chicken','olive','parsley'] as const;
  const batches=groups.map(kind=>additions.filter(s=>s.kind===kind));
</script>

<g transform="translate(160 93)">
  {@render vessel(.56)}{@render butterPool(1,0)}
  {#if step>=12}
    {@const wet=step>12?.58:ease(wine,.25,.78)*(1-.42*ease(p,.62,.98))}
    <ellipse cx={-18*(1-wet)} rx={91*Math.sqrt(wet)} ry={20*Math.sqrt(wet)} fill="#efcf88" fill-opacity=".87" stroke="#d5b16a" stroke-width={wet} />
  {/if}
  {@render ragout(sauce,reduce)}
</g>
{#if step===10 && vegIn<1}{@render feeder(vegIn)}{/if}
{#each veg as s (s.i)}
  <g transform={transfer(vegIn,s.i,veg.length,160+dx(s.x,s.y),93+dy(s.x,s.y),s.angle+12*Math.sin(spin),1-.29*sauce)} opacity={1-.43*sauce}>
    {@render piece(s.kind,soft)}
  </g>
{/each}
{#if step>=11}
  {#if step===11 && garlicIn<1}{@render feeder(garlicIn)}{/if}
  {#each garlic as s (s.i)}
    {@const distribute=step===11?ease(stir,.02,.79):1}
    <g transform={transfer(garlicIn,s.i,garlic.length,160+mix(28*s.x-20,dx(-s.x,s.y),distribute),93+mix(4*s.y+2,dy(-s.x,s.y),distribute),s.angle,.93-.21*sauce)} opacity={1-.68*sauce}>{@render piece('garlic')}</g>
  {/each}
{/if}
{#if step===12}
  {#if wine<1}<g opacity={1-ease(wine,.83,1)}>{@render cupPour(wine,174,49,166,93,'#efda9c',.48,.78)}</g>{/if}
  <g opacity={ease(p,.40,.53)}>{@render timer('1 min',part(p,.51,.96))}</g>
{/if}
{#if step===13}
  {@const dump=ease(puree,.28,.66)}
  {#if p<.21}<g transform="translate({126-17*ease(puree,.72,1)} {56-25*ease(puree,.72,1)}) rotate({33*ease(puree,.03,.35)}) scale(.94)" opacity={1-ease(puree,.72,1)}>{@render spoon()}</g>{/if}
  {#if stir<.75}<g transform="translate({126+15*dump} {mix(53,92,dump)}) scale({.73*(1-ease(stir,.06,.75))})">{@render paste()}</g>{/if}
  {#if p>=.18 && can<1}
    {@const tilt=ease(can,.02,.25)-ease(can,.81,1)}
    <g transform="translate({143-78*ease(can,.83,1)} {48-26*ease(can,.83,1)}) rotate({94*tilt}) scale(.86) translate(-19 0)" opacity={1-ease(can,.83,1)}>{@render openedCan('tomato',1-ease(can,.22,.75))}</g>
    {@render stream(143,48,147,94,'#cc5e41',7,ease(can,.23,.32)-ease(can,.73,.81))}
  {/if}
  {#if p>=.4 && stock<1}<g opacity={1-ease(stock,.86,1)}>{@render cupPour(stock,188,47,175,95,'#d7ad60',.94,.83)}</g>{/if}
  {#if p>=.69}<g opacity={ease(p,.69,.78)}>{@render timer('10–15 min',part(p,.77,.98))}</g>{/if}
{/if}
{#if step>=13}
  {#each tomatoes as s (s.i)}
    {@const at=.24+.37*s.i/tomatoes.length}
    {@const drop=part(can,at,at+.15)}
    {#if drop>0}<g transform="translate({mix(143,160+dx(s.y,-s.x),drop)} {mix(48,93+dy(s.y,-s.x),drop*drop)}) rotate({s.angle+20*(1-drop)}) scale({1-.23*reduce})">{@render piece('tomato')}</g>{/if}
  {/each}
{/if}
{#if step===17}
  {#each batches as batch,k (groups[k])}
    {@const load=part(p,.01+.17*k,.19+.17*k)}
    {#if p>=.01+.17*k || k===0}
      {#if load<1}{@render feeder(load)}{/if}
      {#each batch as s,i (s.i)}
        {@const disperse=ease(stir,.03,.81)}
        <g transform={transfer(load,i,batch.length,160+mix((k-1)*42+25*s.x,dx(s.x,s.y),disperse),94+mix(9*s.y,dy(s.x,s.y),disperse),s.angle,1-.08*disperse)}>{@render piece(s.kind)}</g>
      {/each}
    {/if}
  {/each}
{/if}
<g transform="translate(160 93)">{@render bubbling(p,(step===10?.35*soft:step===12?.70*ease(wine,.24,.77):step===13?.38+.48*reduce:.28))}{@render vapour(p,.42*soft)}</g>
{#if stir>0 && stir<1}
  {@const reach=ease(stir,0,.1)-ease(stir,.90,1)}
  <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+48*Math.cos(spin)} y={93+11*Math.sin(spin)-27*(1-reach)} angle={27+14*Math.cos(spin)} /></g>
{/if}
{#if step===17 && p>=.76}{@render seasoning(part(p,.76,.88),'salt',133,94,34)}{/if}
{#if step===17 && p>=.87}{@render seasoning(part(p,.87,.99),'pepper',184,94,38)}{/if}
