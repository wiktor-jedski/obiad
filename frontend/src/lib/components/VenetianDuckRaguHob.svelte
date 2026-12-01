<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Transfer from './VenetianDuckRaguTransfer.svelte';
  import { pan, platter, browningPlate, leg, legs, spread, solids, onion, garlic } from './VenetianDuckRaguFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { mix, part, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const doses=[[-34,'#a86037'],[-20,'#a86037'],[18,'#f8ead2'],[31,'#f8ead2']] as const;
</script>

{#if step===5}
  {@const t=part(p,.015,.71)}
  {@const heat=ease(p,.16,.74)}
  <g transform="translate(160 101)">{@render pan(heat*.82,.84*ease(t,.65,.82))}</g>
  {@render oilMeasure(t,160,101)}
  <g opacity={ease(p,.71,.97)} fill="none" stroke="#f7dd8e" stroke-width="2"><path d="M111 104q8 1 17 -1m41 -10q8 -2 17 -.7m5 17 10 -2" transform="translate({2*Math.sin(20*p)} 0)"/></g>
{:else if step===6}
  {@const turns=4*part(p,.10,.55)}
  {@const k=Math.min(3,Math.floor(turns))}
  {@const f=turns-k}
  {@const cam=ease(p,.54,.66)}
  {@const cx=mix(160,105,cam)}
  {@const cy=mix(101,117,cam)}
  {@const size=mix(1,.73,cam)}
  {@const px=mix(405,240,cam)}
  <g transform="translate({cx} {cy}) scale({size})">{@render pan(.82,.84,ease(p,.06,.55))}</g>
  <g transform="translate({px} 133) scale(.71)">{@render browningPlate()}</g>
  {#if p<.635}
    <g transform="translate({cx} {cy}) scale({size})">
      {#each legs as l,i (l)}
        {@const turn=ease(turns-i,.22,.74)}
        {@const rise=Math.sin(turn*Math.PI)}
        {@const brown=.25*ease(p,.03,.20)+.75*ease(turn,.43,.85)}
        <g transform="translate({l[0]} {l[1]-12*rise}) rotate({l[2]+9*rise}) scale(.87 {.713*(1-.80*rise)})">{@render leg(brown,0,turn)}</g>
      {/each}
      {#if turns>0 && turns<4}
        {@const next=legs[Math.min(3,k+1)]}
        {@const swap=ease(f,.77,1)}
        {@const contact=ease(f,0,.2)-ease(f,.75,.9)}
        <g transform="translate({mix(legs[k][0],next[0],swap)} {mix(legs[k][1],next[1],swap)-15*(1-contact)-12*Math.sin(Math.PI*ease(f,.22,.74))}) rotate(-14) scale(.68)" opacity={ease(turns,0,.1)-ease(turns,3.83,4)}>{@render tongs(1-contact)}</g>
      {/if}
    </g>
  {:else}<Transfer progress={part(p,.655,.99)} fromPan={true} {cx} {cy} {size} {px} py={133} plateSize={.71}/>{/if}
  <g transform="translate(0 1) scale(.84)" opacity={1-cam}>{@render timer('10 min',part(p,.02,.56))}</g>
{:else if step>=7 && step<=9}
  {@const addOnion=step===7}
  {@const addGarlic=step===8}
  {@const powders=step===9}
  {@const settle=addOnion?ease(p,.02,.14):1}
  {@const cx=mix(105,160,settle)}
  {@const cy=mix(117,101,settle)}
  {@const size=mix(.73,1,settle)}
  {@const stir=part(p,powders?.49:.38,.96)}
  {@const a=stir*4*Math.PI}
  {@const sx=160+58*Math.sin(a)}
  {@const sy=101+12*Math.cos(a)}
  {@const food=part(p,addOnion?.14:.015,.40)}
  {@const trayX=134-90*ease(food,.65,1)}
  {@const trayY=56-31*ease(food,.65,1)}
  {@const soft=addOnion?ease(stir,.02,.88):1}
  <g transform="translate({cx} {cy}) scale({size})">{@render pan(mix(.82,.51,settle),.80,1)}</g>
  {#if addOnion && settle<1}
    <g transform="translate({240+165*settle} 133) scale(.71)">
      {@render browningPlate()}
      {#each spread as l (l)}<g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale(1 .82)">{@render leg(1,0,1)}</g>{/each}
    </g>
  {/if}
  {#if !powders && food<1}<g transform="translate({trayX} {trayY}) rotate({19*ease(food,.03,.33)})" opacity={(addOnion?ease(p,.09,.16):1)*(1-ease(food,.73,1))}>{@render platter(.78,.68)}</g>{/if}
  {#each solids as s (s.i)}
    {@const move=addOnion?ease(food,.11+.011*s.i,.36+.014*s.i):1}
    {@const dx=stir>0 && stir<1?8*Math.sin(a+s.i*.3)*Math.sin(stir*Math.PI):0}
    {#if !addOnion || p>=.09}<g transform="translate({mix(134+32*s.x,cx+size*(82*s.x+dx),move)} {mix(55+7*s.y+8*s.x*ease(food,.03,.33),cy+size*(17*s.y+dx*.20),move*move)}) rotate({s.angle})" opacity={addOnion?ease(p,.09,.16):1}>{@render onion(soft,powders?ease(stir,.06,.68):0)}</g>{/if}
    {#if !addOnion && s.i<20}
      {@const fall=addGarlic?ease(food,.12+.018*s.i,.38+.022*s.i):1}
      <g transform="translate({mix(134+29*s.x,160+77*s.x+3+dx,fall)} {mix(55+6*s.y+8*s.x*ease(food,.03,.33),100+16*s.y+dx*.2,fall*fall)}) rotate({s.angle})">{@render garlic()}</g>
    {/if}
  {/each}
  {#if powders}
    {#each doses as d,i (d)}
      {@const scoop=part(p,.015+i*.115,.13+i*.115)}
      {@const x=160+d[0]}
      {@const amount=ease(scoop,.36,.95)*(1-ease(stir,.04+i*.055,.47+i*.08))}
      {#if amount>0}<g transform="translate({x+12*stir} 100) scale({Math.sqrt(amount)} {amount})"><path d="M-12 2q2 -3 5 -4q3 -4 7 -3q3 .3 5 4l5 2q-9 5 -22 1Z" fill={d[1]} stroke="none"/></g>{/if}
      {#if scoop>0 && scoop<1}{@render powderSpoon(scoop,x,101,d[1])}{/if}
    {/each}
  {/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.1)-ease(stir,.86,1)}><WoodenSpoon x={sx} y={sy-25*(1-ease(stir,0,.11))} angle={23-16*Math.sin(a)}/></g>{/if}
  <g opacity={ease(stir,.07,.29)}>{@render steam(211,82,p)}</g>
  <g transform="translate(0 1) scale(.84)" opacity={ease(stir,0,.15)}>{@render timer(addOnion?'5 min':'1 min',stir)}</g>
{/if}
