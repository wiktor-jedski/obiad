<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { pasta, filling, pot, egg, elbow, custard, saltBowl, heap, cheddar, strands } from './MacaroniPieFood.svelte';

  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const grains=[-6,-3,0,3,6,9,12];
  const rad=Math.PI/180;
</script>

{#snippet pouringBowl(load:number,x:number,y:number,rim:number)}
  {@const leave=ease(load,.81,1)}
  {#if leave<1}
    <g opacity={1-leave} transform="translate({-12*leave} {-8*leave})">
      <g transform={tipPose(Math.min(load,.81),x,y,rim,71)}>{@render bowl()}</g>
    </g>
  {/if}
{/snippet}

{#snippet boil()}
  {@const load=part(p,.19,.68)}
  {@const soft=ease(p,.53,.94)}
  {@const scoop=ease(p,.015,.11)}
  {@const tip=ease(p,.105,.17)}
  {@const away=ease(p,.22,.33)}
  {@const sx=mix(265,175,scoop)}
  {@const sy=mix(136,58,scoop)-15*Math.sin(Math.PI*scoop)}
  {@render burner(151,168,.84)}
  <g transform="translate(151 112)">{@render pot('#9cc6c6')}</g>
  {@render pouringBowl(load,128,63,38)}
  {#each pasta as s (s.i)}
    {@const wiggle=soft*Math.sin(p*24+s.i*.7)}
    <g transform="{feedPose(load,128,63,38,s.x,s.y,s.i/37,151+50*s.x+wiggle,111+10*s.y+wiggle*.55)} rotate({s.angle}) scale({.59+.1*soft})">{@render elbow(soft)}</g>
  {/each}
  <g transform="translate(151 112)">{@render ripples(p,.96)}</g>
  {@render steam(170,93,p)}
  <g transform="translate(268 140) scale(.43 .39)">{@render saltBowl(1-.48*ease(p,0,.06))}</g>
  {#if away<1}
    <g transform="translate({sx+53*away} {sy-33*away}) rotate({-27+57*tip}) scale(.67)" opacity={1-away}>
      {@render spoon()}
      {#if p<.21}<path d="M-12 1 q2 -4 5 -5 q4 -4 8 -1 l8 1 q-3 6 -14 7Z" fill="#fff9e9" stroke="#b6b09b" stroke-width="1" opacity={1-ease(p,.12,.21)} />{/if}
    </g>
    {#each grains as x,i (x)}
      {@const f=part(p,.13+i*.009,.197+i*.009)}
      {#if f>0 && f<1}<path d="m{175+x*(.28+f*.7)} {60+51*f*f} 1.5 -1 1.3 1 -1.6 1.3Z" fill="#fffbea" stroke="#d5cfb9" stroke-width=".45" />{/if}
    {/each}
  {/if}
  <g opacity={ease(p,.46,.59)}>{@render clock(263,52,'≈8 min',part(p,.51,.96))}</g>
{/snippet}

{#snippet drainReturn()}
  {@const move=ease(p,.40,.65)}
  {@const potX=mix(139,191,move)}
  {@const potY=mix(75,125,move)}
  {@const ps=mix(.75,1,move)}
  {@const tilt=36*(ease(p,.025,.14)-ease(p,.39,.61))}
  {@const cap=1-ease(p,.12,.42)}
  {@const lift=ease(p,.52,.73)}
  {@const out=ease(p,.92,1)}
  {@const lipX=mix(167,142,lift)+48*out}
  {@const lipY=mix(114,84,lift)-28*out}
  {@const ca=-42*(ease(p,.64,.76)-ease(p,.93,1))}
  {@const drips=ease(p,.16,.23)-ease(p,.42,.55)}
  <g opacity={1-move}>{@render basin()}</g>
  <g transform="translate({potX} {potY}) rotate({tilt}) scale({ps}) translate(-65 0)">
    {@render pot('#88786b')}
    {#if cap>0}
      <clipPath id="{id}-water"><ellipse rx="60" ry="15" /></clipPath>
      <rect x={60-122*cap} y="-15" width="122" height="30" clip-path="url(#{id}-water)" fill="#accdca" stroke="none" />
    {/if}
  </g>
  {@render stream('M139 75 Q167 84 192 113',.12,.426,p,'#a5c9ca',6.9)}
  {@render stream('M139 75 Q168 85 192 112',.12,.424,p,'#d7e8dd',2)}
  <g transform="translate({lipX} {lipY}) rotate({ca}) scale(.8) translate(60 0)" opacity={1-out}>{@render colander()}</g>
  {#if drips>0}<g fill="#a2cccf" stroke="#74a5af" stroke-width=".75" opacity={drips}>
    {#each [-18,-9,2,12,24] as x,i (x)}
      {@const f=(p*9+i*.22)%1}
      <path d="M{214+x} {147+21*f*f-x*x*.007} q-3 3.8 -.8 5 q3.6 1.2 .8 -5Z" />
    {/each}
  </g>{/if}
  {#each pasta as s (s.i)}
    {@const at=.117+.143*s.i/37}
    {@const slip=ease(p,at-.075,at)}
    {@const f=part(p,at,at+.135)}
    {@const back=.715+.106*s.i/37}
    {@const slide=ease(p,back-.11,back)}
    {@const r=part(p,back,back+.118)}
    {@const dx=(-65+s.x*50)*ps*(1-slip)}
    {@const dy=(10*s.y-1)*ps*(1-slip)}
    {@const ex=(60+49*s.x)*.8*(1-slide)}
    {@const ey=(8*s.y-2)*.8*(1-slide)}
    {@const onPotX=potX+dx*Math.cos(tilt*rad)-dy*Math.sin(tilt*rad)}
    {@const onPotY=potY+dx*Math.sin(tilt*rad)+dy*Math.cos(tilt*rad)}
    {@const inColX=lipX+ex*Math.cos(ca*rad)-ey*Math.sin(ca*rad)}
    {@const inColY=lipY+ex*Math.sin(ca*rad)+ey*Math.cos(ca*rad)}
    {@const x=mix(mix(onPotX,inColX,f),126+50*s.x,r)}
    {@const y=mix(mix(onPotY,inColY,f*f),125+10*s.y-1.9*(1-s.x*s.x),r*r)}
    <g transform="translate({x} {y}) rotate({s.angle+tilt*(1-f)+ca*f*(1-r)}) scale({.57+.12*r})">{@render elbow()}</g>
  {/each}
  <g opacity={.8}>{@render steam(mix(106,126,move),mix(51,99,move),p)}</g>
{/snippet}

{#snippet mixIn()}
  {@const fat=step===5}
  {@const grated=step===7}
  {@const stirring=part(p,fat?.28:grated?.43:.47,.98)}
  {@const down=ease(stirring,0,.16)-ease(stirring,.86,1)}
  {@const angle=stirring*6*Math.PI}
  {@const blended=ease(stirring,.17,.84)}
  {@const coat=fat?0:grated?blended:1}
  {@const wet=step===10?ease(p,.18,.59):0}
  <g transform="translate(149 116) scale(1.12)">
    {@render pot('#a28765')}
    {@render filling(angle,down,coat,fat?blended:1,wet)}
  </g>
  <g opacity=".65">{@render steam(167,93,p)}</g>
  {#if fat}
    {@const tilt=ease(p,.025,.19)}
    {@const fall=part(p,.165,.31)}
    {@const leave=ease(p,.23,.39)}
    {#if leave<1}<g transform="translate({127-41*leave} {64-31*leave}) rotate({24*tilt}) scale(.88)" opacity={1-leave}>{@render spoon()}</g>{/if}
    {#if blended<1}<g transform="translate({mix(126,139,fall)+13*Math.sin(angle)*down} {mix(62,115,fall*fall)+2*down*Math.cos(angle)}) rotate({15*tilt-15*fall}) scale({.74*(1-blended)})">{@render butter()}</g>{/if}
    {#if blended>0 && blended<1}<path d="M128 114 q9 -6 21 -3 t21 1 q5 4 -14 6" stroke="#f9d980" stroke-width="2.9" fill="none" opacity={Math.sin(Math.PI*blended)} />{/if}
  {:else if grated}
    {@const load=part(p,0,.61)}
    {@render pouringBowl(load,133,61,44)}
    {#if blended<1}{#each strands as s (s.i)}
      <g transform="{feedPose(load,133,61,44,s.x,s.y,s.i/50,149+s.x*52+12*down*Math.sin(angle),114+s.y*11+down*Math.cos(angle)*2)} rotate({s.angle+22*down*Math.sin(angle)}) scale({.8-.22*blended})" opacity={1-blended}>{@render cheddar(s.i)}</g>
    {/each}{/if}
    <g transform="translate(276 144) scale(.43 .41)">{@render bowl()}{@render heap(true)}</g>
  {:else}
    {@const tilt=ease(p,.015,.16)-ease(p,.50,.66)}
    {@const left=1-ease(p,.125,.51)}
    {@const leave=ease(p,.54,.69)}
    {#if leave<1}
      <g transform="translate({132-26*leave} {61-20*leave}) rotate({42*tilt}) scale(.56) translate(-71 0)" opacity={1-leave}>
        {@render bowl()}{#if left>0}<g transform="translate({53*(1-left)} 0) scale({left} {Math.sqrt(left)})">{@render egg(1,1,1)}</g>{/if}
      </g>
    {/if}
    {@render stream('M132 61 Q146 80 133 113',.125,.54,p,custard,6)}
    {#if wet>0 && blended<1}<path d="M132 113 q-3 -4 5 -4 q8 0 11 2 q13 3 21 3 q4 4 -7 5 q-12 1 -19 -2 q-18 1 -19 -2Z" fill="#f2d89e" stroke="none" opacity={wet*(1-blended)} />{/if}
  {/if}
  {#if down>0}<g opacity={Math.min(1,down*2.7)}><WoodenSpoon x={152+39*down*Math.sin(angle)+27*(1-down)} y={115+7*Math.cos(angle)*down-43*(1-down)} angle={26+13*down*Math.sin(angle)} /></g>{/if}
{/snippet}

{#if step===2}{@render boil()}
{:else if step===4}{@render drainReturn()}
{:else}{@render mixIn()}{/if}
