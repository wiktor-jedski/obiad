<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { board, ease,mix,part } from './ZucchiniKitchen.svelte';
  import { seasoning } from './BeefStroganoffFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { point } from './MolassesBakedBeansFood.svelte';
  import { peaSurface,vegSurface,peppered,flecks,veg,vegetables,pot,simmer,sausage,belly,slice,meats,puree,stock,type Meat } from './SnertDutchSplitPeaSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const kinds:Meat[]=['chop','belly','sausage'];
</script>

{#snippet slab()}<g transform="translate(184 108) scale(.44 .37)">{@render belly()}</g>{/snippet}
{#snippet cookedSoup(heat:number,soft:number)}
  {@render pot(heat,stock)}{@render peaSurface(1)}{@render vegSurface(soft)}
{/snippet}
{#snippet addVegetables()}
  {@const tilt=17*(ease(p,.04,.22)-ease(p,.79,.91))}
  {@const away=ease(p,.80,.935)}
  {@render pot(.30,stock)}{@render peaSurface(1)}{@render slab()}
  {#if away<1}<g transform="translate(143 66) rotate({tilt}) scale(.50 .55) translate(-279 -128)" opacity={1-away}>{@render board()}</g>{/if}
  {#each vegetables as s (s.i)}
    {@const col=s.i%6}
    {@const row=Math.floor(s.i/6)}
    {@const at=.255+col*.068+row*.018}
    {@const slide=ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.135)}
    {@const from=point(143,66,1,tilt,(-18-col*17+(row%2)*2)*(1-slide),(-13+row*7)*(1-slide))}
    <g transform="translate({mix(from[0],160+52*s.x,drop)} {mix(from[1],112+11*s.y,drop*drop)}) rotate({s.angle*.72+tilt*(1-drop)}) scale({mix(.56,.42,drop)} {mix(.53,.39,drop)})">{@render veg(s.i)}</g>
  {/each}
  {@render simmer(p,.24)}
{/snippet}

{#snippet boilAgain()}
  {@const high=ease(p,.025,.225)}
  {@const low=ease(p,.302,.44)}
  {@const heat=.3+.7*high-.7*low}
  {@const soft=ease(p,.39,.935)*.70}
  {@const water=part(p,.592,.93)}
  {@const loosen=ease(water,.23,.80)}
  {@const sticky=ease(p,.445,.611)*(1-loosen)}
  {@render cookedSoup(heat,soft)}{@render slab()}
  {#if sticky>0}<g opacity={sticky}>
    <path d="M107 110 q3 4 11 6 l-4 2 -7 -3Z M111 116 q7 5 17 4 l4 3 q-15 -1 -21 -7Z" fill="#8b7e4c" stroke="#776f45" stroke-width="1"/>
    <g transform="translate(114 115) scale(.36 .31)">{@render veg(2)}</g>
  </g>{/if}
  {#if water>0 && water<1}<g opacity={ease(water,0,.1)-ease(water,.85,1)}>{@render cupPour(water,126,69,117,116,'#bad3cd',.27,.64)}</g>{/if}
  {#if loosen>0 && loosen<1}<path d="M109 115 q3 4 12 3 t13 2 m-18 -6 q9 2 14 -.5" stroke="#d7d9a1" fill="none" opacity={Math.sin(Math.PI*loosen)} stroke-width="2"/>{/if}
  {@render simmer(p,heat)}
  {#if low>0}<g opacity={low}>{@render clock(263,61,'15 min',ease(p,.39,.967))}</g>{/if}
{/snippet}

{#snippet heatSausage()}
  {@const reach=ease(p,.023,.12)}
  {@const add=ease(p,.125,.36)}
  {@const retreat=ease(p,.365,.442)}
  {@const x=mix(250,148,add)}
  {@const y=mix(73,114,add)-31*Math.sin(Math.PI*add)}
  {@const time=ease(p,.38,.776)}
  {@const probe=.67+.26*ease(p,.748,.901)}
  {@render cookedSoup(.31,.70+.3*time)}{@render slab()}
  {#if retreat<1}<g transform="translate({249+20*retreat} {78-9*retreat}) scale(.79 .82)" opacity={1-retreat}>{@render plate()}</g>{/if}
  <g transform="translate({x} {y}) scale({mix(.70,.56,add)} {mix(.64,.42,add)})">{@render sausage()}</g>
  {#if retreat<1 && reach>0}<g transform="translate({x+10+15*retreat} {y-5-26*(1-reach+retreat)}) scale(.63)" opacity={Math.min(1,reach*3)*(1-retreat)}>{@render tongs(1-reach+retreat)}</g>{/if}
  {@render simmer(p,.27)}
  {#if add>.85}<g opacity={ease(p,.32,.43)}>{@render clock(76,68,'15 min',time)}</g>{/if}
  {#if p>.748}<g transform="translate(149 108) scale(.98) translate(-171 -134)">{@render thermometer(probe,'71°C')}</g>{/if}
{/snippet}

{#snippet removeMeat()}
  {@const frame=ease(p,.012,.17)}
  <g transform="translate({-37*frame} 0)">{@render cookedSoup(.29,1)}{@render simmer(p,.23)}</g>
  <g transform="translate({250+30*(1-frame)} 129) scale(.89 1.01)" opacity={frame}>{@render plate()}</g>
  {#each ['belly','sausage'] as k (k)}
    {@const link=k==='sausage'}
    {@const t=link?part(p,.074,.526):part(p,.513,.976)}
    {@const reach=ease(t,.032,.25)}
    {@const move=ease(t,.25,.81)}
    {@const away=ease(t,.81,.99)}
    {@const x=mix((link?148:184)-37*frame,link?241:263,move)}
    {@const y=mix(link?114:108,link?121:139,move)-52*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) scale({mix(link?.56:.44,link?.72:.69,move)} {mix(link?.42:.37,link?.64:.58,move)})">{#if link}{@render sausage()}{:else}{@render belly()}{/if}</g>
    {#if reach>0 && away<1}<g transform="translate({x+5+12*away} {y-(link?6:1)-27*(1-reach+away)}) scale(.72)" opacity={Math.min(1,reach*4)*(1-away)}>{@render tongs(1-reach+away)}</g>{/if}
  {/each}
{/snippet}

{#snippet pureeVegetables()}
  {@const enter=ease(p,.03,.256)}
  {@const run=part(p,.274,.793)}
  {@const spin=run*Math.PI*4}
  {@const away=ease(p,.824,.98)}
  {@const bladeX=mix(203,160,enter)+15*Math.sin(spin)+38*away}
  {@const bladeY=mix(87,122,enter)-35*away}
  {@const liquid=`rgb(${mix(167,140,run)} ${mix(172,155,run)} ${mix(110,87,run)})`}
  {@render pot(0,liquid)}
  <g opacity={1-run}>{@render peaSurface(1,spin)}</g>
  {@render flecks(run)}{@render vegSurface(1,run,spin)}
  <clipPath id={id+'-waterline'}><rect x="35" y="-100" width="261" height="213"/></clipPath>
  {#if away<1}<g clip-path="url(#{id}-waterline)" opacity={1-ease(away,.65,1)}><g transform="translate({bladeX} {bladeY}) rotate({28-16*enter+4*Math.sin(spin)+14*away}) scale(.92)"><Blender/></g></g>{/if}
  {#if run>0 && run<1}<g fill="none" stroke="#c9cf91" stroke-width="1.7" opacity={Math.sin(Math.PI*run)}><path d="M{bladeX-21} 113 C{bladeX-25} 105 {bladeX+18} 105 {bladeX+17} 112 Q{bladeX+14} 116 {bladeX+3} 115 M{bladeX-31} 117 Q{bladeX-11} 125 {bladeX+21} 117"/></g>{/if}
{/snippet}

{#snippet returnSlices()}
  {@const tilt=27*(ease(p,.02,.15)-ease(p,.55,.63))}
  {@const leave=ease(p,.535,.651)}
  {@const orbit=2*Math.PI*ease(p,.615,.919)}
  {@const dip=ease(p,.544,.616)-ease(p,.92,.986)}
  {@render pot(0,puree)}{@render flecks(1)}{@render peppered(1)}
  <g transform="translate(268 151) scale(.53 .61)">{@render plate()}
    {#each [-25,1,26] as x,i (x)}<g transform="translate({x} {i%2?3:-2}) rotate({i*21}) scale(.93)">{@render slice('sausage',i)}</g>{/each}
  </g>
  {#if leave<1}<g transform="translate(139 64) rotate({tilt}) translate(-52 0) scale(.80 .94)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each meats as s (s.i)}
    {@const col=s.i%3}
    {@const row=Math.floor(s.i/3)}
    {@const at=.13+col*.082+row*.027}
    {@const slide=ease(p,at-.093,at)}
    {@const fall=part(p,at,at+.118)}
    {@const q=point(139,64,1,tilt,(-12-col*31-row*2.7)*(1-slide),(-6+(row%3)*6)*(1-slide))}
    {@const xx=160+50*(s.x*Math.cos(orbit)-s.y*Math.sin(orbit))}
    {@const yy=112+10*(s.y*Math.cos(orbit)+s.x*Math.sin(orbit))}
    <g transform="translate({mix(q[0],xx,fall)} {mix(q[1],yy,fall*fall)}) rotate({mix(44+tilt,s.angle+(col===2?0:64),fall)+15*Math.sin(orbit)}) scale({mix(.53,.45,fall)} {mix(.51,.42,fall)})">{@render slice(kinds[col],s.i)}</g>
  {/each}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+43*Math.cos(orbit)} y={113+9*Math.sin(orbit)-35*(1-dip)} angle={22+16*Math.cos(orbit)}/></g>{/if}
{/snippet}

{#if step===11}{@render addVegetables()}
{:else if step===12}{@render boilAgain()}
{:else if step===13}{@render heatSausage()}
{:else if step===14}{@render removeMeat()}
{:else if step===16}{@render pureeVegetables()}
{:else if step===17}
  {@const salt=part(p,.02,.94)}
  {@render pot(0,puree)}{@render flecks(1)}{@render peppered(ease(salt,.028,.84))}{@render seasoning(salt,134,182,112)}
{:else if step===18}{@render returnSlices()}{/if}
