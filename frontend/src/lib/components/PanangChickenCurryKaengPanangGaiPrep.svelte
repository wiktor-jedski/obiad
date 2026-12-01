<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Garlic from './ChickenMandiPrep.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { aromatic, chopped, limeLeaf, stalk } from './BeefRendangFood.svelte';
  import { lime, aromatic as zest } from './ThaiSteamedFishFood.svelte';
  import { pod } from './LiegeoiseSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { foodDefs, strip, edges, rings } from './PanangChickenCurryKaengPanangGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const chillies=[
    {kind:'dried',cx:88,ys:[101,116,131,146],left:-35,right:34,n:6},
    {kind:'fresh',cx:175,ys:[88,101,114,127,140,153],left:-35,right:34,n:6},
    {kind:'garnish',cx:250,ys:[103],left:-28,right:1,n:6},
  ];
  const rhizomes=[{kind:'galangal',cx:106,ys:[125],left:-45,right:45,n:10}, {kind:'stalk',cx:226,ys:[127],left:-46,right:47,n:10}];
  const curls=sites(29), beanRows=[92,108,124,140,156], leafX=[116,217];
  const columns=Array.from({length:11},(_,i)=>i), leaves=[-1,1];
  const breastTime=(t:number)=>8*part(t,.035,.94);
  function bladePos(groups:typeof chillies,k:number){const n=groups[0].n;const g=groups[Math.floor(k/n)];return g.cx+mix(g.left,g.right,(1+k%n)/(n+1));}
</script>

{#snippet blade(x:number,y:number,scale=.65)}<ChefKnife transform="translate({x} {y}) rotate(-98) scale({scale}) translate(48 22)"/>{/snippet}
{#snippet wholePlant(kind:string)}
  {#if kind==='galangal'}<g transform="scale(1.25 1.39)">{@render aromatic('galangal')}</g>
  {:else if kind==='stalk'}<g transform="scale(.50 1.12)">{@render stalk()}</g>
  {:else}
    <g transform="scale({kind==='garnish'?.75:.70} {kind==='dried'?.49:.54})" style:filter={kind==='dried'?'saturate(.64) brightness(.77)':undefined}>
      {@render chilli(false)}
      {#if kind==='dried'}<path d="m-43 -6 6 3 -2 4m8 -7 5 4 -3 4m13 -6 5 4 -3 3m12 -7 5 4 -3 4m9 -4 5 2" stroke="#84422e" stroke-width="2.4" fill="none"/>{/if}
    </g>
  {/if}
{/snippet}
{#snippet crossSection(kind:string,i:number)}
  {#if kind==='galangal'}<path d="M-3.7 -5.3q4 -3.4 7.3 .3q3.7 5.2 .7 9.2q-4.1 3.6 -7.7 -.4q-3 -4.4 -.3 -9.1Z" fill="#f2dcbc" stroke="#bb8d7b" stroke-width="1.25"/><path d="m-2 -2 1 -1m1 4 1.2 1" stroke="#d5b896" stroke-width="1.1"/>
  {:else if kind==='stalk'}<g transform="scale(.83 1.20)">{@render chopped('stem',i)}</g>
  {:else}{@render rings(kind==='dried')}{/if}
{/snippet}
{#snippet slicePlants(pepper:boolean)}
  {@const groups=pepper?chillies:rhizomes}
  {@const n=groups[0].n}
  {@const count=groups.length*n}
  {@const run=count*part(p,.035,pepper?.83:.94)}
  {@const k=Math.min(count-1,Math.floor(run))}
  {@const phase=run-k}
  {@const reserve=pepper?ease(p,.866,.961):0}
  {@render board()}
  {#if pepper}<g transform="translate(251 159) scale(.43 .48)">{@render plate()}</g>{/if}
  {#if pepper && p>.839 && p<.995}
    {@const reach=ease(p,.839,.866)-ease(p,.961,.995)}
    <g opacity={reach}><ChefKnife transform="translate({211+13*reserve+45*(1-reach)} {102+56*reserve-12*Math.sin(Math.PI*reserve)}) scale(.65) translate(48 22)"/></g>
  {/if}
  {#each groups as g,j (g.kind)}
    {@const w=(g.right-g.left)/(n+1)}
    {#each g.ys as y,row (y)}
      {@const hit=.08+.59*(y+(pepper?3:6)-78)/88}
      {@const local=run-j*n}
      {@const done=Math.max(0,Math.min(n,Math.floor(local+1-hit)))}
      <g transform="translate({g.cx} {y})">
        {#if done<n}
          <clipPath id="{id}-{j}-{row}-rem"><rect x={g.left+w*done} y="-24" width={g.right-g.left-w*done} height="50"/></clipPath>
          <g clip-path="url(#{id}-{j}-{row}-rem)">{@render wholePlant(g.kind)}</g>
        {/if}
        {#each columns as c (c)}
          {#if c<done || (done===n && c===n)}
            {@const free=ease(local,Math.min(c,n-1)+hit,Math.min(c,n-1)+hit+.23)}
            {@const x=g.left+(c+.5)*w-(n-c)*.9*free}
            {@const yCut=(c%2?2:-2)*free}
            {@const garnish=g.kind==='garnish'?reserve:0}
            {@const isRoot=!pepper}
            <g transform="translate({mix(x, (c-3)*6,garnish)} {mix(yCut,159-y+(c%2?1.8:-1.8),garnish)-12*Math.sin(Math.PI*garnish)}) rotate({(c%2?8:-9)*free}) scale({isRoot?.89:g.kind==='garnish'?.35:.60} {isRoot?1.16:.80})">{@render crossSection(g.kind,c)}</g>
          {/if}
        {/each}
      </g>
    {/each}
  {/each}
  {#if p<(pepper?.839:.98)}
    {@const down=part(phase,.08,.67)-ease(phase,.70,.85)}
    <g opacity={1-ease(p,pepper?.83:.94,pepper?.839:.98)}>{@render blade(mix(bladePos(groups,k),bladePos(groups,Math.min(k+1,count-1)),ease(phase,.82,1)),78+88*down,.55)}</g>
  {/if}
{/snippet}

{#snippet zestLimes()}
  <g transform="translate(167 160) scale(.93 .72)">{@render plate()}</g>
  <BoxGrater/>
  {#each [0,1] as i (i)}
    {@const t=part(p,.015+.475*i,.475+.475*i)}
    {@const contact=ease(t,0,.15)-ease(t,.81,1)}
    {@const slide=ease(t,.81,1)}
    {@const rub=part(t,.15,.81)}
    {@const wave=(1-Math.cos(4*Math.PI*rub))/2}
    <g transform="translate({mix(mix(68+42*i,69+41*i,slide),167-14*wave,contact)} {mix(132+8*i,65+57*wave,contact)-19*Math.sin(Math.PI*contact)}) rotate({-21*contact-12*wave}) scale(.75)">{@render lime(rub)}</g>
    {#each curls as s (s.i)}
      {@const release=(s.i%2? .54:.19)+(s.i/29)*.16}
      {@const fall=part(t,release,release+.09)}
      {#if fall>0}<g transform="translate({mix(156+8*s.x,159+27*s.x+i*8,fall)} {mix(105+s.i%7*3,158+6*s.y,fall*fall)}) rotate({s.angle}) scale(.75)">{@render zest(3)}</g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet halveBeans()}
  {@const down=part(p,.12,.68)-ease(p,.76,.93)}
  {@render board()}
  {@render foodDefs(id)}
  {#each beanRows as y (y)}
    {@const hit=.12+.56*(y+2-74)/92}
    {@const split=ease(p,hit,hit+.17)}
    <g transform="translate(160 {y}) scale(1.7 .91)">
      {#each [0,1] as i (i)}<g transform="translate({(i?12:-12)*split} {(i?-1:2)*split})" clip-path="url(#{id}-bean{i})">{@render pod()}<path d="M2 -3.4v5" stroke="#d9dfa3" stroke-width="1.5" opacity={split}/></g>{/each}
    </g>
  {/each}
  {#if p<.975}<g opacity={1-ease(p,.85,.975)}>{@render blade(163.4,74+92*down,.52)}</g>{/if}
{/snippet}

{#snippet stemAndShred()}
  {@const debone=2*part(p,.03,.38)}
  {@const k=Math.min(1,Math.floor(debone))}
  {@const f=debone-k}
  {@const ribs=ease(p,.38,.50)}
  {@const slice=8*part(p,.52,.945)}
  {@const which=Math.min(7,Math.floor(slice))}
  {@const v=slice-which}
  {@const startX=69}
  {@const travel=271-startX}
  {@render board()}
  <defs><g id="{id}-leaf" transform="scale(1.4 1.46)">{@render limeLeaf()}</g></defs>
  {#each leafX as x,h (x)}
    <g transform="translate({x} 125)">
      {#each leaves as side,r (side)}
        {@const open=ease(debone,r+.10+.56*(x+43-startX)/travel,r+.23+.56*(x+43-startX)/travel)}
        {#each [0,1,2,3,4] as c (c)}
          {@const y=side<0?-2-(5-c)*3.6:2+(4-c)*3.6}
          {@const hit=4*r+Math.min(c,3)+.09+.59*(x+43-startX)/travel}
          {@const cut=ease(slice,hit,hit+.17)}
          <clipPath id="{id}-shred{h}-{r}-{c}"><rect x="-45" {y} width="90" height="3.6"/></clipPath>
          <g transform="translate({(c%2?3:-3)*cut} {side*(5*open+(5-c)*2.2*cut)})" clip-path="url(#{id}-shred{h}-{r}-{c})"><use href="#{id}-leaf"/></g>
        {/each}
      {/each}
      <clipPath id="{id}-rib{h}"><rect x="-45" y="-2" width="90" height="4"/></clipPath>
      <g transform="translate({9*ribs} {-41*ribs}) rotate({-4*ribs})"><use href="#{id}-leaf" clip-path="url(#{id}-rib{h})"/><path d="M-48 3Q-29 -2 -1 .3T41 -2" fill="none" stroke="#acac6e" stroke-width="2.4"/></g>
    </g>
  {/each}
  {#if p<.405}
    {@const reset=ease(f,.72,1)}
    <g opacity={1-ease(p,.38,.405)}><ChefKnife transform="translate({startX+travel*(part(f,.10,.66)-reset)} {125+(k?2:-2)-20*Math.sin(Math.PI*reset)}) scale(-.5 .5) translate(48 22)"/></g>
  {:else if p>.50 && p<.98}
    {@const boundary=(n:number)=>125+leaves[Math.floor(n/4)]*(7+(4-n%4)*3.6)}
    {@const reset=ease(v,.72,1)}
    <g opacity={ease(p,.50,.52)-ease(p,.945,.98)}><ChefKnife transform="translate({startX+travel*(part(v,.09,.68)-reset)} {mix(boundary(which),boundary(Math.min(7,which+1)),reset)-16*Math.sin(Math.PI*reset)}) scale(-.50 .50) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet chickenSlices()}
  {@const run=breastTime(p)}
  {@const k=Math.min(7,Math.floor(run))}
  {@const f=run-k}
  <g style="filter:hue-rotate(134deg) saturate(.4)">{@render board()}</g>
  {@render foodDefs(id)}
  <g transform="translate(20 -1)">
    {#each edges.slice(0,-1) as left,i (left)}
      {@const hit=Math.min(i,7)+.63}
      {@const freed=ease(run,hit,hit+.23)}
      {@const gap=i===8?4:-(8-i)*5.5}
      <g transform="translate({gap*freed} {(i%2?2:-2)*freed})">{@render strip(id,i,0,freed)}</g>
    {/each}
    {#if p<.98}<g opacity={1-ease(p,.94,.98)}>{@render blade(mix(edges[k+1],edges[Math.min(k+2,8)],ease(f,.80,1)),82+73*(part(f,.08,.63)-ease(f,.69,.88)),.56)}</g>{/if}
  </g>
{/snippet}

{#if step===1}{@render slicePlants(true)}
{:else if step===2}<Garlic step={5} progress={p} {id}/>
{:else if step===3}{@render slicePlants(false)}
{:else if step===4}{@render zestLimes()}
{:else if step===8}{@render halveBeans()}
{:else if step===9}{@render stemAndShred()}
{:else if step===10}{@render chickenSlices()}{/if}
