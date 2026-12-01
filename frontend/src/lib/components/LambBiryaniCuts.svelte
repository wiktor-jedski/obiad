<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tomatoRound } from './OmeletWithHamAndVegetablesFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { chili } from './LambBiryaniFood.svelte';
  let { step, progress:p }:{ step:number; progress:number }=$props();
  const id=$props.id();
  const items=[0,1,2,3], bounds=[-39,-24,-12,0,12,24,39];
  const pods=[[88,99],[158,99],[229,99],[118,139],[199,139]];
  const cols=[-54,-44,-34,-24,-14,-4,6,16,26,36,46,56],rows=[-28,-15,-5,5,15,28];
</script>

{#snippet bulb(i:number)}
  {#if i===3}<g transform="scale(1.25 1.12)">{@render whole('tomato')}</g>
  {:else}<g transform="rotate(90) scale(.93 .93) translate(-148 -115)">{@render peeledOnion()}</g>{/if}
{/snippet}
{#snippet face(i:number)}
  {#if i===3}{@render tomatoRound()}
  {:else}<g fill="none"><ellipse rx="17" ry="15.4" fill="#f2e4bb" stroke="#bca272" stroke-width="1.3"/><ellipse rx="14" ry="12.2" stroke="#fffae5" stroke-width="2.1"/><ellipse rx="10.8" ry="9" stroke="#ceba91" stroke-width="1.2"/><ellipse rx="7.9" ry="6.4" stroke="#fff8de" stroke-width="2"/><ellipse rx="4.7" ry="3.6" stroke="#d7c49c" stroke-width="1"/></g>{/if}
{/snippet}
{#snippet slicing()}
  {@const time=4*part(p,.015,.97)}
  <g transform="translate(0 -29)">{@render board()}</g>
  {#each [68,162,254] as x (x)}<g transform="translate({x} 165) scale(.67 .95)">{@render plate()}</g>{/each}
  {#each items as item (item)}
    {@const f=part(time-item)}
    {@const ready=ease(f,0,.095)}
    {@const x=mix(65+59*item,166,ready)}
    {@const y=mix(49,102,ready)}
    {@const sc=mix(.48,.9,ready)}
    {@const timeCut=5*part(f,.12,.74)}
    {@const n=Math.min(4,Math.floor(timeCut))}
    {@const cycle=timeCut-n}
    {@const done=n+Number(cycle>=.53)}
    {@const serve=ease(f,.76,.98)}
    {#if done<5}
      <clipPath id="{id}-rest-{item}"><rect x={bounds[done]} y="-42" width={43-bounds[done]} height="84"/></clipPath>
      <g transform="translate({x} {y}) scale({sc})" ><g clip-path="url(#{id}-rest-{item})">{@render bulb(item)}</g></g>
    {/if}
    {#each bounds.slice(1) as right,i (right)}
      {#if i<done || done===5}
        {@const free=ease(timeCut,Math.min(i,4)+.53,Math.min(i,4)+.94)}
        {@const mid=(right+bounds[i])/2}
        {@const dx=i===5?4*free:-(5-i)*3.4*free}
        {@const dest=item<2?68:item===2?162:254}
        {@const dstX=dest+(i-2.5)*12}
        {@const dstY=161+(item===0?-7:item===1?6:0)+(i%2)*2}
        {@const cx=mix(x+sc*(mid+dx),dstX,serve)}
        {@const cy=mix(y+5*free,dstY,serve)-7*Math.sin(Math.PI*serve)}
        {@const diameter=.57+.43*Math.sin(Math.PI*(i+.5)/6)}
        <clipPath id="{id}-slice-{item}-{i}"><rect x={bounds[i]} y="-42" width={right-bounds[i]} height="84"/></clipPath>
        {#if free<1}<g transform="translate({cx-sc*mid} {cy}) scale({sc})" opacity={1-ease(free,.04,.68)}><g clip-path="url(#{id}-slice-{item}-{i})">{@render bulb(item)}</g></g>{/if}
        <g transform="translate({cx} {cy}) scale({mix(.09+.31*free,.31,serve)*diameter} {mix(1.62,item<2?.37:.76,serve)*diameter})" opacity={ease(free,.04,.68)}>{@render face(item)}</g>
      {/if}
    {/each}
    {#if f>.095 && f<.77}
      {@const down=ease(cycle,.035,.53)-ease(cycle,.57,.84)}
      {@const edge=mix(bounds[n+1],bounds[Math.min(n+2,5)],ease(cycle,.84,1))}
      <g opacity={ease(f,.095,.12)-ease(f,.74,.77)}><ChefKnife transform="translate({x+sc*edge} {y-34+66*down}) rotate(-98) scale(.46) translate(48 22)"/></g>
    {/if}
  {/each}
{/snippet}
{#snippet slits()}
  {@const time=5*part(p,.025,.97)}
  {@const n=Math.min(4,Math.floor(time))}
  {@const f=time-n}
  {@const blade=ease(f,.16,.68)}
  {@const next=pods[Math.min(4,n+1)]}
  {@const carry=ease(f,.74,.98)}
  {@render board()}
  {#each pods as at,i (at)}
    <g transform="translate({at[0]} {at[1]}) scale(.89 1.06)">{@render chili(ease(time-i,.16,.68))}</g>
  {/each}
  {@const tipX=mix(pods[n][0]+.89*mix(-28,29,blade),next[0]-.89*28,carry)}
  {@const tipY=mix(pods[n][1]+mix(-3,1,blade),next[1]-3,carry)-13*Math.sin(Math.PI*carry)-16*(1-ease(f,.025,.16))}
  <g opacity={1-ease(p,.945,.99)}><ChefKnife transform="translate({tipX} {tipY}) rotate(-47) scale(.65) translate(48 22)"/></g>
{/snippet}
{#snippet leaves()}
  <g transform="translate(-25 -6) rotate(23)">{@render mint()}</g><g transform="translate(-23 6) rotate(-23)">{@render mint()}</g><g transform="translate(-17 0) rotate(7)">{@render mint()}</g>
  <g transform="translate(23 -2) scale(.86)">{@render sprig()}</g><g transform="translate(25 5) rotate(-14) scale(.79)">{@render sprig()}</g>
{/snippet}
{#snippet chopHerbs()}
  {@const along=4*part(p,.03,.35)}
  {@const across=10*part(p,.37,.79)}
  {@const gather=ease(p,.80,.88)}
  {@const carry=ease(p,.88,.95)}
  {@const leave=ease(p,.95,.99)}
  {@const sweep=mix(202,77,gather)}
  {@render board()}
  <g transform="translate(238 63) scale(.47 .56)">{@render plate()}</g>
  {#if p>.79 && leave<1}
    <g opacity={ease(p,.79,.81)*(1-leave)}><ChefKnife transform="translate({sweep+137*carry+13*leave} {116-59*carry-18*leave}) rotate(-6) scale(.55) translate(48 22)"/></g>
  {/if}
  <g transform="translate(141 123) scale(1.58 1.20)">
    <defs><g id="{id}-leaves">{@render leaves()}</g></defs>
    {#each rows.slice(0,-1) as top,r (top)}
      {#each cols.slice(0,-1) as left,c (left)}
        {@const horizontal=Math.min(3,r)+.10+.59*(54-left)/110}
        {@const rowGap=(r-2)*1.6*ease(along,horizontal,horizontal+.12)}
        {@const contact=Math.min(9,c)+.10+.55*(35+(rows[r+1]+top)/2+rowGap)/74}
        {@const loose=ease(across,contact,contact+.15)}
        {@const cx=(left+cols[c+1])/2}
        {@const cy=(top+rows[r+1])/2}
        {@const pile=cx<0?-24:24}
        {@const x=mix(cx,pile+.62*(cx-pile)+4*Math.sin(r*2.7+c*1.6),loose)}
        {@const y=mix(cy+rowGap,.65*cy+4*Math.cos(2.3*c+r),loose)}
        {@const reserve=r===1 && (c===3 || c===4 || c===7 || c===8)}
        {@const offset=c===3?8:c===4?17:c===7?28:37}
        {@const pickup=(202+offset-(141+1.58*x))/125}
        {@const px=reserve?Math.min(x,(sweep+offset-141)/1.58)+137*carry/1.58:x}
        {@const py=reserve?mix(y,(-4+2*(c%2))/1.2,ease(gather,pickup,pickup+.08))-59*carry/1.2:y}
        <clipPath id="{id}-leaf-{r}-{c}"><rect x={left} y={top} width={cols[c+1]-left} height={rows[r+1]-top}/></clipPath>
        <g transform="translate({px} {py}) rotate({loose*((r*41+c*61)%119-59)}) scale({1-.10*loose} {1-.23*loose}) translate({-cx} {-cy})"><use href="#{id}-leaves" clip-path="url(#{id}-leaf-{r}-{c})"/></g>
      {/each}
    {/each}
    {#if p<.365}
      {@const n=Math.min(3,Math.floor(along))}
      {@const f=along-n}
      {@const advance=part(f,.10,.69)}
      {@const returnTo=ease(f,.71,.99)}
      {@const edge=mix(rows[n+1],rows[Math.min(n+2,4)],returnTo)}
      <g opacity={1-ease(p,.345,.365)}><ChefKnife transform="translate({mix(54,-56,advance)+110*returnTo} {edge-9*Math.sin(Math.PI*returnTo)}) rotate(-27) scale(.46) translate(48 22)"/></g>
    {:else if p<.81}
      {@const n=Math.min(9,Math.floor(across))}
      {@const f=across-n}
      {@const touch=part(f,.10,.65)-ease(f,.72,.93)}
      {@const edge=mix(cols[n+1],cols[Math.min(n+2,10)],ease(f,.79,1))}
      <g opacity={ease(p,.365,.37)-ease(p,.79,.81)}><ChefKnife transform="translate({edge} {-35+74*touch}) rotate(-103) scale(.45) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}
{#if step===2}{@render slicing()}{:else if step===6}{@render slits()}{:else if step===7}{@render chopHerbs()}{/if}
