<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { sprinkle } from './OysterMushroomSoupFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pot, surface, simmer } from './PrawnFennelBisqueFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { base, creamy, cube, finished, food, heads, jam, late, orbit, prawns, stalks, still, stockSolids, strained, tint, vegetables } from './TomYumSoupWithPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const lip={x:148,y:70,r:67,s:.74};
  const firstBatch=[...stockSolids,...cube];
  const wide=$derived(step===17?ease(p,0,.15):0);
  const onCounter=$derived(step===17?ease(p,.15,.38):Number(step===18));
  const reduced=$derived(step===10?ease(p,.17,.94):Number(step>10));
  const addedMilk=$derived(step===15?ease(p,.644,.82):Number(step>15));
  const cooked=$derived(step===16?ease(p,.48,.82):Number(step>16));
  const raw=$derived(step===8?0:step===9?ease(p,.24,.89):1);
  const stirred=$derived(step===9?part(p,.12,.87):step===14?part(p,.44,.74):step===15?part(p,.85,.99):step===18?part(p,.39,.91):0);
  const turn=$derived(ease(stirred,.10,.9));
  const jammed=$derived(step===18?ease(stirred,.07,.85):0);
  const level=$derived(step===8?ease(p,.094,.27):1-.25*reduced+.10*addedMilk);
  const sy=$derived(109+19*(1-level));
  const stock=$derived(step===8?tint([172,204,205],[206,171,103],ease(p,.64,.97)):step===9?tint([206,171,103],[202,143,78],raw):step===10?tint([202,143,78],[195,125,71],reduced):step===15?tint([195,125,71],[231,174,122],addedMilk):step===18?tint([231,174,122],[223,147,100],jammed):step>=16?creamy:strained);
  const heat=$derived(step===10?1-.51*ease(p,.04,.21):step===17?.86*(1-onCounter):step===18?0:step>=14?.58:1);
  const boil=$derived(step===9?raw:step===10?1-.65*ease(p,.04,.23):step===14?.39:step===15?.35:step===16?.23+.77*ease(p,.43,.70):step===17?.88-.88*ease(p,0,.36):0);
  const load=$derived(step===8?part(p,.35,.92):step===14?part(p,.03,.53):step===16?part(p,.04,.48):1);
  const batch=$derived(step===8?firstBatch:step===14?late:prawns);
  const rise=$derived(-12*Math.sin(Math.PI*onCounter));
</script>

{#snippet doseMilk(t:number)}
  {@const tilt=ease(t,.05,.22)-ease(t,.69,.88)}
  {@const leave=ease(t,.79,1)}
  {#if leave<1}<g transform="translate({177+28*leave} {58-12*leave}) rotate({-98*tilt}) scale(.83) translate(18 0)" opacity={1-leave}>{@render tin('coconut',1-ease(t,.27,.68))}</g>{/if}
  {@render jet(t,.23,.64,177,58,170,sy,'#fff1d2',6.3)}
{/snippet}
{#snippet loadBatch()}
  {@const visible=step!==8||p>=.31}
  {#if visible}<g opacity={step===8?ease(p,.31,.36):1}>
    {#if load<1}<g transform={tipped(load,lip)} opacity={1-ease(load,.86,1)}>{@render plate()}</g>{/if}
    {#each batch as s (s)}
      {@const pos=orbit(s.x,s.y,turn)}
      {@const fall=transfer(load,lip,s.x*.81,s.y*.88,160+pos[0],sy+pos[1]*level,s.i)}
      {@const dissolve=s.kind==='cube'?ease(p,.77,.97)*fall.fall:0}
      {#if dissolve<1}<g transform="translate({fall.x} {fall.y}) rotate({s.a+fall.turn}) scale({(1-.72*dissolve)*mix(lip.s,1,fall.fall)})" opacity={1-dissolve}>{@render food(s.kind,s.i,step===14?ease(p,.64,.94):step===16?cooked:0)}</g>{/if}
    {/each}
  </g>{/if}
{/snippet}
{#snippet floating(points:typeof base,cook=1)}
  <g transform="translate(160 {sy}) scale(1 {level})">{@render still(points,cook,turn)}</g>
{/snippet}
{#snippet removeStalks()}
  {@const time=2*part(p,.40,.96)}
  <g transform="translate(75 60) scale(.73 .61)" opacity={ease(p,.32,.40)}>{@render plate()}</g>
  {#each stalks as s,i (s)}
    {@const f=part(time-i)}
    {@const grip=ease(f,.01,.17)-ease(f,.77,.98)}
    {@const lift=ease(f,.2,.74)}
    {@const x=mix(160+s.x,72, lift)}
    {@const y=mix(sy+s.y*level,56+8*i,lift)-29*Math.sin(Math.PI*lift)}
    <g transform="translate({x} {y}) rotate({mix(s.a,-6+i*7,lift)}) scale(1 {mix(level,1,lift)})">{@render food('stalk',i)}</g>
    {#if f>0 && f<1}<g transform="translate({x+5} {y-2-28*(1-grip)}) scale(.62)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{/snippet}

<g transform="translate({mix(160,94,wide)} 171) scale({mix(1,.73,wide)}) translate(-160 -171)">
{#if step!==18}{@render burner(160,178,heat)}{/if}
{#if step===17 && wide>.8}<g transform="translate(345 175)" opacity={ease(wide,.8,1)}>{@render hotPad()}</g>
{:else if step===18}<g transform="translate(160 175)">{@render hotPad()}</g>{/if}
<g transform="translate({step===17?185*onCounter:0} {rise})">
  {@render pot()}{@render surface(stock,level)}
  {#if step===8}{@render loadBatch()}
  {:else if step===9 || step===10}{@render floating(base)}{@render floating(heads,raw)}
  {:else}
    {@render floating(step>=17?vegetables:base)}
    {#if step===14}{@render loadBatch()}{:else}{@render floating(late)}{/if}
    {#if step===16}{@render loadBatch()}{:else if step>16}{@render floating(prawns)}{/if}
    {#if step===17}{@render removeStalks()}{/if}
  {/if}
  {#if boil>0}
    <g transform="translate(160 {sy}) scale(.97 {level}) translate(-160 -109)">{@render simmer(p,boil)}</g>
    <g opacity={.45+.40*boil}>{@render steam(141,88,p)}{#if boil>.5}{@render steam(182,87,p+.31)}{/if}</g>
  {/if}
  {#if step===8 && p<.35}{@render pour(part(p,0,.35),177,58,115,'#adcfd2',1.18)}{/if}
  {#if step===15}
    {#if p<.24}{@render sprinkle(part(p,0,.24),159,sy,false,19)}{/if}
    {#if p>=.20 && p<.42}{@render pour(part(p,.20,.42),166,58,sy,'#946137',.81)}{/if}
    {#if p>=.41 && p<.64}{@render pour(part(p,.41,.64),156,58,sy,'#d7dc92',.81,true)}{/if}
    {#if p>=.61 && p<.86}{@render doseMilk(part(p,.61,.86))}{/if}
    <g transform="translate(0 {sy-109})">{@render swirl(turn,'#ffe9c9',ease(p,.686,.75)*(1-ease(p,.80,.93)))}</g>
  {/if}
  {#if step===18}
    {@const tilt=ease(p,.07,.23)}
    {@const fall=ease(p,.24,.39)}
    {#if p<.44}<g transform="translate({156+25*ease(p,.32,.44)} {68-11*ease(p,.32,.44)}) rotate({-47*tilt}) scale(.83)" opacity={1-ease(p,.32,.44)}>{@render spoon()}</g>{/if}
    {#if jammed<1}<g transform="translate({156-7*tilt+14*Math.sin(turn*6.28)} {mix(65,sy,fall*fall)}) rotate({-32*tilt*(1-fall)}) scale({.78+jammed*.62} {.8-.5*jammed})" opacity={1-jammed}>{@render jam()}</g>{/if}
    {@render swirl(turn,'#ad5433',Math.sin(jammed*Math.PI)*.82,160,sy)}
  {/if}
  {#if stirred>0 && stirred<1}
    {@const dip=ease(stirred,0,.1)-ease(stirred,.9,1)}
    <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+39*Math.sin(turn*2*Math.PI)+24*(1-dip)} y={sy-8*Math.cos(turn*2*Math.PI)-39*(1-dip)} angle={15+12*Math.sin(turn*2*Math.PI)}/></g>
  {/if}
</g>
</g>
{#if step===10 || step===14 || step===16}
  {@const t=step===10?part(p,.17,.94):step===14?part(p,.60,.94):part(p,.51,.84)}
  {#if t>0}<g opacity={Math.min(1,8*t)}>{@render clock(50,45,step===10?'20 min':step===14?'3 min':'1–2 min',t)}</g>{/if}
{/if}
{#if step===16}
  <!-- Broad end of the front-right prawn, not the surrounding liquid. -->
  <g transform="translate({160+prawns[2].x-7-171} {sy+prawns[2].y*level-3-134})">{@render thermometer(p,'63°C')}</g>
{/if}
