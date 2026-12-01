<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { dish } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { oilSpoon } from './GaridesSaganakiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { stick } from './LambAndLemonSouvlakiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { positions, spoonful, saucePour, sauce, pinwheel, leaf } from './MushroomChestnutRotoloFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const crumbs=sites(44), garnishBits=sites(13), sage=sites(7);
  const dishX=158,dishY=132;
  const stations=[0,1,2,5,4,3];
  function center(i:number){return {x:dishX+positions[i][0],y:dishY+positions[i][1]-10};}
  function sprinkleSite(i:number){return center(stations[Math.min(5,i)]);}
</script>

{#snippet base(liquid:number,rest=0)}
  {@render dish()}
  {#if liquid>0}
    {@const reach=Math.sqrt(liquid)}
    <g opacity={Math.min(1,liquid*4)}>
    <ellipse cx={-60*(1-reach)} cy={-19*(1-reach)} rx={(105-15*rest)*reach} ry={(33-5*rest)*reach} fill={rest>.5?'#bfa37a':sauce} stroke="none"/>
    <path d="M-91 1q8 -11 22 -13m91 36q22 -1 36 -7m-50 10 5 -.2" fill="none" stroke="#e1c8a4" stroke-width="2" opacity={liquid*(1-.65*rest)}/>
  </g>{/if}
{/snippet}
{#snippet assembled(liquid:number,bake:number,gold:number,rest=0)}
  {@render base(liquid,rest)}
  {#each positions as pos,i (pos)}<g transform="translate({pos[0]} {pos[1]-10})">{@render pinwheel(i,1,1,bake,gold)}</g>{/each}
{/snippet}
{#snippet stand()}
  {@const time=6*part(p,.035,.94)}
  <g transform="translate(158 58) scale(2.18 1.05)" opacity={1-ease(p,.88,.99)}>{@render towel(.16)}</g>
  <g transform="translate({dishX} {dishY})">{@render base(0)}</g>
  {#each positions as pos,i (pos)}
    {@const f=time-i}
    {@const carry=ease(f,.13,.86)}
    {@const tilt=ease(f,.28,.66)}
    {@const src=52+i*42}
    {@const x=mix(src,dishX+pos[0],carry)}
    {@const y=mix(59,dishY+pos[1]-10,carry)-24*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({(i%2?-90:90)*(1-tilt)}) scale({.73+.27*tilt} {.83+.17*tilt})">{@render pinwheel(i,0,0,0)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-5-7*(1-ease(f,0,.12))-10*ease(f,.86,1)}) scale(.61)">{@render tongs(1-ease(f,.01,.13)+ease(f,.86,.98))}</g>{/if}
  {/each}
{/snippet}
{#snippet fillEnds()}
  {@const time=6*part(p,.025,.97)}
  {@const i=Math.min(5,Math.floor(time))}
  {@const f=time-i}
  {@const to=ease(f,.15,.46)}
  {@const tip=ease(f,.46,.70)}
  {@const back=ease(f,.74,1)}
  {@const c=center(i)}
  <g transform="translate({dishX} {dishY})">{@render base(0)}
    {#each positions as pos,j (pos)}<g transform="translate({pos[0]} {pos[1]-10})">{@render pinwheel(j,ease(time,j+.46,j+.70),0,0)}</g>{/each}
  </g>
  <g transform="translate(81 54) scale(.57)">{@render bowl()}{#each [-21,0,18] as x (x)}<g transform="translate({x} -2) scale({.82*(1-time/6)})">{@render spoonful()}</g>{/each}</g>
  <g transform="translate({mix(mix(81,c.x,to),81,back)} {mix(mix(52,c.y-8,to)-14*Math.sin(to*Math.PI),51,back)-20*Math.sin(back*Math.PI)}) rotate({-27*tip*(1-back)}) scale(.55)" opacity={1-ease(p,.97,1)}>{@render spoon()}
    <g transform="scale({.82*ease(f,.02,.15)*(1-tip)})">{@render spoonful()}</g>
  </g>
{/snippet}
{#snippet covering()}
  {@const t=part(p,.02,.96)}
  {@const move=5*part(t,.23,.70)}
  {@const k=Math.min(4,Math.floor(move))}
  {@const a=sprinkleSite(k)}
  {@const b=sprinkleSite(k+1)}
  {@const x=mix(a.x,b.x,ease(move-k))}
  {@const y=mix(a.y,b.y,ease(move-k))-9}
  <g transform="translate({dishX} {dishY})">{@render base(ease(t,.27,.76))}
    {#each positions as pos,i (pos)}<g transform="translate({pos[0]} {pos[1]-10})">{@render pinwheel(i,1,ease(t,.21+stations.indexOf(i)*.089,.29+stations.indexOf(i)*.088),0)}</g>{/each}
  </g>
  {@render saucePour(t,x+1,y-45,x,y,false)}
{/snippet}
{#snippet oven()}
  {@const second=step===32}
  {@const inside=ease(p,.015,.205)-ease(p,.72,.86)}
  {@const door=1-ease(p,.195,.295)+ease(p,.625,.72)}
  {@const bake=ease(p,.28,.67)}
  {@const posY=mix(138,100,inside)}
  {@const z=mix(.94,.53,inside)}
  <KitchenOven {door} heat={1} setting="180°C" timing={second?'10 min':'≈10 min'}>
    <g transform="translate({dishX} {posY}) scale({z})">{@render assembled(1,second?1:bake,second?1+bake:0)}</g>
  </KitchenOven>
  {#if !second && p>.84}
    {@const test=ease(p,.84,.96)}
    {@const tx=223-15*test}
    {@const ty=90+31*test}
    {@const hidden=2*Math.max(0,34.5*test-25)}
    <!-- Hide the section that has passed inside the right-hand roll. -->
    <g transform="translate({tx} {ty}) rotate(-64) scale(.50) translate(79 0)" opacity={ease(p,.84,.89)}>
      <svg x={-79+hidden} y="-5" width={166-hidden} height="10" viewBox="{-79+hidden} -5 {166-hidden} 10">{@render stick()}</svg>
    </g>
  {/if}
{/snippet}
{#snippet pluck()}
  {@const time=7*part(p,.025,.94)}
  {@render board()}
  <g transform="translate(238 123) scale(.68 .83)">{@render bowl()}</g>
  <path d="M56 146L143 81" stroke="#78906d" fill="none" stroke-width="2.7"/>
  {#each sage as s (s.i)}
    {@const heading=s.i%2?12:-100}
    {@const radians=heading*Math.PI/180}
    {@const taken=ease(time,s.i+.15,s.i+.87)}
    {@const x0=65+s.i*12+14*Math.cos(radians)+4*Math.sin(radians)}
    {@const y0=139-s.i*9+14*Math.sin(radians)-4*Math.cos(radians)}
    <g transform="translate({mix(x0,238+33*s.x,taken)} {mix(y0,121+8*s.y,taken)-24*Math.sin(taken*Math.PI)}) rotate({mix(heading,s.angle,taken)}) scale({1-.18*taken})">{@render leaf(0)}</g>
  {/each}
{/snippet}
{#snippet crumb(i:number,gold=0)}
  <path d="m-2.3 -.5 1.6 -1.5 2.8 .7 .5 1.5 -2.3 1.2 -1.8 -.5Z" fill={`hsl(${41-7*gold} 61% ${72+i%4*3-22*gold}%)`} stroke="#b69967" stroke-width=".45"/>
{/snippet}
{#snippet toss()}
  {@const crumbsIn=part(p,.02,.37)}
  {@const oil=ease(p,.38,.55)}
  {@const toss=part(p,.62,.94)}
  {@const arc=Math.sin(2*Math.PI*toss)**2}
  {@const x=150+7*Math.sin(toss*4*Math.PI)}
  {@const y=117-5*arc}
  <g transform="translate({x} {y}) rotate({5*Math.sin(toss*4*Math.PI)}) scale(1.11)">{@render bowl()}
    <ellipse rx={51*oil} ry={10*oil} fill="#c7b15f" opacity={.50-.30*toss} stroke="none"/>
    {#each sage as s (s.i)}<g transform="translate({44*s.x*Math.cos(toss*Math.PI)-s.y*10*Math.sin(toss*Math.PI)} {7*s.y-(13+s.i%3*4)*arc}) rotate({s.angle+toss*(90+s.i*8)}) scale(.86)">{@render leaf(s.i)}</g>{/each}
  </g>
  {#if crumbsIn<1}<g transform="translate(122 55) rotate({35*ease(crumbsIn,.04,.31)}) translate(-35 0) scale(.50)" opacity={1-ease(crumbsIn,.81,1)}>{@render bowl()}</g>{/if}
  {#each crumbs as s (s.i)}
    {@const release=.18+.49*s.i/44}
    {@const slip=ease(crumbsIn,release-.16,release)}
    {@const fall=ease(crumbsIn,release,release+.19)}
    {@const dest=x+55*s.x*Math.cos(toss*Math.PI)+s.y*10*Math.sin(toss*Math.PI)}
    <g transform="translate({mix(122+(-35+24*s.x)*(1-slip),dest,fall)} {mix(55+(3*s.y-13*slip)*(1-slip),y+9*s.y-(14+s.i%6*2)*arc,fall*fall)}) rotate({s.angle+toss*100})">{@render crumb(s.i)}</g>
  {/each}
  {#if p>.31 && p<.58}{@render oilSpoon(part(p,.31,.58),164,56,117)}{/if}
  {#if p>.49 && p<.69}{@render seasoning(part(p,.49,.69),'pepper',140,115,40)}{/if}
{/snippet}
{#snippet scatter()}
  {@const time=6*part(p,.03,.94)}
  {@const k=Math.min(5,Math.floor(time))}
  {@const f=time-k}
  {@const a=sprinkleSite(k)}
  {@const b=sprinkleSite(k+1)}
  {@const move=ease(f,.78,1)}
  {@const sx=mix(a.x,b.x,move)}
  {@const sy=mix(a.y,b.y,move)-54}
  <g transform="translate({dishX} {dishY})">{@render assembled(1,1,0)}</g>
  <g opacity={1-ease(p,.94,.995)} transform="translate({sx} {sy}) rotate({26+9*Math.sin(time*Math.PI*2)}) translate(-34 0) scale(.48)">
    {@render bowl()}{#each crumbs as s (s.i)}{#if s.i/44>time/6}<g transform="translate({49*s.x} {8*s.y})">{@render crumb(s.i)}</g>{/if}{/each}
    {#each sage as s (s.i)}{#if s.i/7>=time/6}<g transform="translate({43*s.x} {7*s.y}) rotate({s.angle}) scale(.89)">{@render leaf(s.i)}</g>{/if}{/each}
  </g>
  {#each stations as roll,j (roll)}
    {@const at=center(roll)}
    {@const fall=ease(time,j+.13,j+.64)}
    {#if fall>0}<g transform="translate({at.x+4*fall} {mix(at.y-54,at.y-11,fall*fall)}) rotate({mix(-33,roll%2?18:-22,fall)}) scale(.67)">{@render leaf(roll)}</g>{/if}
    {#each garnishBits as s (s.i)}
      {@const d=part(time,j+.03+.021*s.i,j+.38+.026*s.i)}
      {#if d>0}<g transform="translate({at.x+15*s.x*d} {mix(at.y-54,at.y-6+7*s.y,d*d)}) rotate({s.angle+90*(1-d)}) scale(.82)">{@render crumb(s.i)}</g>{/if}
    {/each}
  {/each}
{/snippet}
{#snippet rest()}
  {@const pause=ease(p,.10,.95)}
  <g transform="translate(159 172) scale(1.50 1.15)">{@render hotPad()}</g>
  <g transform="translate({dishX} {dishY})">{@render assembled(1,1,2,pause)}<g transform="translate(-21 -38)">{@render steam(p,.93-.69*pause)}</g></g>
  {@render clock(249,51,'10 min',pause)}
{/snippet}
{#snippet serve()}
  {@const drizzle=part(p,.015,.37)}
  {@const sweep=5*part(drizzle,.218,.593)}
  {@const station=Math.min(4,Math.floor(sweep))}
  {@const a=sprinkleSite(station)}
  {@const b=sprinkleSite(station+1)}
  {@const streamX=mix(a.x,b.x,ease(sweep-station))}
  {@const streamY=mix(a.y,b.y,ease(sweep-station))-7}
  {@const frame=ease(p,.35,.55)}
  {@const cx=mix(dishX,77,frame)}
  {@const cy=mix(dishY,89,frame)}
  {@const z=mix(1,.58,frame)}
  {@const px=218}
  {@const py=143}
  {@const time=2*part(p,.54,.97)}
  <g transform="translate({px} {py+8}) scale(1.34 1.24)" opacity={ease(frame,.6,1)}>{@render plate()}<ellipse rx={41*ease(time,.62,.89)} ry={11*ease(time,.62,.89)} fill="#d5b78f" stroke="none"/></g>
  <g transform="translate({cx} {cy}) scale({z})">{@render base(1,1)}
    {#each positions as c,i (c)}
      {#if i!==4 && i!==5}<g transform="translate({c[0]} {c[1]-10})">{@render pinwheel(i,1,1,1,2)}<path d="M-12 -7q3 2 7 -1" fill="none" stroke="#edd58a" stroke-width="2" opacity={ease(drizzle,.168+.075*stations.indexOf(i),.23+.075*stations.indexOf(i))}/></g>{/if}
    {/each}
  </g>
  {#each [4,5] as i,j (i)}
    {@const f=time-j}
    {@const carry=ease(f,.18,.80)}
    {@const c=positions[i]}
    {@const x=mix(cx+c[0]*z,px+(j===0?-22:22),carry)}
    {@const y=mix(cy+(c[1]-10)*z,py-5+4*j,carry)-25*Math.sin(carry*Math.PI)}
    {#if f>0 && f<1}<g transform="translate({x+5+12*ease(f,.81,.99)} {y+13+(1-ease(f,0,.18))*6}) rotate(19) scale(.85)" opacity={1-ease(f,.81,.99)}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(z,1,carry)})">{@render pinwheel(i,1,1,1,2)}<path d="M-13 -6q4 2 8 -.8m10 3 3 -.9" stroke="#f3d880" stroke-width="1.7" fill="none" opacity={ease(drizzle,.168+.075*stations.indexOf(i),.23+.075*stations.indexOf(i))}/></g>
  {/each}
  {#if p<.39}<g transform="translate({streamX-159} {streamY-120})">{@render oilBottle(drizzle*.31)}</g>{/if}
{/snippet}

{#if step===25}{@render stand()}{:else if step===26}{@render fillEnds()}{:else if step===27}{@render covering()}
{:else if step===28 || step===32}{@render oven()}{:else if step===29}{@render pluck()}{:else if step===30}{@render toss()}
{:else if step===31}{@render scatter()}{:else if step===33}{@render rest()}{:else if step===34}{@render serve()}{/if}
