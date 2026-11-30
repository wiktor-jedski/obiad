<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { basin, bite, colander, kraut, krautBits, noodles, spices, spiceSites } from './LazankiWithSauerkrautAndSausageFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet drips(x:number,y:number,distance:number,strength:number,t:number)}
  {#if strength>0}
    <g fill="#a5d7dc" stroke="#6099a7" stroke-width=".85" opacity={strength}>
      {#each [-24,-11,0,13,22] as dx,i (dx)}
        {@const f=(t*4+.27*i)%1}
        <path transform="translate({x+dx} {y+distance*f*f-Math.abs(dx)*.12}) scale({.55+.45*strength})" d="M0 -3.4 q-4 5 -1 6 q4 1 1 -6Z" />
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet rinsePress()}
  {@const rinse=step===1}
  {@const run=rinse ? ease(p,.06,.17)-ease(p,.71,.83) : 0}
  {@const stroke=part(p,.02,.93)*2}
  {@const n=Math.min(1,Math.floor(stroke))}
  {@const f=stroke-n}
  {@const press=rinse?0:ease(f,.04,.42)-ease(f,.55,.88)}
  {@const squeeze=rinse?0:(.19*ease(stroke,.29,.51)+.21*ease(stroke,1.29,1.51))}
  {@const runoff=rinse ? ease(p,.16,.27)-ease(p,.80,.99) : (ease(f,.27,.46)-ease(f,.56,.95))*(1-.38*n)}
  {@render basin()}
  <g transform="translate(153 111)">{@render sieve()}</g>
  {#each krautBits as s (s.key)}
    {@const wobble=run*Math.sin(p*22+s.i)}
    <g transform="translate({153+s.x*(39+6*squeeze)+wobble*1.1} {108+(s.y*10-8*(1-Math.abs(s.x)))*(1-squeeze)+wobble*.9+4*press}) rotate({s.angle*1.13}) scale(.94)">{@render kraut(s.i,false)}</g>
  {/each}
  {@render drips(153,149,22,runoff,p)}
  {#if rinse}
    {@render shower(148,39,47*ease(p,.065,.16),run)}
    {#if run>0}<g opacity={run} transform="translate(143 {98+Math.sin(p*29)*2})" stroke="#a4d5da" fill="none"><path d="m-4 -1 -6 -5 m15 5 7 -6 m-6 10 5 -2" /></g>{/if}
  {:else}
    <g opacity={1-ease(p,.88,1)} transform="translate({mix(139,166,ease(stroke,.80,1.05))} {71+30*press}) rotate(50) scale(1.35) translate(0 -3)"><WoodenSpoon x={0} y={0} angle={0} /></g>
  {/if}
{/snippet}
{#snippet pot(pasta:boolean)}
  {@const simmer=step===5}
  {@const add=simmer ? 1 : pasta ? part(p,.20,.69) : part(p,0,.41)}
  {@const season=simmer?1:part(p,.33,.62)}
  {@const water=simmer?1:ease(p,.69,.89)}
  {@const cook=simmer?ease(p,.22,.93):pasta?ease(p,.49,.93):0}
  {@render burner(160,168,pasta?.86:simmer?.48:0)}
  <SoupVessel fill={pasta?'#9cc5c7':'#846f58'} />
  {#if !pasta && water>0}<ellipse cx="160" cy="112" rx={60*Math.sqrt(water)} ry={15*Math.sqrt(water)} fill="#d5cc9d" stroke="#c2b98b" stroke-width=".8" />{/if}
  {#if add<1 && (!pasta || p>.18)}<g transform={tipPose(add,132,68,46,67)}>{@render plate()}</g>{/if}
  {#if !pasta || p>.18}
    {#each pasta?noodles:krautBits as s (s.key)}
      {@const wave=cook*Math.sin(p*18+s.i)}
      <g transform="{feedPose(add,132,68,46,s.x,s.y,s.order,160+48*s.x+wave,110+10*s.y-(pasta?0:4*(1-s.x*s.x))+wave*.65)} rotate({s.angle+wave*3}) scale({pasta?.86:1})" opacity={1-(pasta?.21*cook:.20*water)}>
        {@render bite(s.kind,s.i,cook)}
      </g>
    {/each}
  {/if}
  {#if !pasta && (season>0 || simmer)}
    {@const tip=ease(season,.02,.23)}
    {#if season<1}<g transform="translate({162+65*ease(season,.74,1)} {56-48*ease(season,.74,1)}) rotate({27*tip}) scale(.98)" opacity={1-ease(season,.78,1)}>{@render spoon()}</g>{/if}
    {#each spiceSites as loc,i (loc)}
      {@const drop=ease(season,.15+i*.068,.45+i*.068)}
      <g transform="translate({mix(162+(i-2)*3.2,160+loc[0],drop)} {mix(53+(i%2)*2,109+loc[1],drop*drop)}) rotate({loc[2]+38*(1-drop)}) scale({mix(.49,.85,drop)})">{@render spices(i)}</g>
    {/each}
  {/if}
  {#if pasta}
    <g transform="translate(160 112)">{@render ripples(p,.93)}</g>
    {#if p<.30}<g opacity={1-ease(p,.19,.3)}>{@render seasoning(part(p,0,.24),'salt',174,112,25)}</g>{/if}
    {@render steam(170,93,p)}
  {:else if simmer}
    <g transform="translate(160 111)">{@render ripples(p,.22+.38*cook)}</g>
    <g transform="translate(160 112) scale(.67 .62) translate(-146 -120)">{@render cover(1-ease(p,.035,.28),cook)}</g>
    <g opacity={cook*.78}>{@render steam(203,103,p)}</g>
    <g opacity={ease(p,.21,.31)}>{@render timer('≈1 h',part(p,.29,.98))}</g>
  {:else if p>.59}{@render pourWater(part(p,.59,.99),186,111)}{/if}
{/snippet}
{#snippet drain(pasta:boolean)}
  {@const t=part(p,.02,pasta?.94:.69)}
  {@const empty=ease(t,.20,.71)}
  {@const heat=pasta?.67:1-ease(p,.59,.95)}
  {@render basin()}
  {#if t<1}
    <g transform="{tipPose(t,136,68,46,65)} translate(-160 -112)">
      <SoupVessel fill="#8c796a" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+123*empty} y="96" width="124" height="33" fill={pasta?'#afcfce':'#d6cca9'} stroke="none" clip-path="url(#{id}-water)" />
    </g>
  {/if}
  {@render stream('M136 68 Q149 79 156 112',.18,.74,t,pasta?'#a1c9ce':'#cac3a1',6.3)}
  {@render stream('M135 69 Q147 77 155 112',.18,.73,t,'#e5e9d8',1.8)}
  {@render drips(174,pasta?154:148,pasta?16:21,ease(t,.22,.35)-ease(t,.78,1),p)}
  <g transform="translate(174 111)">{#if pasta}{@render colander()}{:else}{@render sieve()}{/if}</g>
  {#each pasta?noodles:krautBits as s (s.key)}
    <g transform="{feedPose(t,136,68,46,s.x,s.y,s.order,174+44*s.x,107+8*s.y-4*(1-s.x*s.x))} rotate({s.angle}) scale({pasta?.89:1})">{@render bite(s.kind,s.i)}</g>
  {/each}
  {#if !pasta}{#each spiceSites as a,i (a)}
    <g transform="{feedPose(t,136,68,46,a[0]/47,a[1]/11,i/4,174+a[0],107+a[1])} rotate({a[2]}) scale(.78)">{@render spices(i)}</g>
  {/each}{/if}
  <g opacity={heat} transform="translate({mix(91,174,empty)} {mix(50,91,empty)})">{@render steam(0,0,p)}</g>
{/snippet}
{#snippet squeezeCooled()}
  {@const lift=ease(p,.05,.27)-ease(p,.77,.94)}
  {@const squeeze=ease(p,.28,.46)-.23*ease(p,.53,.61)+.23*ease(p,.62,.73)}
  {@const runoff=ease(p,.31,.41)-ease(p,.49,.59)+.55*(ease(p,.63,.69)-ease(p,.72,.83))}
  {@render basin()}
  <g transform="translate(174 111)">{@render sieve()}</g>
  {#each spiceSites as a,i (a)}<g transform="translate({174+a[0]} {107+a[1]}) rotate({a[2]}) scale(.78)">{@render spices(i)}</g>{/each}
  <!-- With hands omitted, the lifted handful itself shows the inward squeeze; the runoff stops before it is put back. -->
  {#each krautBits as s (s.key)}
    <g transform="translate({174+s.x*(44-19*lift-11*squeeze)} {107-47*lift+(8*s.y-4*(1-s.x*s.x))*(1+.79*lift-.30*squeeze)}) rotate({s.angle*(1+.85*lift)+10*squeeze}) scale({1-.10*squeeze})">{@render kraut(s.i,true,1)}</g>
  {/each}
  {@render drips(174,77,32,runoff,p)}
  {@render drips(174,149,20,runoff*.66,p+.09)}
{/snippet}

{#if step===1 || step===2}{@render rinsePress()}
{:else if step===4 || step===5 || step===13}{@render pot(step===13)}
{:else if step===6 || step===14}{@render drain(step===14)}
{:else if step===19}{@render squeezeCooled()}{/if}
