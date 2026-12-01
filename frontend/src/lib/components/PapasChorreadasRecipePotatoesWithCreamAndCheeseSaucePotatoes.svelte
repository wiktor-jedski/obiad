<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { steam, bubbles, plate } from './PierogiFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { sites, minutes } from './MejadraKitchen.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { potato, servingDish, sauce, flecks, coating, inPot, onDish, twist, cookingWater, finished, project } from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSauceFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crumbs=sites(19);
  const servingOrder=[0,1,2,3,7,6,5,4];
</script>

{#snippet water(level:number,offset=23*(1-level))}
  {#if level>0}
    <clipPath id="{id}-water"><ellipse rx="60.5" ry="15.1" /></clipPath>
    <g clip-path="url(#{id}-water)">
      <ellipse cx={offset} cy={4*(1-level)} rx={68*Math.sqrt(level)} ry={17*Math.sqrt(level)} fill={cookingWater} fill-opacity=".68" stroke="none" />
      <path d="M-50 2 q9 -2 17 -.7 m27 9 q9 1 17 -.7 m7 -15 q6 -1 13 .7 m-11 11 8 -1" fill="none" stroke="#e1e9d8" stroke-width="1.45" opacity={level} />
    </g>
  {/if}
{/snippet}
{#snippet packed(i:number,scale:number,x:number,y:number,angle=0)}
  <g transform="translate({x} {y}) rotate({angle+twist[i]*.32}) scale({.48*scale} {.32*scale})">{@render potato()}</g>
{/snippet}

{#if step===2}
  {@const load=part(p,.02,.43)}
  {@const tipping=33*ease(load,0,.24)}
  {@const away=ease(load,.81,1)}
  {@const stock=part(p,.42,.625)}
  {@const pour=part(p,.61,.985)}
  {@const wet=ease(pour,.265,.72)}
  {@render burner(154,174,0)}
  <g transform="translate(154 114)">{@render saucepan(id,0,cookingWater)}</g>
  {#if away<1}<g transform="translate({115-49*away} {60-24*away}) rotate({tipping}) scale(.89 1.06) translate(-66 0)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each inPot as xy,i (xy)}
    {@const at=.21+.057*i}
    {@const slide=1-ease(load,at-.14,at)}
    {@const fall=part(load,at,at+.21)}
    {@const from=project(115,60,tipping,1,(-57+xy[0]*.91)*slide,(xy[1]*1.17-2)*slide)}
    {@render packed(i,mix(1.11,1,fall),mix(from[0],154+xy[0],fall),mix(from[1],114+xy[1],fall*fall),tipping*(1-fall))}
  {/each}
  {#if p>=.42}
    {@const lift=ease(stock,.73,1)}
    {#if lift<1}<g transform="translate({143+17*lift} {56-25*lift}) rotate({24*ease(stock,.02,.28)}) scale(.82)" opacity={1-lift}>{@render spoon()}</g>{/if}
    {#each crumbs as s (s.i)}
      {@const fall=part(stock,.16+s.i*.018,.41+s.i*.018)}
      <path d="m-2.6 -.8 1.3 -2 3.4 .3 1 2.4 -1.7 1.7 -3 -.5Z" transform="translate({mix(143+8*s.x,149+39*s.x,fall)} {mix(53+2.6*s.y,114+8*s.y,fall*fall)}) rotate({s.angle+41*fall}) scale({.75+.17*(s.i%3)})" fill={s.i%3?'#ce9e48':'#9e8044'} stroke="#927243" stroke-width=".7" opacity={1-wet} />
    {/each}
  {/if}
  <g transform="translate(154 114)">{@render water(wet)}</g>
  {#if p>=.61 && pour<1}{@render cupPour(pour,181,114,cookingWater,.94,62)}{/if}
{:else if step===3}
  {@const heat=ease(p,.02,.48)}
  {@const test=ease(p,.63,.79)-ease(p,.86,.98)}
  {@const target=inPot[5]}
  {@const fx=154+target[0]+16*(1-test)}
  {@const fy=114+target[1]-3-47*(1-test)}
  {@render burner(154,174,.87*ease(p,0,.20))}
  <g transform="translate(154 114)">
    {@render saucepan(id,1,cookingWater)}
    {#each inPot as xy,i (xy)}{@render packed(i,1,xy[0],xy[1]+Math.sin(25*p+i)*heat*1.1)}{/each}
    {@render water(1)}
  </g>
  <g transform="translate(-6 2)">{@render bubbles(p,heat)}</g>
  <g transform="translate(156 97)">{@render steam(p,heat)}</g>
  {#if heat>0}<g opacity={ease(p,.24,.46)}>{@render minutes(30,75,53)}</g>{/if}
  {#if test>0}
    <clipPath id="{id}-submerged"><rect x="70" y="0" width="230" height={114+target[1]-6} /></clipPath>
    <g clip-path="url(#{id}-submerged)" opacity={Math.min(1,5*test)}><g transform="translate({fx} {fy+4*test}) scale(.88)">{@render fork()}</g></g>
  {/if}
{:else if step===13}
  {@const set=ease(p,.01,.17)}
  {@const potOut=ease(p,.43,.58)}
  {@const tilt=-28*(ease(p,.10,.245)-ease(p,.43,.55))}
  {@const px=mix(89,139,set)+12*potOut}
  {@const py=mix(114,94,set)-6*potOut}
  {@const size=1-.30*set}
  {@const drain=ease(p,.205,.44)}
  {@const hoist=ease(p,.48,.65)}
  {@const basketOut=ease(p,.92,1)}
  {@const bx=146-13*(1-set)+16*hoist-18*basketOut}
  {@const by=123-45*hoist-12*basketOut}
  {@const angle=36*ease(p,.60,.72)}
  {@const dishIn=ease(p,.49,.665)}
  <g opacity={set*(1-dishIn)}>{@render basin()}</g>
  <g transform="translate(0 {96*(1-dishIn)})" opacity={dishIn}>{@render servingDish()}</g>
  {#if set>0 && basketOut<1}<g transform="translate({bx} {by}) rotate({angle}) scale(.79) translate(-60 0)" opacity={set*(1-basketOut)}>{@render colander()}</g>{/if}
  {#if potOut<1}<g transform="translate({px} {py}) rotate({tilt}) scale({size}) translate(65 0)" opacity={1-potOut}>{@render saucepan(id,1-drain,cookingWater,drain)}</g>{/if}
  {#if p<.48}{@render stream(px,py,103,124,cookingWater,6,ease(p,.18,.224)-ease(p,.425,.475))}{/if}
  {#each inPot as xy,i (xy)}
    {@const a=.214+i*.018}
    {@const slide=1-ease(p,a-.064,a)}
    {@const fall=part(p,a,a+.095)}
    {@const b=.686+i*.019}
    {@const slip=1-ease(p,b-.08,b)}
    {@const roll=part(p,b,b+.102)}
    {@const from=project(px,py,tilt,size,(65+xy[0])*slide,xy[1]*slide)}
    {@const basket=project(bx,by,angle,.79,(-60+xy[0])*slip,xy[1]*slip)}
    {@const dest=onDish[i]}
    <g transform="translate({mix(mix(from[0],basket[0],fall),dest[0],roll)} {mix(mix(from[1],basket[1],fall*fall),dest[1],roll*roll)}) rotate({mix(tilt,angle,fall)*(1-roll)+twist[i]*mix(.32,1,roll)}) scale({mix(mix(.48*size,.44,fall),.9,roll)} {mix(mix(.32*size,.36,fall),.86,roll)})">{@render potato()}</g>
  {/each}
  {#if drain<1}<g transform="translate({px} {py}) rotate({tilt}) scale({size}) translate(65 0)">{@render water(1-drain,-59*(1-Math.sqrt(1-drain)))}</g>{/if}
  {#each [-22,-11,0,14,24] as x,i (x)}
    {@const f=(p*7+i*.26)%1}
    <path d="M0 -3 q-3 5 -.8 6 q3.5 .4 .8 -6Z" transform="translate({bx-47+x} {by+38+16*f})" fill="#b2cfcc" stroke="none" opacity={(ease(p,.225,.30)-ease(p,.46,.54))*Math.sin(Math.PI*f)} />
  {/each}
  <g transform="translate({mix(mix(px+53,100,drain),155,dishIn)} {mix(mix(py-20,99,drain),100,dishIn)})">{@render steam(p,.47)}</g>
{:else if step===14}
  {@const travel=7*part(p,.19,.81)}
  {@const k=Math.min(6,Math.floor(travel))}
  {@const f=ease(travel-k)}
  {@const source=onDish[servingOrder[k]]}
  {@const dest=onDish[servingOrder[k+1]]}
  {@const tx=mix(source[0],dest[0],f)}
  {@const ty=mix(source[1],dest[1],f)-11}
  {@const tip=ease(p,.025,.165)-ease(p,.84,.945)}
  {@const out=ease(p,.86,1)}
  {@const level=1-ease(p,.165,.847)}
  {@const flow=ease(p,.14,.181)-ease(p,.811,.85)}
  {@const x=tx+3+13*out}
  {@const y=65+5*Math.sin(Math.PI*f)-13*out}
  {@render servingDish()}
  {#each onDish as xy,i (xy)}
    {@const at=.179+servingOrder.indexOf(i)*.089}
    {@const pool=ease(p,at+.025,at+.115)}
    {#if pool>0}<ellipse cx={xy[0]} cy={xy[1]+6} rx={28*pool} ry={10*pool} fill={finished} stroke="none" />{/if}
  {/each}
  {#each onDish as xy,i (xy)}
    {@const at=.179+servingOrder.indexOf(i)*.089}
    {@const coat=ease(p,at,at+.07)}
    <g transform="translate({xy[0]} {xy[1]}) rotate({twist[i]}) scale(.9 .86)">
      {@render potato()}
      {#if coat>0}<clipPath id="{id}-coat-{i}"><ellipse cx="0" cy="-13" rx={29*Math.sqrt(coat)} ry={29*coat} /></clipPath><g clip-path="url(#{id}-coat-{i})">{@render coating()}</g>{/if}
    </g>
  {/each}
  {@render stream(x,y,tx,ty,finished,8,flow)}
  {#if flow>.04}
    {#each [0,1,2] as i (i)}
      {@const q=(p*11+i/3)%1}
      <ellipse cx={mix(x,tx,1-(1-q)*(1-q))} cy={mix(y,ty,q*q)} rx="1.8" ry="1.25" fill={i===1?'#738656':'#c67455'} stroke="none" opacity={flow} />
    {/each}
  {/if}
  {#if out<1}<g transform="translate({x} {y}) rotate({-22*tip}) scale(.40) translate(-47 -120)" opacity={1-out}>
    <Skillet />
    {#if level>0}<g transform="translate({mix(146,47+88*level,tip)} 120) scale({level})">{@render sauce(1,1)}{@render flecks(77,20)}</g>{/if}
  </g>{/if}
  <g transform="translate(160 99)">{@render steam(p,.60+.35*out)}</g>
{/if}
