<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bigBowl, legs, veg, vegetable, drumstick, roastingPan } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { mix, part, ease, board } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const tau=Math.PI*2;
  // Transform the food and its bowl together until it reaches the pouring lip.
  function pose(bx:number,by:number,cx:number,cy:number,s:number,a:number){
    const r=a*Math.PI/180, x=(bx-160)*s, y=(by-119)*s;
    return [cx+x*Math.cos(r)-y*Math.sin(r),cy+x*Math.sin(r)+y*Math.cos(r)];
  }
</script>

{#snippet panFood(roast:number, stirring=0, turning=0)}
  {@render roastingPan(1)}
  {#each veg as v (v.i)}
    {@const move=ease(stirring,(v.x-65)*.003,(v.x-65)*.003+.35)}
    {@const flip=Math.sin(Math.PI*move)}
    {@const dx=(v.i%2?7:-7)*move}
    <g transform="translate({v.x+dx} {v.y-4*flip+(v.i%3-1)*3*move}) rotate({v.a+(v.i%2?76:-68)*move}) scale({.77-.1*roast} {(.74-.10*roast)*(1-.4*flip)})">{@render vegetable(v.onion,1,roast)}</g>
  {/each}
  {#each legs as leg,i (leg)}
    {@const phase=3*turning-i}
    {@const flip=ease(phase,.17,.81)}
    {@const up=Math.sin(Math.PI*flip)}
    <g transform="translate({leg.x} {leg.y-12*up}) rotate({leg.a+(i%2?-1:1)*(9*up+4*flip)}) scale(.73 {.73*(1-.59*up)})">{@render drumstick(id,1,roast,flip>.5)}</g>
    {#if phase>0 && phase<1}
      {@const grab=ease(phase,.01,.17)-ease(phase,.81,.99)}
      <g transform="translate({leg.x-11} {leg.y-12*up-13*(1-grab)}) rotate({-14+24*flip}) scale(.66)" opacity={Math.min(1,grab*4)}>{@render tongs(1-grab)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===13}
  {@const load=part(p,.045,.44)}
  {@const jiggle=part(p,.46,.94)}
  {@const wave=Math.sin(tau*2*jiggle)*Math.sin(Math.PI*jiggle)}
  {@const raise=26*(1-ease(p,.40,.55))}
  {@const turn=7*wave}
  {@const boardOut=ease(p,.41,.53)}
  <g transform="translate({160-290*boardOut} 44) rotate({10*load}) scale(.78 .58) translate(-160 -119)">{@render board()}</g>
  <g transform="translate({160+6*wave} {119+raise-4*Math.abs(wave)}) rotate({turn}) translate(-160 -119)">{@render bigBowl(1)}</g>
  {#each veg as v (v.i)}
    {@const drop=ease(load,v.i*.042,v.i*.042+.38)}
    {@const picked=ease(jiggle,0,.81)}
    {@const sourceX=83+24*(v.i%7)}
    {@const sourceY=34+15*Math.floor(v.i/7)+(sourceX-160)*load*.17}
    {@const pos=pose(v.bx,v.by,160+6*wave,119+raise-4*Math.abs(wave),1,turn)}
    {@const toss=Math.max(0,Math.sin(tau*2*jiggle-.24*(v.i%4)))*Math.sin(Math.PI*jiggle)}
    <g transform="translate({mix(sourceX,pos[0]+(v.i%2?6:-5)*toss,drop)} {mix(sourceY,pos[1]-24*toss,drop*drop)}) rotate({v.a+34*Math.sin(Math.PI*drop)+55*toss}) scale({mix(.65,.62,drop)})">{@render vegetable(v.onion,picked)}</g>
  {/each}
  {#each legs as leg,i (leg)}
    {@const toss=Math.max(0,Math.sin(tau*2*jiggle-.23*i))*Math.sin(Math.PI*jiggle)}
    {@const pos=pose(leg.bx,leg.by,160+6*wave,119+raise-4*Math.abs(wave),1,turn)}
    <g transform="translate({pos[0]+5*toss} {pos[1]-20*toss}) rotate({leg.ba+turn+24*toss}) scale(.76)">{@render drumstick(id,1,0,true)}</g>
  {/each}
{:else if step===14}
  {@const setup=ease(p,.01,.20)}
  {@const tip=ease(p,.18,.37)-ease(p,.83,.94)}
  {@const away=ease(p,.88,1)}
  {@const cx=mix(160,77,setup)-147*away}
  {@const cy=mix(119,46,setup)-32*away}
  {@const size=mix(1,.54,setup)}
  {@const angle=tip*30}
  {@const spill=ease(p,.53,.85)}
  {@const lip=pose(249,119,cx,cy,size,angle)}
  <g transform="translate({330*(1-setup)} 0)">{@render roastingPan(spill)}</g>
  <g transform="translate({cx} {cy}) rotate({angle}) scale({size}) translate(-160 -119)">{@render bigBowl(1-spill)}</g>
  {#if p>.52 && p<.87}
    {@const flow=ease(p,.52,.57)-ease(p,.82,.87)}
    <path d="M{lip[0]} {lip[1]} Q{lip[0]+9} {lip[1]+13} 149 {mix(lip[1]+4,111,ease(p,.52,.56))}" fill="none" stroke="#bd7f48" stroke-width={5.5*flow}/>
  {/if}
  {#each veg as v (v.i)}
    {@const start=.25+v.i*.021}
    {@const slide=ease(p,start,start+.11)}
    {@const fall=ease(p,start+.11,start+.23)}
    {@const from=pose(v.bx,v.by,cx,cy,size,angle)}
    {@const x=mix(mix(from[0],lip[0],slide),v.x,fall)}
    {@const y=mix(mix(from[1],lip[1],slide),v.y,fall*fall)}
    <g transform="translate({x} {y}) rotate({v.a+angle*(1-fall)+35*Math.sin(Math.PI*fall)}) scale({mix(size*.62,.77,fall)})">{@render vegetable(v.onion,1)}</g>
  {/each}
  {#each legs as leg,i (leg)}
    {@const start=.29+i*.109}
    {@const slide=ease(p,start,start+.10)}
    {@const fall=ease(p,start+.10,start+.24)}
    {@const from=pose(leg.bx,leg.by,cx,cy,size,angle)}
    {@const x=mix(mix(from[0],lip[0],slide),leg.x,fall)}
    {@const y=mix(mix(from[1],lip[1],slide),leg.y,fall*fall)}
    <g transform="translate({x} {y}) rotate({mix(leg.ba+angle,leg.a,fall)+14*Math.sin(Math.PI*fall)}) scale({mix(size*.76,.73,fall)})">{@render drumstick(id,1,0,fall<.5)}</g>
  {/each}
{:else if step===15}
  {@const setup=ease(p,.015,.15)}
  {@const insert=ease(p,.15,.29)}
  {@const close=ease(p,.29,.39)}
  {@const roast=ease(p,.39,.61)}
  {@const open=ease(p,.60,.69)}
  {@const take=ease(p,.69,.79)}
  {@const out=ease(p,.755,.835)}
  {@const inside=insert-take}
  {@const ox=340*(1-setup+out)}
  {@const cx=160-ox}
  {@const cy=119+28*setup-35*inside-28*out}
  {@const s=1-.19*setup-.15*inside+.19*out}
  {@const sy=1-.28*setup-.31*inside+.28*out}
  <g transform="translate({ox} 0)"><KitchenOven setting="200°C" timing="60–90 min" heat={1} door={1-close+open}>
    <g transform="translate({cx} {cy}) scale({s} {sy}) translate(-160 -119)">{@render panFood(roast)}</g>
  </KitchenOven></g>
  {#if open>0}<g opacity={open*.78}>{@render steam(125,cy-26,p)}{@render steam(199,cy-22,p+.25)}</g>{/if}
  {#if p>.80 && p<.923}
    {@const test=ease(p,.802,.854)-ease(p,.872,.923)}
    <g transform="translate(67 {mix(100,135,test)}) rotate(-49) scale(.86)" opacity={Math.min(1,test*4)}>{@render fork()}</g>
  {/if}
  <g transform="translate(-21 3)">{@render thermometer(.65+.35*part(p,.884,.98),'74°C')}</g>
{:else if step===16}
  {@const open=ease(p,.005,.105)}
  {@const pull=ease(p,.105,.23)}
  {@const stir=part(p,.235,.49)}
  {@const turn=part(p,.49,.79)}
  {@const insert=ease(p,.80,.91)}
  {@const shut=ease(p,.91,.995)}
  {@const front=pull-insert}
  {@const ox=326*front}
  <g transform="translate({ox} 0)"><KitchenOven setting="200°C" timing="60–90 min" heat={1} door={open-shut}>
    <g transform="translate({160-ox} {mix(112,122,front)}) scale({mix(.66,1,front)} {mix(.41,1,front)}) translate(-160 -119)">
      {@render panFood(1,stir,turn)}
      {#if stir>0 && stir<1}
        {@const depth=ease(stir,0,.09)-ease(stir,.91,1)}
        <g opacity={Math.min(1,depth*5)}><WoodenSpoon x={74+170*stir} y={112+14*Math.sin(stir*tau*2)-18*(1-depth)} angle={24+15*Math.sin(stir*tau*2)}/></g>
      {/if}
    </g>
  </KitchenOven></g>
{/if}
