<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { bay, lid, cupPour, bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { px, py, dishX, dishY, dishMeatX, dishMeatY, meat, chips, wedges, chip, pork, wedge, hob, liquor, season, saucer, fond, arc, tipped, drop } from './EggplantAdoboFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const specks=sites(24);
  const leaves=[[166,102,-14],[102,111,19]];
  const bright='#a8885d', dark='#775134', reducedColor='#573826';
</script>

{#snippet deglaze()}
  {@const pour=part(p,.015,.42)}
  {@const water=ease(pour,.22,.79)}
  {@const scrape=part(p,.40,.93)}
  {@const k=Math.min(2,Math.floor(scrape*3))}
  {@const f=scrape*3-k}
  {@const stroke=ease(f,.11,.73)}
  {@const x=px-64+42*k+42*stroke}
  {@render hob(.84,1-water)}
  {@render liquor(water,`color-mix(in srgb,#b8c5b7,${bright} ${scrape*100}%)`)}
  {@render fond(scrape,1)}
  {#if water>0}<g opacity={.35*water}>{@render bubbles(p,px,py,62,11,1)}</g>{/if}
  {#if pour<1}<g opacity={1-ease(pour,.83,1)}>{@render cupPour(pour,149,51,px,py,'#acd5da',.85,.88)}</g>{/if}
  {#if scrape>0 && p<.99}
    {@const push=ease(f,0,.13)-ease(f,.77,.94)}
    <g opacity={ease(scrape,0,.04)-ease(p,.93,.99)}><WoodenSpoon {x} y={py+6-17*(1-push)-20*ease(p,.93,.99)} angle={22+14*stroke}/></g>
  {/if}
{/snippet}

{#snippet sauce(add:number,reduce:number,swirl:number)}
  {@const garlic=part(add,0,.22)}
  {@const soy=ease(part(add,.32,.50),.27,.79)}
  {@const leafTime=part(add,.49,.70)}
  {@const source=tipped(254,52,-1,garlic)}
  {@render liquor(1,`color-mix(in srgb,color-mix(in srgb,${bright},${dark} ${100*soy}%),${reducedColor} ${100*reduce}%)`,reduce)}
  {#if garlic<1}<g opacity={1-ease(garlic,.80,1)}>{@render saucer(source.x,source.y,.67,source.a)}</g>{/if}
  {#each chips as s (s.i)}
    {@const x=px+(s.x-px)*(.94-.12*reduce)+swirl*1.6*Math.cos(s.i)}
    {@const y=py+(s.y-py)*(.91-.16*reduce)+4*reduce+swirl*Math.sin(s.i)}
    {@const at=drop(source,garlic,(s.x-px)*.58,(s.y-py)*.66,39,x,y,(s.i%6)*.024)}
    <g opacity={1-.41*soy-.17*reduce} transform="translate({at.x} {at.y}) rotate({s.a+source.a*(1-at.d)}) scale(.76)">{@render chip(s.i,.2*reduce)}</g>
  {/each}
  {#if leafTime>0}
    {@const tip=ease(leafTime,.1,.34)-ease(leafTime,.78,1)}
    {#if leafTime<1}<g transform="translate(128 70) rotate({-42*tip}) scale(.84)" opacity={ease(leafTime,0,.10)-ease(leafTime,.76,1)}>{@render spoon()}</g>{/if}
    {#each leaves as l,i (l)}
      {@const fall=part(leafTime,.27+i*.09,.62+i*.09)}
      <g transform="translate({mix(126+i*3,l[0]+(px-l[0])*.13*reduce,fall)} {mix(70-i*3,l[1]+4*reduce,fall*fall)}) rotate({l[2]+30*arc(fall)}) scale(.86)" opacity={ease(leafTime,0,.1)}>{@render bay()}</g>
    {/each}
  {/if}
  <g fill="#302921" stroke="none" opacity={ease(add,.67,.80)*(.87-.3*reduce)}>
    {#each specks as s (s.i)}<ellipse cx={px+s.x*(61-7*reduce)} cy={py+(14-3*reduce)*s.y+4*reduce} rx="1.25" ry=".82"/>{/each}
  </g>
{/snippet}

{#snippet makeSauce()}
  {@render hob(.84,0)}
  {@render sauce(p,0,0)}
  {#if p>=.16 && p<.34}{@render spoonPour(part(p,.16,.34),117,py,'#e6d7a8',false)}{/if}
  {#if p>=.32 && p<.50}{@render spoonPour(part(p,.32,.50),147,py,'#49302a',false)}{/if}
  {@render season('pepper',part(p,.65,.815),113,py)}
  {@render season('sugar',part(p,.79,.95),151,py)}
  {@render bubbles(p,px,py,63,12,ease(p,.82,.97))}
  <g opacity={.68*ease(p,.82,.97)}>{@render steam(px+8,py-15,p)}</g>
{/snippet}

{#snippet braisingFood(load:number,reduce:number)}
  {@const source=tipped(dishX,dishY,-1,load)}
  {#if load<1}<g opacity={1-ease(load,.76,.98)}>{@render saucer(source.x,source.y,.88,source.a)}</g>{/if}
  {#each meat as s (s.i)}
    {@const at=drop(source,load,dishMeatX(s.x)-dishX,dishMeatY(s.y)-dishY,50,px+(s.x-px)*(.96-.09*reduce),py+(s.y-py)*(.96-.11*reduce)+4*reduce,(s.i%6)*.024+.055)}
    <g transform="translate({at.x} {at.y}) rotate({s.a+(1-at.d)*source.a}) scale(.78)" style:filter={`brightness(${1-.20*reduce})`}>{@render pork(1)}</g>
  {/each}
  {#each wedges as w (w.i)}
    {@const at=drop(source,load,w.plateX-dishX,w.plateY-dishY,50,px+(w.stewX-px)*(1-.105*reduce),py+(w.stewY-py)*(1-.18*reduce)+4*reduce,(w.i%4)*.041)}
    <g transform="translate({at.x} {at.y}) rotate({w.a+source.a*(1-at.d)}) scale(.81 {.82-.15*reduce})">{@render wedge(w.i,1,.20*at.d+.80*reduce,1)}</g>
  {/each}
{/snippet}

{#snippet partialLid(lower:number)}
  {#if lower>0}<g transform="translate({px-26-16*(1-lower)} {py-10-47*(1-lower)}) rotate({-7-11*(1-lower)}) scale(.76 .84)" opacity={ease(lower,0,.20)}>{@render lid()}</g>{/if}
{/snippet}

{#snippet returnAndSimmer(reducing:boolean)}
  {@const load=reducing?1:part(p,.025,.94)}
  {@const lower=reducing?ease(p,.075,.36):0}
  {@const reduction=reducing?ease(p,.34,.95):0}
  {@render hob(.84-(reducing?.48*ease(p,.025,.18):0),0)}
  {@render sauce(1,reduction,Math.sin(12*p))}
  {@render braisingFood(load,reduction)}
  {@render bubbles(p,px,py+4*reduction,64-6*reduction,12-2*reduction,1-.28*lower)}
  <g opacity=".7">{@render steam(px+45,py-8,p)}</g>
  {#if reducing}
    {@render partialLid(lower)}
    <g opacity={ease(p,.17,.34)}>{@render clock(248,67,p<.78?'20 min':'25 min',reduction)}</g>
  {/if}
{/snippet}

{#snippet taste()}
  {@const probe=part(p,.12,.49)}
  {@const dip=ease(probe,.04,.32)}
  {@const lift=ease(probe,.39,.87)}
  {@const x=px+43+27*(1-dip)+57*lift}
  {@const y=py+5-40*(1-dip)-63*lift}
  {@render hob(.36,0)}
  {@render sauce(1,1,Math.sin(10*p))}
  {@render braisingFood(1,1)}
  {@render bubbles(p,px,py+4,56,10,.65)}
  {@render partialLid(1-ease(p,.01,.16))}
  {#if probe>0 && probe<1}<g transform="translate({x} {y}) rotate({-15+19*dip+13*lift}) scale(.85)" opacity={ease(probe,0,.08)-ease(probe,.87,1)}>
    {@render spoon()}<ellipse rx="12.7" ry="5.1" transform="rotate(-20)" fill={reducedColor} stroke="none" opacity={ease(probe,.28,.41)}/>
    <path d="M-6 2 q3 -3 8 -3" fill="none" stroke="#c58f55" opacity={ease(probe,.30,.41)}/>
  </g>{/if}
  {@render season('salt',part(p,.48,.67),118,py+4)}
  {@render season('pepper',part(p,.65,.84),147,py+4)}
  {@render season('sugar',part(p,.82,.99),133,py+4)}
  <g stroke="none" opacity={ease(p,.53,.92)}>{#each specks as s (s.i)}<ellipse cx={px+48*s.x} cy={py+4+11*s.y} rx="1.05" ry=".75" fill={s.i%3?'#44332a':'#eadbbe'}/>{/each}</g>
{/snippet}

{#snippet serve()}
  {@const scatter=part(p,.05,.79)}
  {@const source=tipped(66,52,1,scatter)}
  {@const present=ease(p,.79,.98)}
  <g transform="translate(160 {132+7*present}) scale({1+.045*present}) translate(-160 -132)">
    {@render saucer(160,131,1.90)}
    <g transform="translate(218 125)">{@render riceMound(43,18,1)}</g>
    <path d="M56 133 Q54 120 79 116 Q95 110 112 112 Q132 106 147 114 Q168 111 176 122 Q191 132 175 140 Q161 149 140 148 Q118 155 94 148 Q66 148 56 133Z" fill="#67432e" stroke="#805234" stroke-width="1.3"/>
    <path d="M67 137 q8 6 22 6 m54 -28 q12 -1 18 4 m4 19 6 -2" fill="none" stroke="#c89a64" stroke-width="1.6"/>
    {#each meat as s (s.i)}<g transform="translate({122+1.00*(s.x-px)} {130+(s.y-py)*1.31}) rotate({s.a}) scale(.81)">{@render pork(1)}</g>{/each}
    {#each wedges as w (w.i)}<g transform="translate({121+(w.stewX-px)*1.02} {127+(w.stewY-py)*1.29}) rotate({w.a}) scale(.87 .83)">{@render wedge(w.i,1,1,1)}</g>{/each}
    {#if scatter<1}<g opacity={1-ease(scatter,.74,1)}>{@render saucer(source.x,source.y,.72,source.a)}</g>{/if}
    {#each chips as s (s.i)}
      {@const at=drop(source,scatter,.64*(s.x-px),.72*(s.y-py),43,121+.96*(s.x-px),125+1.26*(s.y-py),(s.i%7)*.035)}
      <g transform="translate({at.x} {at.y}) rotate({s.a+source.a*(1-at.d)+19*arc(at.d)}) scale(.80)">{@render chip(s.i,1)}</g>
    {/each}
    <g opacity=".70">{@render steam(141,108,p)}</g>
  </g>
{/snippet}

{#if step===12}{@render deglaze()}{:else if step===13}{@render makeSauce()}{:else if step===14 || step===15}{@render returnAndSimmer(step===15)}{:else if step===16}{@render taste()}{:else if step===17}{@render serve()}{/if}
