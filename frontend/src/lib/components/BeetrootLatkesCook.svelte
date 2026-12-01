<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import OiledPan, { spatula } from './ZucchiniFrying.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { shreds, latke, sheet, traySites } from './BeetrootLatkesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const panSites=[[98,112],[146,105],[192,112],[96,131],[146,134],[197,131]];
  const bubbles=[[-20,-1],[-13,7],[-2,9],[12,7],[20,-2]];
</script>

{#snippet patty(x:number,y:number,k:number,i:number,face=1,brown=true)}
  <use href="#{id}-{brown?'crisp':'raw'}" transform="translate({x} {y}) scale({k} {k*face}) rotate({(i%3-1)*7})"/>
{/snippet}
{#snippet fryBubbles(x:number,y:number,i:number,strength:number)}
  <g transform="translate({x} {y})" stroke="#e9d8a1" fill="none" opacity={strength}>
    {#each bubbles as [dx,dy],j (dx)}
      {@const f=(p*8+j*.27+i*.34)%1}
      <ellipse cx={dx} cy={dy-2*f} rx={.8+1.6*f} ry={.65+1.05*f} opacity={.88-.75*f} stroke-width="1.1"/>
    {/each}
  </g>
{/snippet}

<defs>
  <g id="{id}-raw">{@render latke(0)}</g>
  <g id="{id}-crisp">{@render latke(1,step===13?ease(p,.39,.72):0)}</g>
</defs>
{#if step===10}
  {@const t=6*part(p,.035,.94)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  {@const scoop=ease(f,.10,.26)}
  {@const travel=ease(f,.26,.61)}
  {@const empty=ease(f,.61,.77)}
  {@const back=ease(f,.78,1)}
  {@const x=mix(78,panSites[n][0],travel)}
  {@const y=mix(60,panSites[n][1]-11,travel)-23*Math.sin(Math.PI*travel)}
  <OiledPan step={18} progress={1}/>
  <g transform="translate(78 61) scale(.66 .64)">{@render bowl()}{@render shreds(1-(n+scoop)/6,1,1)}</g>
  {#each panSites as [px,py],i (px+py)}
    {#if i<n || (i===n && empty===1)}{@render patty(px,py,.9,i,1,false)}{@render fryBubbles(px,py,i,.5)}{/if}
  {/each}
  {#if p<.975}
    {@const sx=mix(x,78,back)}
    {@const sy=mix(y,49,back)-25*Math.sin(Math.PI*back)-11*(1-ease(f,0,.1))+7*empty*(1-back)}
    <g transform="translate({sx} {sy}) rotate({-46*empty*(1-back)}) scale(.89)" opacity={1-ease(p,.94,.975)}>{@render spoon()}</g>
  {/if}
  {#if scoop>0 && empty<1}
    <g transform="translate({x} {mix(y-3,panSites[n][1],empty)}) scale({(.64+.26*empty)*scoop} {(.79+.11*empty)*scoop})"><use href="#{id}-raw"/></g>
  {/if}
{:else if step===11}
  {@const t=6*part(p,.27,.73)}
  <OiledPan step={18} progress={1}/>
  {#if p<.31 || p>.71}
    {@const second=p>.71}
    <g opacity={second?ease(p,.72,.76):1-ease(p,.26,.31)}>{@render clock(65,62,'4–5 min',second?part(p,.73,.96):part(p,.02,.26))}</g>
  {/if}
  {#each panSites as [x,y],i (x+y)}
    {@const f=part(t-i)}
    {@const under=ease(f,.02,.21)-ease(f,.77,1)}
    {@const flip=ease(f,.23,.74)}
    {@const lift=Math.sin(flip*Math.PI)}
    {@render fryBubbles(x,y,i,1-lift)}
    {#if under>0}<g transform="translate({x+5+27*(1-under)} {y+3-21*lift}) rotate(6) scale(.64)" opacity={Math.min(1,3*under)}>{@render spatula()}</g>{/if}
    {@render patty(x,y-23*lift,.9,i,Math.max(.085,Math.abs(Math.cos(flip*Math.PI))),flip>=.5)}
  {/each}
  <g opacity={.44*ease(p,.02,.21)}>{@render steam(141,88,p)}</g>
{:else if step===12}
  {@const frame=ease(p,.005,.16)}
  {@const pk=mix(1,.51,frame)}
  {@const panX=-4*frame}
  {@const panY=45*frame}
  {@const tx=mix(421,228,frame)}
  {@const ty=126}
  {@const tk=.67}
  {@const t=6*part(p,.17,.95)}
  <g transform="translate({panX} {panY}) scale({pk})"><OiledPan step={18} progress={1}/></g>
  <g transform="translate({tx} {ty}) scale({tk}) translate(-158 -111)">{@render sheet()}</g>
  {#each panSites as [px,py],i (px+py)}
    {@const f=part(t-i)}
    {@const under=ease(f,.01,.16)-ease(f,.79,.99)}
    {@const fly=ease(f,.18,.76)}
    {@const lift=Math.sin(Math.PI*fly)}
    {@const x=mix(panX+px*pk,tx+tk*(traySites[i][0]-158),fly)}
    {@const y=mix(panY+py*pk,ty+tk*(traySites[i][1]-111),fly)-31*lift}
    {#if under>0}<g transform="translate({x+2+20*(1-under)} {y+2}) scale(.53)" opacity={Math.min(1,under*3)}>{@render spatula()}</g>{/if}
    {@render patty(x,y,.9*mix(pk,tk,fly),i)}
  {/each}
{:else if step===13}
  {@const inside=ease(p,.03,.24)-ease(p,.80,.97)}
  {@const door=1-ease(p,.24,.35)+ease(p,.70,.80)}
  {@const y=mix(161,112,inside)}
  <KitchenOven heat={1} {door} setting="180°C" timing="10 min">
    <g transform="translate(160 {y}) scale({mix(.94,.74,inside)} {mix(.79,.39,inside)}) translate(-158 -111)">
      {@render sheet()}
      {#each traySites as [x,y],i (x+y)}{@render patty(x,y,.90,i)}{/each}
    </g>
  </KitchenOven>
  {#if p>.80}<g opacity={.69*ease(p,.80,.92)}>{@render steam(159,y-9,p)}</g>{/if}
{/if}
