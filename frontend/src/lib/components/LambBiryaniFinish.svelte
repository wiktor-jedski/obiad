<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { bowl, spoon, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cover } from './BeefMandiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { wedge } from './ChickenBasquaiseFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { longGrain, grains } from './CurryRiceWithChickenFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { lambPan } from './LambBiryaniHob.svelte';
  import { pan, food, garnish, stir, pieceOfLamb, meatSites, riceMound, seed } from './LambBiryaniFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const scoops=[[-28,3],[28,4],[2,-9]];
  const tracks=[[-53,-3],[-1,4],[51,-3]];
  const mask='M65 93Q69 82 90 81Q113 72 135 75Q156 69 174 73Q198 71 216 78Q237 78 250 87Q260 98 239 103Q214 112 193 110Q171 115 147 111Q120 115 104 108Q80 108 69 100Z';
</script>

{#snippet layer(load:number,spread:number,gold:number,fluff=0,fold=0,wave=0)}
  {@const fill=ease(load,.27,.76)}
  {@const rx=46+47*spread}
  {@const ry=12+6*spread}
  {@const center=145+15*spread}
  {#if fill>0}
    <path d={mask} transform="translate({center} {93-3*(1-spread)}) scale({rx/93*Math.sqrt(fill)} {ry/18*Math.sqrt(fill)}) translate(-160 -93)" fill={fold>.55?'#ebd199':'#f1e7c7'} stroke="#cab48c" stroke-width="1"/>
    <g clip-path="url(#{id}-surface)">
      {#each tracks as at,k (at)}
        {@const deposited=ease(gold*3-k,.40,.73)}
        <path d="M{160+at[0]-14} {91+at[1]}q8 -5 16 -1t21 -2" fill="none" stroke="#e9af48" stroke-width={5+5*fluff} opacity={deposited*(.83-.36*fold)} pathLength="1" stroke-dasharray="{deposited} 2"/>
      {/each}
    </g>
  {/if}
  {#each grains as s (s.i)}
    {@const rot=.25*wave*(.7+.3*(s.i%2))}
    {@const gx=s.x*Math.cos(rot)-s.y*Math.sin(rot)}
    {@const gy=s.y*Math.cos(rot)+s.x*Math.sin(rot)}
    {@const x=center+(rx-5)*gx}
    {@const y=93+(ry-3)*gy-(1-gx*gx-gy*gy)*(10-6*spread)-fluff*(1.3+(s.i%4)*.43)-3*Math.abs(wave)*(s.i%3===0?1:0)}
    {@const stripe=Math.max(0,Math.min(2,Math.floor((x-77)/54)))}
    {@const tinted=ease(gold*3-stripe,.4,.75)*(s.i%5!==0 && Math.abs(y-91-tracks[stripe][1])<(4+3*fluff)?1:.12)}
    <g transform="{load===1?`translate(${x} ${y})`:feedPose(load,145,54,45,s.x,s.y,s.i/85,x,y)} rotate({s.angle+17*wave}) scale({.93+fluff*.1})">{@render longGrain(s.i,.8+.2*fluff,tinted*(.74+.08*(s.i%3))+.09*fold)}</g>
    {#if s.i%7===0}<g transform="{load===1?`translate(${x+3} ${y+1})`:feedPose(load,145,54,45,s.x,s.y,s.i/85,x+3,y+1)} scale(.71)">{@render seed(s.i)}</g>{/if}
  {/each}
{/snippet}
{#snippet toppings(load:number,fluff=0,fold=0,wave=0)}
  {#if load<1}<g transform={tipPose(load,152,52,48,67)} opacity={1-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {#each garnish as s,i (s)}
    {@const a=.33*wave+.34*fold}
    {@const xx=s.x*Math.cos(a)-s.y*Math.sin(a)}
    {@const yy=s.y*Math.cos(a)+s.x*Math.sin(a)}
    {@const x=160+78*xx}
    {@const y=91+13*yy-3*(1-s.x*s.x)-fluff*2-2*Math.abs(wave)}
    <g transform="{load===1?`translate(${x} ${y})`:feedPose(load,152,52,48,s.x,s.y,i/(garnish.length-1),x,y)} rotate({s.angle*.69+13*wave}) scale({s.kind==='fried'?.84:.84-.10*fold})" opacity={1-(s.i%3===0?.34:.07)*fold}>{@render food(s.kind,s.i,s.kind==='herbs'?fluff*.4:1)}</g>
  {/each}
{/snippet}
{#snippet ghee(load:number,melt:number)}
  {#each [-27,36] as at,i (at)}
    {@const f=part(load*2-i)}
    {@const tip=ease(f,.06,.37)}
    {@const drop=part(f,.33,.60)}
    {@const out=ease(f,.69,.97)}
    {@const x=160+at}
    {@const y=i===0?87:97}
    {#if load>i*.5 && out<1}<g transform="translate({x+14*out} {54-13*out}) rotate({-46*tip}) scale(.74)" opacity={ease(f,0,.07)*(1-out)}>{@render spoon()}</g>{/if}
    {#if load>i*.5}<g transform="translate({x} {mix(53,y,drop*drop)}) scale({.66+.48*melt} {.70-.41*melt})" opacity={ease(f,0,.05)*(1-.67*melt)}><path d="M-12 1q-1 -5 4 -5q2 -5 7 -2q6 -1 9 2q6 2 3 6q-8 5 -19 3Z" fill="#f4cc61" stroke="#ba963f" stroke-width="1.2"/><path d="M-7 -.7q2 -3 8 -2" stroke="#fff0ad" fill="none" stroke-width="1.6"/></g>{/if}
  {/each}
{/snippet}
{#snippet saffronSpoons(t:number)}
  {@const passes=t*3}
  {@const n=Math.min(2,Math.floor(passes))}
  {@const f=passes-n}
  {@const carry=ease(f,.13,.39)}
  {@const back=ease(f,.73,1)}
  {@const pour=ease(f,.43,.70)}
  {@const x=mix(mix(65,160+tracks[n][0]-14,carry)+35*pour,65,back)}
  {@const y=mix(mix(47,64,carry)-17*Math.sin(Math.PI*carry),47,back)-13*Math.sin(Math.PI*back)}
  {#if t<1}<g opacity={1-ease(t,.94,1)}>
    <g transform="translate(64 47) scale(.53 .65)">{@render bowl()}<ellipse rx={61*(1-.65*(n+carry)/3)} ry={11*(1-.65*(n+carry)/3)} fill="#efbd5b" stroke="none"/></g>
    <g transform="translate({x} {y}) rotate({-34*pour*(1-back)}) scale(.70)">{@render spoon()}
      <ellipse rx={10.8*(1-pour)*ease(f,.03,.13)} ry={4.2*(1-pour)*ease(f,.03,.13)} fill="#f4c368" stroke="none"/>
    </g>
    {@render stream(x-4,y+3,x-3,91+tracks[n][1],'#efbb59',3.3,ease(f,.40,.45)-ease(f,.68,.735))}
  </g>{/if}
{/snippet}
{#snippet topped(fluff:number,fold=0,wave=0)}
  {@render pan('#a77f47')}{@render layer(1,1,1,fluff,fold,wave)}{@render ghee(1,1)}{@render toppings(1,fluff,fold,wave)}
  {#if fold>0}
    {#each meatSites as at,i (at)}
      {#if i%3!==1}
        {@const reveal=ease(fold,.055*(i%6),.25+.055*(i%6))}
        <g transform="translate({at[0]+5*wave*Math.cos(i)} {at[1]-3-3*Math.abs(wave)}) scale({.86+.14*reveal})" opacity={reveal}><svg x="-19" y="-14" width="38" height={3+22*reveal} overflow="hidden"><g transform="translate(19 14)">{@render pieceOfLamb(i,1,.28)}</g></svg></g>
      {/if}
    {/each}
  {/if}
{/snippet}
{#snippet oven()}
  {@const lid=ease(p,.02,.20)-ease(p,.88,.97)}
  {@const show=ease(p,.20,.38)-ease(p,.81,.94)}
  {@const insert=ease(p,.27,.45)-ease(p,.78,.91)}
  {@const door=1-ease(p,.45,.53)+ease(p,.72,.79)}
  {@const panScale=1-.49*insert}
  {#if show>0}<g opacity={show}><KitchenOven heat={1} {door} setting="175°C" timing="{Math.ceil(15*(1-part(p,.52,.73)))} min">
    {#if insert>=.995}<g transform="translate(160 93) scale(.51) translate(-160 -93)">{@render topped(ease(p,.52,.73))}{@render cover(lid,-1)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if insert<.995}<g transform="translate(160 {93+26*show*(1-insert)}) scale({panScale}) translate(-160 -93)">{@render topped(ease(p,.52,.73))}{@render cover(lid,-1)}</g>{/if}
  {#if p>.93}<g transform="translate(160 80)">{@render steam(p,ease(p,.93,.99)*.77)}</g>{/if}
{/snippet}
{#snippet stovetop()}
  {@const medium=ease(p,.04,.20)}
  {@const low=ease(p,.51,.61)}
  {@const off=ease(p,.82,.87)}
  {@const lid=ease(p,.025,.18)-ease(p,.90,.98)}
  {@const cook=ease(p,.18,.84)}
  {@render burner(160,156,medium*(.66-.51*low)*(1-off))}{@render topped(cook)}{@render cover(lid,-1)}
  {#if p>.13}<g opacity={ease(p,.13,.19)}>{@render clock(57,43,p<.575?'12 min':'5 min',p<.575?part(p,.19,.52):part(p,.58,.82))}</g>{/if}
  <g transform="translate({235-75*(1-lid)} {82-3*(1-lid)}) scale(.78)">{@render steam(p,cook*(.34+.44*(1-lid)))}</g>
{/snippet}
{#snippet serve()}
  {@const fold=part(p,.015,.32)}
  {@const wave=Math.sin(fold*4*Math.PI)}
  {@const stage=ease(p,.32,.45)}
  {@const hero=ease(p,.74,.85)}
  {@const potX=mix(160,80,stage)-152*hero}
  {@const potY=mix(93,92,stage)}
  {@const potSize=1-.48*stage}
  {@const plateX=mix(223,160,hero)}
  {@const plateY=136-5*hero}
  {@const dishSize=1+.39*hero}
  {@const clockTime=3*part(p,.445,.749)}
  {@const pass=Math.min(2,Math.floor(clockTime))}
  {@const f=clockTime-pass}
  {@const carry=ease(f,.17,.67)}
  {@const back=ease(f,.76,.98)}
  {@const scoopX=(j:number)=>potX+(-32+j*31)*potSize}
  {@const scoopY=potY-2}
  {@const targetX=plateX+scoops[pass][0]*dishSize}
  {@const targetY=plateY+scoops[pass][1]*dishSize}
  {@const sx=mix(mix(scoopX(pass),targetX,carry),scoopX(Math.min(pass+1,2)),back)}
  {@const sy=mix(mix(scoopY,targetY,carry)-31*Math.sin(Math.PI*carry),scoopY,back)-23*Math.sin(Math.PI*back)}
  {#if hero<1}<g transform="translate({potX} {potY}) scale({potSize}) translate(-160 -93)" opacity={1-hero}>
    {@render topped(1,fold,wave)}{@render stir(fold,2,58)}
    {#each scoops as at,i (at)}
      {@const dent=ease(clockTime,i+.16,i+.34)}
      <g transform="translate({160-32+i*31} 94) scale({dent})"><ellipse rx="12" ry="4.8" fill="#bb8e58" stroke="none"/><path d="m-8 0 3 -1m0 3 4 -.6m2 -2 4 -1" stroke="#ead5a9" stroke-width="1.4"/></g>
    {/each}
    <g transform="translate(160 76)">{@render steam(p,.66)}</g>
  </g>{/if}
  <g transform="translate({plateX} {plateY}) scale({dishSize*(.6+.4*stage)})" opacity={stage}>{@render plate()}</g>
  {#if p>.425 && p<.75}<g transform="translate({sx} {sy+5-20*(1-ease(p,.425,.457))}) scale(.80)" opacity={ease(p,.425,.45)-ease(p,.738,.75)}>{@render slotted()}</g>{/if}
  {#each scoops as at,i (at)}
    {@const f=part(clockTime-i)}
    {@const go=ease(f,.17,.67)}
    {@const drop=ease(f,.65,.79)}
    {@const x=mix(scoopX(i),plateX+at[0]*dishSize,go)}
    {@const y=mix(scoopY,plateY+at[1]*dishSize,go)-31*Math.sin(Math.PI*go)}
    {#if f>.17}<g transform="translate({x} {y}) scale({(.63+.37*go)*dishSize})">
      {@render riceMound(17+13*drop,6+4*drop,1,.79)}
      <g transform="translate(-5 -6) scale(.82)">{@render pieceOfLamb(2+i,1)}</g>
      <g transform="translate(9 -1) scale(.68)">{@render food('cashew',i,1)}</g>
      <g transform="translate(3 -9) rotate({10*i-15}) scale(.75)">{@render food('fried',i,1)}</g>
      <g transform="translate(-17 1) scale(.83)">{@render food('herbs',i,0)}</g><g transform="translate(15 -5) scale(.65)">{@render food('herbs',i+2,0)}</g>
    </g>{/if}
  {/each}
  {#if hero>0}<g transform="translate({plateX} {plateY-19})">{@render steam(p,.70*hero)}</g>{/if}
  {#if p>.82}
    {@const lemon=ease(p,.82,.87)}
    {@const squeeze=ease(p,.87,.915)-ease(p,.93,.975)}
    {@const set=ease(p,.943,.995)}
    {@const lx=mix(186,226,set)}
    {@const ly=mix(76,146,set)}
    <g transform="translate({lx} {ly}) rotate({-18+17*set}) scale({1.22-.26*squeeze} {1.28+.07*squeeze})" opacity={lemon}>{@render wedge()}</g>
    {#each [-7,1,6] as dx,i (dx)}
      {@const fall=part(p,.882+i*.012,.921+i*.012)}
      {#if fall>0 && fall<1}<path d="M0 -3q-3.5 4 -.9 5q3.5 1 2 -2Z" transform="translate({186+dx-7*fall} {82+39*fall*fall})" fill="#f6dc83" stroke="#b69953" stroke-width=".7"/>{/if}
    {/each}
  {/if}
{/snippet}

<defs><clipPath id="{id}-surface"><path d={mask}/></clipPath></defs>
{#if step===20}
  {@const level=part(p,.02,.23)}
  {@const load=part(p,.25,.68)}
  {@const spread=ease(p,.64,.94)}
  {@render lambPan(0,1,1,Math.sin(level*2*Math.PI),level)}{@render stir(level,1)}
  {#if p>.23}
    {#if load<1}<g transform={tipPose(load,145,54,45,61)} opacity={ease(p,.23,.26)*(1-ease(load,.81,1))}>{@render sieve()}</g>{/if}
    <g opacity={ease(p,.23,.26)}>{@render layer(load,spread,0)}</g>
  {/if}
  {@render stir(part(p,.62,.97),1.5,65)}<g transform="translate(160 78)">{@render steam(p,.62*ease(load,.31,.70))}</g>
{:else if step===21}
  {@const top=part(p,.015,.37)}
  {@const fat=part(p,.35,.60)}
  {@const milk=part(p,.61,.985)}
  {@render pan('#a77f47')}{@render layer(1,1,milk,0)}{@render toppings(top)}{@render ghee(fat,ease(p,.55,.92))}
  {#if p>.59}<g opacity={ease(p,.59,.62)}>{@render saffronSpoons(milk)}</g>{/if}
{:else if step===22}{@render oven()}{:else if step===23}{@render stovetop()}{:else if step===24}{@render serve()}{/if}
