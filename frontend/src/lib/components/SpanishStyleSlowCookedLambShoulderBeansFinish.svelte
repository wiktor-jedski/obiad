<svelte:options namespace="svg" />
<script lang="ts">
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { potBed, additions } from './SpanishStyleSlowCookedLambShoulderBeansBraise.svelte';
  import { bone, shoulder, shreds, scores, strips, pulses, leaves, pulse } from './SpanishStyleSlowCookedLambShoulderBeansFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-40,-19,-5,9,22,34];
  const bands=edges.slice(0,-1);
  const rowLength=[42,56,60,55,43];
  const serving=pulses.filter(s=>s.i%2===0);
  const leftInPot=pulses.filter(s=>s.i%2!==0);
</script>

{#if step===21}
  {@const lift=ease(p,.08,.28)}
  {@const focus=ease(p,.25,.36)}
  {@const bx=mix(210,160,focus)}
  {@const by=mix(140,126,focus)}
  {@const size=mix(.66,1.10,focus)}
  {@const sx=mix(73,bx,lift)}
  {@const sy=mix(83,by-1,lift)-40*Math.sin(lift*Math.PI)}
  {@const work=5*part(p,.36,.95)}
  {@const k=Math.min(4,Math.floor(work))}
  {@const f=work-k}
  {@const draw=ease(f,.21,.76)}
  {@const reset=ease(f,.78,.995)}
  {@const next=Math.min(4,k+1)}
  <g transform="translate({73-133*focus} 88) scale(.60)" opacity={1-focus}>{@render potBed(1,1)}{@render additions(1)}</g>
  <g transform="translate({bx} {by}) scale({size}) translate(-160 -122)">{@render board()}</g>
  {#if lift<1}{@render movingJoint(sx,sy,mix(.56,.76,lift))}
  {:else}
    <defs><g id="{id}-joint">{@render shoulder(id,scores.length,1,1,false)}</g></defs>
    <g transform="translate({sx} {sy}) scale({mix(.76,1.08,focus)})">
      <g transform="translate({7*ease(work,3.8,4.9)} {5*ease(work,3.8,4.9)})">{@render bone()}</g>
      {#each bands as top,row (top)}
        {@const pulled=ease(work-row,.21,.76)}
        {#if pulled<1}
          {#each [-1,1] as side (side)}
            {@const edge=70*pulled}
            <clipPath id="{id}-{row}-{side}"><rect x={side===1?edge:-72} y={top} width={72-edge} height={edges[row+1]-top}/></clipPath>
            <g clip-path="url(#{id}-{row}-{side})"><use href="#{id}-joint"/></g>
          {/each}
        {/if}
        {#each strips as s (s.i)}
          {#if s.group===row}
            {@const j=s.i%11}
            {@const xx=(j/10-.5)*2*rowLength[row]}
            {@const torn=ease(pulled,Math.abs(xx)/83,Math.abs(xx)/83+.20)}
            {#if torn>0}<g transform="translate({xx+(xx<0?-1:1)*9*torn} {(top+edges[row+1])/2+7*s.y+(row-2)*1.95*torn}) rotate({s.angle*.50+13*s.x*torn}) scale({.77*torn} {.91*torn})">{@render shreds(s.i,s.long)}</g>{/if}
          {/if}
        {/each}
      {/each}
      {#if p>=.32 && p<.99}
        {#each [-1,1] as side (side)}
          {@const dx=mix(side*(4+rowLength[k]*draw),side*4,reset)}
          {@const dy=mix((edges[k]+edges[k+1])/2,(edges[next]+edges[next+1])/2,reset)}
          <g transform="translate({dx} {dy-13*(1-ease(f,0,.19))-16*Math.sin(reset*Math.PI)-24*ease(p,.925,.99)}) rotate({side*33-24+side*7*draw}) scale(.83)" opacity={ease(p,.32,.36)-ease(p,.94,.99)}>{@render fork()}</g>
        {/each}
      {/if}
    </g>
  {/if}
  {#if p<.33}<g transform="translate({sx+9} {sy-9-23*(1-ease(p,.01,.08))-22*ease(p,.28,.33)}) scale(.71)" opacity={1-ease(p,.29,.33)}>{@render tongs(1-ease(p,.03,.08)+ease(p,.28,.32))}</g>{/if}
{:else if step===22}
  {@const toss=ease(p,.04,.16)}
  {@const stir=part(p,.14,.38)}
  {@const theta=4*Math.PI*stir}
  {@const arrange=ease(p,.32,.46)}
  {@const finish=ease(p,.87,.99)}
  {@const px=mix(150,72,arrange)-170*finish}
  {@const py=mix(119,103,arrange)}
  {@const ps=mix(.98,.59,arrange)}
  {@const plateX=mix(373,221,arrange)-61*finish}
  {@const plateY=145-10*finish}
  {@const plateS=.99+.44*finish}
  {@const scoop=ease(p,.455,.54)}
  {@const go=ease(p,.535,.659)}
  {@const tip=ease(p,.652,.712)}
  {@const lx=mix(px,plateX-5,go)}
  {@const ly=mix(py,plateY-17,go)-36*Math.sin(go*Math.PI)-23*(1-scoop)}
  {@const meat=ease(p,.755,.855)}
  {@const trayX=242+143*(1-arrange)+145*finish}
  {@const trayY=56}
  <g transform="translate({px} {py}) scale({ps})" opacity={1-finish}>
    {@render potBed(1,1)}
    {#each leftInPot as s (s.i)}<g transform="translate({73*(s.x*Math.cos(theta)-s.y*Math.sin(theta))} {15*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}) rotate({s.angle+16*Math.sin(theta)})">{@render pulse(s.i,1)}</g>{/each}
    {#if p<.21}<g transform="translate({-31-40*ease(p,.15,.21)} {-44-13*ease(p,.15,.21)}) rotate({18*toss}) scale(.34)" opacity={1-ease(p,.15,.21)}>{@render plate()}</g>{/if}
    {#each leaves as g (g.i)}
      {@const fall=part(p,.04+g.i*.002,.135+g.i*.002)}
      <g transform="translate({mix(-31+19*g.x,71*(g.x*Math.cos(theta)-g.y*Math.sin(theta)),fall)} {mix(-44+3*g.y,14*(g.y*Math.cos(theta)+g.x*Math.sin(theta)),fall*fall)}) scale(.83)">{@render herbs(g.i)}</g>
    {/each}
  </g>
  {#if arrange>0}<g transform="translate({trayX} {trayY}) scale(.48 .47) translate(-160 -122)" opacity={arrange*(1-finish)}>{@render board()}</g>{/if}
  <g transform="translate({plateX} {plateY}) scale({plateS} {plateS*1.12})">{@render plate()}
    {#if tip>0}<g transform="translate(-2 -2) scale({tip})"><path d="M-54 1q-2 -8 18 -11q18 -7 38 -3q18 -5 33 .3q19 1 21 9q-.6 7 -22 11q-15 5 -34 3q-29 3 -48 -4Z" fill="#b68147" stroke="#a57143" stroke-width="1"/></g>{/if}
  </g>
  {#if p>.40 && p<.76}<g transform="translate({lx} {ly-29*ease(p,.72,.76)}) rotate({37*tip}) scale(.99) translate(11 1)" opacity={ease(p,.40,.46)-ease(p,.72,.76)}><KitchenLadle full={scoop*(1-tip)} liquid="#b9844c"/></g>{/if}
  {#each serving as s (s.i)}
    {@const collect=ease(p,.465,.54)}
    {@const pour=part(p,.654+.022*(1+s.x)/2,.703+.024*(1+s.x)/2)}
    {@const fromX=px+ps*73*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const fromY=py+ps*15*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
    {@const dishX=plateX+plateS*(57*s.x-1)}
    {@const dishY=plateY+plateS*(14*s.y-1)}
    <g transform="translate({mix(mix(fromX,lx+8*s.x,collect),dishX,pour)} {mix(mix(fromY,ly-2+2*s.y,collect),dishY,pour*pour)}) rotate({s.angle+16*Math.sin(theta)}) scale({mix(mix(ps,.42,collect),plateS*1.01,pour)})">{@render pulse(s.i,1)}{#if s.i%3===0 && pour>0}<g transform="translate(4 -1) scale(.78)" opacity={pour}>{@render herbs(s.i)}</g>{/if}</g>
  {/each}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.08)-ease(stir,.85,1)}><WoodenSpoon x={px+42*Math.sin(theta)*ps} y={py+9*Math.cos(theta)*ps-25*(1-ease(stir,0,.09))-25*ease(stir,.87,1)} angle={26+18*Math.sin(theta)}/></g>{/if}
  {#each strips as s (s.i)}
    {@const portion=s.i%2===0}
    {@const carried=portion?meat:0}
    {@const xx=mix(trayX+36*s.x,plateX+plateS*(13+34*s.x),carried)}
    {@const yy=mix(trayY+8*s.y,plateY+plateS*(-7+8*s.y),carried)-23*Math.sin(carried*Math.PI)}
    {#if arrange>0 && (portion || finish<1)}<g transform="translate({xx} {yy}) rotate({s.angle*.58}) scale({mix(.58,plateS*.84,carried)})" opacity={arrange*(portion?1:1-finish)}>{@render shreds(s.i,s.long)}</g>{/if}
  {/each}
  {#if p>.70 && p<.90}<g transform="translate({mix(trayX,plateX+13,meat)} {mix(trayY,plateY-7,meat)-23*Math.sin(meat*Math.PI)-17*(1-ease(p,.70,.755))-17*ease(p,.855,.90)}) scale(.70)" opacity={ease(p,.70,.74)-ease(p,.86,.90)}>{@render tongs(1-ease(p,.72,.755)+ease(p,.855,.89))}</g>{/if}
  {#if finish>0}<g opacity={finish*.7}>{@render steam(plateX-21,plateY-19,p)}{@render steam(plateX+30,plateY-23,p+.23)}</g>{/if}
{/if}
{#snippet movingJoint(x:number,y:number,s:number)}<g transform="translate({x} {y}) scale({s})">{@render shoulder(id,scores.length,1,1)}</g>{/snippet}
