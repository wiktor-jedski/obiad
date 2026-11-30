<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bay, lid, bubbles } from './OssobucoFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bowl, sieve, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { leg, beef, peel, onion, leek, chunk, herbs, stockColor, grain } from './MeatCroquettesFood.svelte';
  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const meatPositions=[[126,104,-13],[160,97,-29],[189,107,9]];
  const bits=[
    [0,104,103],[0,117,99],[0,179,93],[0,203,103],[0,151,117],[0,171,108],
    [1,108,109],[1,146,91],[2,168,101],[2,203,109],[3,147,111],
    [4,190,101],[4,133,103],[5,150,99],[5,180,111],[6,112,102],[6,198,98],
    ...Array.from({length:14},(_,i)=>[i<4?7:8,162+67*grain[i+20].x,103+14*grain[i+20].y])
  ];
</script>

{#snippet pot(fill:string)}<g transform="translate(160 104) scale(1.30 1.41) translate(-160 -112)"><SoupVessel {fill}/></g>{/snippet}
{#snippet cover(x:number,y:number,angle=0)}<g transform="translate({x} {y}) rotate({angle}) scale(.83 1)">{@render lid()}</g>{/snippet}
{#snippet piece(i:number,cooked:number)}{#if i===2}{@render beef(cooked)}{:else}{@render leg(cooked)}{/if}{/snippet}
{#snippet addition(kind:number,i:number)}
  {#if kind<3}{@render chunk(kind)}{:else if kind===3}{@render leek()}{:else if kind===4}{@render onion(1,.7)}{:else if kind===5}{@render peel(i%3)}{:else if kind===6}{@render bay()}{:else}<circle r={kind===7?4.8:2.9} fill={kind===7?'#76543d':'#4b4036'} stroke="#463c30" stroke-width=".9"/><circle cx="-.8" cy="-1.1" r={kind===7?1.1:.7} fill="#b79b76" stroke="none"/>{/if}
{/snippet}
{#snippet meatSurface(cooked:number,depth:number)}
  <g clip-path="url(#{id}-surface)">
    {#each meatPositions as [x,y,a],i (x)}<g transform="translate({x} {y+depth*4}) rotate({a}) scale(.72 .62)" opacity={1-depth*.55}>{@render piece(i,cooked)}</g>{/each}
    <ellipse cx="160" cy="104" rx="80" ry="22" fill={stockColor} opacity={depth*.28} stroke="none"/>
  </g>
{/snippet}
{#snippet vegetables(time:number, enter:boolean)}
  {#each bits as [kind,x,y],i (i)}
    {@const start=.11+i*.020}
    {@const d=enter?ease(time,start,start+.24):1}
    {@const z=kind===4?.46:kind===3?.62:kind<3?.69:.79}
    {#if d>0}<g transform="translate({mix(191+(i%5)*6,x,d)} {mix(40+(i%3)*2,y,d*d)}) rotate({i*33%92-44}) scale({z} {z*(1-.38*d)})" opacity={1-.16*d}>{@render addition(kind,i)}</g>{/if}
  {/each}
{/snippet}
{#snippet greens(time:number,enter:boolean)}
  {#each [0,1,2,3] as i (i)}{@const d=enter?ease(time,.14+.105*i,.49+.105*i):1}
    <g transform="translate({mix(182+i*5,126+i*19,d)} {mix(53-i*2,106+(i%2)*5,d*d)}) rotate({-26+i*15}) scale(.65 {.61-.23*d})">{@render herbs(i===3)}</g>
  {/each}
{/snippet}
{#snippet foam()}
  <g fill="#d5d2bd" stroke="#969789" stroke-width=".95">
    <path d="M-20 1 q0 -4 5 -4 q0 -5 7 -3 q4 -4 8 -1 q5 -6 11 -1 q8 -1 9 4 q7 5 -2 8 q-9 3 -14 0 q-6 4 -14 0 q-10 2 -10 -3Z"/>
    <path d="M-14 -1 q4 -4 8 -1 m8 -3 q4 -2 7 0 m2 6 q2 -2 5 -1" fill="none" stroke="#fcf3dc" stroke-width="1.7"/>
  </g>
{/snippet}
<clipPath id="{id}-surface"><ellipse cx="160" cy="104" rx="79.5" ry="21.8"/></clipPath>
{#if step===2}
  {@const water=ease(p,.53,.78)}
  {@const boil=ease(p,.77,.96)}
  {@render burner(160,184,ease(p,.58,.79))}{@render pot('#887665')}
  {#each meatPositions as [x,y,a],i (x)}
    {@const down=ease(p,.025+.124*i,.215+.124*i)}
    <g transform="translate({mix(84+i*63,x,down)} {mix(58+(i%2)*5,y+water*4,down)}) rotate({a}) scale(.72 .62)" opacity={1-.28*water}>{@render piece(i,boil*.48)}</g>
    {#if p>=.12*i && p<.21+.124*i}<g transform="translate({mix(84+i*63,x,down)+7} {mix(57+(i%2)*5,y,down)}) scale(.56)" opacity={1-ease(down,.76,1)}>{@render tongs(0)}</g>{/if}
  {/each}
  {#if water>0}<ellipse cx="160" cy="104" rx={79*Math.sqrt(water)} ry={22*Math.sqrt(water)} fill="#aacbba" opacity=".61" stroke="#c6d6bc" stroke-width="1"/>{/if}
  {#if p>.40 && p<.88}{@render cupPour(part(p,.40,.88),166,104,'#b4d7df',1,50)}{/if}
  {@render bubbles(p,160,103,71,16,boil)}<g transform="translate(158 88) scale(.8)">{@render steam(p,boil)}</g>
  {#each [-1,1] as side (side)}<g transform="translate({159+side*28} {103+side*3}) scale({boil*.9})">{@render foam()}</g>{/each}
{:else if step===3}
  {@render burner(160,184,1)}{@render pot('#d6c6a0')}{@render meatSurface(.6,.68)}{@render bubbles(p,160,104,71,17,.74)}
  <g transform="translate(261 143) scale(.55)">{@render bowl()}</g>
  {#each [-1,1] as side,i (side)}
    {@const t=part(p,.035+.47*i,.505+.47*i)}
    {@const dip=ease(t,0,.24)}
    {@const carry=ease(t,.28,.69)}
    {@const drop=ease(t,.66,.85)}
    {@const sx=159+side*28}
    {@const sy=103+side*3}
    {@const x=mix(sx,261+side*5,carry)}
    {@const y=mix(sy,126,carry)-32*Math.sin(Math.PI*carry)}
    {#if t>0 && t<1}<g transform="translate({x+29*(1-dip)} {y-28*(1-dip)-22*ease(t,.86,1)}) rotate({-21*drop}) scale(.83)" opacity={1-ease(t,.86,1)}>{@render slotted()}</g>{/if}
    <g transform="translate({x} {y+15*drop}) scale({.9-.18*drop})">{@render foam()}</g>
  {/each}
{:else if step===4 || (step>=9 && step<=12)}
  {@const first=step===4}
  {@const low=first?ease(p,.025,.32):1}
  {@render burner(160,184,1-.62*low)}{@render pot(stockColor)}{@render meatSurface(first?.7+.3*p:1,.78)}
  {#if step>=9}{@render vegetables(p,step===9)}{/if}
  {#if step===9 && p<.84}
    {@const leave=ease(p,.71,.84)}
    <g transform="translate({202+90*leave} {38-28*leave}) rotate({13*ease(p,0,.18)}) scale(.57)" opacity={1-leave}>{@render plate()}
      {#each bits as [kind],i (i)}{#if p<=.11+i*.020}<g transform="translate({grain[i].x*56} {grain[i].y*7-4}) rotate({grain[i].angle}) scale({kind===4?.42:.62})">{@render addition(kind,i)}</g>{/if}{/each}
    </g>
  {/if}
  {#if step>=11}{@render greens(p,step===11)}{/if}
  {@render bubbles(p,160,106,65,13,1-.62*low)}
  {#if first}
    {@const down=ease(p,.20,.63)}
    {@render cover(mix(220,160,down),mix(56,110,down),mix(14,0,down))}
    {@render timer('30 min',part(p,.50,1))}
  {:else if step===9}
    {@const away=ease(p,.01,.16)}
    {#if away<1}<g opacity={1-away}>{@render cover(160-68*away,110-50*away,-12*away)}</g>{/if}
  {:else if step===10}
    {@const down=ease(p,.01,.22)}
    {@const opening=ease(p,.34,.46)-ease(p,.66,.78)}
    {@render cover(mix(215,176,down)+33*opening,mix(55,99,down)-21*opening,-9*down-8*opening)}
    <g transform="translate(99 89) scale(.70)">{@render steam(p,.65)}</g>
    {@render timer('2½–3 h',p)}
    {#if p>.34 && p<.72}
      {@const t=part(p,.34,.72)}
      {@const tip=ease(t,.20,.46)}
      <g transform="translate({118-45*ease(t,.75,1)} {55-24*ease(t,.75,1)}) rotate({27*tip}) scale(.84)" opacity={ease(t,0,.12)-ease(t,.80,1)}>{@render spoon()}<ellipse rx={12*(1-tip)} ry="3" cy="-2" fill="#fff7de" stroke="none"/></g>
      {#each grain.slice(0,22) as g (g.i)}{@const f=part(t,.2+g.i*.010,.48+g.i*.010)}{#if f>0 && f<1}<circle cx={118+g.x*(5+12*f)} cy={55+47*f*f} r="1.35" fill="#fff6d8" stroke="#b3a17e" stroke-width=".45"/>{/if}{/each}
    {/if}
  {:else if step===11}
    {@const open=ease(p,0,.20)-ease(p,.78,.96)}
    {@render cover(176-82*open,99-39*open,-9-11*open)}
    <g transform="translate(101 88) scale(.65)">{@render steam(p,.65)}</g>
    <g transform="translate(219 -1)">{@render timer('30 min',p)}</g>
  {:else}
    {@const open=ease(p,.015,.19)}
    {#if open<1}<g opacity={1-open}>{@render cover(176+50*open,99-41*open,-9+15*open)}</g>{/if}
    {#if p<.56}
      {@const into=ease(p,.09,.23)}
      {@const up=ease(p,.26,.49)}
      <g transform="translate({mix(136,102,up)} {mix(65,105,into)-68*up}) rotate({-31*up}) scale(.83)" opacity={ease(p,.07,.13)-ease(p,.46,.56)}>{@render spoon()}<ellipse cy="-1" rx={10*ease(p,.19,.26)} ry="3.5" fill={stockColor} stroke="none"/></g>
    {/if}
    {#if p>.45}{@render seasoning(part(p,.45,.77),'salt',133,105,21)}{/if}
    {#if p>.65}{@render seasoning(part(p,.65,.98),'pepper',179,105,24)}{/if}
  {/if}
{:else if step===13}
  {@const pour=ease(p,.09,.43)}
  {@const leave=ease(p,.44,.55)}
  {@const lift=ease(p,.44,.59)}
  {@const bx=116}
  {@const by=143}
  <g transform="translate({bx} {by}) scale(1.02)">{@render bowl()}<ellipse rx={62*Math.sqrt(pour)} ry={13*Math.sqrt(pour)} fill={stockColor} stroke="none"/></g>
  <g transform="translate({mix(bx,68,lift)} {mix(112,91,lift)}) scale(.82)">{@render sieve()}
    {#each [0,1,2] as i (i)}{@const d=ease(p,.16+i*.047,.26+i*.047)}{#if d>0}<g transform="translate({mix(-16,-28+i*26,d)} {mix(-50,-6+(i%2)*7,d*d)}) rotate({i*19-14}) scale(.45)">{@render piece(i,1)}</g>{/if}{/each}
    {#each [0,1,2,3,4,5,6,7,8] as i (i)}{@const d=ease(p,.21+i*.015,.30+i*.015)}{#if d>0 && (i>=6 || p<.59)}<g transform="translate({mix(-8,-36+i*9,d)} {mix(-52,-1+(i%2)*4,d*d)}) scale(.57)">{@render addition(i<6?0:i===6?1:i===7?3:6,i)}</g>{/if}{/each}
  </g>
  {#if p<.54}<g transform="translate({104-115*leave} {59-26*leave}) rotate({31*ease(p,.01,.12)}) scale(.56) translate(-227 -112)" opacity={1-leave}><SoupVessel fill={pour<.9?stockColor:'#897665'}/></g>{/if}
  {#if p>.06 && p<.47}<path d="M103 60 Q112 69 114 106" stroke={stockColor} stroke-width={6*(ease(p,.06,.12)-ease(p,.42,.47))} fill="none"/>{/if}
  {#each [-1,0,1] as side (side)}{@const f=(p*8+(side+1)*.39)%1}<ellipse cx={mix(bx,68,lift)+side*8} cy={mix(112,91,lift)+29+f*(2+lift*17)} rx="1.6" ry="2.6" fill={stockColor} stroke="none" opacity={ease(p,.11,.17)-ease(p,.53,.68)}/>{/each}
  <g transform="translate(238 131) scale(.72)">{@render plate()}</g>
  {@const take=ease(p,.59,.78)}
  {@const deliver=ease(p,.75,.83)}
  {@const sx=mix(57,238,take)}
  {@const sy=mix(92,116,take)-32*Math.sin(Math.PI*take)}
  {#if p>.52 && p<.88}<g transform="translate({sx} {sy+6-22*(1-ease(p,.52,.59))-24*ease(p,.82,.88)}) rotate({-15+39*deliver}) scale(.86)" opacity={ease(p,.52,.56)-ease(p,.82,.88)}>{@render slotted()}</g>{/if}
  {#if p>=.59}{#each [0,1,2,3,4,5] as i (i)}
    <g transform="translate({sx+mix((i-2.5)*7.4,(i%3-1)*20,deliver)} {sy+mix(-2+(i%2)*3,8+Math.floor(i/3)*10,deliver)}) rotate({i*7*deliver}) scale({.47+.13*deliver})">{@render chunk(0)}</g>
  {/each}{/if}
  {@const scoop=ease(p,.80,.85)}{@const carry=ease(p,.85,.925)}{@const decant=ease(p,.925,.985)}
  <g transform="translate(225 167) scale(.68)">{@render measuringCup(decant*.47,stockColor)}</g>
  {#if p>.79 && p<1}<g transform="translate({mix(139,225,carry)} {mix(107,142,scoop)-49*Math.sin(Math.PI*carry)-20*carry}) rotate({-27*decant}) translate({mix(11,24,carry)} 1)" opacity={ease(p,.79,.815)-ease(p,.985,1)}><KitchenLadle full={scoop*(1-decant)} liquid={stockColor}/></g>{/if}
  {#if p>.925 && p<.99}<path d="M225 122 q3 12 1 36" stroke={stockColor} stroke-width={3*(ease(p,.925,.943)-ease(p,.968,.99))} fill="none"/>{/if}
  {#if decant>0}<text x="225" y="196" text-anchor="middle" fill="#efe9d7" stroke="none" font-family="sans-serif" font-size="12" opacity={decant}>100 ml</text>{/if}
{/if}
