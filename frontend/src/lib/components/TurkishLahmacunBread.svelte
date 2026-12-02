<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, bowl, sieve, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { roller, dough } from './PierogiDough.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { flatbread, ball, veg, beef, garnishBit, bakingTray, mealDust, rounds, garnishSites } from './TurkishLahmacunFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const quarters=[0,1,2,3], boundaries=[-75,-37,0,37,75], flecks=sites(11);
  const logShape='M-73 1Q-75 -14 -63 -17Q-44 -20 -6 -18Q28 -20 56 -17Q72 -17 74 -4Q77 9 66 13Q36 17 -1 16Q-36 18 -63 14Q-72 13 -73 1Z';
  const ballX=(i:number)=>76+56*i;
  const front=[[-42,-17],[42,-17],[-43,16],[43,16]];
</script>

{#snippet breads(baked:number)}
  {#each rounds as xy (xy)}<g transform="translate({xy[0]} {xy[1]}) scale(.94)">{@render flatbread(1,baked)}</g>{/each}
{/snippet}
{#snippet topping(scale:number)}
  {#if scale>0}<g transform="scale({scale})">{@render beef()}{#each flecks as d (d.i)}<g transform="translate({43*d.x} {10*d.y})">{@render veg(d.i%4,d.i)}</g>{/each}</g>{/if}
{/snippet}
{#if step===8}
  {@const pass=part(p,.07,.87)}
  {@const away=ease(p,.85,.98)}
  {@const x=60+Math.min(190,225*pass)}
  {@render bakingTray(pass)}
  {#if away<1}
    <g transform="translate({x} {49-17*away+2*Math.sin(pass*42)}) rotate({-4+4*Math.sin(pass*46)}) scale(.44)" opacity={1-away}>
      {@render sieve()}<ellipse rx={45*Math.sqrt(1-pass)} ry={7*(1-pass)} fill="#eac272" stroke="#ba974e"/>
    </g>
    {#each mealDust as d (d.i)}
      {@const land=(d.x-60)/225}
      {@const fall=part(pass,Math.max(0,land-.085),land+.02)}
      {#if fall>0 && fall<1}<ellipse cx={mix(x,d.x,fall)} cy={mix(63,d.y,fall*fall)} rx="1.1" ry="1.35" fill="#d9b35f" stroke="#a69562" stroke-width=".45"/>{/if}
    {/each}
  {/if}
{:else if step===19}
  {@const knead=part(p,.015,.25)}
  {@const smooth=ease(p,.19,.32)}
  {@const time=3*part(p,.33,.68)}
  {@render board()}
  {#if smooth<1}<g transform="translate(160 128) scale({1+.49*smooth} {1-.30*smooth})" opacity={1-smooth}>{@render dough(.13,Math.max(0,Math.sin(knead*4*Math.PI)),Math.max(0,-Math.sin(knead*4*Math.PI)))}</g>{/if}
  <defs><g id="{id}-log"><path d={logShape} fill="#edd9b2" stroke="#ae916c"/><path d="M-61 -7q12 -10 42 -6M22 11l14 -1" stroke="#fff0cb" fill="none"/></g></defs>
  {#each quarters as j (j)}
    {@const cut=ease(time,Math.min(j,2)+.55,Math.min(j,2)+.89)}
    {@const shape=ease(p,.68+.045*j,.81+.045*j)}
    {@const mid=(boundaries[j]+boundaries[j+1])/2}
    {@const x=mix(160+mid+(j-1.5)*7.5*cut,ballX(j),shape)}
    <g transform="translate({x} {128-8*Math.sin(shape*Math.PI)}) rotate({13*Math.sin(shape*Math.PI)})" opacity={smooth}>
      {#if shape<1}<clipPath id="{id}-quarter{j}"><rect x={boundaries[j]} y="-23" width={boundaries[j+1]-boundaries[j]} height="46"/></clipPath>
        <g transform="translate({-mid} 0) scale({1-.10*shape} 1)" opacity={1-shape}><use href="#{id}-log" clip-path="url(#{id}-quarter{j})"/>
          {#if j>0}<path d="M{boundaries[j]} -17v32" stroke="#b79770" stroke-width="1.2" opacity={ease(time,j-1+.55,j-1+.80)}/>{/if}
        </g>
      {/if}
      {#if shape>0}<g opacity={shape}>{@render ball()}</g>{/if}
    </g>
  {/each}
  {#if time>0 && time<3}
    {@const k=Math.floor(time)}
    {@const f=time-k}
    <ChefKnife transform="translate({160+mix(boundaries[1+k],boundaries[Math.min(3,k+2)],ease(f,.81,1))} {96+49*(part(f,.08,.55)-ease(f,.62,.81))}) rotate(-103) scale(.66) translate(48 22)"/>
  {/if}
{:else if step===20}
  {@const setup=ease(p,0,.085)}
  {@const time=4*part(p,.085,.89)}
  {@const show=ease(p,.89,.99)}
  <g transform="translate(0 {18*setup})" opacity={1-show}>{@render board()}</g>
  <g transform="translate(160 {mix(116,76,setup)+40*show}) scale({.72+.28*show}) translate(-160 -116)" opacity={setup}>{@render bakingTray()}</g>
  {#each quarters as i (i)}
    {@const f=part(time-i)}
    {@const move=ease(f,.005,.14)}
    {@const flat=ease(f,.15,.57)}
    {@const transfer=ease(f,.65,.95)}
    {@const trayScale=.72+.28*show}
    {@const x=mix(mix(ballX(i),156,move),160+(rounds[i][0]-160)*trayScale,transfer)}
    {@const y=mix(mix(128+36*setup,132,move),76+40*show+(rounds[i][1]-116)*trayScale,transfer)-19*Math.sin(transfer*Math.PI)}
    {#if f>.58 && f<1}<g transform="translate({x+25*(1-ease(f,.58,.67))+21*ease(f,.91,1)} {y+3}) rotate(6) scale(.64)" opacity={ease(f,.58,.65)-ease(f,.91,1)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y})">
      {#if flat<1}<g transform="scale({1+.84*flat} {1-.48*flat})" opacity={1-flat}>{@render ball()}</g>{/if}
      {#if flat>0}<g transform="scale({mix(.36+.63*flat,.94*trayScale,transfer)} {mix(.6+.4*flat,.94*trayScale,transfer)})" opacity={flat}>{@render flatbread(0)}</g>{/if}
    </g>
    {#if f>.09 && f<.65}
      {@const press=ease(f,.09,.16)-ease(f,.56,.65)}
      <g transform="translate({x+9*(1-press)} {y-21*(1-press)-4-9*Math.cos(part(f,.14,.56)*4*Math.PI)}) rotate(-7) scale(.60)" opacity={press}>{@render roller()}</g>
    {/if}
  {/each}
{:else if step===21}
  {@const time=4*part(p,.03,.95)}
  {@render bakingTray()}
  <g transform="translate(67 45) scale(.53 .51)">{@render bowl()}{@render topping(Math.sqrt(Math.max(0,1-time/4)))}</g>
  {#each rounds as xy,i (xy)}
    {@const f=part(time-i)}
    {@const carry=ease(f,.08,.31)}
    {@const dollop=ease(f,.31,.39)}
    {@const spread=ease(f,.38,.84)}
    {@const lift=ease(f,.84,.98)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.94)">{@render flatbread(.09*dollop+.91*spread)}</g>
    {#if time>=i && time<i+1}
      <g transform="translate({mix(67,xy[0],carry)+34*spread*Math.sin(spread*3*Math.PI)} {mix(44,xy[1]-1,carry)-17*Math.sin(Math.PI*carry)+9*spread*Math.cos(spread*3*Math.PI)-24*lift}) rotate({9+16*spread}) scale(.60)" opacity={1-lift}>
        {@render spoon()}<g transform="scale(.24 .43)">{@render topping(ease(f,.01,.095)*(1-dollop))}</g>
      </g>
    {/if}
  {/each}
{:else if step===22}
  {@const inside=ease(p,.035,.23)-ease(p,.66,.80)}
  {@const closed=ease(p,.225,.33)-ease(p,.56,.66)}
  {@const baked=ease(p,.30,.64)}
  {@const oven=ease(p,0,.06)-ease(p,.76,.83)}
  {@const cx=160}
  {@const cy=mix(116,115,inside)+30*oven*(1-inside)}
  {#snippet loaded()}
    <g transform="translate({cx} {cy}) scale({mix(1,.70,inside)} {mix(1,.39,inside)}) translate(-160 -116)">{@render bakingTray()}{@render breads(baked)}</g>
  {/snippet}
  <g opacity={oven}><KitchenOven setting="240°C" timing="10–15 min" heat={1} door={1-closed}>{#if inside===1}{@render loaded()}{/if}</KitchenOven></g>
  {#if inside<1}{@render loaded()}{/if}
  {#if p>.80}<g transform="translate(209 137) scale(.93) translate(-171 -134)">{@render thermometer(.67+.33*part(p,.805,.98),'71°C')}</g>{/if}
{:else if step===23}
  {@render bakingTray()}{@render breads(1)}
  {#each [0,1] as kind (kind)}
    {@const t=part(p,.025+.39*kind,.57+.40*kind)}
    {@const sx=kind?237:78}
    {@const tilt=ease(t,.06,.24)}
    {@const away=ease(t,.83,1)}
    {#if away<1}<g transform="translate({sx+(kind?32:-32)*away} {45-20*away}) rotate({(kind?-1:1)*19*tilt}) scale(.56 .56)" opacity={1-away}>{@render plate()}</g>{/if}
  {/each}
  {#each rounds as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]-13}) scale(.5)">{@render steam(p,.48)}</g>
    {#each garnishSites as d (d.i)}
      {@const onion=d.i%3===0}
      {@const t=part(p,.025+.39*Number(onion),.57+.40*Number(onion))}
      {@const fall=ease(t,.12+.12*i+.019*d.i,.34+.12*i+.019*d.i)}
      {@const sx=(onion?237:78)+21*d.x+(i-1.5)*3}
      {@const sy=44+5*d.y+.9*i}
      <g transform="translate({mix(sx,xy[0]+32.9*d.x,fall)} {mix(sy,xy[1]+10.34*d.y,fall*fall)-10*Math.sin(fall*Math.PI)}) rotate({d.angle*(.3+.7*fall)}) scale(.94)">{@render garnishBit(d.i)}</g>
    {/each}
  {/each}
{:else if step===24}
  {@const squeeze=4*part(p,.015,.58)}
  {@const set=ease(p,.57,.67)}
  {@const serving=4*part(p,.67,.965)}
  {@const leave=ease(p,.965,1)}
  <g transform="translate({160-64*set} {116-48*set-14*leave}) scale({1-.36*set}) translate(-160 -116)" opacity={1-leave}>{@render bakingTray()}</g>
  {#if set>0}<g transform="translate(181 {144-7*set}) scale(1.75 2.37)" opacity={set}>{@render plate()}</g>{/if}
  {#each rounds as xy,i (xy)}
    {@const f=part(serving-i)}
    {@const pick=ease(f,.17,.80)}
    {@const zoom=mix(1-.36*set,.92,pick)}
    {@const x=mix(160-64*set+(xy[0]-160)*(1-.36*set),181+front[i][0],pick)}
    {@const y=mix(116-48*set+(xy[1]-116)*(1-.36*set),137+front[i][1],pick)-22*Math.sin(Math.PI*pick)}
    {#if f>0 && f<1}<g transform="translate({x+17*(1-ease(f,0,.16))+24*ease(f,.82,1)} {y+3}) scale(.62)" opacity={ease(f,0,.13)-ease(f,.84,1)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) scale({.94*zoom})">{@render flatbread(1,1,1,ease(squeeze-i,.40,.73))}<g transform="translate(0 -14) scale(.65)">{@render steam(p,.42)}</g></g>
  {/each}
  {#if squeeze<4}
    {@const i=Math.min(3,Math.floor(squeeze))}
    {@const f=squeeze-i}
    {@const next=rounds[Math.min(3,i+1)]}
    {@const move=i<3?ease(f,.78,1):0}
    {@render lemonSqueeze(i<3?Math.min(.78,f):f,mix(rounds[i][0],next[0],move),mix(rounds[i][1],next[1],move)-50-10*Math.sin(move*Math.PI),rounds[i][1],.71)}
  {/if}
{/if}
