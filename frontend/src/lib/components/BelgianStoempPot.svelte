<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Skillet from './Skillet.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { ribbon, seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { roots, piece, transfer, feedPlate, greens, herbs, milk, water, stoemp } from './BelgianStoempFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const zones=[-33,32,0];
  const zone=(x:number)=>x<-.29?0:x>.29?1:2;
  const spices=['salt','pepper','nutmeg'] as const;
  const spiceX=[135,178,154];
  function point(cx:number,cy:number,scale:number,degrees:number,x:number,y:number){
    const a=degrees*Math.PI/180;
    return [cx+scale*(x*Math.cos(a)-y*Math.sin(a)), cy+scale*(x*Math.sin(a)+y*Math.cos(a))];
  }
</script>

{#snippet fillPot()}
  {@const load=part(p,0,.43)}
  {@const pour=part(p,.40,.77)}
  {@const level=ease(pour,.26,.74)}
  <SoupVessel />
  {@render feedPlate(load,130,62)}
  {#each roots as d,i (d)}
    <g transform={transfer(load,i,roots.length,130,62,d[0]/47,d[1]/11,160+d[0],110+d[1])}><g transform="scale({.72+.12*load})">{@render piece(i)}</g></g>
  {/each}
  <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60.7" ry="15.4" /></clipPath>
  <g clip-path="url(#{id}-water)"><ellipse cx={mix(177,160,level)} cy={116-4*level} rx={68*Math.sqrt(level)} ry={22*level} fill={water} fill-opacity=".73" stroke="none" />
    <path d="M109 115 q8 3 19 2 m42 -12 q11 -1 23 2 m-43 13 14 .3" fill="none" stroke="#d7e9e4" stroke-width="1.7" opacity={level} />
  </g>
  {#if p>=.40 && pour<1}{@render cupPour(pour,181,114,water,.90,63)}{/if}
  {#if p>=.75}<g opacity={1-ease(p,.94,.995)}>{@render seasoning(part(p,.75,.98),'salt',158,111,42)}</g>{/if}
{/snippet}
{#snippet boil()}
  {@const heat=ease(p,.08,.51)}
  {@const test=ease(p,.58,.73)-ease(p,.86,.98)}
  {@const raise=(ease(p,.74,.81)-ease(p,.83,.89))*10}
  {@render burner(160,172,.98)}<SoupVessel fill={water} />
  {#each roots as d,i (d)}
    {@const y=110+d[1]+1.5*heat*Math.sin(22*p+i)-(i===3?raise:0)}
    <g transform="translate({160+d[0]} {y}) scale(.84)" opacity={i===3?.79+.021*raise:.57}>{@render piece(i)}</g>
  {/each}
  <ellipse cx="160" cy="112" rx="61" ry="15.5" fill={water} fill-opacity=".30" stroke="none" />
  {@render bubbles(p,heat)}<g transform="translate(147 94)">{@render steam(p,heat)}</g>
  {#if test>0}<g transform="translate({191+9*(1-test)} {102-37*(1-test)-raise}) scale(.83)" opacity={Math.min(1,4*test)}>{@render fork()}</g>{/if}
{/snippet}
{#snippet drain()}
  {@const set=ease(p,.015,.19)}
  {@const back=ease(p,.50,.66)}
  {@const park=set*(1-back)}
  {@const tip=36*(ease(p,.11,.26)-ease(p,.48,.62))}
  {@const lipX=221-69*park}
  {@const lipY=112-32*park}
  {@const size=1-.23*park}
  {@const lift=ease(p,.58,.70)}
  {@const away=ease(p,.90,.99)}
  {@const left=mix(166,169,lift)+194*(1-set)+188*away}
  {@const top=mix(131,74,lift)-29*away}
  {@const rock=3*Math.sin(4*Math.PI*part(p,.47,.59))}
  {@const tilt=-36*ease(p,.66,.79)+rock}
  {@const wet=1-ease(p,.25,.49)}
  {@const front=part(p,.19,.25)}
  {@const tail=part(p,.44,.51)}
  <g opacity={park}>{@render basin()}</g>
  <g transform="translate({lipX} {lipY}) rotate({tip}) scale({size}) translate(-221 -112)">
    <SoupVessel />
    <ellipse cx="160" cy="112" rx={61*wet} ry={15.5*wet} fill={water} stroke="none" />
  </g>
  <g transform="translate({left} {top}) rotate({tilt}) scale(.76) translate(58 0)">{@render colander()}</g>
  {#if front>tail}<path d="M{lipX} {lipY} Q{lipX+28} {lipY+4} 204 130" fill="none" stroke={water} stroke-width="6.4" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} />{/if}
  {#each roots as d,i (d)}
    {@const at=.225+i*.009}
    {@const slide=1-ease(p,at-.08,at)}
    {@const drop=part(p,at,at+.10)}
    {@const out=.72+i*.0072}
    {@const slip=1-ease(p,out-.08,out)}
    {@const returned=part(p,out,out+.10)}
    {@const from=point(lipX,lipY,size,tip,(-61+d[0])*slide,(d[1]-2)*slide)}
    {@const basket=point(left,top,.76,tilt,(58+d[0])*slip,(d[1]-2)*slip)}
    <g transform="translate({mix(mix(from[0],basket[0],drop),160+d[0],returned)} {mix(mix(from[1],basket[1],drop*drop),110+d[1],returned*returned)}) scale({mix(mix(.84*size,.68,drop),.84,returned)})" opacity={.70+.30*drop}>{@render piece(i)}</g>
  {/each}
  {#each [-21,-7,9,23] as x,i (x)}
    {@const f=(p*8+i*.23)%1}
    <path d="M0 -3 q-3 4 -.6 5 q3 0 .6 -5Z" transform="translate({210+x} {159+17*f})" fill={water} stroke="none" opacity={(ease(p,.23,.32)-ease(p,.54,.62))*Math.sin(Math.PI*f)} />
  {/each}
  <g transform="translate({mix(160,203,park)} {95+12*park})">{@render steam(p,.48)}</g>
{/snippet}

{#snippet additions(t:number,presses:number)}
  {@const cabbage=part(t,0,.27)}
  {@const tipping=24*ease(cabbage,0,.21)}
  {@const gone=ease(cabbage,.79,1)}
  {@const parsley=part(t,.25,.44)}
  {@const pour=part(t,.43,.61)}
  {@const milkIn=ease(pour,.26,.77)}
  {@const pat=ease(t,.59,.70)}
  {@const crush=(x:number)=>ease(presses,zone(x)+.38,zone(x)+.59)}
  <SoupVessel />
  {#if milkIn>0}<ellipse cx="160" cy="113" rx={58*milkIn} ry={14*milkIn} fill={milk} opacity={1-ease(presses,0,2.6)} stroke="none" />{/if}
  {#each roots as d,i (d)}
    {@const amount=crush(d[0]/48)}
    {#if amount<1}<g transform="translate({160+d[0]} {110+d[1]}) scale(.84 {.84*(1-.64*amount)})" opacity={1-amount}>{@render piece(i)}</g>{/if}
  {/each}
  {#if gone<1}<g transform="translate({128-25*gone} {67-18*gone}) rotate({tipping}) scale(-.49 .49) translate(-49 -120)" opacity={1-gone}><Skillet /></g>{/if}
  {#each greens as s (s.i)}
    {@const at=.19+.37*s.i/greens.length}
    {@const slide=1-ease(cabbage,at-.13,at)}
    {@const fall=part(cabbage,at,at+.24)}
    {@const from=point(128,67,.49,tipping,(-97+68*s.x)*slide,17*s.y*slide)}
    {@const amount=crush(s.x)}
    {#if amount<1}<g transform="translate({mix(from[0],160+47*s.x,fall)} {mix(from[1],109+12*s.y,fall*fall)}) rotate({s.angle+tipping*(1-fall)}) scale({mix(.49,.69,fall)*(1-.55*amount)})" opacity={1-amount}>{@render ribbon(s.i,1)}</g>{/if}
  {/each}
  {#if t>=.25}
    {@render feedPlate(parsley,165,61)}
    {#each herbs as s (s.i)}
      {@const amount=crush(s.x)}
      {#if amount<1}<g transform={transfer(parsley,s.i,herbs.length,165,61,s.x,s.y,160+46*s.x,108+11*s.y)} opacity={1-amount}><g transform="rotate({s.angle}) scale(.76)">{@render garnish(1)}</g></g>{/if}
    {/each}
  {/if}
  {#if pour>0 && pour<1}{@render cupPour(pour,182,114,milk,.42,59)}{/if}
  {#if t>.58 && crush(.7)<1}<g transform="translate(191 {mix(63,109,pat)}) scale({.73*(1-crush(.7))})" opacity={ease(t,.58,.60)}>{@render butter()}</g>{/if}
  {#each spices as kind,i (kind)}
    {@const start=.685+i*.097}
    {#if t>=start}<g opacity={1-ease(presses,.30,1.65)}>{@render seasoning(part(t,start,start+.11),kind,spiceX[i],110,21)}</g>{/if}
  {/each}
  {#each zones as x,i (x)}
    {@const crushed=ease(presses,i+.38,i+.59)}
    {#if crushed>0}<g transform="translate({160+x} {112+(i===2?3:0)}) scale({.79*crushed} {.67*crushed})">{@render stoemp()}</g>{/if}
  {/each}
{/snippet}
{#snippet mash()}
  {@const strokes=3*part(p,.02,.57)}
  {@const n=Math.min(2,Math.floor(strokes))}
  {@const f=strokes-n}
  {@const down=ease(f,.04,.48)-ease(f,.59,.88)}
  {@const leave=ease(p,.56,.63)}
  {@const extra=part(p,.29,.45)}
  {@const dip=ease(p,.62,.70)}
  {@const taste=ease(p,.70,.81)}
  {@render additions(1,strokes)}
  {#if extra>0 && extra<1}{@render cupPour(extra,124,112,milk,.19,57)}{/if}
  {#if leave<1}<g transform="translate({160+mix(zones[n],zones[Math.min(2,n+1)],ease(f,.82,1))+26*leave} {74+39*down-32*leave}) scale(1.03)" opacity={1-leave}>{@render masher()}</g>{/if}
  {#if p>.59 && taste<1}
    <g transform="translate({151+28*(1-dip)+93*taste} {111-40*(1-dip)-119*taste})" opacity={ease(p,.59,.64)}>
      {@render spoon()}
      {#if dip>.88}<g transform="scale({.35*ease(dip,.88,1)} {.41*ease(dip,.88,1)})">{@render stoemp()}</g>{/if}
    </g>
  {/if}
  {#each spices as kind,i (kind)}
    {@const start=.79+i*.061}
    {#if p>=start}{@render seasoning(part(p,start,start+.072),kind,spiceX[i],109,19)}{/if}
  {/each}
  <g transform="translate(154 91)">{@render steam(p,.48)}</g>
{/snippet}

{#if step===3}{@render fillPot()}
{:else if step===4}{@render boil()}
{:else if step===15}{@render drain()}
{:else if step===16}{@render additions(p,0)}
{:else if step===17}{@render mash()}{/if}
