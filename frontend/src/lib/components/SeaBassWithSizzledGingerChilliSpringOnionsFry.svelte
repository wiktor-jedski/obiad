<svelte:options namespace="svg" />
<script module lang="ts">
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilSpoon } from './GaridesSaganakiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { foil } from './CheeseBurekFood.svelte';
  import { fish, pan, hob, shimmer, platter, inPan, onPlate, plateSize } from './SeaBassWithSizzledGingerChilliSpringOnionsFood.svelte';
  export { heatOil };
  const batch=[0,1,2], reserved=[3,4,5];
  const tray=[[68,33],[114,33],[68,45],[114,45],[68,57],[114,57]];
  function pose(a:number,b:number,q:number){return `translate(${a} ${b}) scale(${q})`}
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet heatOil(t:number,n:number)}
  {@const pour=n*part(t,n===1?.26:.10,.82)}
  {@const k=Math.min(n-1,Math.floor(pour))}
  {@const f=pour-k}
  {@const amount=(k+ease(f,.27,.68))/n}
  {@render hob(n===2 || t>.07)}{@render pan(n===1?amount:.13+.87*amount)}
  {@render shimmer(t,ease(t,.73,.96))}
  {#if n===2 && t<.72}<path d="M109 117q4 -3 8 -1m31 16 6 -1m13 -29 7 1" stroke="#926640" stroke-width="2" fill="none" opacity={1-ease(t,.06,.72)}/>{/if}
  {#if t>(n===1?.19:.03) && t<.82}<g opacity={ease(t,n===1?.19:.03,n===1?.26:.10)}>{@render oilSpoon(f,148,65,120)}</g>{/if}
{/snippet}
{#snippet trayPlate()}<g transform="translate(91 46) scale(.71 1.02)">{@render plate()}</g>{/snippet}
{#snippet turner(x:number,y:number,scale:number,on:number,roll=0)}
  {#if on>0}<g transform="translate({x+16*(1-on)} {y+4-20*(1-on)}) rotate({roll}) scale({scale})" opacity={on}>{@render spatula()}</g>{/if}
{/snippet}
{#snippet oilFizz(x:number,y:number,heat:number,t:number)}
  {#if heat>0}<g fill="none" stroke="#f3d37e" stroke-width="1.2" opacity={heat}>
    {#each [-38,-24,24,34] as dx,i (dx)}
      {@const f=(t*4+.27*i)%1}
      <ellipse cx={x+dx} cy={y+(i%2?7:-6)-3*f} rx={1+1.6*f} ry={.7+f} opacity={1-f*.84}/>
    {/each}
  </g>{/if}
{/snippet}

{#snippet firstBatch(turn:boolean)}
  {@render hob(true)}{@render pan(1)}{@render shimmer(p,1)}{@render trayPlate()}
  {#each reserved as i (i)}<g transform={pose(tray[i][0],tray[i][1],.43)}>{@render fish(true,0,0,3,1,1)}</g>{/each}
  {#each batch as i (i)}
    {@const f=part(p,.035+i*.145,.29+i*.145)}
    {@const load=ease(f,.11,.80)}
    {@const flip=turn?ease(f,.18,.79):ease(f,.22,.71)}
    {@const sear=turn?1:ease(p,.29+i*.145,.87+i*.025)}
    {@const opaque=turn?.62+.38*ease(p,.48,.86):.62*sear}
    {@const x=turn?inPan[i][0]+5*Math.sin(Math.PI*flip):mix(tray[i][0],inPan[i][0],load)}
    {@const y=turn?inPan[i][1]-22*Math.sin(Math.PI*flip):mix(tray[i][1],inPan[i][1],load)-15*Math.sin(Math.PI*load)}
    {@const s=turn?.94:mix(.43,.94,load)}
    {@const on=ease(f,0,.14)-ease(f,.80,.99)}
    {@render turner(x,y,s*.78,on,15*Math.sin(Math.PI*flip))}
    <g transform="translate({x} {y}) scale({s} {s*.69*(1-.91*Math.sin(Math.PI*flip))})">{@render fish(turn?flip>.5:flip<.5,sear,opaque,3,1,1)}</g>
    {@render oilFizz(inPan[i][0],inPan[i][1],turn?1-Math.sin(Math.PI*flip):ease(f,.79,1),p+i*.3)}
  {/each}
  {#if p>.53}<g transform="translate(239 38)" opacity={ease(p,.53,.62)}>{@render clock(0,0,turn?'30–60 s':'5 min',part(p,.53,.94))}</g>{/if}
  {#if turn}<g transform="translate(-70 5)">{@render thermometer(p,'63°C')}</g>{/if}
{/snippet}

{#snippet secondBatch()}
  {@const frame=ease(p,.008,.14)}
  {@const ps=mix(1,.62,frame)}
  {@const px=-12*frame}
  {@const py=50*frame}
  {@const plateX=mix(399,232,frame)}
  {@const plateY=139}
  {@const dish=.65}
  {@const warm=ease(p,.335,.415)-ease(p,.755,.82)}
  {@const trayScale=1-.18*frame}
  <g transform={pose(px,py,ps)}>{@render hob(p<.855)}{@render pan(1-.50*ease(p,.825,.96))}{@render shimmer(p,.8)}</g>
  <g transform={pose(-12*frame,7*frame,trayScale)}>{@render trayPlate()}</g>
  <g transform={pose(plateX,plateY,dish)}>{@render platter()}</g>
  {#each batch as i (i)}
    {@const t=part(p,.14+i*.055,.253+i*.055)}
    {@const q=ease(t,.14,.77)}
    {@const x=mix(px+ps*inPan[i][0],plateX+dish*onPlate[i][0],q)}
    {@const y=mix(py+ps*inPan[i][1],plateY+dish*onPlate[i][1],q)-29*Math.sin(Math.PI*q)}
    {@const s=mix(ps*.94,dish*plateSize,q)}
    {@render turner(x,y,s*.93,ease(t,0,.14)-ease(t,.78,1))}
    <g transform="translate({x} {y}) scale({s} {s*.69})">{@render fish(true,1,1,3,1,1)}</g>
  {/each}
  {#if warm>0}<g transform="translate({plateX+8*(1-warm)} {plateY-62*(1-warm)}) scale(.61 .40) translate(-160 -117)" opacity={warm}>{@render foil()}</g>{/if}
  {#each batch as i (i)}
    {@const j=i+3}
    {@const t=part(p,.369+i*.036,.463+i*.036)}
    {@const load=ease(t,.1,.79)}
    {@const firstFlip=ease(t,.17,.76)}
    {@const second=part(p,.612+i*.030,.677+i*.030)}
    {@const flip=ease(second,.10,.80)}
    {@const unload=part(p,.794+i*.041,.885+i*.041)}
    {@const place=ease(unload,.12,.80)}
    {@const sear=ease(p,.49+i*.028,.604+i*.028)}
    {@const x=mix(mix(-12*frame+trayScale*tray[j][0],px+ps*inPan[i][0],load),plateX+dish*onPlate[j][0],place)}
    {@const y=mix(mix(7*frame+trayScale*tray[j][1],py+ps*inPan[i][1],load),plateY+dish*onPlate[j][1],place)-16*Math.sin(Math.PI*load)-14*Math.sin(Math.PI*flip)-27*Math.sin(Math.PI*place)}
    {@const s=mix(mix(trayScale*.43,ps*.94,load),dish*plateSize,place)}
    {@const working=ease(t,0,.14)-ease(t,.79,1)+ease(second,0,.12)-ease(second,.80,1)+ease(unload,0,.12)-ease(unload,.80,1)}
    {@render turner(x,y,s*.88,working)}
    <g transform="translate({x} {y}) scale({s} {s*(1-.31*load)*(1-.9*Math.sin(Math.PI*firstFlip))*(1-.9*Math.sin(Math.PI*flip))})">{@render fish(firstFlip<.5 || flip>.5,sear,.65*sear+.35*ease(p,.70,.79),3,1,1)}</g>
    {#if t===1 && unload===0}<g transform={pose(px,py,ps)}>{@render oilFizz(inPan[i][0],inPan[i][1],1,p+i*.2)}</g>{/if}
  {/each}
  {#if p>.50 && p<.80}<g opacity={ease(p,.50,.53)-ease(p,.77,.80)}>{@render clock(228,47,p<.655?'5 min':'30–60 s',p<.655?part(p,.50,.655):part(p,.655,.78))}</g>{/if}
{/snippet}

{#if step===4}{@render heatOil(p,1)}
{:else if step===5 || step===6}{@render firstBatch(step===6)}
{:else if step===7}{@render secondBatch()}{/if}
