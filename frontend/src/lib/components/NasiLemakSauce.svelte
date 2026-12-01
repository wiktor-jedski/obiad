<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner,measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle,steam } from './ChickenCouscousTools.svelte';
  import { cupPour,bubbles,paste } from './OssobucoFood.svelte';
  import { fish,fishSites,oil,allium,aromaticSites,relish } from './NasiLemakFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { rangeClock } from './KoshariFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose,feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const specks=sites(29);
</script>

{#snippet powder(x:number,y:number,scale:number,color:string)}
  {#if scale>0}<g transform="translate({x} {y}) scale({Math.sqrt(scale)})">
    <path d="M-14 3Q-12 0 -7 -3Q-.5 -10 5 -6Q9 -5 16 1Q14 5 1 5Q-10 6 -14 3Z" fill={color} stroke={color==='#f5ecd7'?'#c3b294':'#9e462b'} stroke-width=".85"/>
    {#each specks as a (a.i)}<circle cx={a.x*10} cy={a.y*3} r=".69" fill={color==='#f5ecd7'?'#fff9ec':'#e89150'} stroke="none"/>{/each}
  </g>{/if}
{/snippet}
{#snippet spoonMeasure(t:number,howMany:number,x:number,y:number,color:string)}
  {@const time=t*howMany}
  {@const k=Math.min(howMany-1,Math.floor(time))}
  {@const f=time-k}
  {@const empty=ease(f,.23,.69)}
  {@const leave=ease(f,.70,1)}
  {@const xx=x+(k-(howMany-1)/2)*7}
  {#if t<1}<g transform="translate({xx+20*leave} {y-57-15*leave}) rotate({-42*ease(f,.05,.35)}) scale(.83)" opacity={1-leave}>{@render spoon()}{@render powder(0,-2,1-empty,color)}</g>{/if}
  {#each specks as d (d.i)}
    {@const at=.21+.28*d.i/specks.length}
    {@const g=part(f,at,at+.24)}
    {#if g>0 && g<1}<circle cx={mix(xx-6+d.x*3,xx+d.x*14,g)} cy={mix(y-54+d.y*3,y+d.y*3,g*g)} r="1.25" fill={color} stroke="none"/>{/if}
  {/each}
{/snippet}
{#snippet chilli()}
  {@const dust=part(p,.035,.40)}
  {@const wet=ease(p,.48,.60)}
  {@const stir=part(p,.63,.94)}
  {@const blend=ease(stir,.08,.91)}
  {@const wave=Math.sin(stir*4*Math.PI)}
  <g transform="translate(153 121) scale(1.02)">{@render bowl()}
    <ellipse rx={(33-12*blend)*Math.sqrt(wet)} ry={(8-4*blend)*Math.sqrt(wet)} fill={`hsl(${mix(185,12,blend)} ${35+38*blend}% ${77-39*blend}%)`} opacity={1-blend} stroke="none"/>
    <g opacity={1-blend}>
      {@render powder(-8,0,ease(dust,.12,.34),'#b4462c')}{@render powder(7,-1,ease(dust,.62,.85),'#b4462c')}
    </g>
    {#if blend>0}<g transform="scale({1.09+.35*blend} {.70+.1*blend})" opacity={blend}>{@render paste()}</g>{/if}
  </g>
  {#if p<.41}{@render spoonMeasure(dust,2,152,119,'#b4462c')}{/if}
  {#if p>.40 && p<.64}<g opacity={ease(p,.40,.42)-ease(p,.61,.64)}>{@render cupPour(part(p,.42,.64),185,75,170,121,'#a5ced2',.30,.72)}</g>{/if}
  {#if stir>0 && stir<1}
    {@const c=ease(stir,0,.09)-ease(stir,.86,1)}
    <g transform="translate({153+23*wave} {119+6*Math.cos(stir*4*Math.PI)-28*(1-c)}) rotate({13*wave}) scale(.92)" opacity={c}>{@render spoon()}</g>
  {/if}
{/snippet}
{#snippet tamarind()}
  {@const release=ease(p,.14,.27)}
  {@const water=ease(p,.41,.61)}
  {@const blend=ease(p,.62,.92)}
  {@const stir=part(p,.60,.94)}
  {@const sx=146+5*Math.sin(stir*5*Math.PI)}
  <!-- The quarter-cup graduation remains next to the finished liquid level. -->
  <g transform="translate(146 118) scale(1.78)">
    {@render measuringCup(.25*water,`hsl(${mix(183,22,blend)} ${mix(33,49,blend)}% ${mix(77,32,blend)}%)`)}
    <text x="-.4" y="12.3" fill="#425353" stroke="none" font-size="6.5" font-weight="bold">¼</text>
  </g>
  {#if p<.36}<g transform="translate(146 {66-20*ease(p,.28,.36)}) rotate({-43*ease(p,.055,.18)}) scale(.82)" opacity={1-ease(p,.28,.36)}>{@render spoon()}</g>{/if}
  <g transform="translate({146-3*release} {mix(64,145,release*release)}) scale({1-.84*blend} {1-.78*blend})" opacity={1-blend}>
    <path d="M-10 2Q-13 -2 -8 -4Q-7 -9 -1 -7Q4 -11 8 -6Q13 -6 13 -.5Q10 5 4 4Q-4 8 -10 2Z" fill="#643c2d" stroke="#503328" stroke-width="1.15"/><path d="M-6 -2q5 -4 9 -3 m0 6 4 -1" stroke="#a37752" fill="none" stroke-width="1.2"/>
  </g>
  {#if p>.28 && p<.65}<g opacity={ease(p,.28,.32)-ease(p,.61,.65)}>{@render cupPour(part(p,.32,.65),167,48,154,139,'#a6cdd0',.38,.68)}</g>{/if}
  {#if stir>0 && stir<1}
    {@const c=ease(stir,0,.12)-ease(stir,.85,1)}
    <g transform="translate({sx} {132-42*(1-c)}) rotate(-19) scale(.73)" opacity={c}>{@render spoon()}</g>
    <path d="M127 138q10 -4 22 0t20 -1" fill="none" stroke="#b58563" opacity={c} stroke-width="1.9"/>
  {/if}
{/snippet}
{#snippet skilletSauce()}
  {@const load=step===21?part(p,.22,.52):1}
  {@const soft=step===21?ease(p,.52,.92):1}
  {@const chili=step===22?ease(p,.21,.38):Number(step>22)}
  {@const spread=step===22?ease(p,.32,.58):Number(step>22)}
  {@const dry=step===22?ease(p,.53,.65)-ease(p,.69,.79):0}
  {@const fishLoad=step===23?part(p,.045,.41):Number(step===24)}
  {@const juice=step===24?ease(p,.36,.48):0}
  {@const thick=step===24?ease(p,.64,.95):0}
  {@const stir=step===21?part(p,.47,.94):step===22?part(p,.29,.95):step===23?part(p,.36,.94):part(p,.58,.94)}
  {@const angle=4*Math.PI*stir}
  {@const wave=Math.sin(angle)}
  {@const c=ease(stir,0,.10)-ease(stir,.9,1)}
  {@const scaleX=1.79+.24*juice-.28*thick}
  {@render burner(146,175,step===24?.39:.64)}<Skillet/>
  {@render oil(.42*(step===21?ease(p,.050,.197):1))}
  {#if step===21 && p<.30}{@render oilBottle(p)}{/if}
  {#if step===21 && p>=.19 && load<1}<g transform={tipPose(load,120,74,40,71)} opacity={ease(p,.19,.22)}>{@render bowl()}</g>{/if}
  {#if p>.19 || step>21}<g opacity={step===21?ease(p,.19,.22):1}>
    {#each aromaticSites as a (a.i)}
      <g transform={feedPose(load,120,74,40,a.x,a.y,a.i/32,146+a.x*74+5*wave*Math.cos(a.i),120+a.y*19+3*wave*Math.sin(a.i))}>
        <g transform="rotate({a.angle+wave*11}) scale(.86)">{@render allium(a.i,soft)}</g>
      </g>
    {/each}
  </g>{/if}
  {#if chili>0}
    <g transform="translate({134+12*spread} 120) scale({.38+scaleX*.80*spread} {.57+1.47*spread-.25*(dry+thick)})" opacity={chili}>
      {@render relish(.66*dry+thick)}
    </g>
    {#each aromaticSites as a (a.i)}{#if a.i%3===0}<g transform="translate({146+a.x*68+4*wave} {119+a.y*17}) rotate({a.angle}) scale(.72)" opacity={spread*.76}>
      <path d="M-10 0q7 5 18 -1" fill="none" stroke="#dc915d" stroke-width="1.8"/>
    </g>{/if}{/each}
    {#if dry>0}<g opacity={dry} stroke="#70432e" stroke-width="2.3" fill="none"><path d="M103 118q6 4 14 2m25 15 9 -2m22 -19 11 2"/></g>{/if}
  {/if}
  {#if step===22 && p<.41}
    {@const fall=ease(p,.11,.25)}
    {@const exit=ease(p,.27,.39)}
    <g transform="translate({132+25*exit} {72-21*exit}) rotate({-40*ease(p,.03,.13)}) scale(1.05)" opacity={1-exit}>{@render spoon()}</g>
    <g transform="translate({132-4*fall} {mix(69,118,fall*fall)}) scale({.83+.24*fall} {.74-.25*fall})" opacity={1-ease(p,.24,.35)}>{@render paste()}</g>
  {/if}
  {#if step===22 && p>.61 && p<.81}<g opacity={ease(p,.61,.64)-ease(p,.78,.81)}>{@render cupPour(part(p,.64,.80),179,74,172,118,'#a9ccd1',.19,.67)}</g>{/if}
  {#if step>=23}
    {#if fishLoad<1}<g transform={tipPose(fishLoad,118,73,39,71)}>{@render bowl()}</g>{/if}
    {#each fishSites as a (a.i)}<g transform={feedPose(fishLoad,118,73,39,a.x,a.y,a.i/11,146+a.x*63+6*wave*Math.sin(a.i),119+a.y*15+2*wave*Math.cos(a.i))}>
      <g transform="rotate({.65*a.angle+wave*11}) scale(.82)" opacity={1-.24*ease(stir,.3,1)}>{@render fish(0,step===24?1:ease(stir,.15,.86))}</g>
    </g>{/each}
  {/if}
  {#if step===24}
    {@const sugar=part(p,.008,.28)}
    {#if sugar<1}{@render spoonMeasure(sugar,3,133,117,'#f5ecd7')}{/if}
    <g opacity={1-ease(p,.37,.61)}>{#each [0,1,2] as i (i)}{@render powder(126+7*i,117,ease(3*sugar,i+.26,i+.82)*.36,'#f5ecd7')}{/each}</g>
    {#if p>.265 && p<.53}<g opacity={ease(p,.265,.29)-ease(p,.50,.53)}>{@render cupPour(part(p,.29,.52),173,65,161,118,'#724630',.25,1.05)}</g>{/if}
    {#if p>.46 && p<.68}<g opacity={ease(p,.46,.49)-ease(p,.63,.68)}>{@render seasoning(part(p,.48,.66),'salt',157,120,32)}</g>{/if}
  {/if}
  {@render bubbles(p,146,120,69,18,step===21?.38*soft:.57*(1-.63*thick))}
  {#if c>0}<g opacity={c}><WoodenSpoon x={146+48*wave} y={121+9*Math.cos(angle)-25*(1-c)} angle={22-wave*16}/></g>{/if}
  <g opacity={.55*(step===21?soft:1)}>{@render steam(141,98,p)}</g>
  <g opacity={ease(p,step===22?.39:.56,step===22?.48:.73)}>
    {#if step===21}{@render rangeClock(251,48,'1–2 min',stir)}{:else}{@render clock(263,48,step===22?'10 min':'5 min',stir)}{/if}
  </g>
{/snippet}
{#if step===19}{@render chilli()}{:else if step===20}{@render tamarind()}{:else}{@render skilletSauce()}{/if}
