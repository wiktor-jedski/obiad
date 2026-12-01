<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { ease, part, mix, bowl, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { openedCan, onions, meats, crumbles, sauce, tomatoes, tomatoSites, seasoningBit, seasoned, bubbles, stirring, veg, additions, stock } from './ChiliConCarneFood.svelte';
  let {step,progress:p}: {step:number;progress:number}=$props();
  const pinches=sites(27);
  const aromatics=sites(22);
  const groups=[[-42,1],[-13,-8],[13,10],[45,-4]];
  const stir=$derived(step===3 ? part(p,.31,.96) : step===7 ? part(p,.765,.977) : step===9 ? part(p,.46,.70) : step===12 ? part(p,.60,.965) : 0);
  const cooked=$derived(step<9?0:step===9?ease(p,.22,.93):1);
</script>

{#snippet browning()}
  {@const tilt=ease(p,.02,.15)}
  {@const away=ease(p,.30,.42)}
  {@const x=77-114*away}
  {@const y=65-58*away}
  <ellipse cx="146" cy="120" rx="90" ry="25" fill="#d5aa42" stroke="none" opacity=".15" />
  {@render onions()}
  {#if away<1}<g transform="translate({x} {y}) rotate({19*tilt}) scale(.67)">{@render plate()}</g>{/if}
  {#each meats as s (s.i)}
    {@const g=s.i%4}
    {@const drop=ease(p,.04+g*.037+(s.i%3)*.008,.16+g*.037+(s.i%3)*.008)}
    {@const loose=ease(p,.32+g*.055,.65+g*.05)}
    {@const brown=ease(p,.38+g*.052,.75+g*.05)}
    {@const dx=mix(groups[g][0]+11*s.x,79*s.x,loose)}
    {@const dy=mix(groups[g][1]+6*s.y,22*s.y,loose)}
    {@const px=mix(x+30*s.x,146+dx,drop)}
    {@const py=mix(y-4+8*s.y+8*s.x*tilt,120+dy,drop*drop)}
    <g transform="translate({px} {py}) rotate({mix(12*tilt,s.angle,loose)}) scale(.92)">
      {@render mince(brown)}
      {#if brown<.95}<path d="M-7 0 q0 -4 3 -3 l5 4 q3 2 5 -1 m-13 2 q1 -2 4 0 l3 2" fill="none" stroke="#e9a29a" stroke-width="2.3" opacity={1-brown} />{/if}
    </g>
  {/each}
{/snippet}

{#snippet aromaticsAndSauce()}
  {@const garlicTime=part(p,.01,.217)}
  {@const dishTip=ease(garlicTime,.04,.32)}
  {@const dishAway=ease(garlicTime,.78,1)}
  {@const fusion=ease(stir,.12,.9)}
  {@const canTime=part(p,.395,.67)}
  {@const canTilt=ease(canTime,.03,.29)-ease(canTime,.74,.92)}
  {@const canAway=ease(canTime,.78,1)}
  {@const tomato=ease(canTime,.36,.78)}
  {@const brothTime=part(p,.59,.845)}
  {@const liquid=ease(brothTime,.27,.68)}
  {@render sauce(tomato*(.82+.18*liquid),0)}
  {@render onions()}{@render crumbles(stir,.65*tomato+.35*fusion)}
  {#if dishAway<1}
    <g transform="translate({108-127*dishAway} {65-28*dishAway}) rotate({35*dishTip}) scale(.52) translate(-71 0)">{@render bowl()}</g>
  {/if}
  {#each aromatics as s (s.i)}
    {@const garlic=s.i%3===0}
    {@const fall=ease(garlicTime,.28+.012*s.i,.46+.012*s.i)}
    {@const slide=ease(garlicTime,.12+.012*s.i,.28+.012*s.i)}
    {@const dx=(s.x*21-(garlic?30:16))*(1-slide)}
    {@const dy=(s.y*3-2)*(1-slide)}
    <g transform="translate({mix(108+dx*Math.cos(.61*dishTip)-dy*Math.sin(.61*dishTip),mix(119+(garlic?-7:8)+s.x*16,146+s.x*78,fusion),fall)} {mix(65+dx*Math.sin(.61*dishTip)+dy*Math.cos(.61*dishTip),mix(119+s.y*6,120+s.y*21,fusion),fall*fall)}) rotate({s.angle}) scale({garlic?.30:.65})" opacity={1-.43*fusion}>
      {#if garlic}{@render garlicMash()}{:else}{@render cutPiece('chilli',0)}{/if}
    </g>
  {/each}
  {#each [0,1] as i (i)}
    {@const t=part(p,.192+i*.104,.309+i*.104)}
    {@const drop=ease(t,.32,.72)}
    {@const leave=ease(t,.68,1)}
    {@const sx=128+i*20}
    {#if t>0 && t<1}<g transform="translate({sx+54*(1-ease(t,0,.24))+54*leave} {72-18*(1-ease(t,0,.24))-48*leave}) rotate({-41*ease(t,.22,.43)}) scale(.85)">{@render spoon()}
      {#if drop===0}<g transform="translate(-2 -4)">{@render paste()}</g>{/if}
    </g>{/if}
    {#if drop>0 && fusion<1}<g transform="translate({sx-4} {mix(69,118+i*6,drop*drop)}) scale({.95+fusion*.6} {.88-.66*fusion})" opacity={1-fusion}>{@render paste()}</g>{/if}
  {/each}
  {#if p>=.395 && canAway<1}
    <g transform="translate({130-120*canAway} {55-24*canAway}) rotate({96*canTilt}) scale(.92) translate(-19 0)">{@render openedCan('tomato',1-ease(canTime,.27,.7))}</g>
    {@const flow=ease(canTime,.245,.31)-ease(canTime,.67,.745)}
    {#if flow>0}<path d="M130 55 Q142 62 146 119" fill="none" stroke="#c95837" stroke-width={8*flow} />{/if}
  {/if}
  {#each tomatoSites as s (s.i)}
    {@const fall=part(canTime,.27+.018*s.i,.42+.018*s.i)}
    {#if fall>0}<g transform="translate({mix(130,mix(146+s.x*42,146-s.x*78,fusion),fall)} {mix(55,mix(119+s.y*12,121-s.y*23,fusion),fall*fall)}) rotate({s.angle}) scale(.73 .61)">{@render bite('tomato')}</g>{/if}
  {/each}
  {#if p>.59 && brothTime<1}
    {@render cupPour(brothTime,188,119,stock,1,65)}
    {@const swirl=ease(brothTime,.27,.49)-ease(stir,.1,.79)}
    {#if swirl>0}<path d="M183 118 q-9 5 -22 3 q-10 -4 -21 0" fill="none" stroke="#db9754" stroke-width={3*swirl} />{/if}
  {/if}
{/snippet}

{#snippet seasoning()}
  {#each [0,1,2,3,4] as kind (kind)}
    {@const t=part(p,[.0,.07,.29,.51,.73][kind],[.24,.31,.52,.75,.98][kind])}
    {@const x=[109,180,136,157,175][kind]}
    {#if t>0 && t<1}
      <g opacity={ease(t,0,.10)-ease(t,.86,1)}>
        {#if kind<2}{@render shaker(x,kind===1,t)}
        {:else}
          {@const unload=ease(t,.3,.70)}
          <g transform="translate({x+29*(1-ease(t,0,.2))+48*ease(t,.78,1)} {62-24*ease(t,.78,1)}) rotate({-33*ease(t,.20,.40)}) scale({kind===4?.64:.84})">
            {@render spoon()}
            {#if unload<1}<g transform="scale({1-unload})"><path d="M-11 -.4 q2 -5 5 -5 q4 -4 8 -2 q7 0 8 3 q-11 6 -21 4Z" fill={kind===2?'#899254':kind===3?'#fff0d6':'#b38b51'} stroke={kind===2?'#656e41':'#bfaa87'} stroke-width=".9" />
              {#each [-5,0,5] as dx (dx)}<g transform="translate({dx} -4) scale(.8)">{@render seasoningBit(kind)}</g>{/each}</g>{/if}
          </g>
        {/if}
      </g>
    {/if}
    {#each pinches as s (s.i)}
      {#if s.i%5===kind}
        {@const fall=part(t,.23+s.i*.011,.475+s.i*.011)}
        {#if fall>0}
          <g transform="translate({mix(x+(kind<2?3*Math.sin(t*22):-5),146+s.x*79,fall)} {mix(64,120+s.y*23,fall*fall)}) rotate({s.angle}) scale({mix(1.05,.76,fall)})">{@render seasoningBit(kind)}</g>
        {/if}
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet vegetables()}
  {@const pepperTime=part(p,.14,.51)}
  {@const beanTime=part(p,.31,.69)}
  {#if step===12}
    {#each [0,1] as batch (batch)}
      {@const t=batch?beanTime:pepperTime}
      {@const away=ease(t,.76,1)}
      {@const enter=ease(t,0,.13)}
      {@const sx=batch?211:107}
      {@const sign=batch?-1:1}
      {#if t>0 && away<1}<g transform="translate({sx-sign*(88*(1-enter)+119*away)} {62-15*(1-enter)-25*away}) rotate({sign*32*ease(t,.11,.29)}) scale({batch?.69:.64}) translate({batch?60:-76} 0)">
        {#if batch}{@render sieve()}{:else}{@render plate()}{/if}
      </g>{/if}
    {/each}
  {/if}
  {#each additions as s (s.i)}
    {@const pulse=s.kind!=='pepper'}
    {@const t=step===12?(pulse?beanTime:pepperTime):1}
    {@const mixIn=step===12?ease(stir,.07,.91):1}
    {@const arrive=ease(t,0,.13)}
    {@const at=.24+.37*s.i/46}
    {@const slide=ease(t,at-.075,at)}
    {@const fall=part(t,at,at+.18)}
    {@const sign=pulse?-1:1}
    {@const lip=pulse?211:107}
    {@const start=(s.y*(pulse?32:34)-sign*(pulse?41:48))*(1-slide)}
    {@const theta=sign*32*ease(t,.11,.29)*Math.PI/180}
    {@const drift=Math.sin(stir*Math.PI)*Math.sin(11*stir+s.i)*4}
    {#if t>0}<g transform="translate({mix(lip-sign*88*(1-arrive)+start*Math.cos(theta),mix(lip+sign*13+31*s.y,146+80*s.y,mixIn)+drift,fall)} {mix(62-15*(1-arrive)+start*Math.sin(theta)-7*s.x*(1-slide),mix(120-9*s.x,119-22*s.x,mixIn)+drift*.36,fall*fall)}) rotate({s.angle+theta*26*(1-fall)}) scale(.83)">{@render veg(s.kind)}</g>{/if}
  {/each}
{/snippet}

{@render burner(146,169,step<9?.77:.43)}<Skillet metalHandle />
{#if step===3}{@render browning()}
{:else if step===7}{@render aromaticsAndSauce()}
{:else}
  {@render sauce(1,cooked)}{@render crumbles(stir,1)}{@render tomatoes(stir)}
  {#if step===8}{@render seasoning()}{:else}{@render seasoned()}{/if}
  {#if step>=12}{@render vegetables()}{/if}
  {#if step===9 || step===13}{@render bubbles(p,.83)}{/if}
{/if}
{#if step!==3 || p>.38}<g opacity={step===3 ? .48*ease(p,.38,.76) : .45}>{@render steam(141,95,p)}</g>{/if}
{@render stirring(stir)}
{#if step===9 || step===13}
  {@const closed=ease(p,.02,.19)-(step===9?ease(p,.33,.46)-ease(p,.70,.81):0)}
  {@render cover(1-closed,cooked*closed)}
  {#if p>.17}<g opacity={ease(p,.17,.24)} transform="translate(261 161) scale(1.13) translate(-261 -161)">{@render clock(261,161,step===9?'20 min':'10–15′',part(p,.21,.97))}</g>{/if}
{:else if step===12 && p<.18}{@render cover(ease(p,.015,.17),1)}{/if}
