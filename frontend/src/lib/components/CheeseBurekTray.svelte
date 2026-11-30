<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Flammkuchen from './Flammkuchen.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Shaping, { counter } from './CheeseBurekShaping.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { ring, cutFace, tin, cream, foil } from './CheeseBurekFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centers=[107,213];
  const straight=[-36,-12,12,36];
  const paths=[[70,74],[248,74],[64,92],[252,92],[59,111],[258,111],[55,130],[262,130],[49,149],[268,149]];
  const passes=paths.slice(1);
  const drops=Array.from({length:28},(_,i)=>({i,at:i/36}));
  const stages=[8,9,10,11,12,13,14];
  const cy=110;
  function oilPath(t:number) {
    return {x:73+t*172,y:110+18*Math.sin(t*5*Math.PI)};
  }
  const oilTrail=Array.from({length:81},(_,i)=>{const a=oilPath(i/80);return `${i?'L':'M'}${a.x} ${a.y}`}).join(' ');
</script>

{#snippet greased(t:number)}
  {@const run=t*passes.length}
  {@render tin()}
  <clipPath id="{id}-well"><path d="M60 64 H256 L278 156 H44Z" /></clipPath>
  <g clip-path="url(#{id}-well)" fill="none" opacity=".55" stroke-linecap="round">
    {#each passes as to,i (i)}
      {@const f=part(run-i)}
      {#if f>0}
        {@const line=`M${paths[i]} L${mix(paths[i][0],to[0],f)} ${mix(paths[i][1],to[1],f)}`}
        <path d={line} stroke="#e7cf89" stroke-width="18" />
        <path d={line} stroke="#fff0c1" transform="translate(0 -3)" stroke-width="1.7" />
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet first()}
  <g transform="translate({centers[0]} {cy})">{@render ring(1)}</g>
{/snippet}

{#snippet portions(cut:number,baked:number,shine:number,removed=false)}
  {@const front=260-207*cut}
  {@const gap=3.8*ease(cut,.015,.11)}
  <defs>
    <g id="{id}-tube">{@render ring(1,baked,shine)}</g>
    <clipPath id="{id}-upper"><rect x="-52" y="-53" width="104" height="53" /></clipPath>
    {#each [0,1] as half (half)}<clipPath id="{id}-bottom{half}"><rect x={half?0:-52} y="0" width="52" height="54" /></clipPath>{/each}
    <clipPath id="{id}-unsevered"><rect x="0" y="0" width={front} height="200" /></clipPath>
    <clipPath id="{id}-severed"><rect x={front} y="0" width={320-front} height="200" /></clipPath>
  </defs>
  {#if cut<1}<g clip-path="url(#{id}-unsevered)">
    {#each centers as x (x)}<use href="#{id}-tube" transform="translate({x} {cy})" />{/each}
  </g>{/if}
  {#if cut>0}<g clip-path="url(#{id}-severed)">
    {#each centers as x,h (x)}
      <g transform="translate({x} {cy-gap})"><use href="#{id}-tube" clip-path="url(#{id}-upper)" /></g>
      {#each [0,1] as half (half)}
        {#if !(removed && h===0 && half===0)}
          <g transform="translate({x} {cy+gap})">
            <use href="#{id}-tube" clip-path="url(#{id}-bottom{half})" />
            {#each straight.slice(half*2,half*2+2) as dx (dx)}<g transform="translate({dx} 0)">{@render cutFace(baked)}</g>{/each}
          </g>
        {/if}
      {/each}
    {/each}
  </g>{/if}
{/snippet}

{#snippet rackTray(inside:number,gold:number)}
  <g transform="translate(160 {mix(152,110,inside)}) scale({mix(.86,.66,inside)} {mix(.6,.28,inside)}) translate(-160 -116)">
    {@render greased(1)}{@render portions(1,gold,1)}
  </g>
{/snippet}

{#if step===15}
  {@const paint=part(p,.19,.88)}
  {@const k=Math.min(passes.length-1,Math.floor(paint*passes.length))}
  {@const f=paint*passes.length-k}
  {@const go=ease(p,.02,.19)}
  {@render greased(paint)}
  <g transform="translate(31 65) scale(.38)">{@render bowl()}<ellipse rx="63" ry="13" fill="#dbbf63" stroke="#b0984e" /></g>
  <g transform="translate({mix(31,mix(paths[k][0],passes[k][0],f),go)} {mix(65,mix(paths[k][1],passes[k][1],f),go)-9*Math.sin(Math.PI*go)-32*ease(p,.88,1)}) rotate(18) scale(.78) translate(0 -5)" opacity={1-ease(p,.92,1)}>{@render brushHead()}</g>
{:else if step===16}
  {@const place=ease(p,.07,.87)}
  {@const bend=ease(p,.2,.9)}
  {@render greased(1)}
  <g transform="translate({mix(158,centers[0],place)} {mix(74,cy,place)}) scale({mix(.78,1,bend)} {mix(35/46,1,bend)})">{@render ring(bend)}</g>
{:else if step===17}
  {@const clock=7*part(p,.015,.69)}
  {@const k=Math.min(6,Math.floor(clock))}
  {@const pan=ease(p,.69,.89)}
  {@const size=mix(.45,1,pan)}
  {@const place=ease(p,.71,.96)}
  <g transform="translate({mix(252,160,pan)} {mix(141,110,pan)}) scale({size}) translate(-160 -110)">{@render greased(1)}{@render first()}</g>
  {#if pan<1}<g transform="translate(101 77) scale(.6) translate(-158 -114)" opacity={1-pan}>
    {#if clock<7}<Shaping id="{id}-second" step={stages[k]} progress={clock-k} second={true}/>{:else}
      {@render counter()}
    {/if}
  </g>{/if}
  {#if clock>=7}
    {@const bend=ease(p,.77,.97)}
    <g transform="translate({mix(101,centers[1],place)} {mix(77,cy,place)-20*Math.sin(place*Math.PI)}) scale({mix(.6,1,place)*mix(.78,1,bend)} {mix(.6,1,place)*mix(35/46,1,bend)})">{@render ring(bend)}</g>
  {/if}
{:else if step===18}
  <Flammkuchen step={6} progress={p} />
{:else if step===19}
  {@const pour=part(p,.18,.84)}
  {@const a=oilPath(pour)}
  {@const bottleTime=p<.18?mix(0,.085,part(p,0,.18)):p<=.84?mix(.085,.18,pour):mix(.18,.217,part(p,.84,.93))}
  {@render greased(1)}{@render portions(0,0,0)}
  <mask id="{id}-oilmask">
    <g style="filter:brightness(0) invert(1)">{#each centers as x (x)}<g transform="translate({x} {cy})">{@render ring(1)}</g>{/each}</g>
  </mask>
  {#if pour>0}<g mask="url(#{id}-oilmask)" fill="none"><path d={oilTrail} pathLength="1" stroke-dasharray="{pour} 2" stroke="#d7ac4e" stroke-width="3.8" /><path d={oilTrail} pathLength="1" stroke-dasharray="{pour} 2" stroke="#fff3b7" stroke-width="1.55" /></g>{/if}
  <g transform="translate({a.x} {a.y-6*ease(p,.93,1)}) scale(.76) translate(-159 -120)" opacity={1-ease(p,.93,1)}>{@render oilBottle(bottleTime)}</g>
{:else if step===20}
  {@const cut=part(p,.2,.80)}
  {@const enter=ease(p,.03,.20)}
  {@const lift=ease(p,.80,.98)}
  {@render greased(1)}{@render portions(cut,0,1)}
  <g opacity={1-lift}><ChefKnife transform="translate({260-207*cut} {cy-31*(1-enter)-39*lift}) rotate(-52) scale(.62) translate(48 22)" /></g>
{:else if step===21}
  {@const inside=ease(p,.035,.28)}
  {@const closed=ease(p,.29,.41)}
  {@const gold=ease(p,.415,.94)}
  <KitchenOven heat={1} door={1-closed} setting="250°C" timing="20–30 min">{@render rackTray(inside,gold)}</KitchenOven>
{:else if step===22}
  {@const door=ease(p,.015,.18)}
  {@const pull=ease(p,.18,.48)}
  {@const sprinkle=part(p,.54,.90)}
  <g opacity={1-ease(p,.27,.48)}><KitchenOven heat={1} {door} setting="250°C">
    {#if door<1}{@render rackTray(1,1)}{/if}
  </KitchenOven></g>
  {#if door===1}<g transform="translate(160 {mix(110,116,pull)}) scale({mix(.66,1,pull)} {mix(.28,1,pull)}) translate(-160 -116)">
    {@render greased(1)}{@render portions(1,1,1)}
    <g transform="translate(153 71)" opacity={pull}>{@render steam(p,.62)}</g>
  </g>{/if}
  {#if p>.48}
    {@const sweep=part(sprinkle,0,.77)}
    <g transform="translate({82+153*sweep} {66+6*Math.sin(sweep*4*Math.PI)-16*(1-ease(p,.48,.54))-21*ease(p,.85,.98)}) rotate({-27+6*Math.sin(sweep*4*Math.PI)}) scale(.8)" opacity={ease(p,.48,.54)-ease(p,.87,.99)}>
      {@render spoon()}<ellipse cx="-2" rx={11*(1-sweep)} ry={4*(1-sweep)} fill="#add8df" stroke="none" />
    </g>
    {#each drops as d (d.i)}
      {@const f=part(sprinkle,d.at,d.at+.18)}
      {@const x=82+153*d.at/.77}
      {@const y=66+6*Math.sin(d.at/.77*4*Math.PI)}
      {#if f>0 && f<1}<path d="M0 -3 q4 4 1 5 q-3 1 -2 -1Z" transform="translate({x+(d.i%3-1)*3*f} {mix(y,94+d.i*7%40,f*f)})" stroke="#79a9b5" fill="#c4e6ec" stroke-width=".8" />{/if}
    {/each}
  {/if}
{:else if step===23}
  {@const cover=ease(p,.07,.74)}
  {@const settle=ease(p,.67,.9)}
  {@render greased(1)}{@render portions(1,1,1)}
  <g transform="translate({mix(90,160,cover)} {mix(32,110,cover)}) rotate({-5*(1-cover)}) scale({mix(.49,1,cover)} {mix(.28,.92,cover)+.08*settle}) translate(-160 -110)">{@render foil()}</g>
{:else if step===24}
  {@const uncover=ease(p,.015,.19)}
  {@const load=ease(p,.2,.34)}
  {@const travel=ease(p,.34,.79)}
  {@const slide=ease(p,.78,.96)}
  {@const sourceX=72+.46*(centers[0]-24-160)}
  {@const sourceY=69+.46*(cy+3.8+17-116)}
  {@const px=mix(sourceX,167,travel)}
  {@const py=mix(sourceY,133,travel)-32*Math.sin(travel*Math.PI)}
  {@const scale=mix(.46,1.64,travel)}
  <g transform="translate(72 69) scale(.46) translate(-160 -116)">{@render greased(1)}{@render portions(1,1,1,p>=.34)}
    {#if uncover<1}<g transform="translate({mix(160,280,uncover)} {mix(110,2,uncover)}) rotate({-8*uncover}) scale({1-.52*uncover} {1-.62*uncover}) translate(-160 -110)" opacity={1-ease(uncover,.65,1)}>{@render foil()}</g>{/if}
  </g>
  <g transform="translate(182 140) scale(1.58 1.7)">{@render plate()}</g>
  <g transform="translate(249 113) scale(.46)">{@render bowl()}<ellipse rx="62" ry="12" fill="#fffaeb" stroke="#bdb19a" /><g transform="translate(0 -4) scale(2 .82)">{@render cream()}</g></g>
  {#if p>.18 && slide<1}<g transform="translate({px+9+27*(1-load)+45*slide} {py+8+11*(1-load)-22*slide}) rotate(-13) scale({mix(.49,1.12,travel)})" opacity={ease(p,.18,.25)*(1-slide)}>{@render spatula()}</g>{/if}
  {#if p>=.34}
    <g transform="translate({px} {py}) rotate({-37*travel}) scale({scale}) translate(24 -17)">
      <use href="#{id}-tube" clip-path="url(#{id}-bottom0)" />
      {#each [-36,-12] as x (x)}<g transform="translate({x} 0)">{@render cutFace(1)}</g>{/each}
    </g>
  {/if}
{/if}
