<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { cover, thermometer } from './ChickenCouscousTools.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { panToCounter, counterBase } from './CarbonaraFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { tipped, transfer, type Lip } from './KungPoPrawnsFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { chicken, vegetables, ribbons, basil, garnish, garlicSites, inBasket, turned, sauce, garlic, morsel, simmerBubbles, type Piece } from './ThaiGreenCurryFood.svelte';
  import { pasteMeasures, coconut, season } from './ThaiGreenCurrySeasoning.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=144,cy=120;
  const garlicDish: Lip={x:134,y:67,s:1.04,r:30};
  const meatDish: Lip={x:140,y:89,s:.73,r:85};
  const basket: Lip={x:143,y:81,s:.78,r:60};
  const herbDish: Lip={x:147,y:79,s:.63,r:85};
  const zestDish: Lip={x:134,y:69,s:.94,r:30};
  const stirRange:Record<number,[number,number]>={10:[.40,.95],11:[.52,.98],13:[.64,.98],14:[.48,.96],17:[.45,.95],18:[.38,.74]};
  const feedRange:Record<number,[number,number]>={10:[.012,.54],14:[.02,.58],16:[.02,.78],17:[.02,.55],18:[.01,.50],19:[.06,.96]};
  const stir=$derived(stirRange[step]?part(p,...stirRange[step]):0);
  const turn=$derived(2*Math.PI*ease(stir,.10,.9));
  const feed=$derived(feedRange[step]?part(p,...feedRange[step]):1);
  const spread=$derived(step===11?ease(stir,.10,.88):Number(step>11));
  const milk=$derived(step===12?ease(p,.24,.68):Number(step>12));
  const cook=$derived(step===15?ease(p,.24,.72):Number(step>15));
  const off=$derived(step===18?ease(p,.75,.98):Number(step>18));
  const heat=$derived(step<15?.83:step===15?mix(.83,.30,ease(p,.02,.15)):.30*(1-ease(off,0,.24)));
  const vigour=$derived(step===12?.63*ease(p,.67,.91):step===13 || step===14?.60:step===15?mix(.60,.23,ease(p,.03,.19)):step===16?.23+.17*ease(p,.64,.91):step===17?.32:step===18?.32*(1-off):0);
</script>

{#snippet garlicOil()}
  {#if step===10 && feed<1}<g transform={tipped(feed,garlicDish)} opacity={1-ease(feed,.83,1)}>{@render bowl()}</g>{/if}
  {#each garlicSites as s (s.i)}
    {@const dx=cx+56*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
    {@const dy=cy+9*(s.y*Math.cos(turn)+s.x*Math.sin(turn))}
    {@const pos=transfer(step===10?feed:1,garlicDish,23*s.x,4.8*s.y,dx,dy,s.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s.angle+pos.turn+turn*12}) scale({mix(.78,1.08,pos.fall)})" opacity={1-.85*milk}>
      {@render garlic(s.i,step===10?ease(p,.44,.90)*pos.fall:1)}
    </g>
  {/each}
{/snippet}
{#snippet source(t:number,lip:Lip,kind:'plate'|'basket'|'bowl')}
  {#if t<1}<g transform={tipped(t,lip)} opacity={1-ease(t,.83,1)}>
    {#if kind==='basket'}{@render colander()}{:else if kind==='plate'}{@render plate()}{:else}
      {@render bowl()}<g transform="translate(0 13) scale(.43 .36)">{@render limeHalf()}</g>
    {/if}
  </g>{/if}
{/snippet}
{#snippet batch(items:Piece[],addAt:number,lip:Lip,kind:'plate'|'basket'|'bowl')}
  {#if step>=addAt}
    {@const t=step===addAt?feed:1}
    {#if step===addAt}{@render source(t,lip,kind)}{/if}
    {#each items as v (v)}
      {@const at=turned(v,turn)}
      {@const from=kind==='basket'?inBasket(v):{x:v.x*(kind==='bowl'?.33:.92),y:v.y*(kind==='bowl'?.32:.74)}}
      {@const pos=transfer(t,lip,from.x,from.y,cx+at.x,cy+at.y,v.i)}
      <g transform="translate({pos.x} {pos.y}) rotate({v.a+pos.turn+10*Math.sin(turn)}) scale({v.size*mix(lip.s,1,pos.fall)})">
        {@render morsel(v,v.kind==='chicken'?cook:1)}
        {#if v.kind==='chicken' && pos.fall>.92}<path d="M-7 3q5 3 9 2l4 -.7" stroke="#c5c986" fill="none" opacity=".8" stroke-width="1.7"/>{/if}
      </g>
    {/each}
  {/if}
{/snippet}
{#snippet seasoningSwirl()}
  {@const reach=ease(stir,0,.10)-ease(stir,.89,1)}
  {#if reach>0}
    {@render swirl(stir,step<=11?'#e1c66c':'#f0ebc0',.77*Math.sin(Math.PI*stir),cx,cy)}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={cx+47*Math.sin(turn)+22*(1-reach)} y={cy+10*Math.cos(turn)-45*(1-reach)} angle={22+16*Math.sin(turn)}/></g>
  {/if}
{/snippet}
{#snippet simmerChicken()}
  {@const shut=ease(p,.075,.25)-ease(p,.68,.81)}
  {@const fog=ease(p,.24,.53)-ease(p,.72,.84)}
  <g transform="translate({cx} {cy}) scale(.98 .83) translate(-146 -120)">{@render cover(1-shut,fog)}</g>
  {@render clock(263,40,'8 min',part(p,.24,.69))}
  <!-- The last, largest cube is at (168,131), three pixels left/up from the probe asset's tip. -->
  <g transform="translate(-3 -3)">{@render thermometer(.68+.18*part(p,.80,.95),'74°C')}</g>
{/snippet}

{#if off>0}
  <!-- Keep only the trivet from the shared counter; this wok keeps its own fixed gas ring. -->
  <defs><clipPath id="{id}-counter"><rect x={146-75*off+78*(1-.23*off)} y="0" width="230" height="200"/></clipPath></defs>
  <g clip-path="url(#{id}-counter)">{@render counterBase(off,0)}</g>
{/if}
<g transform={panToCounter(off)}>
  {@render burner(heat)}
  <g transform="translate({148*off} {-14*Math.sin(Math.PI*off)})">
    <g transform="translate({cx} {cy})">
      {@render wok(1)}
      {#if spread>0}<g transform="scale({Math.sqrt(spread)})">
        <path d="M-62 0q1 -6 22 -6 17 -8 34 -4 20 -4 30 1 36 -.5 39 8 -4 8 -33 7 -20 6 -45 2 -33 2 -47 -8Z" fill="#80944d" stroke="#728347" stroke-width="1.2"/>
        <path d="M-46 -2q10 -4 19 -3 m5 11q12 2 24 .5 m28 -8 10 1" stroke="#bdbe71" fill="none" stroke-width="2"/>
      </g>{/if}
      {@render sauce(milk)}
    </g>
    {@render garlicOil()}
    {#if step===11}{@render pasteMeasures(p,spread)}{:else if step===12}{@render coconut(p,milk)}{:else if step===13}{@render season(p,stir)}{/if}
    {#if vigour>0}<g transform="translate({cx} {cy})">{@render simmerBubbles(p,vigour)}</g>{/if}
    {@render batch(chicken,14,meatDish,'plate')}
    {@render batch(vegetables,16,basket,'basket')}
    {@render batch(ribbons,17,herbDish,'plate')}
    {@render batch(basil,18,herbDish,'plate')}
    {#if step===19}
      {@const sweep=74*ease(feed,.14,.72)-24}
      {@render batch(garnish,19,{...zestDish,x:zestDish.x+sweep},'bowl')}
    {/if}
    {#if step>=12}<g transform="translate({cx-31} {cy-18})">{@render steam(p,step===12?.64*ease(p,.63,.94):step===15?.49:step===16?.37+.42*ease(p,.61,.92):.56)}</g>{/if}
    {@render seasoningSwirl()}
    {#if step===15}{@render simmerChicken()}{/if}
  </g>
</g>
