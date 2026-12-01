<svelte:options namespace="svg" />
<script lang="ts">
  import { casserole, soup, bread, onion, cheese, dressed, seats, shreds, soupColor } from './RibollitaFood.svelte';
  import { ease, part, mix, bowl } from './ZucchiniKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Leftovers from './BreadOmeletteLeftovers.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const startX=[74,129,184,239];
  const ringX=[-15,0,16];
  const bowls=[[52,119],[153,119],[105,160],[226,160]];
  const pourOrder=[0,1,3,2];
  const sy=.54;
  const deg=Math.PI/180;
  function seatPoint(i:number,x:number,y:number){
    const [dx,dy,a]=seats[i];
    return [160+dx+x*Math.cos(a*deg)-sy*y*Math.sin(a*deg),98+dy+x*Math.sin(a*deg)+sy*y*Math.cos(a*deg)];
  }
  function drizzleAt(i:number,d:number){
    const u=d<.5?d*2:d*2-1;
    return seatPoint(i,-24+48*d,(d<.5?-16:16)*u*(1-u));
  }
</script>

{#snippet base()}
  {@render casserole()}<g transform="translate(160 98)">{@render soup(true)}</g>
{/snippet}
{#snippet placeBread()}
  {@const time=4*part(p,.07,.94)}
  {@const leave=ease(p,.88,1)}
  {@render base()}
  <g transform="translate(160 {47-12*leave}) scale(1.14 .49) translate(-160 -112)" opacity={1-leave}>{@render tray()}</g>
  {#each seats as xy,i (xy)}
    {@const f=part(time-i)}
    {@const grip=ease(f,.01,.17)-ease(f,.77,.96)}
    {@const travel=ease(f,.16,.76)}
    {@const x=mix(startX[i],160+xy[0],travel)}
    {@const y=mix(46+(i%2?1:-1),98+xy[1],travel)-25*Math.sin(Math.PI*travel)}
    {#if grip>0}<g transform="translate({x+(i<2?1:-1)*(5+18*(1-grip))} {y+3}) scale({i<2?.71:-.71} .71) rotate(18)" opacity={grip}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({mix(i%2?-4:4,xy[2],travel)}) scale({mix(.78,1,travel)} {mix(.79,sy,travel)})">{@render bread()}</g>
  {/each}
{/snippet}
{#snippet layer(i:number,onions:boolean,sheen:number)}
  {@const xy=seats[i]}
  <g transform="translate({160+xy[0]} {98+xy[1]}) rotate({xy[2]}) scale(1 {sy})">
    {@render bread()}
    {#if onions}{#each ringX as dx,j (dx)}<g transform="translate({dx} {j===1?4:-4})">{@render onion(j)}</g>{/each}{/if}
    {#if sheen>0}<path d="M-24 0q11 -8 24 0t24 0" pathLength="1" stroke-dasharray="{sheen} 2" fill="none" stroke="#efc15a" stroke-width="2.5"/>{/if}
  </g>
{/snippet}
{#snippet scatter(parmesan:boolean)}
  {@const time=4*part(p,.07,.94)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const travel=ease(f,.79,1)}
  {@const approach=ease(p,0,.07)}
  {@const leave=ease(p,.94,1)}
  {@const tx=160+mix(seats[n][0],seats[Math.min(3,n+1)][0],travel)-34*(1-approach)+22*leave}
  {@const ty=63+mix(seats[n][1],seats[Math.min(3,n+1)][1],travel)-9*(1-approach)-8*leave}
  {@const tilt=.62*(ease(f,.01,.17)-ease(f,.73,.92))}
  {@render base()}
  {#each seats as xy,i (xy)}{@render layer(i,parmesan,parmesan?1:0)}{/each}
  {#if leave<1}<g transform="translate({tx} {ty}) rotate({tilt*180/Math.PI}) scale(.50) translate(-66 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each seats as xy,i (xy)}
    {@const bits=parmesan?shreds.length:ringX.length}
    {#each (parmesan?shreds:ringX) as _,j (j)}
      {@const at=.16+.40*j/bits}
      {@const slide=ease(time,i+at-.15,i+at)}
      {@const fall=part(time,i+at,i+at+.22)}
      {@const v=shreds[j]}
      {@const dx=(-32+25*(parmesan?v.x:(j-1)*.52+i*.06))*(1-slide)}
      {@const dy=(parmesan?4*v.y:(i-1.5)*1.6)*(1-slide)}
      {@const dest=seatPoint(i,parmesan?24*v.x:ringX[j],parmesan?9*v.y:j===1?4:-4)}
      <g transform="translate({mix(tx+dx*Math.cos(tilt)-dy*Math.sin(tilt),dest[0],fall)} {mix(ty+dx*Math.sin(tilt)+dy*Math.cos(tilt),dest[1],fall*fall)}) rotate({mix(tilt*180/Math.PI,xy[2],fall)}) scale({parmesan?.93:1} {mix(.78,sy,fall)*(parmesan?.93:1)})">
        {#if parmesan}<g transform="rotate({v.angle})">{@render cheese(j)}</g>{:else}{@render onion(j)}{/if}
      </g>
    {/each}
  {/each}
{/snippet}
{#snippet drizzle()}
  {@const t=.31*p}
  {@const time=4*part(t,.046,.202)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const d=part(f,0,.77)}
  {@const here=drizzleAt(pourOrder[n],n<2?d:1-d)}
  {@const next=drizzleAt(pourOrder[Math.min(3,n+1)],n+1<2?0:1)}
  {@const bridge=n===3?0:ease(f,.77,1)}
  {@render base()}
  {#each seats as xy,i (xy)}
    {@const slot=pourOrder.indexOf(i)}
    {@const amt=part(time-slot,0,.77)}
    {@render layer(i,true,slot<2?amt:0)}
    {#if slot>=2 && amt>0}<g transform="translate({160+xy[0]} {98+xy[1]}) rotate({xy[2]}) scale(1 {sy})"><path d="M24 0q-13 8 -24 0t-24 0" pathLength="1" stroke-dasharray="{amt} 2" fill="none" stroke="#efc15a" stroke-width="2.5"/></g>{/if}
  {/each}
  <g transform="translate({mix(here[0],next[0],bridge)} {mix(here[1],next[1],bridge)}) scale(.78) translate(-159 -120)" opacity={1-ease(t,.215,.30)}>{@render oilBottle(Math.min(t,.217))}</g>
{/snippet}
{#snippet loaded(brown:number)}
  {#if step===13}
    <g transform="translate(160 99) scale(1.14 .66) translate(-160 -112)">{@render tray()}</g>
    {#each startX as x,i (x)}<g transform="translate({x} {98+(i%2?1:-1)}) rotate({i%2?-4:4}) scale(.78 .79)">{@render bread(0,brown)}</g>{/each}
  {:else}
    {@render base()}
    {#each seats as xy (xy)}<g transform="translate({160+xy[0]} {98+xy[1]}) rotate({xy[2]}) scale(1 {sy})">{@render dressed(brown)}</g>{/each}
  {/if}
{/snippet}
{#snippet bake()}
  {@const camera=ease(p,.02,.15)-ease(p,.79,.96)}
  {@const zoom=mix(.48,1,camera)}
  {@const ox=mix(82,160,camera)}
  {@const oy=mix(53,99,camera)}
  {@const rack=ease(p,.15,.29)-ease(p,.72,.84)}
  {@const door=ease(p,.03,.14)-ease(p,.29,.37)+ease(p,.63,.72)-ease(p,.85,.96)}
  {@const gold=ease(p,.39,.69)}
  {@const shelfY=step===13?121:92}
  {@const size=step===13?.65:.38}
  <g transform="translate({ox} {oy}) scale({zoom}) translate(-160 -99)">
    <KitchenOven heat={1} {door} setting="260°C" timing={step===13?undefined:'10–15 min'}>
      {#if rack===1}<g transform="translate(160 {shelfY}) scale({size}) translate(-160 -98)">{@render loaded(gold)}</g>{/if}
    </KitchenOven>
  </g>
  {#if rack<1}<g transform="translate({mix(160,ox,rack)} {mix(step===13?132:108,oy+(shelfY-99)*zoom,rack)-10*Math.sin(Math.PI*rack)}) scale({mix(.95,size*zoom,rack)}) translate(-160 -98)">{@render loaded(gold)}</g>{/if}
  {#if p>.83}<g opacity={ease(p,.83,.94)}>{@render steam(141,90,p)}{@render steam(181,88,p+.34)}</g>{/if}
{/snippet}
{#snippet portion()}
  {@const time=4*part(p,.015,.98)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const empty=ease(f,.50,.65)}
  {@const scooped=ease(f,.22,.30)}
  {@const full=scooped*(1-empty)}
  {@const level=1-(n+scooped)/4}
  {@const surface=(.82+.18*level)*Math.sqrt(Math.min(1,4*level))}
  {@const move=ease(f,.31,.50)-ease(f,.66,.74)}
  {@const dip=ease(f,.15,.25)-ease(f,.30,.38)}
  {@const x=mix(158+.59*seats[n][0],bowls[n][0]-5,move)}
  {@const y=mix(47+(.59*seats[n][1]+11)*dip,bowls[n][1]-22,move)-13*Math.sin(Math.PI*move)}
  <g transform="translate(158 57) scale(.59) translate(-160 -98)">
    {@render casserole()}
    {#if level>0}<g transform="translate(160 {98+4*(1-level)}) scale({surface})">{@render soup(true)}</g>{/if}
  </g>
  {#each bowls as xy,i (xy)}
    {@const soupIn=part(n+empty-i)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.63)">{@render bowl()}
      {#if soupIn>0}<g transform="scale({.67*Math.sqrt(soupIn)} {.60*Math.sqrt(soupIn)})">{@render soup(true)}</g>{/if}
    </g>
  {/each}
  {#if f>.14 && f<.74}
    {@const tip=ease(f,.46,.54)-ease(f,.65,.72)}
    {#if empty>0 && empty<1}<path d="M{x+9} {y+5}Q{x+12} {y+13} {bowls[n][0]} {bowls[n][1]}" stroke={soupColor} stroke-width={5*Math.sin(Math.PI*empty)} fill="none"/>{/if}
    <g transform="translate({x} {y}) rotate({39*tip}) scale(.73) translate(11 0)" opacity={ease(f,.14,.21)-ease(f,.66,.74)}><KitchenLadle {full} liquid={soupColor}/></g>
  {/if}
  {#each seats as s,i (s)}
    {@const phase=part(time-i)}
    {@const lift=ease(phase,.04,.20)}
    {@const carry=ease(phase,.71,.94)}
    {@const grip=ease(phase,0,.07)-ease(phase,.93,1)}
    {@const bx=mix(158+s[0]*.59+(s[0]<0?-36:36)*lift,bowls[i][0],carry)}
    {@const by=mix(57+s[1]*.59-17*lift,bowls[i][1],carry)-9*Math.sin(Math.PI*carry)}
    {#if grip>0}<g transform="translate({bx+4+10*(1-grip)} {by+2}) rotate(31) scale(.49)" opacity={grip}>{@render spatula()}</g>{/if}
    <g transform="translate({bx} {by}) rotate({mix(s[2],i%2?4:-4,carry)}) scale({mix(.59,.93,carry)} {mix(.59*sy,.56,carry)})">{@render dressed(1)}</g>
  {/each}
{/snippet}

{#if step===13 || step===21}{@render bake()}{:else if step===17}{@render placeBread()}{:else if step===18 || step===20}{@render scatter(step===20)}{:else if step===19}{@render drizzle()}{:else if step===22}{@render portion()}{:else if step===23}
  <Leftovers step={6} progress={p}>
    {#snippet leftovers()}<g transform="scale(.48 .53)">{@render soup(true)}</g><g transform="translate(0 -2) scale(.82 .62)">{@render dressed(1)}</g>{/snippet}
  </Leftovers>
{/if}
