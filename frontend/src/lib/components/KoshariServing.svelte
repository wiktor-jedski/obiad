<svelte:options namespace="svg" />
<script lang="ts">
  import CanDrain from './CurryWithZucchiniChickpeasAndMushroomsPrep.svelte';
  import { microwave, door } from './KoshariMicrowave.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pea } from './ChickenCouscousFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { elbow, pasta, pot } from './MacaroniPieFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { drips, seed, peas, rice, lentils, ring, rings, source, tap } from './KoshariFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const fluff=$derived(step===21?part(p,.12,.43):1);
  const load=$derived(step===21?part(p,.43,.77):1);
  const spread=$derived(step===21?part(p,.73,.96):1);
  const fx=$derived(69+39*fluff+10*Math.sin(fluff*6*Math.PI));
  const depth=$derived(Math.max(0,Math.sin(fluff*6*Math.PI)));
</script>

{#snippet rinseChickpeas()}
  {@const rinse=ease(p,.515,.59)-ease(p,.79,.87)}
  {@render basin()}{@render tap(152,36,41,rinse)}
  <CanDrain step={3} progress={part(p,.015,.52)}/>
  {@const rinsed=ease(p,.57,.88)}
  {#if rinsed>0}<ellipse cx="151" cy="144" rx={56+5*rinsed} ry={8.3+2*rinsed} fill="#b9c9b9" opacity={.8*rinsed} stroke="none"/>{/if}
  {@render drips(151,118,p,ease(p,.55,.63)-ease(p,.86,.98))}
{/snippet}
{#snippet warm()}
  {@const lid=ease(p,.02,.15)}
  {@const enter=ease(p,.15,.32)-ease(p,.77,.94)}
  {@const closed=ease(p,.32,.43)-ease(p,.68,.77)}
  {@const on=ease(p,.43,.48)-ease(p,.635,.675)}
  {@const x=mix(64,196,enter)}
  {@const y=mix(140,106,enter)-8*Math.sin(enter*Math.PI)}
  {@render microwave(on)}
  <g transform="translate({x} {y}) scale({mix(.78,.55,enter)})">
    {@render bowl()}
    {#each peas as s (s.i)}<g transform="translate({s.x*49} {s.y*8-2.4}) rotate({s.angle}) scale(1.05)">{@render pea()}</g>{/each}
    <!-- An inverted ceramic saucer, not a metal saucepan lid, covers the bowl. -->
    <g transform="translate({-9*(1-lid)} {-5-43*(1-lid)}) scale(1.06 -.63)">{@render plate()}</g>
    {#if p>.67}<g opacity={.75*ease(p,.67,.85)}>{@render steam(43,-8,p)}</g>{/if}
  </g>
  {@render door(closed)}
{/snippet}
{#snippet platter()}
  <g transform="translate(136 147) scale(1.63 1.48)">{@render plate()}</g>
{/snippet}
{#snippet grainBed(isRice:boolean)}
  {#each isRice?rice:lentils as s (s.i)}
    {@const sx=isRice?-s.x:s.x}
    {@const sy=isRice?-s.y:s.y}
    {@const shift=ease(spread,(sx+1)*.17,(sx+1)*.17+.59)}
    {@const px=mix(133+36*sx,136+87*sx,shift)}
    {@const py=mix(138+7*sy-7*(1-sx*sx),145+17*sy-3*(1-sx*sx),shift)}
    {@const touch=1-ease(Math.abs(fx-(93+29*sx)),4,22)}
    {@const loose=step===21 && load===0?touch*depth:0}
    <g transform="{feedPose(load,133,75,40,sx,sy,s.i/(isRice?58:43),px,py)} translate({loose*3} {-loose*7}) rotate({s.angle+12*loose}) scale(.91)">{@render seed(isRice,s.i,1)}</g>
  {/each}
{/snippet}
{#snippet fluffAndSpread()}
  {@render platter()}
  {#if load<1}<g transform={tipPose(load,133,75,40,65)} opacity={1-ease(load,.81,1)}>{@render pot('#b3a17f')}</g>{/if}
  {@render grainBed(false)}{@render grainBed(true)}
  {#if p<.13}<g transform="translate(93 75) scale(.43 .34) translate(-146 -120)">{@render cover(ease(p,.008,.125),.24)}</g>{/if}
  {#if p>.095 && p<.45}
    {@const lift=1-ease(p,.095,.15)+ease(p,.4,.45)}
    <g transform="translate({fx} {75-8*depth-17*lift}) rotate({-15+depth*18}) scale(.82)" opacity={1-lift}>{@render fork()}</g>
  {/if}
  {#if spread>0 && spread<1}
    {@const sweep=spread<.51?ease(spread,0,.49):1-ease(spread,.51,.98)}
    <g transform="translate({mix(95,205,sweep)} {141+4*Math.sin(spread*Math.PI*2)}) rotate({-21+19*sweep}) scale(.82)" opacity={ease(spread,0,.09)-ease(spread,.9,1)}>{@render spoon()}</g>
  {/if}
{/snippet}
{#snippet layer(kind:'macaroni'|'peas',t:number)}
  {@const isPasta=kind==='macaroni'}
  {@const items=isPasta?pasta:peas}
  {@render source(t,140,68,35)}
  {#each items as s (s.i)}
    <g transform="{feedPose(t,140,68,35,s.x,s.y,s.i/(items.length-1),136+(isPasta?73:64)*s.x,(isPasta?141:135)+(isPasta?12:11)*s.y-4*(1-s.x*s.x))} rotate({s.angle}) scale({isPasta?.72:1})">
      {#if isPasta}{@render elbow()}{:else}{@render pea()}{/if}
    </g>
  {/each}
{/snippet}
{#snippet topping()}
  {@const t=part(p,.585,.965)}
  {@const tip=ease(t,.06,.24)-ease(t,.57,.72)}
  {@const park=ease(t,.65,.99)}
  {@const lipX=mix(170,298,park)}
  {@const lipY=mix(73,145,park)-6*Math.sin(Math.PI*park)}
  {@const a=tip*.61}
  <g transform="translate({lipX} {lipY}) rotate({35*tip}) translate(-30 0) scale(.4225)">{@render bowl()}</g>
  {#each rings as r (r.i)}
    {@const keep=r.slice%2===1}
    {@const landing=Math.floor(r.slice/2)*2+Number(r.inner)}
    {@const theta=r.i*2.4}
    {@const lx=-30+Math.cos(theta)*(keep?12:20)}
    {@const ly=Math.sin(theta)*(keep?4:6)}
    {@const dropAt=.245+landing*.032}
    {@const slide=keep?0:ease(t,dropAt-.12,dropAt)}
    {@const fall=keep?0:part(t,dropAt,dropAt+.19)}
    {@const offX=lx*(1-slide)}
    {@const offY=ly*(1-slide)}
    {@const x=mix(lipX+offX*Math.cos(a)-offY*Math.sin(a),[86,116,146,176,112,156][landing],fall)}
    {@const y=mix(lipY+offX*Math.sin(a)+offY*Math.cos(a),[135,126,133,135,143,144][landing],fall*fall)}
    <g transform="translate({x} {y}) rotate({r.slice*9-19+15*tip}) scale({r.size*(.78+.12*park*Number(keep))})">{@render ring(r.i,1,1)}</g>
  {/each}
{/snippet}
{#if step===19}{@render rinseChickpeas()}
{:else if step===20}{@render warm()}
{:else if step===21}{@render fluffAndSpread()}
{:else if step===22}
  {@render platter()}{@render grainBed(false)}{@render grainBed(true)}
  {@render layer('macaroni',part(p,.018,.31))}
  {#if p>=.31}<g opacity={ease(p,.31,.335)}>{@render layer('peas',part(p,.32,.585))}</g>{/if}
  {#if p>=.575}<g opacity={ease(p,.575,.605)}>{@render topping()}</g>{/if}
{/if}
