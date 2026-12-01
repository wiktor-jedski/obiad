<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import OilHeat from './KoshariOnion.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { drainPlate } from './PoutineFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { rangeClock } from './KoshariFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { world } from './ChineseTomatoEggStirFryFood.svelte';
  import { ingredient, grains, type Kind } from './KaftejiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const kind=$derived<Kind>(step===12 || step===13?'onion':step===16 || step===17?'pumpkin':'potato');
  const groups=[[-42,-13],[28,-11],[-34,11],[41,11]];
  const offsets=[[-13,-1],[9,-4],[2,6]];
  const sites=groups.flatMap(([x,y],g)=>offsets.map(([dx,dy],j)=>({i:3*g+j,g,j,x:x+dx,y:y+dy,dx,dy,a:((g*5+j*11)%23)-11})));
  function point(g:number, drain:boolean, frame:number){
    const [gx,gy]=groups[g];
    const panX=drain?mix(146,89,frame):mix(146,192,frame);
    const panY=drain?mix(120,110,frame):mix(120,125,frame);
    const k=drain?mix(1,.70,frame):mix(1,.78,frame);
    const dishX=drain?mix(408,233,frame):mix(-81,59,frame);
    const dishY=drain?143:91;
    return {panX:panX+k*gx,panY:panY+k*gy,dishX:dishX+.73*gx,dishY:dishY+.83*gy,k};
  }
  function carrying(g:number,t:number,drain:boolean,frame:number){
    const v=point(g,drain,frame),f=part(t-g),fly=ease(f,.16,.74);
    const pos=drain?1-fly:fly;
    return {x:mix(v.dishX,v.panX,pos),y:mix(v.dishY,v.panY,pos)-31*Math.sin(Math.PI*fly),pos,fly,k:v.k};
  }
</script>

{#snippet surface(amount:number,hot:number)}
  <g transform="translate({159-13*amount} 120) scale(1.03 1.36)">{@render oil(amount)}</g>
  {#if hot>0 && amount>.35}<g transform="translate({2*Math.sin(p*19)} 0)" opacity={hot*.8} fill="none" stroke="#fff0ad" stroke-width="1.7"><path d="M77 119q12 -5 22 -5m65 23q17 -1 26 -6m-2 -23 10 2"/></g>{/if}
{/snippet}
{#snippet bubbles(x:number,y:number,i:number,show:number)}
  {#if show>0}
    {@const f=(p*8+i*.31)%1}
    <g fill="none" stroke="#fff0b5" stroke-width="1.1" opacity={show*(1-.82*f)}><ellipse cx={x-8} cy={y+2-2*f} rx={1.4+2.2*f} ry={.8+.9*f}/><ellipse cx={x+9} cy={y+3-f} rx={1.1+f} ry=".9"/></g>
  {/if}
{/snippet}

{#if step===3}<OilHeat step={16} progress={p}/>
{:else if step===4 || step===5 || step===12 || step===16 || step===17}
  {@const drain=step===5 || step===17}
  {@const onion=step===12}
  {@const heatFirst=onion || step===16}
  {@const frameIn=ease(p,heatFirst?.17:.015,heatFirst?.27:.14)}
  {@const frame=frameIn-(drain?0:ease(p,.58,.68))}
  {@const panX=mix(146,drain?89:192,frame)}
  {@const panY=mix(120,drain?110:125,frame)}
  {@const k=mix(1,drain?.70:.78,frame)}
  {@const t=4*part(p,heatFirst?.27:.15,drain?.955:.577)}
  {@const active=Math.min(3,Math.floor(t))}
  {@const f=t-active}
  {@const brown=drain?1:ease(p,.61,.955)}
  {@const turn=drain?0:part(p,.61,.96)}
  {@const wave=Math.sin(turn*Math.PI*4)}
  {@const spoonY=9*Math.cos(turn*Math.PI*4)}
  {@const heated=drain?1-ease(p,.75,.94):heatFirst?ease(p,.01,.23):1}
  {@const amt=onion?ease(p,.043,.15):1}
  <g transform="translate({panX} {panY}) scale({k}) translate(-146 -120)">
    {@render burner(146,170,.82*heated)}<Skillet metalHandle={onion}/>{@render surface(amt,heated)}
  </g>
  {#if drain}<g transform="translate({mix(408,233,frame)} 143) scale(.96 1.02) translate(-228 -145)">{@render drainPlate(ease(p,.27,.94))}</g>
  {:else if frame>0}<g transform="translate({mix(-81,59,frame)} 91) scale(.81 .95)">{@render plate()}</g>{/if}
  {#if t>0 && t<4}
    {@const c=carrying(active,t,drain,frame)}
    {@const n=carrying(Math.min(3,active+1),active+1,drain,frame)}
    {@const reset=ease(f,.78,1)}
    {@const handX=mix(c.x,n.x,reset)}
    {@const handY=mix(c.y,n.y,reset)-21*(1-ease(f,.01,.16)+Math.sin(Math.PI*reset))}
    <g transform="translate({handX} {handY+5}) rotate({-4-20*ease(f,.67,.76)*(1-reset)}) scale(.79)" opacity={Math.min(1,t*16,active===3?1-ease(f,.77,1):1)}>{@render slotted()}</g>
    {#if drain && c.fly>.06 && c.fly<.90}{#each [-5,3] as dx (dx)}
      {@const drip=(f*6+(dx+5)*.045)%1}
      <ellipse cx={c.x+dx} cy={c.y+8+15*drip} rx="1.15" ry="2.3" fill="#ddb557" stroke="none" opacity={1-drip}/>
    {/each}{/if}
  {/if}
  {#each sites as s (s.i)}
    {@const c=carrying(s.g,t,drain,frame)}
    {@const pulse=turn>0 && turn<1?Math.max(0,Math.sin(turn*4*Math.PI-s.g*.48))*Math.sin(Math.PI*turn):0}
    {@const x=c.x+s.dx*mix(.73,c.k,c.pos)+c.pos*(.15*s.y*wave+4*pulse)}
    {@const y=c.y+s.dy*mix(.83,c.k,c.pos)-5.8*pulse}
    <g transform="translate({x} {y}) rotate({s.a+24*pulse+Math.sin(Math.PI*c.fly)*10}) scale({mix(.62,.77*c.k,c.pos)} {mix(.61,.74*c.k,c.pos)*(1-.13*pulse)})">{@render ingredient(kind,s.i,brown)}</g>
    {@render bubbles(x,y,s.i,c.pos*heated)}
  {/each}
  {#if onion}<g transform="translate({panX} {panY}) scale({k}) translate(-146 -120)">{@render oilBottle(p)}</g>{/if}
  {#if turn>0 && turn<1}
    {@const contact=ease(turn,0,.11)-ease(turn,.90,1)}
    <g opacity={Math.min(1,3*contact)}><WoodenSpoon x={panX+49*wave} y={panY+spoonY-27*(1-contact)} angle={22+wave*16}/></g>
  {/if}
  {#if !drain && turn>0}<g opacity={ease(turn,0,.1)}>{@render rangeClock(65,49,onion?'15 min':step===16?'10–15 min':'20 min',turn)}</g>{/if}
{:else if step===13}
  {@const tip=ease(p,.07,.22)-ease(p,.39,.5)}
  {@const out=ease(p,.39,.52)}
  {@const stir=part(p,.43,.95)}
  {@const angle=2*Math.PI*stir}
  {@const heat=1-ease(p,.88,.96)}
  {@render burner(146,170,.71*heat)}<Skillet metalHandle/>{@render surface(.78,.68*heat)}
  {#each sites as s (s.i)}
    {@const x=146+s.x*Math.cos(angle)-s.y*2.35*Math.sin(angle)}
    {@const y=120+s.y*Math.cos(angle)+s.x/2.95*Math.sin(angle)}
    <g transform="translate({x} {y}) rotate({s.a+13*Math.sin(angle)}) scale(.81 .78)">{@render ingredient('onion',s.i,1,stir)}</g>
  {/each}
  {#if out<1}<g transform="translate({144+34*out} {63-37*out}) rotate({-39*tip}) scale(.92)" opacity={1-out}>
    {@render spoon()}<path d="M-12 0Q-10 -5 -5 -6Q0 -13 7 -8Q15 -7 12 -2Q5 3 -5 4Q-10 5 -12 0Z" fill="#b87533" stroke="#8c592d" opacity={1-ease(p,.16,.4)}/>
  </g>{/if}
  {#each grains as g (g.i)}
    {@const at=.15+g.i*.0045}
    {@const fall=part(p,at,at+.135)}
    {#if p>=at}<ellipse cx={mix(141+g.x*.05,143+g.x*mix(.18,1,stir),fall)} cy={mix(64,120+g.y*mix(.16,1,stir),fall*fall)} rx="1.5" ry=".93" fill={g.i%3?'#bd7e35':'#875331'} stroke="none"/>{/if}
  {/each}
  {#if stir>0 && stir<1}
    {@const contact=ease(stir,0,.10)-ease(stir,.9,1)}
    <g opacity={Math.min(1,3*contact)}><WoodenSpoon x={146+49*Math.cos(angle)} y={120+14*Math.sin(angle)-30*(1-contact)} angle={25+12*Math.cos(angle)}/></g>
  {/if}
{:else if step===18}
  {@const lift=ease(p,.035,.28)}
  {@const pour=ease(p,.28,.45)-ease(p,.79,.92)}
  {@const empty=ease(p,.45,.75)}
  {@const collected=ease(p,.50,.80)}
  {@const set=ease(p,.82,.96)}
  {@const pose={x:mix(89,227,lift),y:mix(110,88,lift)+15*set,k:mix(.70,.60,lift),a:-31*pour}}
  {@const rim=world(pose,-97,2)}
  {@const head=part(p,.45,.50)}
  {@const tail=part(p,.75,.80)}
  {@const cupX=mix(362,171,lift)}
  {@const oilWidth=1.03-.47*pour}
  <g transform="translate(89 110) scale(.70) translate(-146 -120)">{@render burner(146,170,0)}</g>
  <g transform="translate({cupX} 161)">{@render measuringCup(collected*.82,'#d4ad58')}</g>
  <g transform="translate({pose.x} {pose.y}) rotate({pose.a}) scale({pose.k})"><g transform="translate(-146 -120)"><Skillet/></g>
    {#if empty<1}<g transform="translate({pour*(-97+85*oilWidth*Math.sqrt(1-empty))} {2*pour}) scale({oilWidth} {1.36-.61*pour})">{@render oil(1-empty)}</g>{/if}
  </g>
  {#if head>tail}<path d="M{rim.x} {rim.y} Q{cupX} {rim.y+9} {cupX} {180-38*collected*.82}" stroke="#d7ae55" stroke-width={5.2-1.6*empty} fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/if}
