<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  import { broth, creamy, ingredient, vegetables, stockSurface, pureeSurface, cheeseBed, stilton } from './BroccoliStiltonSoupFood.svelte';
  import { puree } from './BroccoliCreamSoupFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const glassX=163, glassY=109, glassS=.82, bowlX=265,bowlY=143,bowlS=.70;
  const types=['crown','potato','stalk','leek','onion','crown','celery','potato'];
  const servedSpecks=[[-34,-3],[-24,4],[-20,-7],[-12,-1],[-3,7],[5,-5],[13,3],[23,-2],[32,5],[42,0]];
</script>

{#snippet motor(run:number)}
  <g transform="translate({glassX} {glassY}) scale({glassS}) translate(-158 -99)">
    <clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46"/></clipPath>
    <g clip-path="url(#{id}-motor)"><Blender step={8} progress={run>.05?.5:0}/></g>
  </g>
{/snippet}

{#snippet pitcher(level:number,blend:number,run:number,angle:number)}
  {@const slope=-Math.tan(angle*Math.PI/180)}
  {@const h=Math.max(32-76*level,-42+38*slope)}
  {@render jug(0,0,0)}
  <clipPath id="{id}-glass"><path d="M-37 -42 L27 -42 L21 31 Q5 37 -17 32 L-27 -31Z"/></clipPath>
  {#if level>0}<g clip-path="url(#{id}-glass)">
    <path d="M-43 {h-43*slope} L32 {h+32*slope} V180 H-43Z" fill={broth} stroke="none"/>
    <path d="M-43 {h-43*slope} L32 {h+32*slope} V180 H-43Z" fill={puree} opacity={blend} stroke="none"/>
    <path d="M-43 {h-43*slope} L32 {h+32*slope}" stroke="#d7df95" stroke-width="2.1"/>
    {#if blend<1}
      {#each types as kind,i (i)}
        <g transform="translate({(i%2?11:-10)*Math.cos(run*.44)+1.4*Math.sin(run+i)} {mix(31,h+4,(i+.4)/8)}) rotate({i*21+run*13}) scale({.77*(1-blend)*ease(level,0,.24)})">{@render ingredient(kind,1,1)}</g>
      {/each}
    {/if}
    {#if run>0 && blend<1}<path d="M-14 {h+3} q13 7 28 0 m-19 7 q7 3 13 -.5" stroke="#e1e9ab" fill="none" stroke-width="1.6"/>{/if}
  </g>{/if}
  <path d="M-23 -17l3.4 29m35 -32h6m-7 10h6m-7 10h6m-7 10h6" fill="none" stroke="#f2f2dc" stroke-width="1.4"/>
{/snippet}

{#snippet vent(seal:number,run:number)}
  <g transform="translate({mix(209,glassX,seal)} {mix(179,glassY-45*glassS,seal)-18*Math.sin(Math.PI*seal)}) scale({glassS})">
    <path d="M-33 -2 Q-6 -10 39 -2 L36 4 Q3 -1 -31 4Z" fill="#556362" stroke="#3e5150"/>
    <ellipse cx="2" cy="-4.1" rx="8.5" ry="2.6" fill="#243b3c" stroke="#93a9a2" stroke-width="1.3"/>
    {#if seal>.95}<g transform="translate(2 -7) scale(.34 .75)">{@render steam(p,.31+.36*run)}</g>{/if}
  </g>
  <g transform="translate(249 184) rotate(-13)"><ellipse rx="7.8" ry="2.8" fill="#77918f"/><path d="M-6.5 -.8v-5 Q-.4 -8 6 -5v5 Q1 2 -6.5 -.8Z" fill="#a5b9b1" stroke="#5d7674" stroke-width="1.2"/></g>
{/snippet}

<!-- One ladle goes below the source surface, carries food, then tips at the receiving rim. -->
{#snippet transfer(t:number,sx:number,sy:number,tx:number,ty:number,landing:number,color:string,withVegetables:boolean)}
  {@const dip=ease(t,.015,.145)}
  {@const lift=ease(t,.205,.39)}
  {@const travel=ease(t,.31,.52)}
  {@const back=ease(t,.81,.99)}
  {@const x=mix(mix(sx+7,sx,dip),tx,travel)*(1-back)+(sx+7)*back}
  {@const y=mix(mix(sy-28,sy,dip)-36*lift,ty,travel)*(1-back)+(sy-28)*back}
  {@const tilt=46*(ease(t,.51,.63)-ease(t,.78,.90))}
  {@const full=ease(t,.14,.205)*(1-ease(t,.59,.78))}
  {@const size=withVegetables?.82:1.04}
  {@const lipX=x+13*size*Math.cos(tilt*Math.PI/180)}
  {@const lipY=y+13*size*Math.sin(tilt*Math.PI/180)}
  {@render stream(lipX,lipY,tx+9,landing,color,4.7,ease(t,.56,.63)-ease(t,.76,.80))}
  <g transform="translate({x} {y}) rotate({tilt}) scale({size}) translate(11 1)"><KitchenLadle {full} liquid={color}/></g>
  {#if withVegetables && full>0 && t<=.60}<g transform="translate({x} {y-2}) rotate({tilt-16}) scale({.67*full})">{@render ingredient('crown',1,1)}</g>{/if}
  {#if withVegetables && t>.60 && t<.69}
    {@const drop=part(t,.60,.69)}
    <g transform="translate({mix(lipX,tx+8,drop)} {mix(lipY,landing,drop*drop)}) rotate({54+78*drop}) scale(.44)">{@render ingredient('crown',1,1)}</g>
  {/if}
{/snippet}

{#snippet bowlful(key:string,level:number,finished=false)}
  {@render bowl()}
  <g transform="scale(1.06 .95)">{@render pureeSurface(id+key,level,finished?1:0)}</g>
  {#if finished && level>0}
    <g opacity={ease(level,.08,.54)} transform="translate(0 {16*(1-level)}) scale({Math.sqrt(level)})">
      {#each servedSpecks as s (s)}<ellipse cx={s[0]} cy={s[1]} rx="1.15" ry=".76" fill="#4e4031" stroke="none"/>{/each}
      {#each [-27,8,35] as x,i (x)}<g transform="translate({x} {i%2?-4:3}) scale(.56)">{@render stilton(i)}</g>{/each}
    </g>
  {/if}
{/snippet}

{#if step===12}
  {@const move=ease(p,.02,.17)}
  {@const scale=mix(1.16,.68,move)}
  {@const px=mix(160,66,move)}
  {@const py=mix(109,120,move)-15*Math.sin(Math.PI*move)}
  {@const clock=2*part(p,.19,.975)}
  {@const k=Math.min(1,Math.floor(clock))}
  {@const t=clock-k}
  {@const scoops=2*part(t,.015,.49)}
  {@const n=Math.min(1,Math.floor(scoops))}
  {@const stroke=scoops-n}
  {@const remaining=1-(2*k+n+ease(stroke,.14,.24))/4}
  {@const fill=(n+ease(stroke,.59,.78))/2}
  {@const seal=ease(t,.485,.54)-ease(t,.691,.751)}
  {@const run=ease(t,.54,.562)-ease(t,.674,.693)}
  {@const blend=ease(t,.55,.679)}
  {@const carry=ease(t,.748,.841)-ease(t,.937,1)}
  {@const out=ease(t,.844,.929)}
  {@const angle=-(49+25*out)*(ease(t,.764,.839)-ease(t,.938,.995))}
  {@const jugX=mix(glassX+40*glassS,244,carry)}
  {@const jugY=mix(glassY-45*glassS,106,carry)-17*Math.sin(Math.PI*carry)}
  {@const level=.47*fill*(1-out)}
  {#if move<1}<g opacity={1-move} transform="translate(160 109) scale(1.16) translate(-160 -112)">{@render burner(160,172,.55*(1-ease(p,0,.06)))}</g>{/if}
  <g transform="translate(66 159) scale(.66)" opacity={move}>{@render hotPad()}</g>
  <g transform="translate({px} {py}) scale({scale}) translate(-160 -112)">
    <SoupVessel fill="#816f5d"/>
    <g transform="translate(160 112) scale({.58+.42*remaining} {.67+.33*remaining}) translate(-160 -112)">
      {@render stockSurface(remaining)}
      {@render vegetables([1,1,1,1],1,1,1,0,.22,p,remaining)}
      <ellipse cx="160" cy="112" rx={60*Math.sqrt(remaining)} ry={14.9*Math.sqrt(remaining)} fill={broth} opacity=".16" stroke="none"/>
    </g>
    <g transform="translate(158 88)">{@render steam(p,(.62-.48*move)*remaining)}</g>
  </g>
  {#if move>0}<g opacity={move}>
    <g transform="translate({bowlX} {bowlY}) scale({bowlS})">{@render bowlful('collector',(k+out)/2)}</g>
    {@render motor(run)}
    <g transform="translate({jugX+run*Math.sin(p*210)*.7} {jugY}) scale({-glassS} {glassS}) rotate({angle}) translate(40 45)">{@render pitcher(level,blend,part(t,.54,.69)*23,angle)}</g>
    {@render vent(seal,run)}
    {#if t<.5 && p>.17}
      <g opacity={ease(p,.17,.19)*(1-ease(t,.478,.50))}>{@render transfer(stroke,66,120,glassX-9,glassY-58*glassS,glassY+(32-76*level)*glassS,broth,true)}</g>
    {/if}
    {@render stream(jugX,jugY,260,bowlY+7*(1-(k+out)/2),puree,4.7,ease(t,.835,.855)-ease(t,.921,.94))}
  </g>{/if}
{:else if step===13}
  {@const home=ease(p,.025,.23)}
  {@const x=mix(66,160,home)}
  {@const y=mix(120,109,home)-10*Math.sin(Math.PI*home)}
  {@const size=mix(.68,1.16,home)}
  {@const lift=ease(p,.09,.26)}
  {@const pour=ease(p,.264,.441)}
  {@const away=ease(p,.444,.53)}
  {@const tilt=-52*lift*(1-away)}
  {@const lipX=mix(bowlX-66*bowlS,177,lift)+36*away}
  {@const lipY=mix(bowlY,86,lift)-12*Math.sin(Math.PI*lift)-8*away}
  {@const slope=-Math.tan(tilt*Math.PI/180)}
  {@const surface=mix(-18,32*slope,lift)+50*pour}
  {@const feed=part(p,.505,.80)}
  {@const stir=part(p,.67,.95)}
  {@const turn=.66*Math.sin(stir*4*Math.PI)}
  {@const melt=ease(stir,.09,.97)}
  {#if home<1}<g opacity={1-home}>
    {@render motor(0)}<g transform="translate({glassX} {glassY}) scale({-glassS} {glassS})">{@render pitcher(0,1,0,0)}</g>{@render vent(0,0)}
  </g>{/if}
  <g transform="translate({x} {mix(159,178,home)}) scale({size})">{@render hotPad()}</g>
  <g transform="translate({x} {y}) scale({size}) translate(-160 -112)">
    <SoupVessel fill="#816f5d"/>
    <g transform="translate(160 112)">{@render pureeSurface(id+'pan',pour,melt)}</g>
    {#if p>=.49}
      <g opacity={ease(p,.49,.505)}>
        {#if feed<1}<g opacity={1-ease(feed,.81,1)} transform={tipPose(Math.min(feed,.81),151,75,43,67)}>{@render plate()}</g>{/if}
        {@render cheeseBed(feed,melt,turn)}
      </g>
      {#if stir>0 && p<.982}
        {@const up=1-ease(stir,0,.19)+ease(p,.938,.982)}
        <g opacity={1-up}><WoodenSpoon x={161+31*Math.sin(stir*4*Math.PI)+18*up} y={114-6*Math.cos(stir*4*Math.PI)-39*up} angle={19+15*Math.cos(stir*4*Math.PI)}/></g>
      {/if}
    {/if}
  </g>
  {#if away<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale({bowlS}) translate(66 0)" opacity={1-away}>
    {@render bowl()}
    {#if pour<1}
      <clipPath id="{id}-return-level"><path d="M-72 {surface-72*slope} L72 {surface+72*slope} V180 H-72Z"/></clipPath>
      <g clip-path="url(#{id}-return-level)"><g transform="scale(1.06 .95)">{@render pureeSurface(id+'pouring',1)}</g></g>
    {/if}
  </g>{/if}
  {@render stream(lipX,lipY,170,109,puree,6.6,ease(p,.251,.277)-ease(p,.433,.451))}
{:else}
  {@const season=part(p,.01,.37)}
  {@const frame=ease(p,.33,.52)}
  {@const x=mix(160,81,frame)}
  {@const y=mix(109,117,frame)}
  {@const size=mix(1.16,.77,frame)}
  {@const clock=2*part(p,.51,.96)}
  {@const n=Math.min(1,Math.floor(clock))}
  {@const t=clock-n}
  {@const poured=(n+ease(t,.59,.78))/2}
  {@const taken=(n+ease(t,.14,.205))/2}
  <g transform="translate({x} {y+59*size}) scale({size})">{@render hotPad()}</g>
  <g transform="translate({x} {y}) scale({size}) translate(-160 -112)">
    <SoupVessel fill="#816f5d"/>
    <g transform="translate(160 112)">{@render pureeSurface(id+'seasoned',1-.32*taken,1)}</g>
    <g transform="translate(160 {112+4*taken}) scale({1-.23*taken} {1-.30*taken}) translate(-160 -112)">
      {@render cheeseBed(1,1)}{@render seasoning(season,'pepper',160,112,44)}
    </g>
  </g>
  {#if frame>0}<g opacity={frame} transform="translate({mix(236,228,frame)} 136) scale(1.07)">{@render bowlful('served',poured,true)}
    {#if poured>0}<g transform="translate(8 -8) scale(.90 .75)">{@render steam(p,.34*poured)}</g>{/if}
  </g>{/if}
  {#if p>.48 && p<.97}<g opacity={ease(p,.48,.51)-ease(p,.944,.97)}>{@render transfer(t,81,117+3*taken,218,101,136+11*(1-poured),creamy,false)}</g>{/if}
{/if}
