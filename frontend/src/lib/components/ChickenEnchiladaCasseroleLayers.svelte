<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { pot } from './AjiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { dish, contents, tortillaAt, strandAt, cheeseAt, cutFace, surfaceY, tortillaX, chickenRows, jack, cheeseDrop, sauceOn, spread, red } from './ChickenEnchiladaCasseroleDish.svelte';

  let {step,progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const cx=160,cy=133;
  const build=$derived(step===11?8*part(p,.012,.98):0);
  const phase=$derived(step===11?4+Math.min(7,Math.floor(build)):step-7);
  const layer=$derived(Math.max(0,Math.floor(phase/4)));
  const action=$derived(phase%4);
  const t=$derived(step===11?4+build-phase:part(p,.025,.96));
  const work=$derived(step===6?0:step>=12?12:phase+t);
  const top=$derived(cy+surfaceY(layer));
  const saucePotX=53,saucePotY=61;
  const sourceVis=$derived(ease(t,0,.045)-ease(t,.93,1));
  const sprinkleX=(q:number)=>cx+mix(-86,88,part(q,.13,.72));
  const pileX=(layer:number,row:number)=>110+40*layer+(row%2?6:-6);
  const pileY=(row:number)=>63+(row<2?-4:4);
  const looseX=(i:number)=>(i%5-2)*5.7+(i<5?-1:1);
  const looseY=(i:number)=>(i<5?-2:2)+i%3;
</script>

{#snippet baseTin(base:number)}
  <g transform="translate({cx} {cy})">{@render dish()}{@render contents(id,base,work)}</g>
{/snippet}

{#snippet spoonSauce(wide:boolean)}
  {@const clock=wide?t:2*t}
  {@const k=Math.min(1,Math.floor(clock))}
  {@const f=wide?t:clock-k}
  {@const target=cx+(wide?-59:tortillaX(k)-20)}
  {@const landY=wide?cy:top}
  {@const scoop=ease(f,.07,.17)}
  {@const carry=ease(f,.17,.41)}
  {@const tip=ease(f,.39,.45)-ease(f,.53,.61)}
  {@const drain=sauceOn(f)}
  {@const wipe=spread(f)}
  {@const back=ease(f,.82,.96)}
  {@const x=mix(mix(saucePotX,target-6,carry)+(wide?127:51)*wipe,saucePotX,back)}
  {@const y=mix(mix(saucePotY-10*(1-scoop),landY-22,carry)-24*Math.sin(Math.PI*carry)+22*ease(f,.53,.6),saucePotY-10,back)-20*Math.sin(Math.PI*back)}
  {@const level=wide?1-.13*scoop:Math.max(0,.87-(layer+(k+scoop)/2)*.29)}
  {@const head=ease(f,.42,.46)}
  {@const tail=ease(f,.515,.55)}
  <g opacity={step===11?sourceVis:1}>
    <g transform="translate({saucePotX} {saucePotY}) scale(.39 .46) translate(-160 -116)">
      {@render pot('#88786b',false)}
      {#if level>0}<ellipse cx="160" cy={121-level*5} rx={78*(.49+.51*Math.sqrt(level))} ry={14*(.28+.72*level)} fill={red} stroke="#923e2e" stroke-width="1.25"/><path d="M111 119q10 4 22 4" fill="none" stroke="#d98860" opacity={level}/>{/if}
    </g>
    {#if head>tail}<path d="M{x+7} {y+5}Q{x+9} {y+13} {target} {landY}" stroke={red} stroke-width="4.7" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({x} {y}) rotate({43*tip+16*wipe*(1-back)}) scale(.82) translate(11 1)" opacity={1-ease(t,.94,1)}><KitchenLadle full={scoop*(1-drain)} liquid={red}/></g>
  </g>
{/snippet}

{#snippet layTortillas()}
  {@const clock=2*t}
  {@const k=Math.min(1,Math.floor(clock))}
  {@const f=clock-k}
  {@const fromX=81}
  {@const fromY=66}
  {@const fly=ease(f,.23,.74)}
  {@const lower=ease(f,.05,.22)-ease(f,.75,.9)}
  {@const remaining=2*(3-layer)-k}
  {@const x=mix(fromX,cx+tortillaX(k),fly)}
  {@const y=mix(fromY-2.25*(remaining-1),top,fly)-19*Math.sin(Math.PI*fly)}
  <g opacity={step===11?sourceVis:1}>
    <g transform="translate({fromX} {fromY+3}) scale(.66 .86)">{@render plate()}</g>
    {#each [0,1,2,3,4,5] as i (i)}{#if i<remaining-1}<g transform="translate({fromX} {fromY-i*2.25}) scale(.84 .69)">{@render tortillaAt(i%2)}</g>{/if}{/each}
    {#if f<.74}<g transform="translate({x} {y}) scale({mix(.84,1,fly)} {mix(.69,1,fly)}) rotate({-8*Math.sin(fly*Math.PI)})">{@render tortillaAt(k)}</g>{/if}
    {#if t<.97 && f<.98}<g transform="translate({x+14} {y-3-14*(1-lower)}) scale(.66)" opacity={ease(f,0,.12)-ease(f,.85,.98)}>{@render tongs(1-lower)}</g>{/if}
  </g>
{/snippet}

{#snippet spreadChicken()}
  {@const clock=4*t}
  {@const g=Math.min(3,Math.floor(clock))}
  {@const f=clock-g}
  {@const row=chickenRows[g]}
  {@const next=Math.min(3,g+1)}
  {@const collect=ease(f,.06,.18)}
  {@const move=ease(f,.18,.48)}
  {@const wipe=part(f,.49,.674)}
  {@const back=ease(f,.82,.98)}
  {@const x=mix(mix(pileX(layer,g),cx+row[0].x,move)+61*wipe,pileX(layer,next),back)}
  {@const y=mix(mix(pileY(g),top+row[0].y-8,move)-21*Math.sin(Math.PI*move),pileY(next),back)-19*Math.sin(Math.PI*back)}
  <g opacity={step===11?sourceVis:1}>
    <g transform="translate(150 65) scale(.90 1)">{@render plate()}</g>
    <!-- Each helping starts on the plate and stays on the spoon until its shreds fall. -->
    {#each [2,1,0] as l (l)}{#each chickenRows as r,h (h)}
      {#if l>layer || (l===layer && h>g)}
        {#each r as s (s.i)}<g transform="translate({pileX(l,h)+looseX(s.i)} {pileY(h)+looseY(s.i)}) scale(.78)">{@render strandAt(s.a)}</g>{/each}
      {/if}
    {/each}{/each}
    <g transform="translate({x} {y+2-11*(1-ease(f,.01,.16))}) rotate({28*move*(1-back)}) scale(.69)" opacity={1-ease(t,.96,1)}>{@render slotted()}</g>
    {#each row as s (s.i)}
      {@const fall=part(f,s.release,s.release+.10)}
      {@const onSpoon=(s.i%5-2)*3.2}
      {@const dropX=cx+row[0].x+61*part(s.release,.49,.674)+onSpoon}
      {#if fall<1}<g transform="translate({fall?mix(dropX,cx+s.x,fall):x+mix(looseX(s.i),onSpoon,collect)} {fall?mix(top+row[0].y-10-s.i%3,top+s.y,fall*fall):y+mix(looseY(s.i),-2-s.i%3,collect)}) scale({.78+.22*Math.max(fall,move)})">{@render strandAt(s.a)}</g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet sprinkle()}
  {@const leave=ease(t,.84,1)}
  {@const x=sprinkleX(t)}
  {@const lipY=64}
  <g opacity={step===11?sourceVis:1}>
    {#if leave<1}<g transform="translate({x+69*leave} {lipY-23*leave}) rotate({32*ease(t,.02,.13)-23*leave}) scale(.48) translate(-71 0)">
      {@render bowl()}
      {#each jack as s (s.i)}
        {#if cheeseDrop(s.x)>t}<g transform="translate({-41+(s.i%10)*8.8} {-10+Math.floor(s.i/10)*2.6}) scale(1.05)">{@render cheeseAt(s.a)}</g>{/if}
      {/each}
    </g>{/if}
    {#each jack as s (s.i)}
      {@const start=cheeseDrop(s.x)}
      {@const fall=part(t,start,start+.16)}
      {#if fall>0 && fall<1}<g transform="translate({mix(sprinkleX(start),cx+s.x,fall)} {mix(lipY,top+s.y,fall*fall)})">{@render cheeseAt(s.a+57*(1-fall))}</g>{/if}
    {/each}
  </g>
{/snippet}

{#snippet bake()}
  {@const inRack=ease(p,.025,.25)-ease(p,.79,.97)}
  {@const open=1-ease(p,.25,.38)+ease(p,.67,.79)}
  {@const hot=ease(p,.39,.71)}
  <KitchenOven heat={1} door={open} setting="190°C" timing="20–30 min">
    <g transform="translate(160 {mix(144,103,inRack)}) scale({mix(.94,.69,inRack)} {mix(.79,.40,inRack)})">
      {@render dish()}{@render contents(id,1,12,hot,p)}
      {#if p>.77}<g opacity={.75*ease(p,.77,.94)}>{@render steam(1,-19,p)}</g>{/if}
    </g>
  </KitchenOven>
{/snippet}

{#snippet serve()}
  {@const frame=ease(p,0,.22)}
  {@const scoot=ease(p,.20,.36)}
  {@const up=ease(p,.37,.57)}
  {@const travel=ease(p,.50,.77)}
  {@const land=ease(p,.75,.85)}
  {@const away=ease(p,.85,.98)}
  {@const panX=mix(160,77,frame)}
  {@const panY=mix(133,92,frame)}
  {@const panSize=mix(1,.54,frame)}
  {@const plateX=mix(420,211,frame)}
  {@const size=mix(panSize,1.32,travel)}
  {@const x=mix(panX+47*panSize,plateX,travel)}
  {@const y=mix(panY+8*panSize-29*up,102,travel)+28*land}
  <defs>
    <clipPath id="{id}-remain"><path d="M-125 -60H125V-6H3V54H-125Z"/></clipPath>
    <clipPath id="{id}-portion"><rect x="3" y="-6" width="108" height="50"/></clipPath>
    <clipPath id="{id}-cap"><path d="M3 -6H94L99 12Q100 17 93 17H10Q5 17 5 13Z"/></clipPath>
    <g id="{id}-food">{@render contents(id,1,12,1,0)}</g>
  </defs>
  <g transform="translate({panX} {panY}) scale({panSize})">
    {@render dish()}
    {#if up>0}<g opacity={up}>
      <path d="M3 -7H94L102 21Q104 26 97 26H3Z" fill="#c2795e" stroke="none"/>
      <path d="M3 -6H94L96 5H3Z" fill="#b35137" stroke="#98432f" stroke-width=".8"/>
      <path d="M3 -4h91M3 0h92m-92 4h93" fill="none" stroke="#e9c987" stroke-width="1.3"/>
      <path d="M20 17q12 2 21 0m26 5q9 1 17-2" fill="none" stroke="#ae5034" stroke-width="2"/>
    </g>{/if}
    <g clip-path="url(#{id}-remain)"><use href="#{id}-food"/></g>
  </g>
  <g transform="translate({plateX} 150) scale(1.1 1.18)">{@render plate()}</g>
  {#if p>.14 && away<1}
    <g transform="translate({x+14*size+36*(1-scoot)+47*away} {y+14*size-12*(1-scoot)-14*away}) scale({size*.97})" opacity={ease(p,.14,.24)*(1-away)}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) scale({size}) translate(-47 -8)">
    {#if up<1}<g clip-path="url(#{id}-portion)" opacity={1-up}><use href="#{id}-food"/></g>{/if}
    {#if up>0}<g opacity={up}>{@render cutFace()}<g clip-path="url(#{id}-cap)"><use href="#{id}-food"/></g></g>{/if}
    {#if up>0}<g opacity={.8*up}>{@render steam(46,-8,p)}</g>{/if}
  </g>
{/snippet}

{#if step===12}{@render bake()}
{:else if step===13}{@render serve()}
{:else}
  {@render baseTin(step===6?t:1)}
  {#if step===6}{@render spoonSauce(true)}
  {:else if action===0}{@render layTortillas()}
  {:else if action===1}{@render spreadChicken()}
  {:else if action===2}{@render spoonSauce(false)}
  {:else if action===3}{@render sprinkle()}{/if}
{/if}
