<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bubbles, cupPour, stream } from './OssobucoFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { fried, paste, water } from './MeeGorengMamakFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bits=sites(28), dish={x:121,y:76,r:67,s:.80};
  function levelPath(level:number,angle=0){
    const slope=-Math.tan(angle*Math.PI/180), h=32-level*75;
    return `M-40 ${h-40*slope}L32 ${h+32*slope}V210H-40Z`;
  }
</script>

{#snippet oil(amount:number)}
  <g transform="translate(146 120) scale({amount})"><ellipse rx="86" ry="25" fill="#b39850" stroke="#d6b465" stroke-width="1.5"/><path d="M-71 -4q14 -8 34 -9m52 29q25 1 43 -7" fill="none" stroke="#f2d284" stroke-width="2"/></g>
{/snippet}
{#snippet appliance(run:number)}
  <g clip-path="url(#{id}-motor)" transform="translate(-158 -99)"><Blender step={8} progress={run>.01?.5:0}/></g>
{/snippet}
{#snippet lid(open:number)}
  <g transform="translate({-88*(1-open)} {117*(1-open)-33*Math.sin(open*Math.PI)})"><g transform="translate(-158 -99)" clip-path="url(#{id}-lid)"><Blender step={8} progress={1}/></g></g>
{/snippet}
<defs><clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46"/></clipPath><clipPath id="{id}-lid"><rect x="115" y="35" width="78" height="22"/></clipPath><clipPath id="{id}-inside"><path d="M-37 -42L27 -42 21 31Q5 37 -17 32L-27 -31Z"/></clipPath></defs>

{#if step===1}
  {@const load=part(p,.19,.57)}
  {@const cook=part(p,.54,.97)}
  {@const theta=cook*Math.PI*2}
  {@render burner(146,169,.60)}<Skillet/>{@render oil(ease(p,.02,.17))}
  {#if p<.21}{@render oilBottle(.31*part(p,0,.21))}{/if}
  {#if p>.14 && load<1}<g transform={tipped(load,dish)} opacity={ease(p,.14,.19)-ease(load,.81,1)}>{@render plate()}</g>{/if}
  {#each bits as b (b.i)}
    {@const angle=theta*.45*Math.sin(Math.PI*cook)}
    {@const tx=146+77*(b.x*Math.cos(angle)-b.y*Math.sin(angle))}
    {@const ty=120+19*(b.y*Math.cos(angle)+b.x*Math.sin(angle))}
    {@const s=transfer(load,dish,b.x*53,b.y*12,tx,ty,b.i)}
    <g opacity={ease(p,.14,.19)} transform="translate({s.x} {s.y}) rotate({s.turn+b.angle}) scale({mix(.78,1,s.fall)})">{@render fried(b.i,cook)}</g>
  {/each}
  {@render bubbles(p,146,120,77,19,ease(p,.35,.60)*.75)}
  {#if cook>0 && cook<1}<g opacity={ease(cook,0,.12)-ease(cook,.88,1)}><WoodenSpoon x={146+42*Math.sin(theta)} y={121-9*Math.cos(theta)} angle={26+17*Math.sin(theta)}/></g>{/if}
  <g transform="translate(144 96)">{@render steam(p,.58*cook)}</g>
{:else if step===2}
  {@const reframe=ease(p,0,.16)}
  {@const panX=mix(146,83,reframe)}
  {@const panY=mix(120,130,reframe)}
  {@const k=mix(1,.70,reframe)}
  {@const time=3*part(p,.15,.96)}
  {@const stroke=Math.min(2,Math.floor(time))}
  {@const f=time-stroke}
  {@const reach=ease(f,.22,.59)-ease(f,.80,.99)}
  {@const up=ease(f,.19,.35)-ease(f,.85,.99)}
  {@const sx=mix(83,233,reach)}
  {@const sy=mix(130,53,up)-9*Math.sin(reach*Math.PI)}
  <g transform="translate({panX} {panY}) scale({k}) translate(-146 -120)">{@render burner(146,169,.6*(1-reframe))}<Skillet/>{@render oil(1)}</g>
  <g transform="translate(233 104) scale(.93)" opacity={reframe}>{@render appliance(0)}{@render jug(0,0,0)}{@render lid(0)}</g>
  {#if p>.11}<g transform="translate({sx} {sy}) scale(.82) rotate({16+27*(ease(f,.57,.67)-ease(f,.77,.85))})" opacity={ease(p,.11,.15)-ease(p,.96,1)}>{@render slotted()}</g>{/if}
  {#each bits as b (b.i)}
    {@const batch=Math.min(2,Math.floor(b.i/10))}
    {@const local=time-batch}
    {@const gather=ease(local,.015,.19)}
    {@const carry=ease(local,.22,.59)}
    {@const hoist=ease(local,.19,.35)}
    {@const fall=part(local,.625+(b.i%3)*.016,.78+(b.i%3)*.016)}
    {@const cx=mix(panX+77*k*b.x,83+13*b.x,gather)+150*carry}
    {@const cy=mix(panY+19*k*b.y,129+4*b.y,gather)-77*hoist-9*Math.sin(carry*Math.PI)}
    <g transform="translate({mix(cx,233+14*b.x,fall)} {mix(cy,125+9*b.y-batch*4,fall*fall)}) rotate({b.angle+25*carry}) scale({mix(k,.60,Math.max(fall,.3*gather))})">{@render fried(b.i,1)}</g>
  {/each}
  {#if f>.23 && f<.42}{#each [-6,3] as dx,i (dx)}{@const d=part(f,.23+.03*i,.37+.03*i)}<ellipse cx={sx+dx-6*d} cy={mix(sy+5,130,d*d)} rx="1.7" ry="3" fill="#c79a48" stroke="none" opacity={Math.sin(Math.PI*d)}/>{/each}{/if}
{:else if step===3}
  {@const camera=ease(p,0,.13)}
  {@const cx=mix(233,154,camera)}
  {@const cy=mix(104,102,camera)}
  {@const size=mix(.93,1.08,camera)}
  {@const add=part(p,.14,.33)}
  {@const waterT=part(p,.30,.56)}
  {@const wet=ease(waterT,.25,.78)}
  {@const close=ease(p,.54,.65)}
  {@const spin=part(p,.65,.95)}
  {@const run=ease(p,.645,.68)-ease(p,.93,.97)}
  {@const smooth=ease(spin,.03,.95)}
  {#if camera<1}<g opacity={1-camera} transform="translate(83 130) scale(.70) translate(-146 -120)">{@render burner(146,169,0)}<Skillet/>{@render oil(1)}</g>{/if}
  <g transform="translate({cx} {cy}) scale({size})">{@render appliance(run)}
    <g transform="translate({.97*run*Math.sin(spin*70)} 0)">{@render jug(0,0,0)}
      <g clip-path="url(#{id}-inside)">
        {#if wet>0}<path d={levelPath(.64*wet)} fill={water} stroke="none" opacity=".8"/>{/if}
        {#each bits as b (b.i)}{@const batch=Math.min(2,Math.floor(b.i/10))}
          {#if smooth<1}<g transform="translate({15*b.x*Math.cos(spin*23)+4*run*Math.sin(b.i+spin*20)} {22.6+9.7*b.y-batch*4.3-15*wet*(1+b.y)-3*run*Math.sin(b.i+spin*28)}) rotate({b.angle+25+spin*183}) scale({.645*(1-smooth)})">{@render fried(b.i,1)}</g>{/if}
        {/each}
        {#if add>=.70 && smooth<1}<g transform="translate({-3+7*run*Math.sin(spin*22)} {14-9*wet}) scale({.37*(1-smooth)} {.42*(1-smooth)})"><path d="M-17 1q-2 -10 8 -11q8 -6 15 -2q11 0 11 11q-5 8 -18 7q-12 1 -16 -5Z" fill="#67432e" stroke="#493325"/></g>{/if}
        {#if smooth>0}<path d={levelPath(.64)} fill="#ba5033" opacity={smooth} stroke="none"/>
          <path d="M-26 -16q10 -4 23 0t27 -1m-39 9q13 5 26 -.3" stroke="#dc8860" fill="none" stroke-width="1.8" transform="translate({2*run*Math.sin(spin*38)} 0)" opacity={smooth}/>{/if}
      </g>
      {@render lid(close)}
    </g>
  </g>
  {#if p>.10 && p<.35}
    {@const drop=part(add,.39,.70)}
    {@const tilt=ease(add,.1,.39)}
    <g transform="translate(156 49) rotate({18-36*tilt}) scale(.68)" opacity={ease(p,.10,.14)-ease(add,.71,1)}>{@render spoon()}</g>
    {#if add<.70}<g transform="translate({156-5*tilt} {mix(48,117,drop*drop)}) scale(.40 .45)" opacity={ease(p,.10,.14)}><path d="M-17 1q-2 -10 8 -11q8 -6 15 -2q11 0 11 11q-5 8 -18 7q-12 1 -16 -5Z" fill="#67432e" stroke="#493325"/></g>{/if}
  {/if}
  {#if p>=.33 && p<.60}<g opacity={ease(p,.33,.35)-ease(p,.56,.60)}>{@render cupPour(waterT,164,45,158,121-47*wet,water,1,.65)}</g>{/if}
{:else if step===4}
  {@const pour=ease(p,.22,.46)}
  {@const approach=ease(p,.04,.22)-ease(p,.48,.60)}
  {@const tilt=-35*ease(p,.04,.22)-45*pour+80*ease(p,.48,.60)}
  {@const lipX=mix(209,160,approach)}
  {@const lipY=mix(29,75,approach)}
  {@const cook=ease(p,.47,.94)}
  {@const turn=part(p,.45,.95)*Math.PI*4}
  {@render burner(146,169,.34)}<Skillet/>{@render oil(1)}
  {#if pour>0}<g transform="translate({mix(161,146,pour)} 120) scale({pour*(4.44-.49*cook)} {pour*(1.9-.3*cook)})">{@render paste(cook)}</g>
    <g opacity={cook} stroke="#f0b059" stroke-width="3.3" fill="none"><path d="M65 118q6 -9 23 -10m-13 22q16 8 38 8m64 -2q25 -1 36 -9m-29 -22 15 3"/></g>
  {/if}
  {#if p<.60}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale(.73) translate(40 45)" opacity={1-ease(p,.51,.60)}>
    {@render jug(0,0,0)}
    {#if pour<1}
      {@const slope=-Math.tan(tilt*Math.PI/180)}
      <g clip-path="url(#{id}-inside)"><path d={pour===0?levelPath(.64,tilt):`M-40 ${-42-3*slope}L32 ${-42+69*slope}V400H-40Z`} fill="#ba5033" stroke="none"/></g>
    {/if}
  </g>{/if}
  {@render stream(lipX,lipY,161,119,'#bc5637',8,ease(p,.22,.245)-ease(p,.435,.46))}
  {#if p>.42 && p<.98}<g opacity={ease(p,.42,.49)-ease(p,.94,.98)}><WoodenSpoon x={145+47*Math.sin(turn)} y={120+9*Math.cos(turn)} angle={24+15*Math.sin(turn)}/></g>{/if}
  <g transform="translate(150 92)">{@render steam(p,cook*.62)}</g>
{/if}
