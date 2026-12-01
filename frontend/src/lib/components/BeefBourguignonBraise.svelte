<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { casserole, morsel, stew, sauce, enamelFoil } from './BeefBourguignonFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sectors=Array.from({length:16},(_,i)=>{
    const a=2*Math.PI*i/16,b=2*Math.PI*(i+1)/16;
    return {i,dx:Math.cos((a+b)/2),dy:Math.sin((a+b)/2),path:`M0 0 L${190*Math.cos(a)} ${65*Math.sin(a)} L${190*Math.cos(b)} ${65*Math.sin(b)}Z`};
  });
  const crustX=[-65,-42,-20,1,25,48,68];
  const potX=107,potY=113,scale=.70,plateX=240,plateY=130;
</script>

{#snippet base(level:number,rich:number, heat:number)}
  {@render casserole(heat,'#965938')}<g transform="translate(160 93)">{@render sauce(level,rich)}</g>
{/snippet}
{#snippet solids(depth:number, wave=0)}
  {#each stew as s,i (s)}<g transform="translate({160+s.x+wave*Math.sin(i)} {93+s.y+wave*.5*Math.cos(i)}) rotate({s.a}) scale(1 {s.k==='beef'?1:1-.20*depth})">{@render morsel(s.k,i,1,depth)}</g>{/each}
{/snippet}
{#snippet wineAndWater()}
  {@const wine=part(p,.015,.59)}
  {@const water=part(p,.60,.97)}
  {@const level=.40+.48*ease(wine,.22,.8)+.12*ease(water,.22,.8)}
  {@render base(level,.40*(1-ease(wine,.22,.8)),.52)}{@render solids(.20+.69*(level-.40)/.6)}
  {#if p<.60}<g opacity={1-ease(p,.56,.60)}>{@render cupPour(wine,154,53,143,93,'#873a50',1,1.08)}</g>
  {:else if p<.99}<g opacity={ease(p,.60,.63)-ease(p,.955,.99)}>{@render cupPour(water,182,55,167,94,'#afd3d2',.58,.78)}</g>{/if}
{/snippet}
{#snippet boilAndScrape()}
  {@const heat=ease(p,.03,.45)}
  {@const touch=ease(p,.14,.26)-ease(p,.88,.99)}
  {@const sweep=part(p,.27,.87)}
  {@const sx=mix(87,234,sweep)}
  {@render base(1,.08+.48*sweep,.48+.50*heat)}
  {@render solids(.85,1.4*Math.sin(sweep*2*Math.PI))}
  <g transform="translate(160 93)">{@render bubbling(p,.87*heat)}{@render vapour(p,.63*heat)}</g>
  <path d="M{sx-23} 100 q10 -5 27 -3 l3 5 q-12 5 -30 3Z" fill="#9c7658" stroke="#bd8966" stroke-width="1" opacity={touch*.82}/>
  {#each crustX as cx,i (cx)}
    {@const release=part(sx-160,cx-3,cx+22)}
    <path d="M-5 0l3 -2 4 .5 2 -1 3 2 -3 2 -4 -.2Z" transform="translate({160+cx+8*release} {101+i%2-9*release}) rotate({(i%3)*12-47*release}) scale({1-.5*release})" fill="#673c29" stroke="#8c563b" stroke-width=".7" opacity={1-release}/>
  {/each}
  {#if touch>0}<g opacity={touch}><WoodenSpoon x={sx} y={98-33*(1-touch)} angle={33-8*Math.sin(sweep*Math.PI)}/></g>{/if}
{/snippet}
{#snippet ovenHeat()}
  {@const h=ease(p,.03,.86)}
  <KitchenOven heat={h} setting="150°C" fanSetting="130°C" />
{/snippet}
{#snippet sheet()}
  <g transform="scale(1.05 1.18)">{@render enamelFoil()}</g>
{/snippet}
{#snippet fittedFoil()}
  <g clip-path="url(#{id}-oval)">{@render sheet()}</g><ellipse rx="92" ry="22" fill="none" stroke="#9caeb0" stroke-width="1.6"/>
{/snippet}
{#snippet foilContact()}
  {@const unroll=ease(p,.02,.28)}
  {@const tear=ease(p,.27,.36)}
  {@const lay=ease(p,.37,.57)}
  {@const cut=part(p,.61,.955)}
  {@const a=cut*2*Math.PI}
  {@const y=53+40*lay}
  {@render base(1,.56,0)}{@render solids(.86)}
  <defs>
    <clipPath id="{id}-unrolled"><rect x="-125" y="-42" width={16+234*unroll} height="84"/></clipPath>
    <mask id="{id}-trim" maskUnits="userSpaceOnUse" x="-140" y="-70" width="280" height="140"><rect x="-140" y="-70" width="280" height="140" fill="white" stroke="none"/><ellipse rx="92" ry="22" fill="black" stroke="none"/></mask>
    {#each sectors as s (s.i)}<clipPath id="{id}-w{s.i}"><path d={s.path}/></clipPath>{/each}
  </defs>
  <g transform="translate(160 {y})">
    {#if p<.60}<g clip-path="url(#{id}-unrolled)">{@render sheet()}</g>
    {:else}
      {@render fittedFoil()}
      {#each sectors as s (s.i)}
        {@const drop=ease(16*cut,s.i+.72,s.i+1)}
        {#if drop<1}<g transform="translate({s.dx*13*drop} {(25+s.dy*8)*drop})" opacity={1-drop}><g clip-path="url(#{id}-w{s.i})"><g mask="url(#{id}-trim)">{@render sheet()}</g></g></g>{/if}
      {/each}
    {/if}
  </g>
  {#if tear<1}<g transform="translate({51+224*unroll+33*tear} {53-27*tear}) rotate(8)" opacity={1-tear}><path d="M-8 -35q8 -5 16 0v67q-9 5 -16 0Z" fill="#acbac0" stroke="#647781"/><path d="M-3 -32v59" fill="none" stroke="#edf0e9" stroke-width="3.4"/><ellipse cy="32" rx="8" ry="4.6" fill="#cad4d5"/><ellipse cy="32" rx="3.6" ry="2.1" fill="#83725e" stroke-width="1"/></g>{/if}
  {#if p>.575 && p<.99}<g opacity={ease(p,.575,.61)-ease(p,.956,.99)}><ChefKnife transform="translate({160+92*Math.cos(a)} {93+22*Math.sin(a)-15*(1-ease(p,.575,.61))}) rotate({-64-30*Math.cos(a)}) scale(.50) translate(48 22)"/></g>{/if}
{/snippet}
{#snippet ovenCook()}
  {@const insert=ease(p,.03,.22)}
  {@const shut=ease(p,.24,.39)}
  {@const time=ease(p,.39,.78)}
  {@const open=ease(p,.78,.9)}
  {@const out=ease(p,.90,.98)}
  {@const pos=insert-out}
  <KitchenOven heat={1} door={1-shut+open} setting="150°C" timing={time===1?'3:00 h':`${Math.floor(3*time)}:${String(Math.floor(180*time)%60).padStart(2,'0')} h`}>
    <g transform="translate({mix(139,160,pos)} {mix(151,104,pos)}) scale({mix(.62,.34,pos)}) translate(-160 -93)">{@render casserole(-1,'#754a37')}<g transform="translate(160 93)">{@render fittedFoil()}</g></g>
  </KitchenOven>
{/snippet}
{#snippet reserve()}
  {@const uncover=ease(p,.01,.17)}
  {@const clock=6*part(p,.16,.96)}
  {@const batch=Math.min(5,Math.floor(clock))}
  {@const f=clock-batch}
  {@const gather=ease(f,.11,.26)}
  {@const carry=ease(f,.26,.70)}
  {@const release=ease(f,.71,.87)}
  {@const reset=ease(f,.87,1)}
  {@const site=stew[batch*3+1]}
  {@const next=stew[Math.min(5,batch+1)*3+1]}
  {@const sx=mix(potX+scale*site.x,plateX+.54*site.x,carry)}
  {@const sy=mix(potY+scale*site.y,plateY+.6*site.y-13,carry)-35*Math.sin(carry*Math.PI)}
  <g transform="translate({potX} {potY}) scale({scale}) translate(-160 -93)">{@render base(1,.75,-1)}</g>
  <g transform="translate({plateX} {plateY}) scale(.96 .81)">{@render plate()}</g>
  {#if p>.14 && p<.99}<g transform="translate({mix(sx,potX+scale*next.x,reset)} {mix(sy+3,potY+scale*next.y-13,reset)-15*(1-gather)}) rotate({release*24}) scale(.77)" opacity={ease(p,.14,.18)-ease(p,.96,.99)}>{@render slotted()}</g>{/if}
  {#each stew as s,i (s)}
    {@const j=Math.floor(i/3)}
    {@const active=j===batch}
    {@const at=j<batch?1:active?release:0}
    {@const x=mix(mix(potX+scale*s.x,sx+(i%3-1)*8,active?gather:0),plateX+.54*s.x,at)}
    {@const y=mix(mix(potY+scale*s.y,sy-1+(i%2)*2,active?gather:0),plateY+.6*s.y,at)}
    <g transform="translate({x} {y}) rotate({s.a}) scale(.70)">{@render morsel(s.k,i,1,j<batch?0:.8*(1-(active?carry:0)))}</g>
  {/each}
  {#if uncover<1}<g transform="translate({potX-53*uncover} {potY-67*uncover}) rotate({-20*uncover}) scale({scale})" opacity={1-uncover}>{@render fittedFoil()}</g>{/if}
{/snippet}
{#snippet reduce()}
  {@const heat=ease(p,.01,.28)}
  {@const reduce=ease(p,.23,.90)}
  <g transform="translate({potX} {potY}) scale(.74) translate(-160 -93)">
    {@render casserole(.88*heat+.12,'#8e624c')}
    <g transform="translate(160 93)">{@render sauce(1-.24*reduce,.67+.33*reduce)}{@render bubbling(p,heat*(1-.21*reduce))}{@render vapour(p,.90*heat)}
      <path d="M-54 1q8 -4 17 -2m44 12q14 1 24 -3m23 -16q7 1 10 4" fill="none" stroke="#b37a57" stroke-width={1+1.7*reduce} opacity={reduce}/>
    </g>
  </g>
  <g transform="translate({plateX} {plateY})"><g transform="scale(.96 .81)">{@render plate()}</g>
    {#each stew as s,i (s)}<g transform="translate({.54*s.x} {.60*s.y}) rotate({s.a}) scale(.70)">{@render morsel(s.k,i,1)}</g>{/each}
  </g>
{/snippet}
{#snippet restore()}
  {@const lift=ease(p,.025,.32)}
  {@const tip=ease(p,.32,.56)}
  {@const exit=ease(p,.83,.97)}
  {@const px=mix(plateX,168,lift)+75*exit}
  {@const py=mix(plateY,53,lift)-28*exit}
  <g transform="translate({potX} {potY}) scale(.74) translate(-160 -93)">{@render base(.76,.98,.18)}</g>
  <g transform="translate({px} {py}) rotate({-34*tip}) scale(.96 .81)" opacity={1-exit}>{@render plate()}</g>
  {#each stew as s,i (s)}
    {@const fall=ease(p,.42+(s.x+82)*.0015,.61+(s.x+82)*.0015)}
    {@const a=-34*tip*Math.PI/180}
    {@const x=.54*s.x}
    {@const y=.6*s.y}
    <g transform="translate({mix(px+x*Math.cos(a)-y*Math.sin(a),potX+.74*s.x,fall)} {mix(py+x*Math.sin(a)+y*Math.cos(a),potY+.74*s.y,fall*fall)}) rotate({s.a-24*tip*(1-fall)}) scale(.72)">{@render morsel(s.k,i,1,.61*fall)}</g>
  {/each}
{/snippet}

<defs><clipPath id="{id}-oval"><ellipse rx="92" ry="22"/></clipPath></defs>
{#if step===11}{@render wineAndWater()}{:else if step===12}{@render boilAndScrape()}{:else if step===13}{@render ovenHeat()}{:else if step===14}{@render foilContact()}{:else if step===15}{@render ovenCook()}{:else if step===16}{@render reserve()}{:else if step===17}{@render reduce()}{:else if step===18}{@render restore()}{/if}
