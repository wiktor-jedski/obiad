<svelte:options namespace="svg" />
<script lang="ts">
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { slurryDish, chip, soy, water, slurry } from './BeefAndBroccoliStirFryFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { teriyaki } from './TeriyakiChickenCasseroleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(22), garlic=sites(9);
  const x=137, y=107;
</script>

{#snippet base(level:number,color:string)}
  <g transform="translate({x} {y}) scale(1.09)">{@render saucepan(id,level,color)}</g>
{/snippet}
{#snippet lid(lift:number,fog:number)}
  <g transform="translate({x} {y}) scale(.75 .61) translate(-146 -120)">{@render cover(lift,fog)}</g>
{/snippet}
{#snippet stir(t:number)}
  {@const dip=ease(t,0,.13)-ease(t,.88,1)}
  {@const a=part(t,.13,.88)*Math.PI*4}
  {#if t>0 && t<1}<g opacity={dip}><WoodenSpoon x={x+35*Math.cos(a)+14*(1-dip)} y={y+6*Math.sin(a)-36*(1-dip)} angle={33+13*Math.cos(a)}/></g>{/if}
{/snippet}
{#snippet crushedGarlic(t:number, blend:number)}
  {@const tilt=ease(t,.08,.42)}
  {#if t<1}<g transform="translate(154 {64-7*(1-tilt)}) rotate({-27*tilt}) scale(.75)" opacity={1-ease(t,.77,.94)}>{@render spoon()}</g>{/if}
  {#each garlic as s (s.i)}
    {@const drop=part(t,.22+s.i*.041,.42+s.i*.041)}
    <g transform="translate({mix(154+s.x*6,x+22+s.x*13,drop)-28*blend} {mix(62+s.y*3,y+3+s.y*4,drop*drop)}) rotate({s.angle}) scale({.59-.19*blend})" opacity={1-.43*blend}>{@render chip(s.i)}</g>
  {/each}
{/snippet}

{#if step===4}
  {@const so=part(p,0,.204)}
  {@const wa=part(p,.19,.365)}
  {@const sugar=part(p,.35,.52)}
  {@const ginger=part(p,.51,.65)}
  {@const mince=part(p,.63,.77)}
  {@const turn=part(p,.745,.99)}
  {@const blend=ease(turn,.08,.88)}
  {@const level=.54*ease(so,.22,.79)+.34*ease(wa,.22,.79)+.12*ease(sugar,.25,.81)}
  {@render burner(x,170,0)}{@render base(level,'#64412f')}
  {#if wa>0 && blend<1}<path d="M116 103q6 -5 22 -5q30 -1 31 5q-3 5 -19 6" fill="none" stroke="#b89b78" stroke-width="2.6" opacity={ease(wa,.24,.8)*(1-blend)}/>{/if}
  {#if so<1}<g opacity={1-ease(so,.86,1)}>{@render cupPour(so,114,64,114,y,soy,.75,.70)}</g>{/if}
  {#if p>=.19 && wa<1}<g opacity={ease(wa,0,.08)-ease(wa,.85,1)}>{@render cupPour(wa,150,62,149,y,water,.50,.70)}</g>{/if}
  {#if p>=.35 && blend<1}
    {@const tip=ease(sugar,.02,.28)-ease(sugar,.80,.97)}
    {#if sugar<1}<g transform="translate(116 65) rotate({-72*tip}) scale(.78) translate(27 25)" opacity={1-ease(sugar,.85,1)}>{@render measuringCup(.25*(1-part(sugar,.26,.78)),'#a07348')}</g>{/if}
    {#each grains as s (s.i)}
      {@const fall=part(sugar,.22+s.i*.019,.38+s.i*.020)}
      {#if fall>0}<path d="m-2 -1 2 -1.5 2.7 .8 -.2 2 -2.9 .7Z" transform="translate({mix(116+s.x*2,117+s.x*17,fall)+11*blend} {mix(65,107+s.y*4,fall*fall)}) rotate({s.angle})" fill={s.i%3?'#ac7a4d':'#cc9d68'} stroke="#805139" stroke-width=".45" opacity={1-blend}/>{/if}
    {/each}
  {/if}
  {#if p>=.51 && blend<1}<g opacity={1-blend}>{@render powder(ginger,135,105,'#cfb37a',true)}</g>{/if}
  {#if p>=.63}{@render crushedGarlic(mince,blend)}{/if}
  {@render stir(turn)}
{:else if step===5 || step===6}
  {@const lift=step===5?1-ease(p,.02,.35):ease(p,.04,.32)}
  {@const boil=step===5?ease(p,.39,.87):1}
  {@render burner(x,170,step===5?.63*ease(p,.12,.47):.63)}{@render base(1,'#64412f')}
  {@render bubbles(p*1.6,x,y,55,12,boil)}
  <g opacity={boil*.8}>{@render steam(x-30,95-25*(1-lift),p)}{@render steam(x+21,95-29*(1-lift),p+.2)}</g>
  {@render lid(lift,boil)}
  {#if step===6}<g opacity={ease(p,.23,.39)}>{@render clock(258,129,'1 min',part(p,.33,.98))}</g>{/if}
{:else if step===7}
  {@const first=part(p,.02,.23)}
  {@const second=part(p,.25,.46)}
  {@const turn=part(p,.48,.96)}
  {@const smooth=ease(turn,.16,.84)}
  {@const waterLevel=.5*ease(first,.28,.76)+.5*ease(second,.28,.76)}
  <g transform="translate(160 122) scale(1.55)">{@render slurryDish(waterLevel,smooth)}</g>
  {#if smooth<1}
    <g transform="translate({160-6*smooth} 121) scale({1-.4*smooth} {1-.78*smooth})" opacity={1-smooth}>
      <path d="M-39 1q-2-4 9-6q5-6 13-7q13-9 24-4q9-2 17 7q13 1 16 8q-8 7-39 7q-29 1-40-5Z" fill="#f2eddb" stroke="#bab59e" stroke-width="1.4"/>
      <path d="m-20-4 7-4m17-2 7 3m4 5 7 2" fill="none" stroke="#d4cdb9" stroke-width="1.6"/>
    </g>
  {/if}
  {#if first<1}{@render spoonPour(first,139,119,water,false)}{/if}
  {#if p>=.25 && second<1}{@render spoonPour(second,174,121,water,false)}{/if}
  {#if turn>0 && turn<1}
    {@const dip=ease(turn,0,.12)-ease(turn,.87,1)}
    {@const a=part(turn,.12,.87)*Math.PI*4}
    <g transform="translate({160+31*Math.cos(a)} {120+5*Math.sin(a)-25*(1-dip)}) rotate({7*Math.sin(a)}) scale(.76)" opacity={dip}>{@render spoon()}</g>
  {/if}
{:else if step===8}
  {@const pour=part(p,.035,.43)}
  {@const tip=ease(pour,.02,.24)-ease(pour,.78,.96)}
  {@const drained=part(pour,.23,.77)}
  {@const flow=ease(pour,.22,.30)-ease(pour,.70,.80)}
  {@const turn=part(p,.26,.72)}
  {@const thick=ease(p,.55,.79)}
  {@const move=ease(p,.59,.94)}
  <g transform="translate(74 10) scale(.88)">
    {@render burner(x,170,.63*(1-move))}
    <g transform="translate({-143*move} {-12*Math.sin(move*Math.PI)})">
    {@render base(1,thick>.54?teriyaki:'#64412f')}
    {@render bubbles(p,x,y,53,11,1-thick*.86)}
    <g opacity={1-.46*move}>{@render steam(x-12,95,p)}</g>
    {#if drained>0 && thick<1}<path d="M117 103q11 -4 23 -3q25 3 19 8q-8 8 -34 4q-12 -4 -1 -6q13 -4 26 -1" fill="none" stroke="#e8dcc5" stroke-width={5-2*thick} pathLength="1" stroke-dasharray="{.18*drained+.82*ease(turn,0,.55)} 2" opacity={drained*(1-thick)}/>{/if}
    {#if thick>0}<g opacity={thick} fill="none" stroke="#c89664" stroke-width="2.7"><path d="M92 106q10 -6 22 -6m20 16q27 1 43 -7"/><path d="M115 108q10 3 18 2" stroke="#edc39a" stroke-width="1.7"/></g>{/if}
    {#if pour<1}<g opacity={1-ease(pour,.85,1)}>
      {@render stream(122,69,120,105,slurry,5.5,flow)}
      <g transform="translate(122 69) rotate({-57*tip}) translate(38 0) scale(.91)">{@render slurryDish(1-drained,1)}</g>
    </g>{/if}
    {@render stir(turn)}
    </g>
  </g>
{/if}
