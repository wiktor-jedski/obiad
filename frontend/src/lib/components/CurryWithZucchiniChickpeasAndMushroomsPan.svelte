<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { oilBottle, steam, harissa } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { cupPour, batterBowl } from './PancakeBatter.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { morsel, onionSpots, positions, drained } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';
  import type { Ingredient } from './CurryWithZucchiniChickpeasAndMushroomsFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  type Spot = (typeof onionSpots)[number];
  type Food = Exclude<Ingredient, 'onion'>;
  const secondSpots = { zucchini: sites(positions.zucchini.length), scallion: sites(positions.scallion.length) };
  const grains = sites(18);
  const cycle = Math.PI * 2;

  function panPoint(s: Spot, kind: Ingredient, stir = 0) {
    const offset = kind==='garlic' ? 1.9 : kind==='scallion' ? 2.85 : 0;
    const a = offset + Math.sin(stir*Math.PI)*Math.sin(stir*cycle*2 + .6*s.x)*.42;
    const x = s.x*Math.cos(a)-s.y*Math.sin(a), y = s.x*Math.sin(a)+s.y*Math.cos(a);
    return { x:146+(kind==='onion'?73:83)*x, y:120+(kind==='onion'?18:23.5)*y };
  }
  function size(kind: Ingredient, cooked: number) {
    if(kind==='onion') return .65;
    if(kind==='mushroom') return 1.27-.18*cooked;
    if(kind==='zucchini') return 1.07-.09*cooked;
    return kind==='chickpea' ? 1.05 : 1;
  }
</script>

{#snippet onionLayer(stir=0, sauce=0)}
  {#each onionSpots as s (s.i)}
    {@const xy=panPoint(s,'onion',stir)}
    <g transform="translate({xy.x} {xy.y}) rotate({s.angle+27}) scale(.65)" opacity={.76-.35*sauce}>{@render morsel('onion',s.i)}</g>
  {/each}
{/snippet}

{#snippet layer(kind: Food, stir=0, sauce=0)}
  {#each positions[kind] as s (s.i)}
    {@const xy=panPoint(s,kind,stir)}
    <g transform="translate({xy.x} {xy.y}) rotate({s.angle+6*stir}) scale({size(kind,1)})" opacity={kind==='garlic'?1-.45*sauce:1}>{@render morsel(kind,s.i)}</g>
  {/each}
{/snippet}

{#snippet stirrer(t:number)}
  {@const dip=ease(t,0,.12)-ease(t,.87,1)}
  {#if dip>0}<g opacity={Math.min(1,2.4*dip)}><WoodenSpoon x={146+42*Math.sin(t*cycle*2.35)+26*(1-dip)} y={117+13*Math.cos(t*cycle*2.35)-43*(1-dip)} angle={25+12*Math.sin(t*cycle*2.35)} /></g>{/if}
{/snippet}

{#snippet plateSource(t:number)}
  {@const out=ease(t,.83,1)}
  {#if out<1}<g transform="translate({87-100*out} {57-35*out}) rotate({20*ease(t,.03,.29)}) scale(.54 .66)" opacity={1-out}>{@render plate()}</g>{/if}
{/snippet}

{#snippet fromPlate(kind: Food, source: Spot[], t:number, cooked:number, stir:number)}
  {@const plateAngle=20*ease(t,.03,.29)*Math.PI/180}
  {#each source as s,i (s.i)}
    {@const start=.11+.47*i/source.length+(kind==='garlic'?.075:0)}
    {@const fall=ease(t,start,start+.24)}
    {@const px=kind==='garlic'?28+8*s.x:kind==='mushroom'?-10+23*s.x:33*s.x}
    {@const py=s.y*5.5-3}
    {@const dest=panPoint(s,kind,stir)}
    <g transform="translate({mix(87+px*Math.cos(plateAngle)-py*Math.sin(plateAngle),dest.x,fall)} {mix(57+px*Math.sin(plateAngle)+py*Math.cos(plateAngle),dest.y,fall*fall)}) rotate({s.angle+18*(1-fall)}) scale({size(kind,cooked)*mix(.83,1,fall)})">{@render morsel(kind,s.i,cooked)}</g>
  {/each}
{/snippet}

{#snippet mushroomFry()}
  {@const add=part(p,0,.46)}
  {@const liquid=ease(p,.23,.49)-ease(p,.54,.87)}
  {@const brown=ease(p,.54,.91)}
  {@const stir=part(p,.35,.87)}
  {@render burner(146,170,1)}<Skillet />{@render fat(1,.25)}
  {#if liquid>0}<ellipse cx="146" cy="120" rx={82*Math.sqrt(liquid)} ry={24*Math.sqrt(liquid)} fill="#a18b6e" stroke="#c5ac8b" stroke-width="1.3" />{/if}
  {@render onionLayer(stir)}
  {@render plateSource(add)}
  {@render fromPlate('mushroom',positions.mushroom,add,brown,stir)}
  {@render fromPlate('garlic',positions.garlic,add,1,stir)}
  {@render bubbles(p,146,120,74,19,liquid)}
  {#if p>.31}<g opacity={ease(p,.31,.43)*(1-.68*brown)}>{@render steam(141,95,p)}</g>{/if}
  {@render stirrer(stir)}
  {#if p>.38}<g opacity={ease(p,.38,.48)}>{@render clock(254,51,'7–10 min',part(p,.4,.92))}</g>{/if}
{/snippet}

{#snippet secondFry(kind:'zucchini'|'scallion')}
  {@const add=part(p,.25,.61)}
  {@const cooked=ease(p,.54,.94)}
  {@const stir=part(p,.50,.92)}
  {@render burner(146,170,ease(p,.005,.14))}<Skillet metalHandle />{@render fat(.76*ease(p,.066,.213),.2)}
  {@render oilBottle(p)}
  {#if p>=.25}
    {@render plateSource(add)}{@render fromPlate(kind,secondSpots[kind],add,cooked,stir)}
  {/if}
  {#if stir>0}<g opacity={.58*ease(p,.54,.75)}>{@render steam(147,98,p)}</g>{/if}
  {@render stirrer(stir)}
  {#if kind==='scallion' && p>.47}<g opacity={ease(p,.47,.59)}>{@render clock(254,53,'1 min',part(p,.49,.94))}</g>{/if}
{/snippet}

{#snippet mainPan(withZucchini:boolean)}
  {@render burner(146,170,.8)}<Skillet />{@render fat(1,.25)}
  {@render onionLayer()}{@render layer('garlic')}{@render layer('mushroom')}
  {#if withZucchini}{@render layer('zucchini')}{/if}
{/snippet}

<!-- The pan tips around its near lip. Each solid slides to that lip before it falls;
     removing the now-empty source does not move the solids in the receiving pan. -->
{#snippet transferSolids(kind:'zucchini'|'scallion'|'chickpea', t:number, zoom:number)}
  {@const mesh=kind==='chickpea'}
  {@const sourceX=mesh?157:168}
  {@const sourceY=mesh?75:81}
  {@const tilt=ease(t,.04,.28)-ease(t,.76,.93)}
  {@const depart=ease(t,.75,.98)}
  {@const zoomScale=mix(.82,1,zoom)}
  {@const destX=mix(126,146,zoom)}
  {@const destY=mix(140,120,zoom)}
  {@const srcScale=mesh?.64:.52}
  {@const srcAngle=mesh?-31*tilt:-27*tilt}
  {@const panFoods=positions[kind]}
  {#if depart<1}
    <g transform="translate({sourceX+155*depart} {sourceY-50*depart}) rotate({srcAngle}) scale({srcScale})" opacity={1-depart}>
      {#if mesh}<g transform="translate(59 0)">{@render sieve()}</g>
      {:else}<g transform="translate(-44 -118)"><Skillet metalHandle />{@render fat(.31,.28)}</g>{/if}
    </g>
  {/if}
  {#each panFoods as s,i (s.i)}
    {@const slideStart=.10+.36*(i/panFoods.length)}
    {@const slide=ease(t,slideStart,slideStart+.14)}
    {@const fall=part(t,slideStart+.14,slideStart+.31)}
    {@const seed=mesh?drained[i]:secondSpots[kind as 'zucchini'|'scallion'][i]}
    {@const source=mesh?{x:59+48*seed.x,y:-2+6.6*seed.y}:panPoint(seed,kind)}
    {@const localX=(mesh?source.x:source.x-44)*(1-slide)}
    {@const localY=(mesh?source.y:source.y-118)*(1-slide)}
    {@const a=srcAngle*Math.PI/180}
    {@const dest=panPoint(s,kind)}
    <g transform="translate({mix(sourceX+srcScale*(localX*Math.cos(a)-localY*Math.sin(a)),destX+(dest.x-146)*zoomScale,fall)} {mix(sourceY+srcScale*(localX*Math.sin(a)+localY*Math.cos(a)),destY+(dest.y-120)*zoomScale,fall*fall)}) rotate({mix(seed.angle+srcAngle,s.angle,fall)}) scale({size(kind,1)*mix(srcScale,zoomScale,fall)})">{@render morsel(kind,s.i)}</g>
  {/each}
{/snippet}

{#snippet transfers()}
  {@const both=step===11}
  {@const zoom=ease(p,both?.90:.81,.99)}
  <g transform="translate({mix(126,146,zoom)} {mix(140,120,zoom)}) scale({mix(.82,1,zoom)}) translate(-146 -120)">{@render mainPan(both)}</g>
  {@render transferSolids(both?'scallion':'zucchini',part(p,0,both?.49:.90),zoom)}
  {#if both && p>=.49}
    <g opacity={ease(p,.49,.51)}>{@render transferSolids('chickpea',part(p,.49,.95),zoom)}</g>
  {/if}
{/snippet}

{#snippet seasoning(t:number, tools:boolean, stir:number)}
  {#each [false,true] as pepper,j (pepper)}
    {@const f=part(t,j*.46,.52+j*.46)}
    {@const x=pepper?179:119}
    {#if tools && f<1}<g opacity={1-ease(f,.85,1)}>{@render shaker(x,pepper,f)}</g>{/if}
    {#each grains as s (s.i)}
      {@const fall=part(f,.17+s.i*.018,.48+s.i*.018)}
      {#if fall>0}<circle cx={mix(x+5*Math.sin((.17+s.i*.018)*7*Math.PI),x+27*s.x+(pepper?-13:13)*stir,fall)} cy={mix(63,120+(pepper?1:-1)*10*s.y+5*stir*s.x,fall*fall)} r={pepper?1.32:1.04} fill={pepper?'#504133':'#fff9e9'} stroke="none" opacity={pepper?.93:.88-.55*stir} />{/if}
    {/each}
  {/each}
{/snippet}

{#snippet milkPour(t:number)}
  {@const tip=ease(t,.04,.23)-ease(t,.74,.92)}
  {@const leave=ease(t,.77,.99)}
  {@const head=part(t,.2,.3)}
  {@const tail=part(t,.69,.78)}
  {#if leave<1}<g transform="translate({112-36*leave} {74-15*leave}) rotate({55*tip}) scale(.55) translate(-65 0)" opacity={1-leave}>
    {@render batterBowl('#fff8e4',1-ease(t,.2,.73))}
    <!-- A split coconut on the serving bowl identifies the white milk before it pours. -->
    <g transform="translate(0 26) rotate(-8)"><path d="M-13 -2 Q-13 9 -3 12 Q9 13 14 0Z" fill="#8b664f" stroke="#734e3d" stroke-width="1.3"/><ellipse cy="-1" rx="13" ry="5" fill="#fbf1d9" stroke="#946e54" stroke-width="1.5"/><ellipse cy="-1" rx="8" ry="2.8" fill="#d5d9c4" stroke="none"/></g>
  </g>{/if}
  {#if head>tail}<path d="M112 74 Q118 88 110 120" fill="none" stroke="#fff7de" stroke-width="5.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
{/snippet}

{#snippet curry()}
  {@const liquids=step===12}
  {@const heating=step===14}
  {@const pasteStep=step===15}
  {@const milkT=part(p,0,.51)}
  {@const brothT=part(p,.49,.99)}
  {@const milk=liquids?ease(milkT,.28,.73):1}
  {@const broth=liquids?ease(brothT,.27,.68):1}
  {@const stir=heating?part(p,.06,.93):pasteStep?part(p,.39,.87):0}
  {@const boil=heating?ease(p,.22,.85):Number(pasteStep)}
  {@const mixed=pasteStep?ease(p,.40,.88):0}
  {@const heat=heating?mix(.68,1,ease(p,.03,.29)):pasteStep?1:.68}
  {@render burner(146,170,heat)}<Skillet />{@render fat(1,.25)}
  {#if milk>0}
    <ellipse cx={mix(110,146,milk)} cy="120" rx={(81+12*broth)*Math.sqrt(milk)} ry={(22+8*broth)*Math.sqrt(milk)} fill="hsl({48-6*broth-20*mixed} {50+12*mixed}% {91-8*broth-20*mixed}%)" stroke="hsl({48-23*mixed} 34% {76-23*mixed}%)" stroke-width="1.5" />
    {#if liquids && brothT>0}<path d="M180 119 q-10 -4 -21 0 t-30 3 m27 5 q14 5 31 -2" fill="none" stroke="#d7b070" opacity={ease(brothT,.27,.37)-ease(brothT,.68,.94)} stroke-width="3.3" />{/if}
    {#if pasteStep && mixed>0 && mixed<1}
      <g transform="translate(146 118) scale({.32+.68*mixed} {.28+.72*mixed})" opacity={Math.sin(Math.PI*mixed)}><path d="M-7 0 Q11 -8 26 -2 Q29 4 9 6 Q-25 9 -42 1 Q-53 -9 -12 -13 Q26 -18 50 -11 M-48 8 Q-20 21 32 12" stroke="#bc5b37" stroke-width={5.5-2*mixed} fill="none" /></g>
    {/if}
  {/if}
  {@render onionLayer(stir,milk)}{@render layer('garlic',stir,milk)}{@render layer('mushroom',stir)}{@render layer('zucchini',stir)}{@render layer('scallion',stir)}{@render layer('chickpea',stir)}
  {#if step>=13}{@render seasoning(step===13?p:1,step===13,heating?ease(p,.05,.87):pasteStep?1:0)}{/if}
  {#if boil>0}
    {#each [0,1,2,3,4,5,6,7,8] as i (i)}
      {@const rise=(p*3.4+i*.37)%1}
      {@const a=i*cycle/9}
      <g transform="translate({146+85*Math.cos(a)} {120+26*Math.sin(a)}) scale({boil*(.48+.52*rise)})" opacity={boil*(1-ease(rise,.78,1))}>
        <path d="M-5.8 1 C-5.7 -7 4.3 -8 5.8 1 Q.8 4.3 -5.8 1Z" fill="#fff5dd" fill-opacity=".4" stroke="#a57e54" stroke-width="1.3"/>
        <path d="M-3.1 -1.6 Q-2.7 -3.4 -.8 -3.7" fill="none" stroke="#fffaf0" stroke-width="1.4"/>
        {#if rise>.72}<ellipse cy="1" rx={6+7*(rise-.72)} ry="2.1" fill="none" stroke="#a57e54" stroke-width="1.2"/>{/if}
      </g>
    {/each}
    <g opacity={boil*.85}>{@render steam(146,91,p)}</g>
  {/if}
  {#if liquids}
    {@render milkPour(milkT)}
    {#if p>=.49}{@render cupPour(brothT,185,120,'#d7ad65',.86)}{/if}
  {:else if heating}
    {@render stirrer(stir)}
  {:else if pasteStep}
    {@render harissa(p)}
  {/if}
{/snippet}

{#if step===5}{@render mushroomFry()}
{:else if step===7}{@render secondFry('zucchini')}
{:else if step===10}{@render secondFry('scallion')}
{:else if step===8 || step===11}{@render transfers()}
{:else if step>=12 && step<=15}{@render curry()}{/if}
