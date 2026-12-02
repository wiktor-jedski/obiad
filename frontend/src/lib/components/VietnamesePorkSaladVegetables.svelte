<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import Stems from './ThaiPorkPeanutCurryPrep.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { half } from './JamaicanSteamedCabbageFood.svelte';
  import { cucumber } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  import { stalk } from './BeefRendangFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { saladBit } from './VietnamesePorkSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const strips=Array.from({length:15},(_,i)=>i), leaves=[91,127,162,198,231];
  const batonRows=[{y:81,bands:[-13,-6,0,6,13]},...Array.from({length:5},(_,i)=>({y:105+i*14,bands:[-5,0,5]}))];
  const onionRows=[88,103,118,139,155];
  const chunks=Array.from({length:17},(_,i)=>i);
</script>

{#snippet knife(x:number,y:number,along=false)}
  <ChefKnife transform="translate({x} {y}) rotate({along?-14:-103}) scale({along?.49:.44}) translate(48 22)"/>
{/snippet}
{#snippet chilliCut(t:number)}
  <Chilli step={t<.4?4:5} progress={t<.4?.668*part(t,0,.4):part(t,.4,1)}/>
{/snippet}
{#snippet celery()}
  <path d="M-59 -3Q-57 -5 -52 -4Q-5 -2 31 -4L56 -5Q60 -5 60 -2L59 3Q57 5 51 3Q9 1 -21 3L-55 5Q-60 5 -59 -3Z" fill="#b7cc8e" stroke="#799056" stroke-width="1.1"/>
  <path d="M-56 -2Q-13 0 34 -2L55 -3M-54 2Q-13 .5 13 .7l40 .2" fill="none" stroke="#e1ecbb" stroke-width="1.1"/>
{/snippet}
{#snippet onion()}
  <path d="M-64 -2Q-62 -6 -54 -5Q-44 -4 -36 -3L8 -3Q27 -3 64 -6L65 -3 24 0 64 1 61 4 9 2 -37 3Q-50 7 -60 5Q-66 4 -64 -2Z" fill="url(#{id}-spring)" stroke="#769060" stroke-width="1"/>
  <path d="M-54 -1Q-32 -2 -12 -.5Q10 -1 36 -3" fill="none" stroke="#d7e6bd" stroke-width="1.1"/>
{/snippet}
{#if step===4}
  {@const set=ease(p,.53,.62)}
  <g transform="translate({3*set} {52*set}) scale({1-.64*set})">{@render chilliCut(part(p,.01,.54))}</g>
  <g display={set===0?'none':'inline'} transform="translate({mix(320,92,set)} 18) scale(.74 .87)"><Stems step={3} progress={part(p,.61,.985)}/></g>
{:else if step===22}{@render chilliCut(p)}
{:else if step===19}
  {@const t=14*part(p,.032,.95)}{@const n=Math.min(13,Math.floor(t))}{@const f=t-n}
  {@render board()}
  <defs><clipPath id="{id}-quarter"><rect x="-.9" y="-49" width="73" height="99"/></clipPath>
    <g id="{id}-wedge" clip-path="url(#{id}-quarter)">{@render half()}<path d="M0 -46Q2 -17 0 43" fill="none" stroke="#a8b785" stroke-width="2"/></g>
  </defs>
  <g transform="translate(144 123) scale(1.47 .87)">
    {@const next=-1+(n+1)*4.88}{@const reach=.06+.53*(52+44*Math.sqrt(Math.max(.04,1-(next/70)**2)))/99}
    {@const taken=n+(f>=reach?(n===13?2:1):0)}{@const start=-1+taken*4.88}
    <clipPath id="{id}-uncut"><rect x={start} y="-50" width={74-start} height="99"/></clipPath>
    {#if taken<15}<use href="#{id}-wedge" clip-path="url(#{id}-uncut)"/>{/if}
    {#each strips as i (i)}
      {@const c=Math.min(i,13)}{@const edge=-1+(c+1)*4.88}{@const height=44*Math.sqrt(Math.max(.04,1-(edge/70)**2))}
      {@const at=.06+.53*(height+52)/99}{@const free=ease(t,c+at,c+at+.27)}
      {#if i<taken}
        {@const x=-1+(i+.5)*4.88}
        {#if free<1}<clipPath id="{id}-strip{i}"><rect x={x-2.44} y="-50" width="4.88" height="99"/></clipPath>
          <g transform="translate({-5*free} 0)" opacity={1-free}><use href="#{id}-wedge" clip-path="url(#{id}-strip{i})"/></g>{/if}
        {#each [-1,0,1] as j (j)}
          <g transform="translate({mix(x,-43+4.8*i+8*Math.sin(i*2.1+j),free)} {mix(j*height*.56,j*12+11*Math.sin(i*1.8+j),free)}) rotate({mix(88,(i*37+(j+1)*49)%98-49,free)}) scale({.71+.28*height/44} 1)" opacity={free}>{@render saladBit(0,i+j+1)}</g>
        {/each}
      {/if}
    {/each}
  </g>
  <g opacity={1-ease(p,.95,.99)}>{@render knife(144+1.47*(-1+4.88*(n+1+(n<13?ease(f,.83,1):0))),123+.87*(-52+99*(part(f,.06,.59)-ease(f,.61,.83))))}</g>
{:else if step===20}
  {@const cross=2*part(p,.03,.24)}{@const col=Math.min(1,Math.floor(cross))}{@const f=cross-col}
  {@const longs=8*part(p,.28,.96)}{@const pass=Math.min(7,Math.floor(longs))}{@const q=longs-pass}
  <g transform="translate(0 -45) scale(1 1.28)">{@render board()}</g>
  <defs><g id="{id}-cucumber" transform="scale(1.23 .91)">{@render cucumber()}</g><g id="{id}-celery">{@render celery()}</g></defs>
  {#each batonRows as r,j (r.y)}
    {@const first=j===0?0:j+2}{@const kind=j===0?'cucumber':'celery'}
    <g transform="translate(167 {r.y})">
      {#each [0,1,2] as c (c)}
        {@const at=.08+.51*(r.y+3-60)/110}{@const dx=c===0?-12*ease(cross,at,at+.18):c===2?10*ease(cross,1+at,1+at+.18):0}
        {#each r.bands.slice(1) as end,b (end)}
          {@const begin=r.bands[b]}{@const total=r.bands.length-1}{@const hit=.09+.51*(167-61+(c+1)*41+dx-75)/165}
          {@const cut=first+Math.min(b,total-2)+hit}{@const free=ease(longs,cut,cut+.13)}
          {@const earlier=b>0?ease(longs,first+b-1+hit,first+b-1+hit+.13):0}
          {@const dy=j===0?(b===3?4*earlier:-(3-b)*3.2*free):(b===0?-2.4*free:2*earlier)}
          {@const x=-61+c*41}
          <clipPath id="{id}-baton{j}-{c}-{b}"><rect {x} y={begin} width="41" height={end-begin}/></clipPath>
          <g transform="translate({dx} {dy})"><use href="#{id}-{kind}" clip-path="url(#{id}-baton{j}-{c}-{b})"/>
            <g clip-path="url(#{id}-baton{j}-{c}-{b})" opacity={free}><path d="M{x+2} {begin+.6}l36 -.3 -1.5 {Math.max(1,end-begin-2)} -34.5 .4Z" fill={j===0?'#dfedb7':'#d6e5ab'} stroke={j===0?'#83a666':'#a2b579'} stroke-width=".8"/>
              {#if j===0 && (b===0 || b===3)}<path d="M{x+3} {end-1.6}l33 -.3" stroke="#719659" stroke-width="1.3"/>{/if}</g>
          </g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if p<.27}<g opacity={1-ease(p,.24,.27)}>{@render knife(147+41*(col+(col<1?ease(f,.82,1):0)),60+110*(part(f,.08,.59)-ease(f,.62,.82)))}</g>
  {:else}
    {@const row=pass<3?batonRows[0]:batonRows[pass-2]}{@const y=row.y+(pass<3?row.bands[pass+1]:0)}
    <g opacity={ease(p,.27,.29)-ease(p,.96,.99)}>{@render knife(75+165*(part(q,.09,.60)-ease(q,.66,.97)),y-15*(1-ease(q,0,.09))-16*ease(q,.66,.95),true)}</g>
  {/if}
{:else if step===21}
  {@const t=14*part(p,.032,.95)}{@const n=Math.min(13,Math.floor(t))}{@const f=t-n}
  {@render board()}
  <defs><linearGradient id="{id}-spring"><stop stop-color="#f2ebc9"/><stop offset=".32" stop-color="#dce8b4"/><stop offset=".64" stop-color="#92b773"/><stop offset="1" stop-color="#578650"/></linearGradient>
    <g id="{id}-allium">{@render onion()}</g><g id="{id}-grass" transform="scale(.7 .62)">{@render stalk()}</g></defs>
  {#each onionRows as y,r (y)}
    {#each strips as i (i)}
      {@const left=-68+i*9}{@const at=.06+.54*(y+4-67)/101}{@const contact=Math.min(i,13)+at}{@const free=ease(t,contact,contact+.20)}
      {@const dx=(i-14)*3.3*free}{@const x=175+left+4.5}
      <clipPath id="{id}-ring{r}-{i}"><rect x={left} y="-11" width="9" height="22"/></clipPath>
      {#if free<1}<g transform="translate({175+dx} {y})" opacity={1-free}><use href="#{id}-{r<3?'allium':'grass'}" clip-path="url(#{id}-ring{r}-{i})"/></g>{/if}
      {#if free>0}<g transform="translate({x+dx} {y+1.2*Math.sin(i+r)*free}) rotate({mix(80,9*(i%3-1),free)}) scale({mix(.65,.94,free)})" opacity={free}>
        {#if r<3}<ellipse rx="4.4" ry="2.9" fill={i<5?'#e4e6b6':'#96bb7f'} stroke={i<5?'#b0be89':'#628858'} stroke-width="1.2"/><ellipse rx="2.25" ry="1.15" fill="#b0996d" stroke="#c5d6a0" stroke-width=".85"/>
        {:else}{@render saladBit(4,i)}{/if}</g>{/if}
    {/each}
  {/each}
  <g opacity={1-ease(p,.95,.99)}>{@render knife(175-68+9*(n+1+(n<13?ease(f,.82,1):0)),67+101*(part(f,.06,.60)-ease(f,.64,.82)))}</g>
{:else if step===23}
  {@const split=2*part(p,.03,.23)}{@const row=Math.min(1,Math.floor(split))}{@const u=split-row}
  {@const t=16*part(p,.26,.95)}{@const n=Math.min(15,Math.floor(t))}{@const f=t-n}
  {@render board()}
  {#each [103,141] as y,r (y)}
    <defs><g id="{id}-leaves{r}">{#each leaves as x,i (x)}<g transform="translate({x} {y+2*(i%2)}) rotate({i%2?7:-6}) scale({r===0?1.13:.88})">{#if r===0}<PadThaiBite kind="coriander"/>{:else}{@render mint()}{/if}</g>{/each}</g></defs>
    {#each chunks as i (i)}{#each [0,1] as b (b)}
      {@const x=69+i*11}{@const hit=.09+.49*(x+11-65)/192}{@const dy=(b===0?-4:3)*ease(split,r+hit,r+hit+.17)}
      {@const at=.08+.50*(y+(b===0?0:14)+dy-77)/96}{@const contact=Math.min(15,i)+at}{@const move=ease(t,contact,contact+.22)}
      <clipPath id="{id}-herb{r}-{i}-{b}"><rect {x} y={y+(b===0?-20:0)} width="11" height="20"/></clipPath>
      <g transform="translate({((i-16)*1.3+(11*i+7*b+r)%9-4)*move} {dy+((7*i+11*b+5*r)%19-9)*move}) rotate({((43*i+69*b+23*r)%135-67)*move} {x+5.5} {y+(b===0?-4:4)})"><use href="#{id}-leaves{r}" clip-path="url(#{id}-herb{r}-{i}-{b})"/></g>
    {/each}{/each}
  {/each}
  {#if p<.25}<g opacity={1-ease(p,.23,.25)}>{@render knife(65+192*(part(u,.09,.58)-ease(u,.67,.95)),(row===0?103:141)-13*(1-ease(u,0,.09))-16*ease(u,.67,.95),true)}</g>
  {:else}<g opacity={ease(p,.25,.27)-ease(p,.95,.99)}>{@render knife(80+11*(n+(n<15?ease(f,.81,1):0)),77+96*(part(f,.08,.58)-ease(f,.62,.81)))}</g>{/if}
{/if}
