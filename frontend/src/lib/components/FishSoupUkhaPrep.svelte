<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { crescent } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import SalmonFillet from './SalmonFillet.svelte';
  import { cod } from './FishInGreekStyleFood.svelte';
  import { carrot, coin } from './BeefStewFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fishCube } from './FishSoupUkhaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rootSites=[[104,83],[220,83],[104,137],[220,137]];
  const rows=[-18,-6,6,18];
  const carrotEdges=Array.from({length:15},(_,i)=>-2+i*144/14);
  const fishEdges=[-76,-55,-33,-11,11,33,55,76];
  const potatoEdges=[-37,-18,0,18,37];
  const onionEdges=[-2,8,18,28,38,48,58,68,76];
</script>

{#snippet worktop()}
  <g transform="translate(0 -70) scale(1 1.43)">{@render board()}</g>
{/snippet}

{#snippet sliceOnion(n:number,t:number)}
  {@const time=7*part(t,.025,.94)}
  <g transform="translate({n?191:82} 85)">
    <defs><g id="{id}-half-{n}"><g transform="scale(1 .83)">{@render onionHalf()}</g></g></defs>
    {#each onionEdges.slice(1) as right,c (right)}
      {@const left=onionEdges[c]}
      {@const free=ease(time,Math.min(c,6)+.60,Math.min(c,6)+.87)}
      <clipPath id="{id}-slice-{n}-{c}"><rect x={left} y="-43" width={right-left} height="51"/></clipPath>
      {#if free<1}<use href="#{id}-half-{n}" clip-path="url(#{id}-slice-{n}-{c})" opacity={1-free}/>{/if}
      {#if free>0}
        <g transform="translate({(left+right)/2+(c-4)*2.5*free} {-11+(c%2)*3}) rotate({-73+4*(c%3)}) scale({.59+.42*Math.sin(Math.PI*(c+.5)/8)})" opacity={free}>{@render crescent()}</g>
      {/if}
    {/each}
    {#if t<.99 && (n===0 || t>0)}
      {@const k=Math.min(6,Math.floor(time))}
      {@const f=time-k}
      {@const down=ease(f,.04,.60)-ease(f,.66,.89)}
      <g opacity={1-ease(t,.94,.99)}><ChefKnife transform="translate({mix(onionEdges[k+1],onionEdges[Math.min(7,k+2)],ease(f,.88,1))} {-37+39*down}) rotate(-78) scale(.34) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet carrots(n:number,t:number)}
  {@const time=13*part(t,.025,.94)}
  <g transform="translate(107 {n?148:115})">
    {#each carrotEdges.slice(1) as right,c (right)}
      {@const left=carrotEdges[c]}
      {@const mid=(left+right)/2}
      {@const free=ease(time,Math.min(c,12)+.58,Math.min(c,12)+.87)}
      {@const size=.18+.86*Math.min(1,Math.max(0,mid)/123)}
      <clipPath id="{id}-coin-{n}-{c}"><rect x={left} y="-17" width={right-left} height="34"/></clipPath>
      <g transform="translate({(c-11)*4.0*free} {(c%2?2:-2)*free})">
        {#if free<1}<g clip-path="url(#{id}-coin-{n}-{c})" opacity={1-free}>{@render carrot()}</g>{/if}
        {#if free>0}<g transform="translate({mid} 0) rotate(-72) scale({size} {size*.57})" opacity={free}>{@render coin()}</g>{/if}
      </g>
    {/each}
    {#if t>0 && t<.985}
      {@const cut=Math.min(12,Math.floor(time))}
      {@const f=time-cut}
      {@const tipY=mix(5,15,Math.min(1,carrotEdges[cut+1]/124))}
      {@const lift=1-ease(f,.06,.58)+ease(f,.63,.85)}
      <g opacity={ease(t,0,.025)-ease(t,.94,.985)}><ChefKnife transform="translate({mix(carrotEdges[cut+1],carrotEdges[Math.min(13,cut+2)],ease(f,.85,1))} {tipY-39*lift}) rotate(-89) scale(.57) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet peel(n:number,t:number)}
  {@const strokes=4*part(t,.04,.94)}
  {@const k=Math.min(3,Math.floor(strokes))}
  {@const f=strokes-k}
  {@const sweep=ease(f,.06,.72)}
  {@const back=ease(f,.76,.98)}
  <g transform="translate({rootSites[n][0]} {rootSites[n][1]}) scale(1.02)">
    {@render potato()}
    <mask id="{id}-skin-{n}" maskUnits="userSpaceOnUse" x="-38" y="-26" width="77" height="53">
      <rect x="-38" y="-26" width="77" height="53" fill="white" stroke="none"/>
      {#each rows as y,r (y)}<rect x="-38" y={y-6.1} width={76*ease(strokes-r,.06,.72)} height="12.2" fill="black" stroke="none"/>{/each}
    </mask>
    <g mask="url(#{id}-skin-{n})">{@render potato(true)}</g>
    {#each rows as y,r (y)}
      {@const strip=ease(strokes-r,.08,.72)}
      {@const drop=ease(strokes-r,.72,.95)}
      {#if strip>0}<path d="M0 0 q-6 7 -12 3 t-14 3" transform="translate({mix(-34+68*strip,38+r*2,drop)} {mix(y,15+4*r,drop)}) rotate({-14+22*r*drop})" fill="none" stroke="#a77a4e" stroke-width="3.2" pathLength="1" stroke-dasharray="{strip} 2"/>{/if}
    {/each}
    {#if t>0 && t<1}
      <g transform="translate({mix(-37+74*sweep,k===3?49:-37,back)} {mix(rows[k],rows[Math.min(3,k+1)],back)-12*Math.sin(Math.PI*back)}) rotate(76) translate(-2 -3)" opacity={ease(t,0,.04)-ease(t,.94,1)}>{@render peeler()}</g>
    {/if}
  </g>
{/snippet}

{#snippet dice(kind:'potato'|'cod'|'salmon',n:number,t:number)}
  {@const root=kind==='potato'}
  {@const salmon=kind==='salmon'}
  {@const edges=root?potatoEdges:fishEdges}
  {@const cuts=edges.length-2}
  {@const key=`${id}-${kind}-${n}`}
  {@const seam=ease(t,.06,.28)}
  {@const time=cuts*part(t,.34,.94)}
  <g transform="translate({root?rootSites[n][0]:161} {root?rootSites[n][1]:salmon?141:74})">
    <defs><g id={key}>{#if root}<g transform="scale(1.02)">{@render potato()}</g>{:else if salmon}<g transform="translate(0 5) scale(2.07 1.26)"><SalmonFillet/></g>{:else}{@render cod()}{/if}</g></defs>
    {#each [0,1] as r (r)}
      {@const y0=r?-1:-27}
      {@const y1=r?26:-1}
      {@const dy=r?(root?3:6)*ease(t,.27,.33):0}
      {@const contact=r?.65:.40}
      {#each edges.slice(1) as right,c (right)}
        {@const left=edges[c]}
        {@const mid=(left+right)/2}
        {@const amount=(salmon?6-c:c)/6}
        {@const taper=.46+.54*Math.min(1,amount*2.7)}
        {@const release=ease(time,Math.min(c,cuts-1)+contact,Math.min(c,cuts-1)+contact+.22)}
        <clipPath id="{key}-{r}-{c}"><rect x={left} y={y0} width={right-left} height={y1-y0}/></clipPath>
        <g transform="translate({(c-cuts/2)*(root?3.5:5.8)*release} {dy+(r?3:-3)*release})">
          {#if release<1}<use href="#{key}" clip-path="url(#{key}-{r}-{c})" opacity={1-release}/>{/if}
          {#if release>0 && !(salmon && c===6 && !r)}
            {#if root}<g transform="translate({mid} {r?8:-10}) scale({c===0 || c===cuts?.57:.70})" opacity={release}>{@render potatoCube()}</g>
            {:else}<g transform="translate({mid} {r?7:-9*taper}) scale({.88*taper})" opacity={release}>{@render fishCube(salmon,0)}</g>{/if}
          {/if}
        </g>
      {/each}
    {/each}
    {#if t>0 && t<.34}
      <g opacity={ease(t,0,.04)-ease(t,.29,.34)}><ChefKnife transform="translate({mix(edges[0],edges[cuts+1],seam)} {-1-17*(1-ease(t,0,.06)+ease(t,.29,.34))}) scale({root?-.41:-.53} {root?.41:.53}) translate(48 22)"/></g>
    {:else if t>=.34 && t<.99}
      {@const k=Math.min(cuts-1,Math.floor(time))}
      {@const f=time-k}
      {@const down=part(f,.08,.65)-ease(f,.71,.90)}
      <g opacity={ease(t,.34,.355)-ease(t,.94,.99)}><ChefKnife transform="translate({mix(edges[k+1],edges[Math.min(k+2,cuts)],ease(f,.90,1))} {-26+55*down}) rotate(-85) scale(.33) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{@render worktop()}
{#if step===1}
  {@render sliceOnion(0,part(p,0,.195))}{@render sliceOnion(1,part(p,.195,.39))}
  {@render carrots(0,part(p,.39,.69))}{@render carrots(1,part(p,.69,1))}
{:else if step===2 || step===3}
  {#each rootSites as xy,n (xy)}
    {@const t=part(p,n*.25,(n+1)*.25)}
    {#if step===2}{@render peel(n,t)}
    {:else}{@render dice('potato',n,t)}{/if}
  {/each}
{:else if step===12}
  {@render dice('cod',0,part(p,0,.5))}{@render dice('salmon',1,part(p,.5,1))}
{/if}
