<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { cx,cy,bx,by,bs,lamb,veg,centers,reserved,position,casserole,fat,bite,dose,spec,piles } from './TunisianLambSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const pulses=$derived(part(p,.06,.87)*centers.length);
  const k=$derived(Math.min(centers.length-1,Math.floor(pulses)));
  const phase=$derived(pulses-k);
  const f=$derived(step===3?part(p,.035,.94)*centers.length:0);
  const pick=$derived(Math.min(centers.length-1,Math.floor(f)));
  const tip=$derived(step===4?ease(p,.12,.38)-ease(p,.67,.91):0);
  const drained=$derived(step===4?ease(p,.42,.68):0);
  const panAngle=$derived(-29*tip);
  const panX=$derived(cx+6*tip);
  const panY=$derived(cy-42*tip);
  const waste=$derived(step===4?ease(p,.01,.16)-ease(p,.81,.98):0);
  const wasteX=$derived(mix(-35,45,waste));
  const addVeg=$derived(step===5?part(p,0,.47):1);
  const cook=$derived(step===5?ease(p,.48,.93):1);
  const turn=$derived(step===5?2*Math.PI*ease(p,.49,.93):0);
  const returnTime=$derived(step===6?part(p,0,.38):0);
  const raise=$derived(ease(returnTime,.015,.33));
  const leave=$derived(ease(returnTime,.85,1));
  const tilt=$derived(-50*ease(returnTime,.29,.57)*(1-leave));
  const lipX=$derived(mix(mix(bx-71*bs,166,raise),bx-71*bs,leave));
  const lipY=$derived(mix(mix(by,80,raise),by,leave));
  const pinchDust=[-7,-3,1,6,9,-5,2,5,-2,7];

  function pickup(j:number,t:number){
    const reach=ease(t,0,.25), lift=ease(t,.31,.49), carry=ease(t,.46,.74), away=j===centers.length-1?ease(t,.86,1):0;
    const start=j===0?centers[0]-12:bx+(.52*(centers[j-1]-cx));
    const end=bx+(.52*(centers[j]-cx));
    return {x:mix(mix(start,centers[j],reach),end,carry)+11*away,
      y:mix(mix(j===0?85:by-25,cy+3,reach)-26*lift,by-25,carry)-17*Math.sin(Math.PI*carry)-36*away};
  }
</script>

{#snippet reservedDish()}
  <g transform="translate({bx} {by}) scale({bs})">{@render bowl()}</g>
{/snippet}

{#snippet browning()}
  {@render casserole()}
  {@render fat(.96*ease(p,.22,.93))}
  {#each lamb as s (s.i)}
    {@const j=Math.floor(s.i/7)}
    {@const split=ease(pulses-j,.31,.8)}
    {@const cooked=ease(p,.12+.065*j,.68+.073*j)}
    <g transform="translate({mix(centers[j]+(s.x-centers[j])*.34,s.x,split)} {mix(cy-4+(s.y-cy)*.39,s.y,split)}) rotate({s.angle*split}) scale({s.size*mix(1.43,1,split)})">{@render bite('lamb',cooked,s.i)}</g>
  {/each}
  {@const press=ease(phase,.03,.32)-ease(phase,.62,.91)}
  {@const next=centers[Math.min(k+1,centers.length-1)]}
  {@const withdraw=ease(p,.86,.99)}
  <g opacity={1-withdraw}><WoodenSpoon x={mix(centers[k],next,ease(phase,.76,1))+8*ease(phase,.31,.59)*(1-ease(phase,.62,.89))+45*withdraw} y={cy-32+32*press-40*withdraw} angle={32-14*press}/></g>
  <g transform="translate(115 94)">{@render steam(p,.48*ease(p,.21,.9))}</g>
{/snippet}

{#snippet skim()}
  {@render casserole()}{@render fat(.96)}{@render reservedDish()}
  {#each lamb as s (s.i)}
    {@const j=Math.floor(s.i/7)}
    {#if f-j<.25}<g transform="translate({s.x} {s.y}) rotate({s.angle}) scale({s.size})">{@render bite('lamb',1,s.i)}</g>{/if}
  {/each}
  {@const t=f-pick}
  {@const tool=pickup(pick,t)}
  <g transform="translate({tool.x} {tool.y}) rotate({27*(ease(t,.72,.81)-ease(t,.9,1))}) scale(-.79 .79)" opacity={1-ease(p,.925,.96)}>{@render slotted()}</g>
  {#each lamb as s (s.i)}
    {@const j=Math.floor(s.i/7)}
    {@const u=part(f-j)}
    {#if u>=.25}
      {@const pos=pickup(j,u)}
      {@const snug=ease(u,.25,.36)}
      {@const fall=part(u,.75,.88)}
      {@const dest=reserved(s)}
      <g transform="translate({mix(pos.x+(s.x-centers[j])*mix(1,.83,snug),dest[0],fall)} {mix(pos.y-3+(s.y-cy)*mix(1,.28,snug),dest[1],fall*fall)}) rotate({s.angle}) scale({s.size*mix(1,.86,fall)})">{@render bite('lamb',1,s.i)}</g>
    {/if}
  {/each}
  {#if t>.34 && t<.58}
    {#each [-6,3,8] as dx,i (dx)}
      {@const drip=part(t,.34+i*.028,.50+i*.034)}
      {#if drip>0 && drip<1}<ellipse cx={tool.x+dx} cy={mix(tool.y+4,cy+4,drip)} rx="1.2" ry="2.4" fill="#dfb65f" stroke="none"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet discardFat()}
  <g transform="translate({wasteX} 144) scale(.43)">{@render bowl()}
    {#if drained>0}<ellipse rx={57*Math.sqrt(drained)} ry={11*drained} fill="#c79b50" stroke="#b18946"/><path d="M-34 -2q9 -3 20 -3" fill="none" stroke="#ffe0a2" opacity={drained}/>{/if}
  </g>
  <g transform="translate({panX} {panY}) rotate({panAngle}) translate({-cx} {-cy})">{@render casserole()}{@render fat(.96-.82*drained,tip)}</g>
  {@const head=ease(p,.35,.42)}
  {@const tail=ease(p,.65,.73)}
  {#if head>tail}
    {@const sx=panX-76*Math.cos(panAngle*Math.PI/180)}
    {@const sy=panY-76*Math.sin(panAngle*Math.PI/180)}
    <path d="M{sx} {sy} Q{sx-10} {sy+2} 48 144" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#e3bd70" stroke-width="4.6"/>
  {/if}
{/snippet}

{#snippet greens()}
  {#if addVeg<1}{@render feeder(addVeg)}{/if}
  {#each veg as s,i (s.i)}
    {@const xy=position(s,turn)}
    {@const y=xy[1]-(s.kind==='spinach'?(1-cook)*7:0)}
    <g transform={addVeg<1?transfer(addVeg,i,veg.length,xy[0],y,s.angle,s.size):`translate(${xy[0]} ${y}) rotate(${s.angle+13*Math.sin(turn)}) scale(${s.size})`}>{@render bite(s.kind,cook,s.i)}</g>
  {/each}
{/snippet}

{#snippet addBack()}
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale({bs}) translate(71 0)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each lamb as s (s.i)}
    {@const dest=reserved(s)}
    {@const at=.46+.24*(1-(s.i+.5)/lamb.length)}
    {@const slide=1-ease(returnTime,at-.14,at)}
    {@const fall=part(returnTime,at,at+.15)}
    {@const a=tilt*Math.PI/180}
    {@const dx=(dest[0]-bx+71*bs)*slide}
    {@const dy=(dest[1]-by)*slide}
    <g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),s.x,fall)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),s.y,fall*fall)}) rotate({s.angle+tilt*(1-fall)}) scale({s.size*mix(.86,1,fall)})">{@render bite('lamb',1,s.i)}</g>
  {/each}
{/snippet}

{#snippet seasonPot()}
  {#each spec as kind,j (kind)}
    {@const at=.33+.201*j}
    {@const t=part(p,at,at+.24)}
    {#if p>=at}
      {@const fall=ease(t,.33,.68)}
      {@const out=ease(t,.72,.97)}
      {@const x=piles[j][0]}
      {@const y=piles[j][1]}
      {@const enter=ease(t,0,.28)}
      {@const sx=x+8+28*(1-enter)+29*out}
      {@const sy=65-6*(1-enter)-6*out}
      {@const tipped=ease(t,.24,.45)-ease(t,.68,.92)}
      {@const angle=kind==='cumin'?18-25*tipped:-46*tipped}
      {@const dishSize=kind==='puree'?.34:.26}
      {@const slide=kind==='cumin'?0:71*dishSize*(1-ease(t,.24,.4))}
      {@const a=angle*Math.PI/180}
      {#if out<1}
        <g transform="translate({sx} {sy}) rotate({angle})" opacity={enter*(1-out)}>
          {#if kind==='cumin'}<g transform="scale(.82)">{@render spoon()}</g>
          {:else}<g transform="scale({dishSize}) translate(71 0)">{@render bowl()}</g>{/if}
        </g>
      {/if}
      <g transform="translate({mix(sx+slide*Math.cos(a),x,fall)} {mix(sy-3+slide*Math.sin(a),y,fall*fall)}) rotate({angle*(1-fall)}) scale({mix(j===2?.69:.79,1,fall)} {mix(.79,.65,fall)})" opacity={enter}>{@render dose(kind)}</g>
      {#if kind==='cumin' && fall>0}
        {#each pinchDust as d,i (i)}
          {@const g=part(t,.32+i*.014,.58+i*.02)}
          <ellipse cx={x+8+d-8*g} cy={mix(65,113+i%4,g*g)} rx="1.5" ry=".8" fill="#a77841" stroke="none"/>
        {/each}
      {/if}
    {/if}
  {/each}
{/snippet}

{@render burner(cx,179,step===2?1:step===4?0:step===3?.28:.65)}
{#if step===2}{@render browning()}
{:else if step===3}{@render skim()}
{:else}
  {#if step===4}{@render discardFat()}{:else}{@render casserole()}{@render fat(.14)}{/if}
  {#if step===4 || step===5}
    {@render reservedDish()}
    {#each lamb as s (s.i)}
      {@const dest=reserved(s)}
      <g transform="translate({dest[0]} {dest[1]}) rotate({s.angle}) scale({s.size*.86})">{@render bite('lamb',1,s.i)}</g>
    {/each}
  {/if}
  {#if step===5 || step===6}{@render greens()}{/if}
  {#if step===5}
    {@const use=ease(p,.44,.51)-ease(p,.91,.98)}
    {#if use>0}<g opacity={use}><WoodenSpoon x={cx+37*Math.cos(turn)+28*(1-use)} y={cy+10*Math.sin(turn)-30*(1-use)} angle={24+16*Math.sin(turn)}/></g>{/if}
    <g transform="translate(106 91)">{@render steam(p,.64*cook)}</g>
    <g opacity={ease(p,.43,.55)}>{@render clock(265,45,'5 min',cook)}</g>
  {:else if step===6}{@render addBack()}{@render seasonPot()}{/if}
{/if}
