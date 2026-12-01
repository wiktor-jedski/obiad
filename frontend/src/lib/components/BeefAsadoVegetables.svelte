<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, potato } from './PierogiFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { aromatic, aromatics, feeder, feed } from './BeefCalderetaFood.svelte';
  import { roots, veg, oil, pan, mist } from './BeefAsadoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[128,150,170,190,210,232];
  const cloves=[[62,113],[89,113],[62,148],[89,148]];
  const frySites=[[-37,-3],[-13,-11],[23,-9],[-11,10],[28,8]];
  const groupX=(i:number,c:boolean)=>233+13*(i-2)+(c?11:-5);
  const groupY=(i:number,c:boolean)=>144+6*(i%2)+(c?9:-6);
</script>

{#if step===10}
  {@const t=9*part(p,.035,.94)}
  {@const active=t<5?0:1}
  {@const age=t-5*active}
  {@const k=Math.min(3,Math.floor(age))}
  {@const f=Math.min(1,age-k)}
  {@const travel=ease(t,4,5)}
  {@render board()}
  <defs>
    <g id="{id}-potato" transform="translate(180 102) scale(1.43 .71)">{@render potato()}</g>
    <g id="{id}-carrot" transform="translate(128 143) scale(.73 .88)">{@render carrot()}</g>
    {#each roots as i (i)}<clipPath id="{id}-sl{i}"><rect x={edges[i]} y="82" width={edges[i+1]-edges[i]} height="80"/></clipPath>{/each}
  </defs>
  {#each ['potato','carrot'] as kind,r (kind)}
    {@const local=t-r*5}
    {@const done=Math.max(0,Math.min(4,Math.floor(local-.56)+1))}
    {@const cy=r?143:102}
    {#if done<4}<clipPath id="{id}-uncut{r}"><rect x={edges[done]} y="80" width={235-edges[done]} height="83"/></clipPath><use href="#{id}-{kind}" clip-path="url(#{id}-uncut{r})"/>{/if}
    {#each roots as i (i)}{#if i<done || done===4}
      {@const released=ease(local,Math.min(i,3)+.56,Math.min(i,3)+.86)}
      {@const mid=(edges[i+1]+edges[i])/2}
      {@const dx=mix(mid,57+39*i,released)}
      <g transform="translate({dx} {cy+2*(i%2)*released})">
        {#if released<1}<g transform="translate({-mid} {-cy})" opacity={1-released}><use href="#{id}-{kind}" clip-path="url(#{id}-sl{i})"/></g>{/if}
        <g transform="rotate({mix(86,-9+3*i,released)}) scale({1.12*released} 1.13)" opacity={released}>{@render veg(i,!!r,0)}</g>
      </g>
    {/if}{/each}
  {/each}
  {#if p<.99}
    {@const at=mix(edges[k+1],edges[Math.min(k+2,4)],ease(f,.81,1))}
    {@const x=active?at:mix(at,edges[1],travel)}
    {@const cy=102+41*travel}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({x} {cy-22+39*(ease(f,.08,.56)-ease(f,.60,.81))}) rotate(-93) scale(.54) translate(48 22)"/></g>
  {/if}
{:else if step===11}
  {@const batch=2*part(p,.14,.97)}
  {@const oilLevel=ease(p,.04,.113)}
  <g transform="translate(106 125) scale(.70) translate(-146 -120)">{@render burner(146,169,.78*oilLevel)}{@render pan(oilLevel,0,0,0,0,0,0,p)}</g>
  <g transform="translate(238 147) scale(.93 .96)">{@render plate()}</g>
  {#if p<.15}<g opacity={1-ease(p,.135,.15)}>{@render cupPour(part(p,0,.14),109,73,106,125,oil,.5,.78)}</g>{/if}
  {#each [false,true] as isCarrot,n (isCarrot)}
    {@const t=part(batch-n)}
    {@const feedT=part(t,0,.26)}
    {@const flip=5*part(t,.27,.62)}
    {@const gather=ease(t,.66,.76)}
    {@const carry=ease(t,.76,.92)}
    {@const set=ease(t,.91,.985)}
    {@const sx=mix(106,236,carry)}
    {@const sy=mix(125,isCarrot?154:141,carry)-37*Math.sin(Math.PI*carry)}
    {#if (batch>=n && t<.26) || (p<.14 && n===0)}{@render feeder(feedT,111,59)}{/if}
    {#if batch>=n && t>.62 && t<1}<g transform="translate({sx-20*(1-gather)+16*set} {sy+6-13*(1-gather)-20*set}) scale(1.28 .85)" opacity={ease(t,.62,.68)-set}>{@render slotted()}</g>{/if}
    {#each roots as i (i)}
      {@const spot=frySites[i]}
      {@const base=feed(feedT,i,5,spot[0]/48,spot[1]/16,106+spot[0],125+spot[1],111,59)}
      {@const turn=ease(flip,i+.08,i+.72)}
      {@const rise=Math.sin(Math.PI*turn)}
      {@const x=feedT<1?base.x:sx+mix(spot[0],mix((i-2)*9,groupX(i,isCarrot)-236,set),gather)}
      {@const y=feedT<1?base.y:sy+mix(spot[1],mix(i%2*4-2,groupY(i,isCarrot)-(isCarrot?154:141),set),gather)-9*rise}
      {#if batch>=n}<g transform="translate({x} {y}) rotate({-14+i*6+19*rise}) scale(.89 {.90*(1-.88*rise)})">{@render veg(i,isCarrot,turn)}</g>{/if}
    {/each}
    {#if batch>=n && t>.25 && t<.65}
      {@const i=Math.min(4,Math.floor(flip))}
      {@const f=flip-i}
      {@const now=frySites[i]}
      {@const next=frySites[Math.min(4,i+1)]}
      {@const travel=ease(f,.77,1)}
      {@const dip=ease(t,.25,.27)-ease(t,.62,.65)}
      <g transform="translate({106+mix(now[0],next[0],travel)} {125+mix(now[1],next[1],travel)-9*Math.sin(Math.PI*ease(f,.08,.72))-16*(1-dip)}) scale(.61)" opacity={dip}>{@render tongs(1-ease(f,0,.1)+ease(f,.72,.83))}</g>
    {/if}
  {/each}
{:else if step===12}
  {@const cut=4*part(p,.47,.94)}
  {@const k=Math.min(3,Math.floor(cut))}
  {@const phase=cut-k}
  <g class="onion" style:--knife={1-ease(p,.43,.47)}><OnionPrep action="dice" progress={part(p,.005,.435)}/></g>
  <defs>
    <g id="{id}-whole-clove" transform="scale(.73)">{@render garlic()}</g>
    {#each [0,1] as row (row)}{#each [0,1] as col (col)}
      <clipPath id="{id}-garlic-{row}-{col}"><rect x={col?0:-20} y={row?-4:-24} width="20" height="20"/></clipPath>
    {/each}{/each}
  </defs>
  {#each cloves as c,i (c)}
    {@const t=2*(cut-i)}
    {@const across=ease(t,.53,.80)}
    {@const down=ease(t,1.53,1.85)}
    <g transform="translate({c[0]} {c[1]})">
      {#if across===0}<use href="#{id}-whole-clove"/>{:else}
        {#each [0,1] as row (row)}{#each [0,1] as col (col)}
          <g transform="translate({(col?3:-3)*down} {(row?2.5:-2.5)*across}) rotate({(col===row?10:-12)*down})">
            <use href="#{id}-whole-clove" clip-path="url(#{id}-garlic-{row}-{col})"/>
          </g>
        {/each}{/each}
      {/if}
    </g>
  {/each}
  {#if p>=.45 && p<.985}
    {@const stroke=Math.min(1,Math.floor(phase*2))}
    {@const f=phase*2-stroke}
    {@const next=cloves[Math.min(k+1,3)]}
    {@const travel=ease(f,.80,1)}
    {@const c=cloves[k]}
    {@const hit=ease(f,.03,.53)-ease(f,.59,.80)}
    {@const x=stroke?mix(c[0],next[0]+15,travel):mix(c[0]+15-29*ease(f,.03,.53),c[0],ease(f,.59,1))}
    {@const y=stroke?mix(c[1]-24,next[1]-4,travel)+33*hit:c[1]-4-20*ease(f,.59,1)}
    <g opacity={ease(p,.45,.47)-ease(p,.94,.985)}><ChefKnife transform="translate({x} {y}) rotate({stroke?mix(-94,-17,travel):mix(-17,-94,ease(f,.59,1))}) scale(.47) translate(48 22)"/></g>
  {/if}
{:else if step===13}
  {@const t=3*part(p,.02,.95)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const dip=ease(f,.035,.17)}
  {@const loaded=ease(f,.15,.25)}
  {@const carry=ease(f,.25,.52)}
  {@const empty=ease(f,.55,.72)}
  {@const back=ease(f,.75,1)}
  {@const x=mix(mix(118,241,carry),118,back)}
  {@const y=mix(mix(111+16*dip,87,carry)-34*Math.sin(Math.PI*carry),111,back)-20*Math.sin(Math.PI*back)}
  <g transform="translate(104 127) scale(.75) translate(-146 -120)">{@render burner(146,169,0)}{@render pan(1-.625*(k+loaded)/3,0,0,0,0,0,0,p)}</g>
  <g transform="translate(243 142) scale(.62 .76)">{@render bowl()}<ellipse rx={63*Math.sqrt((k+empty)/3)} ry={13.5*Math.sqrt((k+empty)/3)} fill={oil} stroke="none"/></g>
  {@render stream(243,91,243,142,oil,3.8,ease(f,.54,.60)-ease(f,.69,.75))}
  {#if p<.99}<g transform="translate({x+9} {y}) rotate({31*(empty-back)}) scale(.91)" opacity={1-ease(p,.94,.99)}><KitchenLadle full={loaded-empty} liquid={oil}/></g>{/if}
{:else if step===14}
  {@const add=part(p,.03,.38)}
  {@const stir=part(p,.35,.92)}
  {@const angle=4*Math.PI*stir}
  {@const soft=ease(p,.51,.89)}
  {@render burner(146,169,.60)}{@render pan(.375,0,0,0,0,0,0,p)}
  {#if add<1}{@render feeder(add,114,59)}{/if}
  {#each aromatics as s (s.i)}
    {@const tx=146+69*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const ty=120+19*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}
    {@const pos=feed(add,s.i,aromatics.length,s.x,s.y,tx,ty,114,59)}
    <g transform="translate({pos.x} {pos.y}) scale({.79-.09*soft})">{@render aromatic(s.i,soft)}</g>
  {/each}
  {#if p>.31 && p<.985}
    {@const dip=ease(p,.31,.375)-ease(p,.91,.985)}
    <g opacity={Math.min(1,4*dip)}><WoodenSpoon x={146+53*Math.cos(angle)} y={118+14*Math.sin(angle)-41*(1-dip)} angle={22+9*Math.sin(angle)}/></g>
  {/if}
  {@render mist(101,94,p,.48*soft)}
{/if}

<style>
  .onion > :global(g:last-child) { opacity: var(--knife); }
</style>
