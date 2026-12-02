<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sesame } from './SesameCucumberSaladFood.svelte';
  import { greens, cuts, mound, saladBit, dressing, slice, inBowl, onPlatter } from './VietnamesePorkSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const portions=[[-42,-6],[-15,-8],[13,-8],[36,-4],[-44,4],[-21,4],[4,4],[22,4],[42,4]];
  const sx=158,sy=138;
</script>

{#snippet platter(pooled=0)}
  <g transform="translate({sx} {sy}) scale(1.71 1.77)">{@render plate()}
    {#if pooled>0}<g transform="scale({Math.sqrt(pooled)} {Math.sqrt(pooled)})"><path d="M-48 1Q-43 -6 -31 -7Q-8 -14 14 -9Q34 -9 46 -3Q54 0 42 5Q24 12 4 11Q-16 14 -35 7Q-52 7 -48 1Z" fill="#bb8b55" opacity=".64" stroke="#b18958" stroke-width=".65"/></g>{/if}
  </g>
{/snippet}
{#snippet porkBowl(x:number,y:number,s:number,juice:number)}
  <g transform="translate({x} {y}) scale({s})">{@render bowl()}{@render dressing(juice*.64,.22)}</g>
{/snippet}
{#if step===24}
  {@const feed=part(p,.035,.39)}{@const tilt=ease(feed,.04,.22)}{@const clear=ease(feed,.84,1)}
  {@const sauce=part(p,.41,.62)}{@const carry=ease(sauce,0,.24)-ease(sauce,.74,.98)}{@const drain=ease(sauce,.34,.72)}
  {@const stir=part(p,.62,.97)}{@const a=stir*2*Math.PI}{@const lift=(Math.sin(2*Math.PI*stir)**2)}
  <g transform="translate(159 130) scale(1.28 1.14)">{@render bowl()}{@render dressing(.38*drain,.8)}</g>
  {#if clear<1}<g transform="translate({126-40*clear} {68-19*clear}) rotate({25*tilt}) scale(.98 .83) translate(-59 0)" opacity={1-clear}>{@render plate()}</g>{/if}
  {#each greens as s (s.i)}
    {@const h=portions[s.kind]}{@const cut=.21+.44*(1-(h[0]+s.x*9+56)/110)}
    {@const slide=ease(feed,cut-.17,cut)}{@const fall=ease(feed,cut,cut+.23)}
    {@const dx=s.x*Math.cos(a)-s.y*Math.sin(a)}{@const dy=s.x*Math.sin(a)+s.y*Math.cos(a)}
    {@const arc=lift*(.28+.72*(1+Math.sin(2.4*s.i+a))*.5)}
    {@const off=(-58+h[0]+s.x*11)*(1-slide)}
    <g transform="translate({mix(126+off,159+dx*(78+7*arc),fall)} {mix(68+off*.41*tilt+(h[1]+4*s.y)*(1-slide),130+dy*18-11*(1-Math.abs(dx))-33*arc,fall*fall)}) rotate({mix(s.angle*.42+17*tilt,s.angle+(a-2*Math.PI)*9*lift+arc*33,fall)}) scale({mix(.65,1,fall)})">
      {@render saladBit(s.kind,s.i)}{#if s.i%7===0 && drain>0}<g opacity={drain} transform="translate(3 1) scale(.67)">{@render sesame(s.i)}</g>{/if}
    </g>
  {/each}
  {@const lipX=mix(217,172,carry)}{@const lipY=mix(56,76,carry)}
  {#if sauce<1}<g transform="translate({lipX} {lipY}) rotate({-27*carry}) scale(.56) translate(68 0)" opacity={1-ease(sauce,.80,1)}>
    {@render bowl()}{@render dressing(.5*(1-drain))}
  </g>{/if}
  {#if sauce>.25 && sauce<.82}{@const hh=part(sauce,.25,.37)}{@const tail=part(sauce,.69,.82)}<path d="M{lipX} {lipY}Q{lipX-5} 90 163 123" fill="none" stroke="#b4844a" stroke-width="4.3" pathLength="1" stroke-dasharray="{hh-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {#if stir>0 && stir<1}
    {@const touch=ease(stir,0,.09)-ease(stir,.91,1)}
    {#each [-1,1] as side (side)}<g transform="translate({159+side*(42-18*lift)} {126-21*lift-24*(1-touch)}) scale({side*.64} .64) rotate(14)" opacity={touch}>{@render spoon()}</g>{/each}
  {/if}
{:else if step===25}
  {@const stage=ease(p,.02,.16)}{@const tilt=ease(p,.17,.27)}{@const out=ease(p,.46,.54)}
  {@const bs=mix(1.28,.72,stage)}{@const bx=mix(159,72,stage)}{@const by=mix(130,53,stage)}
  <g opacity={stage}>{@render platter()}</g>
  <g transform="translate({bx-28*out} {by-18*out}) rotate({26*tilt}) scale({bs} {mix(1.14,.68,stage)})" opacity={1-out}>{@render bowl()}</g>
  {#each greens as s (s.i)}
    {@const slide=ease(p,.165+.085*(1-s.x),.24+.085*(1-s.x))}{@const fall=ease(p,.24+.085*(1-s.x),.35+.085*(1-s.x))}
    {@const dx=mix(s.x*78*(bs/1.28),63*bs,slide)}{@const dy=(18*s.y-11*(1-Math.abs(s.x)))*mix(1,.62,stage)*(1-slide)}
    {@const rad=26*tilt*Math.PI/180}{@const finalY=sy+s.y*18-11*(1-Math.abs(s.x))}
    <g transform="translate({mix(bx+dx*Math.cos(rad)-dy*Math.sin(rad),sx+s.x*78,fall)} {mix(by+dy*Math.cos(rad)+dx*Math.sin(rad),finalY,fall*fall)}) rotate({s.angle+26*tilt*(1-fall)}) scale({mix(mix(1,.62,stage),1,fall)})">{@render saladBit(s.kind,s.i)}
      {#if s.i%7===0}<g transform="translate(3 1) scale(.67)">{@render sesame(s.i)}</g>{/if}
    </g>
  {/each}
  {@const show=ease(p,.18,.35)}{@const time=7*part(p,.49,.977)}
  <g opacity={show}>
    {@render porkBowl(247,60,.68,1)}
    {#each cuts as i (i)}
      {@const k=i%7}{@const f=part(time-k)}{@const first=i<7}{@const mv=first?ease(f,.12,.43):ease(f,.60,.92)}
      {@const w=inBowl(i)}{@const dest=onPlatter(i)}
      <g transform="translate({mix(247+.68*w.x,sx+dest.x,mv)} {mix(57+.68*w.y,sy+dest.y,mv)-14*Math.sin(Math.PI*mv)}) rotate({mix(-8,-22+(i%3)*3,mv)}) scale({mix(.65,1.05,mv)})">{@render slice(i,1)}</g>
    {/each}
    {#if time>0 && time<7}
      {@const k=Math.min(6,Math.floor(time))}{@const f=time-k}{@const first=f<.52}{@const i=first?k:k+7}{@const w=inBowl(i)}{@const dest=onPlatter(i)}
      {@const mv=first?ease(f,.12,.43):ease(f,.60,.92)}{@const hold=first?ease(f,0,.12)-ease(f,.43,.52):ease(f,.52,.60)-ease(f,.92,1)}
      <g transform="translate({mix(247+.68*w.x,sx+dest.x,mv)+5} {mix(57+.68*w.y,sy+dest.y,mv)-14*Math.sin(Math.PI*mv)-13*(1-hold)}) scale(.58)" opacity={hold}>{@render tongs(1-hold)}</g>
    {/if}
  </g>
{:else if step===26}
  {@const time=2*part(p,.035,.95)}{@const i=Math.min(1,Math.floor(time))}{@const f=time-i}
  {@const scoop=ease(f,.06,.20)}{@const move=ease(f,.20,.48)}{@const spill=ease(f,.53,.76)}{@const back=ease(f,.80,.99)}
  {@const served=(i+spill)/2}{@const remain=1-(i+scoop)/2}{@const out=ease(p,.95,1)}
  {@render platter(served)}
  <g transform="translate({sx} {sy})">{@render mound(0,0,1)}</g>
  {#each cuts as n (n)}{@const v=onPlatter(n)}
    <g transform="translate({sx+v.x} {sy+v.y}) rotate({-22+(n%3)*3}) scale(1.05)">{@render slice(n,1)}</g>
  {/each}
  {#each [0,1] as pass (pass)}
    {@const wet=ease(time-pass,.62,.84)}{@const x=pass===0?sx-43:sx+2}{@const y=sy+(pass===0?-14:0)}
    {#if wet>0}<path d="M{x} {y}q11 6 22 1t24 .2" fill="none" stroke="#b17d43" stroke-width="2.3" pathLength="1" stroke-dasharray="{wet} 2" opacity=".85"/>{/if}
  {/each}
  <g transform="translate({25*out} {-12*out})" opacity={1-out}>{@render porkBowl(247,60,.68,remain)}</g>
  {@const tx=(i===0?sx-43:sx+2)+46*spill}{@const ty=sy+(i===0?-14:0)}
  {@const x=mix(mix(247,tx,move),247,back)}{@const y=mix(mix(55-11*(1-scoop),ty-29,move),53,back)-26*Math.sin(Math.PI*move)-19*Math.sin(Math.PI*back)}
  {#if time<2}<g transform="translate({x} {y}) rotate({-44*(ease(f,.48,.56)-ease(f,.78,.85))}) scale(.81)">{@render spoon()}
    <ellipse rx={11*scoop*(1-spill)} ry={4.5*scoop*(1-spill)} transform="rotate(-20)" fill="#ab7944" stroke="none"/>
  </g>{/if}
  {#if f>.51 && f<.84}{@const head=part(f,.51,.61)}{@const tail=part(f,.74,.84)}<path d="M{x-5} {y+4}Q{x-4} {y+16} {tx} {ty}" fill="none" stroke="#b2814a" stroke-width="3.1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/if}
