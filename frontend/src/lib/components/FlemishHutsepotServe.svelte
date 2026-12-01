<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { sausage } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { deepPlate, portion, vegetable, mustard, stewBase, tubers, garden, soupColor } from './FlemishHutsepotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const links=[[107,108,-11],[182,109,7],[106,132,7],[181,133,-9]];
  const plates=[
    {x:81,y:110,scale:.82,hx:82,hy:88,hs:.94}, {x:235,y:110,scale:.82,hx:235,hy:88,hs:.94},
    {x:81,y:159,scale:.96,hx:82,hy:151,hs:1.04}, {x:235,y:159,scale:.96,hx:235,hy:151,hs:1.04}
  ];
  const loads=[[2,6,4],[1,8,0],[5,7,9],[3,10,11]];
  const slots=[[-28,2,12],[-3,-4,-11],[25,3,21]];
  const frame=$derived(step===18?ease(p,.005,.16):1);
  const hero=$derived(step===18?ease(p,.87,.99):1);
  const px=160;
  const py=$derived(mix(93,49,frame));
  const ps=$derived(mix(1,.44,frame));
  const clock=$derived(loads.length*part(p,.16,.87));
  const plateX=(h:number)=>mix(plates[h].x,plates[h].hx,hero);
  const plateY=(h:number)=>mix(plates[h].y,plates[h].hy,hero)+(1-frame)*112;
  const plateS=(h:number)=>mix(plates[h].scale,plates[h].hs,hero);
</script>

{#snippet fry()}
  {@const melt=ease(p,.02,.22)}
  {@const turns=4*part(p,.21,.78)}
  {@const k=Math.min(3,Math.floor(turns))}
  {@const f=turns-k}
  {@const cool=ease(p,.81,.94)}
  {@render burner(146,177,.79-.65*cool)}<Skillet />
  <ellipse cx={155-9*melt} cy="121" rx={11+77*melt} ry={4+23*melt} fill="#c8a05a" stroke="none" opacity=".55" />
  {#if melt<1}<g transform="translate(147 124) scale({.59*(1-melt)})">{@render butter()}</g>{/if}
  {#each links as s,i (s)}
    {@const flip=ease(turns-i,.22,.73)}
    {@const lift=Math.sin(flip*Math.PI)}
    {@const color=.32*ease(p,.09,.38)+.54*flip+.14*ease(p,.73,.85)}
    <g transform="translate({s[0]} {s[1]-11*lift}) rotate({s[2]+9*lift-3*flip}) scale(.89 {.86*(1-.5*lift)})">
      {@render sausage(id+'-fry'+i,0,0,color)}
      <path d="M-27 4 Q-23 -4 -17 -5 m4 -4 5 -1 m13 -2 6 2 m5 2 6 5" fill="none" stroke="#91512a" stroke-width="2.4" opacity={color*.83} />
    </g>
  {/each}
  <g transform="translate(145 91) scale(1.20 .95)">{@render steam(p,melt*(.78-.38*cool))}</g>
  {#if p>=.19 && p<.82}
    {@const grip=ease(f,.04,.22)-ease(f,.75,.91)}
    {@const lift=Math.sin(Math.PI*ease(f,.22,.73))}
    <g transform="translate({mix(links[k][0],links[Math.min(k+1,3)][0],ease(f,.87,1))} {mix(links[k][1],links[Math.min(k+1,3)][1],ease(f,.87,1))-23*(1-grip)-11*lift-3}) rotate({-11+16*lift}) scale(.69)" opacity={ease(p,.19,.21)-ease(p,.78,.82)}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#snippet potAtSide()}
  <g transform="translate({px} {py}) scale({ps}) translate(-160 -93)" opacity={1-hero}>
    {@render burner(160,181,.24)}{@render stewBase(1,1,1,1,1)}
    {#each tubers as v (v)}<g transform="translate({v.x} {v.y}) rotate({v.a}) scale(.76)">{@render vegetable('potato',1)}</g>{/each}
    <g transform="translate(160 74)">{@render steam(p,.68)}</g>
  </g>
{/snippet}
{#snippet filledPlate(h:number,amount:number,solids:boolean)}
  <g transform="translate({plateX(h)} {plateY(h)}) scale({plateS(h)})">
    {@render deepPlate()}{@render portion(amount)}
    {#if solids}
      {#each loads[h] as idx,j (idx)}<g transform="translate({slots[j][0]} {slots[j][1]}) rotate({slots[j][2]}) scale(.65)">{@render vegetable(garden[idx].kind)}</g>{/each}
    {/if}
    {#if amount>0}<g transform="translate(0 -14) scale(.81)">{@render steam(p,amount*.79)}</g>{/if}
  </g>
{/snippet}
{#snippet serveStew()}
  {@render potAtSide()}
  {#each loads as batch,h (batch)}
    {@const t=part(clock-h)}
    {@const dip=ease(t,.02,.21)}
    {@const gather=ease(t,.18,.27)}
    {@const carry=ease(t,.27,.61)}
    {@const pour=ease(t,.63,.88)}
    {@const back=ease(t,.89,.99)}
    {@const sourceX=px+(h%2?13:-13)*ps}
    {@const sourceY=py+2*ps}
    {@const bx=plateX(h)}
    {@const by=plateY(h)}
    {@const bs=plateS(h)}
    {@const x=mix(mix(sourceX,bx-6,carry),sourceX,back)}
    {@const y=mix(mix(sourceY-10*(1-dip),by-21,carry)-12*Math.sin(Math.PI*carry),sourceY-10,back)-8*Math.sin(Math.PI*back)}
    {@const tilt=-25+73*pour*(1-back)}
    {@render filledPlate(h,pour,false)}
    {#if clock>=h && clock<h+1 && frame>.95}
      <g opacity={ease(t,0,.05)-ease(t,.955,1)}>
        {@render stream(x+8*Math.cos(tilt*Math.PI/180),y+8*Math.sin(tilt*Math.PI/180),bx+4,by,soupColor,6,Math.sin(pour*Math.PI))}
        <g transform="translate({x} {y}) rotate({tilt}) scale(.72) translate(11 1)"><KitchenLadle full={gather*(1-pour)} liquid={soupColor}/></g>
      </g>
    {/if}
    {#each batch as idx,j (idx)}
      {@const v=garden[idx]}
      {@const drop=ease(t,.64+.035*j,.775+.035*j)}
      {@const tx=mix(mix(px+(v.x-160)*ps,x+(j-1)*4.6,gather),bx+slots[j][0]*bs,drop)}
      {@const ty=mix(mix(py+(v.y-93)*ps,y-3+(j%2)*2,gather),by+slots[j][1]*bs,drop*drop)}
      <g transform="translate({tx} {ty}) rotate({mix(v.a,slots[j][2],drop)+tilt*gather*(1-drop)}) scale({mix(mix(ps*.75,.47,gather),bs*.65,drop)})">{@render vegetable(v.kind)}</g>
    {/each}
  {/each}
{/snippet}
{#snippet topping()}
  {@const t=plates.length*part(p,.10,.85)}
  {@const enter=ease(p,0,.10)}
  {@const out=ease(p,.85,.94)}
  {@const sy=44}
  {#each plates as plateInfo,h (plateInfo)}{@render filledPlate(h,1,true)}{/each}
  {#if out<1}<g transform="translate(160 {sy}) scale(.94 .87)" opacity={enter*(1-out)}>{@render plate()}</g>{/if}
  {#each plates as plateInfo,h (plateInfo)}
    {@const f=part(t-h)}
    {@const grip=ease(f,.03,.20)-ease(f,.78,.93)}
    {@const move=ease(f,.21,.78)}
    {@const x=mix(160+(h%2?25:-25),plateX(h),move)}
    {@const y=mix(sy+(h<2?-6:7),plateY(h)-3,move)-17*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({mix(h%2?-8:5,h%2?-9:8,move)}) scale({mix(.62,.87*plateS(h),move)})" opacity={enter}>{@render sausage(id+'-serve'+h,0,0,1)}<path d="M-27 4 Q-23 -4 -17 -5 m4 -4 5 -1 m13 -2 6 2 m5 2 6 5" fill="none" stroke="#91512a" stroke-width="2.4" opacity=".83"/></g>
    {#if t>=h && t<h+1 && enter>.8}<g transform="translate({x} {y-2-8*(1-grip)}) rotate({h%2?40:23}) scale(.54)" opacity={ease(f,.005,.04)-ease(f,.94,1)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
  {@const extra=ease(p,.81,.99)}
  <g transform="translate(160 43) scale(.45)" opacity={extra}>{@render bowl()}<ellipse rx="63" ry="13.5" fill="#c8a358" stroke="none"/><g transform="scale(2.2 1.65)">{@render mustard()}</g></g>
{/snippet}

{#if step===14}{@render fry()}
{:else if step===18}{@render serveStew()}
{:else if step===19}{@render topping()}{/if}
