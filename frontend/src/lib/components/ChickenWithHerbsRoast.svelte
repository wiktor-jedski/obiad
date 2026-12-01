<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from 'svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { bird, pan, tomatoes, tomatoFruit, pieces, potatoPiece, potatoBowl } from './ChickenWithHerbsFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  function point(x:number,y:number,cx:number,cy:number,s:number,angle:number) {
    const a=angle*Math.PI/180;
    return [cx+s*(x*Math.cos(a)-y*Math.sin(a)),cy+s*(x*Math.sin(a)+y*Math.cos(a))];
  }
</script>

{#snippet oven(out:number,door:number,timing:string,contents:Snippet)}
  {#snippet loadedPan()}
    <g transform="translate(158 {100+11*out}) scale({.73+.27*out} {.51+.49*out}) translate(-158 -111)">{@render contents()}</g>
  {/snippet}
  <g opacity={1-ease(out,.04,.90)}>
    <KitchenOven setting="180°C" {timing} heat={1} {door}>
      {#if out===0}{@render loadedPan()}{/if}
    </KitchenOven>
  </g>
  {#if out>0}{@render loadedPan()}{/if}
{/snippet}

{#snippet roast(brown:number,turn=0)}
  {@const lift=Math.sin(Math.PI*(turn%1))}
  {@const back=turn>.50 && turn<1.50}
  <g transform="translate(155 {111-12*lift}) rotate({(turn>1?-1:1)*12*lift}) scale(.99 {.8*(1-.59*lift)})">
    {@render bird(id,{coat:1,knot:1,tie:1,brown,back:+back})}
  </g>
{/snippet}
{#snippet potatoes(brown:number)}
  {#each pieces as c,i (c)}<g transform="translate({c.px} {c.py}) rotate({c.a}) scale(.73 .65)">{@render potatoPiece(id,i,1,brown)}</g>{/each}
{/snippet}
{#snippet tomatoAt(i:number,x:number,y:number,roast:number,angle:number)}
  <g transform="translate({x} {y}) rotate({angle}) scale(.51)">{@render tomatoFruit(i,roast)}</g>
{/snippet}
{#snippet allFood(brown:number,tomatoRoast=-1,turn=0)}
  {@render pan(Math.min(1,brown*1.65))}
  {@render potatoes(part(brown,.29,1))}
  {#if tomatoRoast>=0}{#each tomatoes as [x,y],i (x)}{@render tomatoAt(i,x,y,tomatoRoast,85)}{/each}{/if}
  {@render roast(brown,turn)}
{/snippet}

{#snippet firstRoast()}
  {@const inside=ease(p,.025,.40)}
  {@const close=ease(p,.40,.54)}
  {@const brown=.29*ease(p,.54,.93)}
  {#snippet contents()}{@render pan(Math.min(1,brown*1.65))}{@render roast(brown)}{/snippet}
  {@render oven(1-inside,1-close,'30 min',contents)}
{/snippet}

{#snippet addPotatoes()}
  {@const open=ease(p,.015,.12)}
  {@const pull=ease(p,.12,.28)}
  {@const show=ease(p,.24,.39)}
  {@const away=ease(p,.88,1)}
  {@const tilt=ease(p,.36,.53)-ease(p,.87,.97)}
  {@const x=75-13*(1-show+away)}
  {@const y=55-8*away}
  {@const a=35*tilt}
  {@const lip=point(91,0,x,y,.53,a)}
  {#snippet contents()}
    {@render pan(.48)}{@render roast(.29)}
    {#if show>0 && away<1}<g transform="translate({x} {y}) rotate({a}) scale(.53) translate(-160 -123)" opacity={show-away}>{@render potatoBowl()}</g>{/if}
    {#each pieces as c,i (c)}
      {@const slide=ease(p,.38+i*.066,.47+i*.066)}
      {@const fall=ease(p,.47+i*.066,.59+i*.066)}
      {@const from=point(c.bx-160,c.by-123,x,y,.53,a)}
      {@const ax=mix(mix(from[0],lip[0],slide),c.px,fall)}
      {@const ay=mix(mix(from[1],lip[1],slide),c.py,fall*fall)-7*Math.sin(Math.PI*fall)}
      {#if show>0}<g transform="translate({ax} {ay}) rotate({c.a+a*(1-fall)+34*Math.sin(Math.PI*fall)}) scale({mix(.44,.73,fall)} {mix(.44,.65,fall)})" opacity={show}>{@render potatoPiece(id,i,1,0)}</g>{/if}
    {/each}
  {/snippet}
  {@render oven(pull,open,'30 min',contents)}
{/snippet}

{#snippet turnBird()}
  {@const out=1-ease(p,.015,.135)+ease(p,.325,.393)-ease(p,.477,.546)+ease(p,.713,.782)-ease(p,.875,.943)}
  {@const door=1-ease(p,.135,.205)+ease(p,.256,.325)-ease(p,.546,.601)+ease(p,.648,.713)-ease(p,.943,.995)}
  {@const turn=ease(p,.400,.470)+ease(p,.79,.866)}
  {@const warm=.29+.18*ease(p,.185,.294)+.17*ease(p,.576,.694)+.04*ease(p,.954,1)}
  {#snippet contents()}
    {@render allFood(warm,-1,turn)}
    {#each [[.378,.397,.469,.487],[.768,.79,.865,.885]] as interval (interval[0])}
      {@const f=part(p,interval[0],interval[3])}
      {#if f>0 && f<1}
        {@const grab=ease(p,interval[0],interval[1])-ease(p,interval[2],interval[3])}
        {@const lift=Math.sin(Math.PI*(turn%1))}
        <g transform="translate({165+5*lift} {111-12*lift-22*(1-grab)}) rotate({8+13*lift}) scale(.93)" opacity={Math.min(1,grab*5)}>{@render tongs(1-grab)}</g>
      {/if}
    {/each}
  {/snippet}
  {@render oven(out,door,'≈1 h',contents)}
{/snippet}

{#snippet baste()}
  {@const door=ease(p,.015,.105)-ease(p,.93,.995)}
  {@const out=ease(p,.105,.23)-ease(p,.825,.93)}
  {@const t=2*part(p,.235,.82)}
  {#snippet contents()}
    {@render allFood(.68)}
    {#each [0,1] as i (i)}
      {@const f=t-i}
      {@const dip=ease(f,.01,.17)}
      {@const over=ease(f,.25,.49)}
      {@const tilt=ease(f,.5,.65)-ease(f,.77,.91)}
      {@const back=ease(f,.81,.995)}
      {@const full=ease(f,.15,.23)-ease(f,.55,.77)}
      {@const target=i?179:138}
      {@const x=mix(i?226:81,target+6,over)+16*back}
      {@const y=mix(98+20*dip,78+i*5,over)-12*Math.sin(Math.PI*over)-14*back}
      {@const flow=ease(f,.54,.62)-ease(f,.735,.81)}
      {@const wet=ease(f,.63,.79)}
      {#if wet>0}<g transform="translate({target} {i?113:99})" opacity={.88*wet}><path d="M-6 -1 Q-2 -4 3 -2 Q7 -1 8 3 Q7 7 11 9 Q6 10 3 6 Q1 3 -5 3Z" fill="#df9d47" stroke="none"/><path d="M-4 -.6 q5 -2 9 2 m.5 2 2 3" fill="none" stroke="#ffcf70" stroke-width="1.7"/></g>{/if}
      {#if f>0 && f<1}
        {#if flow>0}<path d="M{x-4} {y+5} Q{x-5} {y+11} {target} {mix(y+5,i?113:99,ease(f,.54,.63))}" fill="none" stroke="#e7ae54" stroke-width={3.5*flow}/>{/if}
        <g transform="translate({x} {y}) rotate({9+44*tilt}) scale(.87)" opacity={ease(f,0,.065)-ease(f,.92,1)}>{@render spoon()}{#if full>0}<ellipse rx={10.9*full} ry={4.5*full} transform="rotate(-20)" fill="#dda74f" stroke="none"/>{/if}</g>
      {/if}
    {/each}
  {/snippet}
  {@render oven(out,door,'',contents)}
{/snippet}

{#snippet scatterTomatoes()}
  {@const door=ease(p,.01,.105)-ease(p,.92,.99)}
  {@const out=ease(p,.105,.22)-ease(p,.82,.92)}
  {@const enter=ease(p,.205,.29)}
  {@const away=ease(p,.755,.825)}
  {@const tilt=ease(p,.29,.45)-ease(p,.75,.81)}
  {@const cx=87-17*(1-enter+away)}
  {@const cy=54}
  {@const a=36*tilt}
  {@const lip=point(68,0,cx,cy,.64,a)}
  {#snippet contents()}
    {@render allFood(.72)}
    {#if enter>0 && away<1}<g transform="translate({cx} {cy}) rotate({a}) scale(.64)" opacity={enter-away}>{@render bowl()}</g>{/if}
    {#each tomatoes as [x,y],i (x)}
      {@const slide=ease(p,.29+.044*i,.39+.044*i)}
      {@const fall=ease(p,.39+.044*i,.50+.044*i)}
      {@const start=point(-45+(i%4)*27,-5+Math.floor(i/4)*9,cx,cy,.64,a)}
      {@const bounce=Math.sin(Math.PI*fall)}
      {#if enter>0}<g opacity={enter}>{@render tomatoAt(i,mix(mix(start[0],lip[0],slide),x,fall),mix(mix(start[1],lip[1],slide),y,fall*fall)-bounce*11,0,85*fall)}</g>{/if}
    {/each}
  {/snippet}
  {@render oven(out,door,'15 min',contents)}
{/snippet}

{#snippet finish()}
  {@const browning=ease(p,.015,.30)}
  {@const door=ease(p,.30,.39)}
  {@const out=ease(p,.39,.50)}
  {#snippet contents()}
    {@render allFood(.72+.28*browning,browning)}
    {#if out>0}<g opacity={out*.68}>{@render steam(133,86,p)}{@render steam(183,85,p+.3)}</g>{/if}
    {#if p>.48 && p<.635}
      {@const test=ease(p,.49,.55)-ease(p,.588,.635)}
      <g transform="translate(88 {103+29*test}) rotate(-49) scale(.86)" opacity={Math.min(1,test*4)}>{@render fork()}</g>
    {/if}
    {#each [[.603,.685,.726,.789,140,106],[.785,.89,.995,1.1,181,125]] as check,i (check[0])}
      {@const insert=ease(p,check[0],check[1])-(i?0:ease(p,check[2],check[3]))}
      {#if insert>0}<g transform="translate({check[4]-171} {check[5]-134})">{@render thermometer(.68+.29*insert,'74°C')}</g>{/if}
    {/each}
  {/snippet}
  {@render oven(out,door,'',contents)}
{/snippet}

{#if step===10}{@render firstRoast()}
{:else if step===16}{@render addPotatoes()}
{:else if step===17}{@render turnBird()}
{:else if step===18}{@render baste()}
{:else if step===19}{@render scatterTomatoes()}
{:else if step===20}{@render finish()}
{/if}
