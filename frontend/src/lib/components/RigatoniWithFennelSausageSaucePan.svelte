<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import {burner} from './CarbonaraFood.svelte';
  import {oilBottle,steam,thermometer,cover} from './ChickenCouscousTools.svelte';
  import {cupPour,bubbles} from './OssobucoFood.svelte';
  import {clock} from './BlackBeanMeatStewFeijoadaFood.svelte';
  import {openedCan} from './ChiliConCarneFood.svelte';
  import {tipPose,feedPose} from './PastaWithMincedMeatAndSpinachFood.svelte';
  import {sprinkle} from './KoshariFood.svelte';
  import {plate} from './BreadOmeletteFood.svelte';
  import {slotted} from './BeefStewTools.svelte';
  import {oliveFace} from './ChickenParmentierFood.svelte';
  import {pot} from './MacaroniPieFood.svelte';
  import {bowl,ease,mix,part} from './ZucchiniKitchen.svelte';
  import {sausages,coin,seed,seeds,olives,veg,vegetable,tomatoes,tomato,sauce,tube,garlicWafer,pasta} from './RigatoniWithFennelSausageSauceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>
{#snippet oil(amount:number)}
  {#if amount>0}<g transform="translate(153 121) scale({Math.sqrt(amount)})"><path d="M-81 4C-75 -14 -42 -20 -10 -16Q17 -22 55 -12Q93 2 65 15Q30 27 -3 19Q-54 25 -81 4Z" fill="#b8a657" fill-opacity=".87" stroke="#af9544" stroke-width="1"/><path d="M-62 6q12 8 33 8m64 -24 14 4" fill="none" stroke="#f9df87" stroke-width="2"/></g>{/if}
{/snippet}
{#snippet stirring(t:number)}
  {@const dip=ease(t,0,.1)-ease(t,.87,1)}
  {@const a=t*Math.PI*4}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+44*Math.sin(a)} y={120+12*Math.cos(a)-39*(1-dip)} angle={22+19*Math.sin(a)}/></g>{/if}
{/snippet}
{#snippet skillet()}{@render burner(146,169,step===14?.38:.77)}<Skillet/>{/snippet}
{#snippet fromDish(t:number,lip:number,y:number,r:number,isPlate=false)}
  {#if t<1}<g transform={tipPose(t,lip,y,r,isPlate?86:71)} opacity={1-ease(t,.81,1)}>{#if isPlate}{@render plate()}{:else}{@render bowl()}{/if}</g>{/if}
{/snippet}
{#snippet vegetableBed(load:number,soft:number,turn:number)}
  {@const a=turn*2*Math.PI}
  {#each veg as s (s.i)}
    {@const dx=146+74*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const dy=120+22*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform="{feedPose(load,130,62,47,s.x,s.y,s.i/31,dx,dy)} rotate({s.angle+65*turn}) scale({1.04-.17*soft})">{@render vegetable(s.i,soft)}</g>
  {/each}
{/snippet}
{#snippet brownedLift()}
  {@const clock=part(p,.035,.94)*3}
  {@const k=Math.min(2,Math.floor(clock))}
  {@const f=clock-k}
  {@const gather=ease(f,.04,.22)}
  {@const fly=ease(f,.25,.71)}
  {@const tip=ease(f,.70,.84)}
  {@const leave=ease(f,.83,1)}
  {@const sx=mix(87+k*7,229,fly)}
  {@const sy=mix(118,135,fly)-41*Math.sin(Math.PI*fly)}
  <g transform="translate(94 118) scale(.71) translate(-146 -120)">{@render skillet()}{@render oil(.73)}</g>
  <g transform="translate(235 138) scale(.82 .9)">{@render plate()}</g>
  {#if p<.975}<g transform="translate({sx+14*(1-gather)+24*leave} {sy+2-16*(1-gather)-20*leave}) rotate({-17*tip}) scale(.89)" opacity={1-leave}>{@render slotted()}</g>{/if}
  {#each sausages as a,i (a)}
    {@const batch=i%3}
    {@const phase=part(clock-batch)}
    {@const collect=ease(phase,.04,.22)}
    {@const carry=ease(phase,.25,.71)}
    {@const off=ease(phase,.70,.91)}
    {@const x=mix(mix(94+.71*a[0],87+7*batch+(Math.floor(i/3)-1)*13,collect),229+(Math.floor(i/3)-1)*13,carry)+a[0]*.5*off}
    {@const y=mix(mix(118+.71*a[1],116,collect),133,carry)-41*Math.sin(carry*Math.PI)+(.69*a[1]+3)*off}
    <g transform="translate({x} {y}) rotate({a[2]+10*carry}) scale(.77)">{@render coin(1)}</g>
  {/each}
{/snippet}
{#snippet fryMeat()}
  {@const load=part(p,0,.43)}
  {@const turn=part(p,.33,.92)}
  {@const a=turn*2*Math.PI}
  {@render skillet()}{@render oil(.84)}
  {@render fromDish(load,135,60,48)}
  {#each sausages as s,i (s)}
    {@const x=146+s[0]*Math.cos(a)-s[1]*3.1*Math.sin(a)}
    {@const y=120+s[0]*.32*Math.sin(a)+s[1]*Math.cos(a)}
    <g transform="{feedPose(load,135,60,48,s[0]/70,s[1]/20,i/6,x,y)} rotate({s[2]+180*turn}) scale(.98 {.96-.38*Math.sin(turn*Math.PI*3+i)**2*Math.sin(turn*Math.PI)})">{@render coin(ease(p,.34,.92))}</g>
  {/each}
  {@render stirring(turn)}{@render clock(263,45,'10 min',turn)}
{/snippet}
{#snippet fryVegetables()}
  {@const load=part(p,0,.36)}
  {@const soft=ease(p,.36,.95)}
  {@const turn=part(p,.25,.94)}
  {@const add=part(p,.51,.73)}
  {@render skillet()}{@render oil(.73-.54*ease(p,.17,.48)+.32*ease(add,.15,.68))}
  {@render fromDish(load,130,62,47)}{@render vegetableBed(load,soft,turn)}
  {#if p>=.51 && p<.74}{@render oilBottle(add*.30)}{/if}
  {@render stirring(turn)}{@render clock(266,45,'15 min',turn)}
{/snippet}
{#snippet aromatics(t:number,turn:number)}
  {#each seeds.slice(0,20) as s (s.i)}
    {@const garlic=s.i%3===0}
    <g transform="{feedPose(t,155,63,38,s.x,s.y,s.i/19,146+69*s.x+5*Math.sin(turn*7),119+19*s.y)} rotate({s.angle+35*turn}) scale({garlic?.90:1})">{#if garlic}{@render garlicWafer()}{:else}{@render seed(1,true)}{/if}</g>
  {/each}
{/snippet}
{#snippet wine(amount:number,reduced:number)}
  {#if amount>0}<g transform="translate(152 120) scale({Math.sqrt(amount)*(1-.29*reduced)} {Math.sqrt(amount)*(1-.28*reduced)})"><ellipse rx="89" ry="28" fill={reduced>.5?'#79413d':'#883f49'} fill-opacity=".9" stroke="#673a39"/><path d="M-58 6q18 7 28 5m60 -22q13 1 17 4" fill="none" stroke="#ba766a" stroke-width="2"/></g>{/if}
{/snippet}
{#snippet tomatoSimmer()}
  {@const can=part(p,0,.27)}
  {@const sugar=part(p,.24,.39)}
  {@const water=part(p,.38,.54)}
  {@const meat=part(p,.51,.75)}
  {@const salt=part(p,.70,.83)}
  {@const level=ease(can,.2,.77)}
  {@const simmer=part(p,.84,.99)}
  {@render skillet()}{@render wine(1,1)}{@render vegetableBed(1,1,1)}{@render aromatics(1,1)}
  {#if level>0}<ellipse cx="146" cy="120" rx={90*Math.sqrt(level)} ry={(25+3*ease(water,.2,.8))*Math.sqrt(level)} fill="#bc5239" stroke="#933d2e"/>{/if}
  {#each tomatoes as s (s.i)}
    {@const start=.19+.42*s.i/20}
    {@const fall=part(can,start,start+.18)}
    {#if can>start}<g transform="translate({mix(122,146+77*s.x,fall)} {mix(59,120+21*s.y,fall*fall)}) rotate({s.angle+46*fall})">{@render tomato(s.i)}</g>{/if}
  {/each}
  {#if can<1}
    {@const flow=ease(can,.18,.27)-ease(can,.72,.83)}
    {#if flow>0}<path d="M122 59q7 22 17 60" stroke="#c9583b" stroke-width={7*flow} fill="none"/>{/if}
    <g transform="translate({122-57*ease(can,.79,1)} {59-30*ease(can,.79,1)}) rotate({122*(ease(can,.02,.22)-ease(can,.78,.96))}) scale(.90) translate(-19 0)" opacity={1-ease(can,.79,1)}>{@render openedCan('tomato',1-level)}</g>
  {/if}
  {#if sugar>0 && sugar<1}{@render sprinkle(sugar,151,117,'#f3dfb2',1)}{/if}
  {#if water>0 && water<1}<g opacity={ease(water,0,.09)-ease(water,.87,1)}>{@render cupPour(water,185,59,160,119,'#a4ced1',.53,.68)}</g>{/if}
  {#if p>=.51}{@render fromDish(meat,139,65,41,true)}
    {#each sausages as s,i (s)}<g transform="{feedPose(meat,139,65,41,s[0]/70,s[1]/20,i/6,146+s[0],120+s[1])} rotate({s[2]}) scale(.94)">{@render coin(1)}</g>{/each}
  {/if}
  {#if salt>0 && salt<1}{@render sprinkle(salt,166,118,'#fff9e6',.9)}{/if}
  {@render bubbles(p,146,120,74,20,.62*simmer)}{@render cover(1-ease(p,.80,.91),simmer)}
  {#if simmer>0}<g opacity={ease(simmer,0,.27)}>{@render clock(265,45,'10 min',simmer)}</g>{/if}
{/snippet}
{#snippet reduce()}
  {@const open=ease(p,.03,.24)}
  {@const thick=ease(p,.22,.85)}
  {@render skillet()}
  <g transform="translate(146 120)">{@render sauce(thick,false)}</g>
  {@render bubbles(p,146,120,74,20,.65+.2*thick)}
  <g opacity={open}>{@render steam(133,94,p)}</g>
  {@render cover(open,1-open)}{@render clock(57,42,'20 min',thick)}
  <!-- The probe ends in the front-right sausage, not the surrounding sauce. -->
  <g transform="translate(15 -1)">{@render thermometer(p,'74°C')}</g>
{/snippet}
{#snippet finishOffHeat()}
  {@const off=ease(p,.02,.25)}
  {@const add=part(p,.23,.69)}
  {@const turn=part(p,.62,.94)}
  {@const a=turn*Math.PI*2}
  <g transform="translate(78 126) scale(.70) translate(-146 -120)">{@render burner(146,169,.62*(1-off))}</g>
  <ellipse cx="204" cy="161" rx="49" ry="9" fill="#ba9167" stroke="#896a4b"/>
  <path d="M170 161q33 7 68 0" fill="none" stroke="#d6af7e"/>
  <g transform="translate({78+126*off} {126-14*Math.sin(Math.PI*off)}) scale(.70) translate(-146 -120)"><Skillet/>
    <g transform="translate(146 120)">{@render sauce(1,false)}</g>
    {#if p>=.23}
      {@render fromDish(add,134,59,39)}
      {#each olives as s (s.i)}<g transform="{feedPose(add,134,59,39,s.x,s.y,s.i/8,151+76*(s.x*Math.cos(a)-s.y*Math.sin(a)),120+20*(s.y*Math.cos(a)+s.x*Math.sin(a)))} rotate({s.angle+50}) scale(.54 .66)">{@render oliveFace()}</g>{/each}
      {#each seeds.slice(0,14) as s (s.i)}<g transform="{feedPose(add,134,59,39,-s.x,-s.y,s.i/13,148-73*s.x,122-20*s.y)} rotate({s.angle})">{@render seed(1,true)}</g>{/each}
    {/if}
    {@render stirring(turn)}
  </g>
{/snippet}
{#snippet reheat()}
  {@const on=ease(p,.03,.31)}
  {@const hot=ease(p,.29,.88)}
  <g transform="translate(76 112) scale(.78)">{@render burner(0,55,.77)}{@render pot('#abd1d1')}
    {#each pasta as s (s.i)}<g transform="translate({49*s.x+Math.sin(15*p+s.i)} {9*s.y}) rotate({s.angle}) scale(.62)">{@render tube()}</g>{/each}
    {@render bubbles(p,0,0,48,9,.9)}{@render steam(0,-14,p)}
  </g>
  <g transform="translate(221 126) scale(.65) translate(-146 -120)">{@render burner(146,169,.34+.43*hot)}</g>
  <g transform="translate({240-19*on} {107+19*on}) scale(.65) translate(-146 -120)"><Skillet/>
    <g transform="translate(146 120)">{@render sauce()}</g>{@render bubbles(p,146,120,79,22,.86*hot)}
    <g opacity={hot}>{@render steam(146,95,p)}</g>{@render stirring(part(p,.33,.87))}
  </g>
{/snippet}
{#if step===7}
  <g transform="translate(222 60) scale(.83) translate(-146 -120)">{@render cover(0,0)}</g>
  <g transform="translate(103 133) scale(.83) translate(-146 -120)">
    {@render skillet()}{@render oil(.84*ease(p,.14,.67))}{@render oilBottle(.3*part(p,.02,.81))}
    <g opacity={ease(p,.72,.94)}><path d="M97 125q12 -4 23 -4m44 -4q11 1 19 -1" fill="none" stroke="#f5d773" stroke-width="2"/></g>
  </g>
{:else if step===8}{@render fryMeat()}
{:else if step===9}{@render brownedLift()}
{:else if step===10}{@render fryVegetables()}
{:else if step===11}
  {@const load=part(p,.18,.60)}
  {@const turn=part(p,.56,.95)}
  {@render skillet()}{@render oil(.51)}{@render vegetableBed(1,1,turn)}
  {#if p<=.38}{@render sprinkle(part(p,0,.38),114,122,'#ac4f30',1.45)}{/if}
  {#each seeds as s (s.i)}<ellipse cx={125+43*s.x+17*turn} cy={120+15*s.y} rx="1.7" ry="1.1" fill="#aa4d32" stroke="none" opacity={ease(p,.09,.28)}/>{/each}
  {#if p>=.18}{@render fromDish(load,155,63,38)}{@render aromatics(load,turn)}{/if}
  {@render stirring(turn)}{@render clock(265,44,'2 min',turn)}
{:else if step===12}
  {@const load=part(p,0,.52)}
  {@const reduceBy=ease(p,.52,.96)}
  {@render skillet()}{@render oil(.51)}{@render wine(ease(load,.22,.80),reduceBy)}{@render vegetableBed(1,1,1)}{@render aromatics(1,1)}
  {#if load<1}<g opacity={1-ease(load,.86,1)}>{@render cupPour(load,176,54,151,119,'#83394a',.6,.82)}</g>{/if}
  {@render bubbles(p,151,119,62,14,.9*ease(p,.37,.56))}<g opacity={ease(p,.4,.7)}>{@render steam(126,97,p)}{@render clock(265,44,'30 s',reduceBy)}</g>
{:else if step===13}{@render tomatoSimmer()}
{:else if step===14}{@render reduce()}
{:else if step===15}{@render finishOffHeat()}
{:else if step===17}{@render reheat()}{/if}
