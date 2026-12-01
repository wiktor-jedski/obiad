<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { gingerOutline, peeledGinger, leafDefs, leafPiece } from './KidneyBeanCurryFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const lanes=[-38,-19,0,19];
  const sprigs=[
    { tip:[88,103], fork:[76,119], angle:-49 },
    { tip:[108,85], fork:[99,107], angle:-20 },
    { tip:[134,95], fork:[116,115], angle:6 },
    { tip:[151,111], fork:[126,129], angle:30 },
    { tip:[151,135], fork:[119,141], angle:48 }
  ];
  const columns=Array.from({length:16},(_,i)=>85+i*8.6);
  const rows=[88,101,108,115,122,129,134.5,139.5,144.5,149.5,155.5];
  const scores=rows.slice(1,5);
  const peeled=$derived(part(p,.04,.90)*lanes.length);
  const pickClock=$derived(part(p,.03,.95)*sprigs.length);
  const mince=$derived(part(p,.375,.90));
  const across=$derived(part(mince,.31,.98)*(columns.length-2));
  const scoreClock=$derived(part(mince,.01,.28)*scores.length);
</script>

{#snippet peelRoot()}
  {@render board()}
  <g transform="translate(148 119) scale(1.32)">
    {@render peeledGinger()}
    <defs><g id="{id}-skin">
      <path d={gingerOutline} fill="#c39c68" stroke="#856640" stroke-width="1.7"/>
      <path d="M-30 -8q6 5 5 14M-23 -7q5 3 4 9M-12 -20q4 4 11 2M0 -7q6 6 6 11M14 -18q4 4 11 4M19 3q4 4 3 8" fill="none" stroke="#a47b4c" stroke-width="1.55"/>
      <path d="M-33 -5q-5 5 0 12q3 3 5 -1q1 -6 -2 -10Z" fill="#ecd093" stroke="#a68451" stroke-width="1"/>
    </g></defs>
    {#each lanes as x,i (x)}
      {@const sweep=ease(peeled-i,.12,.72)}
      {@const edge=mix(-29,21,sweep)}
      {#if sweep<1}
        <clipPath id="{id}-lane-{i}"><rect {x} y={edge} width="19.02" height={22-edge}/></clipPath>
        <use href="#{id}-skin" clip-path="url(#{id}-lane-{i})"/>
      {/if}
      {#if sweep>.22}
        {@const curl=ease(sweep,.22,.85)}
        {@const drop=ease(peeled-i,.68,.96)}
        <path transform="translate({x+8.4+(i-1)*3*drop} {mix(Math.min(edge,16),26+(i%2)*2,drop)}) rotate({-14+i*6+43*drop}) scale({curl})" d="M-7 0q1 -4 5 -3q5 1 4 -2q-1 -2 -3 -1q1 -4 5 -3q4 2 2 6q-1 4 -6 3q-4 -.6 -5 3Z" fill="#c29b6b" stroke="#936b46" stroke-width="1"/>
      {/if}
    {/each}
    {#if p<.95}
      {@const i=Math.min(3,Math.floor(peeled))}
      {@const f=peeled-i}
      {@const travel=ease(f,.76,1)}
      <g transform="translate({mix(lanes[i],lanes[Math.min(3,i+1)],travel)+7.3} {mix(-29,21,ease(f,.12,.72)-travel)-5*Math.sin(Math.PI*travel)-3}) scale(1.15)" opacity={1-ease(p,.88,.95)}>{@render peeler()}</g>
    {/if}
  </g>
{/snippet}

{#snippet pickLeaves()}
  {@render board()}{@render leafDefs(id)}
  <g transform="translate(229 134) scale(.65 .62)">{@render bowl()}</g>
  {#each sprigs as s,i (s)}
    {@const sx=s.tip[0]}
    {@const sy=s.tip[1]}
    <path d="M{65+i*2.7} {151+i*.8} Q{s.fork[0]} {s.fork[1]} {sx} {sy}" fill="none" stroke="#557641" stroke-width="3.4"/>
    <path d="M{65+i*2.7} {150+i*.8} Q{s.fork[0]} {s.fork[1]-1} {sx} {sy-1}" fill="none" stroke="#9ab976" stroke-width="1.35"/>
    {@const f=part(pickClock-i)}
    {@const pluck=ease(f,.12,.48)}
    {@const split=ease(f,.55,.72)}
    {@const drop=ease(f,.75,.93)}
    {@const xx=mix(sx,228+(i-2)*7,pluck)}
    {@const yy=mix(sy,84+(i%2)*5,pluck)-19*Math.sin(Math.PI*pluck)}
    {#each [-1,1] as side (side)}
      <g transform="translate({xx+side*(4.4*split+2*drop)} {mix(yy,132+(i%3)*1.4,drop)}) rotate({s.angle*(1-pluck)+side*(split*14+drop*(19+i*11))}) scale({mix(1.72,1.08,drop)})">
        {@render leafPiece(id,side===-1?0:1)}
      </g>
    {/each}
    {#if f>0 && f<.89}
      {@const release=ease(f,.73,.89)}
      <g transform="translate({xx-5-4.4*split-12*release} {yy-2-26*(1-ease(f,0,.12))-28*release}) scale(-.53 .53)" opacity={1-release}>{@render tongs(1-ease(f,.015,.11)+release)}</g>
      {#if f>.43}
        {@const approach=ease(f,.43,.55)}
        <g transform="translate({xx+6+4.4*split+8*(1-approach+release)} {yy-2-22*(1-approach+release)}) scale(.50)" opacity={approach-release}>{@render tongs(1-approach+release)}</g>
      {/if}
    {/if}
  {/each}
{/snippet}

{#snippet aromatics()}
  <g transform="translate(106 113) scale(.56)">{@render whole('garlic')}</g>
  <g transform="translate(142 111) rotate(13) scale(.50)">{@render whole('garlic')}</g>
  <g transform="translate(184 114) scale(.56)">{@render peeledGinger()}</g>
  {#each [132,137,142,147,152] as y,i (y)}
    <path d="M{89+i*3} {y}Q134 {y+1.4} {207-i*3} {y-.8}" fill="none" stroke="#58814a" stroke-width="3.6"/>
    <path d="M{89+i*3} {y-.7}Q134 {y+.5} {207-i*3} {y-1.6}" fill="none" stroke="#a7c87d" stroke-width="1.25"/>
  {/each}
{/snippet}

{#snippet knife(x:number,y:number,angle:number,scale:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({scale}) translate(48 22)"/>
{/snippet}

{#snippet minceAromatics()}
  {@render board()}
  <defs>
    <g id="{id}-raw">{@render aromatics()}</g>
    <mask id="{id}-shape" maskUnits="userSpaceOnUse" x="85" y="88" width="132" height="68" style="mask-type:alpha"><use href="#{id}-raw"/></mask>
    <g id="{id}-scored">
      <use href="#{id}-raw"/>
      <g mask="url(#{id}-shape)">
        {#each scores as y,r (y)}
          <path d="M85 {y}H{85+132*ease(scoreClock-r,.08,.70)}" fill="none" stroke="#ae8c5a" stroke-width="1.05"/>
        {/each}
      </g>
    </g>
  </defs>
  {#each columns.slice(0,-1) as x,c (x)}
    {#each rows.slice(0,-1) as y,r (y)}
      {@const bottom=rows[r+1]}
      {@const hit=.08+.59*(bottom-80)/79}
      {@const cut=Math.min(c,columns.length-3)}
      {@const free=ease(across,cut+hit,cut+hit+.14)}
      {@const distance=Math.max(0,across-c-hit)}
      {@const dx=c===columns.length-2 ? 3*free : -1.8*(Math.floor(distance)+ease(distance%1,0,.14))-(2+(c*3+r*7)%9)*free}
      {@const dy=((r-4)*.5+(c*7+r*3)%15-7)*free}
      {@const twist=((c*29+r*17)%101-50)*free}
      <clipPath id="{id}-cell-{c}-{r}"><rect {x} {y} width={columns[c+1]-x+.01} height={bottom-y+.01}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({twist} {(x+columns[c+1])/2} {(y+bottom)/2})"><g clip-path="url(#{id}-cell-{c}-{r})">
        <use href="#{id}-scored"/>
        {#if free>0}<path d="M{x+.6} {y}V{bottom}" mask="url(#{id}-shape)" fill="none" stroke="#ae8e58" stroke-width="1.35" opacity={free}/>{/if}
      </g></g>
    {/each}
  {/each}
  {#if mince>0 && mince<.30}
    {@const k=Math.min(scores.length-1,Math.floor(scoreClock))}
    {@const f=scoreClock-k}
    {@const move=ease(f,.73,1)}
    {@render knife(85+132*(ease(f,.08,.70)-move),mix(scores[k],scores[Math.min(k+1,scores.length-1)],move)-11*Math.sin(Math.PI*move),-145,.65)}
  {:else if mince>=.30 && mince<1}
    {@const k=Math.min(columns.length-3,Math.floor(across))}
    {@const f=across-k}
    {@const y=80+79*(part(f,.08,.67)-ease(f,.69,.92))}
    <g opacity={ease(mince,.30,.32)-ease(mince,.98,1)}>{@render knife(mix(columns[k+1],columns[Math.min(k+2,columns.length-2)],ease(f,.81,1)),y,-128,.65)}</g>
  {/if}
{/snippet}

{#if step===1}{@render peelRoot()}
{:else if step===2}{@render pickLeaves()}
{:else}
  {@const pan=ease(p,.263,.388)}
  {@const wide=ease(p,.90,.99)}
  {@const zoom=mix(1,.80,wide)}
  <g transform="translate(160 {-35*wide}) scale({zoom}) translate(-160 {-208*pan*(1-wide)})">
    <OnionPrep action="dice" progress={part(p,0,.285)} />
    <g transform="translate(0 {mix(208,110,wide)})">{@render minceAromatics()}</g>
  </g>
{/if}
