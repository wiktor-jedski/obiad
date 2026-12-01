<svelte:options namespace="svg" />
<script lang="ts">
  import { pot, broth, bean, beans, morsels, vegetables, wholeVeg, bigVeg, speck, herbs, mash, soupColor } from './EasyWhiteBeanSoupFood.svelte';
  import { part, ease, mix, spoon, sieve } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { bubbles, cupPour } from './OssobucoFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=151,cy=105;
  const spiceColors=['#71834e','#95824e','#453c33','#f5ecd9','#667347','#d99f45'];
  const servedVeg=[[222,132],[264,138],[241,151]];
  const twopi=Math.PI*2;
</script>

{#snippet stir(t:number, n:number)}
  {@const dip=ease(t,0,.14)-ease(t,.84,1)}
  {#if t>0 && t<1}<g opacity={Math.min(1,dip*2)}><WoodenSpoon x={cx+47*Math.sin(n)} y={cy+9*Math.cos(n)-31*(1-dip)} angle={26+17*Math.cos(n)} /></g>{/if}
{/snippet}
{#snippet saute()}
  {@const oil=ease(p,.045,.18)}
  {@const enter=ease(p,.19,.30)}
  {@const leave=ease(p,.50,.61)}
  {@const trayX=74-138*(1-enter)-118*leave}
  {@const turn=27*(ease(p,.265,.36)-ease(p,.49,.60))}
  {@const swirl=twopi*ease(p,.55,.92)}
  {@const soft=ease(p,.58,.94)}
  {@render pot(.59*ease(p,0,.10))}
  {#if oil>0}<ellipse cx="151" cy="105" rx={72*oil} ry={14*oil} fill="#debb62" stroke="#ac8b44" stroke-width="1.3" />{/if}
  <g transform="translate(-8 -15)">{@render oilBottle(p)}</g>
  {#if enter>0 && leave<1}<g transform="translate({trayX} 61) rotate({turn}) scale(.48 .62)">{@render plate()}</g>{/if}
  {#each vegetables as v (v.i)}
    {@const at=.31+.11*v.i/vegetables.length}
    {@const slide=ease(p,at-.055,at)}
    {@const fall=ease(p,at,at+.10)}
    {@const dx=mix(v.x*33,37,slide)}
    {@const a=Math.atan2(v.y,v.x)+swirl}
    {@const r=Math.hypot(v.x,v.y)}
    <g transform="translate({mix(trayX+dx*Math.cos(turn*Math.PI/180),cx+74*r*Math.cos(a),fall)} {mix(59+dx*Math.sin(turn*Math.PI/180)+6*v.y*(1-slide),cy+15*r*Math.sin(a),fall*fall)}) rotate({v.angle+18*swirl}) scale({.78-.06*soft})">{@render morsels(v.i)}</g>
  {/each}
  {@render stir(part(p,.50,.97),swirl)}
  {#if soft>0}<g opacity={soft}>{@render bubbles(p,cx,cy,67,13,.44)}{@render steam(109,81,p)}{@render clock(263,144,'2 min',soft)}</g>{/if}
{/snippet}

{#snippet assemble()}
  {@const water=ease(p,.305,.435)}
  {@const red=ease(p,.818,.935)}
  {@const tip=36*(ease(p,.025,.095)-ease(p,.19,.27))}
  {@const leave=ease(p,.185,.27)}
  {@const sx=81-163*leave}
  {@const vegIn=ease(p,.45,.53)}
  {@const vegOut=ease(p,.735,.80)}
  {@const plateX=135-206*(1-vegIn)-216*vegOut}
  {@const dishAngle=16*(ease(p,.51,.57)-ease(p,.73,.79))}
  {@render pot(.60)}
  <ellipse cx={cx} cy={cy} rx={72+9*water} ry={14+5*water} fill="#debb62" stroke="none" />
  {#if water>0}<ellipse cx={cx} cy={cy} rx={81*water} ry={18.8*water} fill="#c7c7a6" stroke="none" />{/if}
  {#if red>0}<ellipse cx={mix(207,cx,red)} cy={mix(110,cy,red)} rx={81*red} ry={18.8*red} fill={soupColor} stroke="none" />{/if}
  {#each vegetables as v (v.i)}<g transform="translate({cx+74*v.x} {cy+15*v.y}) rotate({v.angle}) scale(.72)">{@render morsels(v.i)}</g>{/each}
  {#if leave<1}<g transform="translate({sx} 58) rotate({tip}) scale(-.61 .61)">{@render sieve()}</g>{/if}
  {#each beans as b (b.i)}
    {@const at=.085+.073*b.i/beans.length}
    {@const slide=ease(p,at-.045,at)}
    {@const drop=ease(p,at,at+.065)}
    {@const dx=mix(29*b.x,36,slide)}
    {@const a=Math.atan2(b.y,b.x)+.37}
    {@const r=Math.hypot(b.x,b.y)}
    <g transform="translate({mix(sx+dx*Math.cos(tip*Math.PI/180),cx+74*r*Math.cos(a),drop)} {mix(58+dx*Math.sin(tip*Math.PI/180)+4*b.y*(1-slide),cy+15*r*Math.sin(a),drop*drop)}) rotate({b.angle}) scale(.77 .67)">{@render bean(b.i)}</g>
  {/each}
  {#if p>=.25 && p<.48}<g opacity={ease(p,.25,.27)}>{@render pourWater(part(p,.26,.48),177,105)}</g>{/if}
  {#if vegIn>0 && vegOut<1}<g transform="translate({plateX} 47) rotate({dishAngle}) scale(.76 .69)">{@render plate()}</g>{/if}
  {#each bigVeg as v,i (v)}
    {@const at=.535+i*.055}
    {@const drop=ease(p,at,at+.105)}
    {@const dx=(i-1)*38}
    <g transform="translate({mix(plateX+dx*Math.cos(dishAngle*Math.PI/180),cx+v[0],drop)} {mix(40+dx*Math.sin(dishAngle*Math.PI/180),cy+v[1]-3,drop*drop)}) rotate({mix(dishAngle,v[2],drop)})">{@render wholeVeg(i,0)}</g>
  {/each}
  {#if p>.76 && p<.985}<g opacity={ease(p,.76,.80)-ease(p,.95,.985)}>{@render cupPour(part(p,.78,.97),216,49,207,110,'#ae4932',.34,.72)}</g>{/if}
{/snippet}
{#snippet wholeSet(cooked:number,orbit=0)}
  {#each bigVeg as v,i (v)}<g transform="translate({cx+v[0]+5*Math.sin(orbit+i)*Math.sin(orbit*.5)} {cy+v[1]-3+1.6*Math.sin(orbit)}) rotate({v[2]+6*Math.sin(orbit)})">{@render wholeVeg(i,cooked)}</g>{/each}
{/snippet}
{#snippet spices()}
  {@const sw=twopi*ease(p,.62,.94)}
  {@render pot(.60)}<g transform="translate({cx} {cy})">{@render broth(sw,0)}</g>
  {@render wholeSet(0,sw)}
  {#each spiceColors as color,k (color)}
    {@const at=.035+.076*k}
    {@const tip=ease(p,at,at+.075)}
    {@const out=ease(p,at+.145,at+.205)}
    {@const sx=67+k*33}
    {@const sy=51+(k%2)*12}
    {#if out<1}<g transform="translate({sx+9*out} {sy-38*out}) rotate({-27*tip}) scale(.50)" opacity={1-out}>
      {@render spoon()}
      {#if p<at+.14}<ellipse rx={(k===4?8:12)*(1-ease(p,at+.065,at+.14))} ry={(k===4?3.5:5)*(1-ease(p,at+.065,at+.14))} fill={color} stroke="none" />{/if}
    </g>{/if}
    {#each herbs.slice(0,k===4?4:8) as h (h.i)}
      {@const fall=ease(p,at+.055+h.i*.004,at+.15+h.i*.004)}
      {@const tx=107+k*16+12*h.x}
      {@const ty=103+8*h.y+(k%2)*3}
      {@const disperse=ease(p,.62,.94)}
      {@const a=(k*8+h.i)*2.4+sw}
      {@const r=Math.sqrt(((k*8+h.i)%13+.4)/13)}
      {#if fall>0}<g transform="translate({mix(mix(sx-3,tx,fall),cx+72*r*Math.cos(a),disperse)} {mix(mix(sy+1,ty,fall*fall),cy+14*r*Math.sin(a),disperse)}) rotate({h.angle}) scale({1-.26*disperse})">{@render speck(h.i,k)}</g>{/if}
    {/each}
  {/each}
  {@render stir(part(p,.58,.985),sw)}
{/snippet}
{#snippet cook()}
  {@const boil=ease(p,.03,.35)-ease(p,.44,.60)}
  {@const simmer=ease(p,.44,.60)}
  {@const cooked=ease(p,.51,.92)}
  {@render pot(.60+.56*boil-.30*simmer)}
  <g transform="translate({cx} {cy})">{@render broth(0)}</g>
  {@render wholeSet(cooked)}
  {@render bubbles(p*1.6,cx,cy+1,72,15,.20+.8*boil+.23*simmer)}
  <g opacity={boil}>{@render bubbles(p*2.7+.3,cx-3,cy,61,13,1)}</g>
  <g opacity={.25+.75*boil+.33*simmer}>{@render steam(109,78,p)}{@render steam(180,79,p+.4)}</g>
  {#if simmer>0}<g opacity={simmer}>{@render clock(260,146,'2 h',cooked)}</g>{/if}
{/snippet}
{#snippet removeWhole()}
  {@const slide=ease(p,0,.12)}
  {@const scale=1-.28*slide}
  {@const shiftX=-44*slide}
  {@const t=3*part(p,.12,.95)}
  {@const active=Math.min(2,Math.floor(t))}
  {@const phase=t-active}
  <g transform="translate({cx+shiftX} {cy}) scale({scale}) translate({-cx} {-cy})">
    {@render pot(.30)}<g transform="translate({cx} {cy})">{@render broth()}</g>{@render steam(118,81,p)}
  </g>
  <g transform="translate({243+150*(1-slide)} 148) scale(.71 .88)">{@render plate()}</g>
  {#each bigVeg as v,i (v)}
    {@const take=ease(t,i+.24,i+.76)}
    {@const x=mix(cx+shiftX+v[0]*scale,servedVeg[i][0],take)}
    {@const y=mix(cy+(v[1]-3)*scale,servedVeg[i][1],take)-47*Math.sin(Math.PI*take)}
    <g transform="translate({x} {y}) rotate({mix(v[2],i===0?-49:i===1?52:0,take)}) scale({mix(scale,1,take)})">{@render wholeVeg(i,1)}</g>
  {/each}
  {#if p>.095 && p<.99}
    {@const take=ease(phase,.24,.76)}
    {@const v=bigVeg[active]}
    {@const next=Math.min(2,active+1)}
    {@const reach=ease(phase,.79,1)*(next===active?0:1)}
    {@const x=mix(mix(cx+shiftX+v[0]*scale,servedVeg[active][0],take),cx+shiftX+bigVeg[next][0]*scale,reach)}
    {@const y=mix(mix(cy+(v[1]-3)*scale,servedVeg[active][1],take)-47*Math.sin(Math.PI*take),cy+(bigVeg[next][1]-3)*scale,reach)-33*Math.sin(Math.PI*reach)}
    <g transform="translate({x+24*(1-ease(p,.095,.15))} {y-5-26*(1-ease(p,.095,.15))-34*ease(p,.92,.99)}) scale(.69)" opacity={ease(p,.095,.12)-ease(p,.93,.99)}>{@render tongs(1-ease(phase,.09,.24)+ease(phase,.75,.83))}</g>
    {#if take>.04 && take<.87}<path d="M{x-2} {y+12}q-4 5 -1 6q4 1 1 -6Z" fill="#d5a467" stroke="none" />{/if}
  {/if}
{/snippet}

{#snippet returnVegetables()}
  {@const turn=32*(ease(p,.07,.22)-ease(p,.45,.56))}
  {@const out=ease(p,.45,.59)}
  {@const sx=85-172*out}
  {@const sw=twopi*ease(p,.54,.93)}
  {@const blend=ease(p,.52,.92)}
  {@render pot(.30)}<g transform="translate({cx} {cy})">{@render broth(sw,1,blend)}</g>
  {#if out<1}<g transform="translate({sx} 51) rotate({turn}) scale(.64 .71)">{@render plate()}</g>{/if}
  {#each herbs.slice(0,12) as h (h.i)}
    {@const go=ease(p,.17+.01*h.i,.33+.01*h.i)}
    {@const dx=-18+17*h.x}
    <g transform="translate({mix(sx+dx*Math.cos(turn*Math.PI/180),cx+22*h.x-20,go)} {mix(49+dx*Math.sin(turn*Math.PI/180)+h.y*5,cy+7*h.y,go*go)}) rotate({h.angle+turn}) scale(.9)" opacity={1-blend}>
      <path d="M-5 -3l3 -2 6 1 1 4 -5 3 -5 -1Z" fill="#df794c" stroke="#9f5139" stroke-width="1.05" />
    </g>
  {/each}
  {@const drop=ease(p,.27,.43)}
  <g transform="translate({mix(sx+21*Math.cos(turn*Math.PI/180),cx+17,drop)} {mix(48+21*Math.sin(turn*Math.PI/180),cy+2,drop*drop)}) rotate({turn*(1-drop)}) scale({.57+.40*blend} {.50-.31*blend})" opacity={1-blend}>{@render mash()}</g>
  {@render stir(part(p,.48,.985),sw)}{@render steam(191,83,p)}
{/snippet}
{#snippet taste()}
  {@const dip=ease(p,.07,.23)}
  {@const lift=ease(p,.26,.53)}
  {@const x=mix(218,161,dip)+134*lift}
  {@const y=mix(56,105,dip)-93*lift}
  {@render pot(.30)}<g transform="translate({cx} {cy})">{@render broth(0,1,1)}</g>{@render steam(123,82,p)}
  {#if p<.57}<g transform="translate({x} {y}) rotate({8*lift}) scale(.80)" opacity={1-ease(p,.48,.56)}>{@render spoon()}
    {#if p>.22}<ellipse rx={11*ease(p,.22,.28)} ry={4.6*ease(p,.22,.28)} transform="rotate(-20)" fill={soupColor} stroke="none" /><g transform="scale(.43)" opacity={ease(p,.24,.28)}>{@render bean(1)}</g>{/if}
  </g>{/if}
  {#each [0,1] as i (i)}
    {@const t=part(p,.55+i*.145,.79+i*.145)}
    {@const sx=129+43*i}
    {#if t>0 && t<1}{@render salt(sx,61,t,i===1)}{/if}
    {#each herbs.slice(0,9) as h (h.i)}
      {@const fall=ease(t,.15+.04*h.i,.45+.042*h.i)}
      {#if fall>0}<g transform="translate({sx+h.x*13*fall} {mix(62,105+5*h.y,fall*fall)}) scale({1-.4*fall})">{@render speck(h.i,i===1?2:3)}</g>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===5}{@render saute()}{:else if step===6}{@render assemble()}{:else if step===7}{@render spices()}{:else if step===8}{@render cook()}{:else if step===9}{@render removeWhole()}{:else if step===13}{@render returnVegetables()}{:else if step===14}{@render taste()}{/if}
