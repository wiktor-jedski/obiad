<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import ColdStorage from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { cilantro } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pot, surface, soupBowl } from './PrawnFennelBisqueFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { bite, chicken, edible, herbs, mushrooms, peppers, seasoned } from './TomKhaGaiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const centers=[-50,-17,18,51];
  const band=(x:number)=>x< -32?0:x<0?1:x<35?2:3;
  const bins=[0,0];
  const destinations=[[-37,-2],[4,-5],[30,-1],[-12,5],[14,6],[43,4],[-28,-7],[31,-6],[-46,3]];
  const food=edible.map(s=>{
    const n=s.i===1?-1:band(s.x), b=Math.floor(n/2);
    const target=n<0?[0,0]:destinations[bins[b]++];
    return {s,n,b,tx:target[0],ty:target[1]};
  });
  const dishes=[{x:236,y:83,s:.77},{x:204,y:143,s:.96}];
  const dressed=[{x:171,y:73,s:.69},{x:112,y:131,s:1.07}];
  const leafSites=[[-38,-4],[-24,4],[-8,-7],[4,2],[17,-3],[31,5],[40,-4],[-12,6]];
</script>

{#snippet pan(x:number,y:number,k:number,level:number,heat:number)}
  <g transform="translate({x} {y}) scale({k}) translate(-160 -109)">
    {@render burner(160,182,heat)}{@render pot()}{@render surface(seasoned,level)}
    <g opacity=".37">{@render steam(134,94,p)}{@render steam(196,92,p+.4)}</g>
  </g>
{/snippet}
{#if step===14}
  {@const set=ease(p,0,.15)}
  {@const px=mix(160,204,set)}
  {@const py=mix(109,117,set)}
  {@const k=mix(1,.80,set)}
  {@const time=4*part(p,.15,.955)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const dip=ease(f,.0,.14)}
  {@const load=ease(f,.14,.24)}
  {@const lift=ease(f,.23,.43)}
  {@const across=ease(f,.39,.66)}
  {@const spill=ease(f,.66,.80)}
  {@const back=n<3?ease(f,.81,1):0}
  {@const sx=px+centers[n]*k}
  {@const lx=mix(mix(sx,70,across),px+centers[Math.min(3,n+1)]*k,back)}
  {@const ly=mix(mix(py-24+24*dip-31*lift,95,across),py-24,back)-9*Math.sin(Math.PI*across)-18*Math.sin(Math.PI*back)}
  {@render pan(px,py,k,1,.41)}
  <g transform="translate(69 121) scale(.80 .92)" opacity={set}>{@render plate()}</g>
  {#each edible as s (s)}<g transform="translate({px+s.x*k} {py+s.y*k}) rotate({s.a}) scale({k})">{@render bite(s.kind,s.i)}</g>{/each}
  {#if p>=.15 && p<.99}<g transform="translate({lx} {ly+1}) rotate({-27*spill*(1-back)}) scale(.89)" opacity={ease(p,.15,.17)*(1-ease(p,.94,.99))}>{@render slotted()}</g>{/if}
  {#each herbs as s,i (s)}
    {@const b=band(s.x)}
    {@const take=b<n?1:b===n?load:0}
    {@const release=b<n?1:b===n?spill:0}
    {@const ox=px+k*s.x}
    {@const oy=py+k*s.y}
    {@const goX=lx+(s.x-centers[b])*.54}
    {@const goY=ly+s.y*.39-1}
    {@const dx=40+(i%4)*19+(Math.floor(i/4)%2)*2}
    {@const dy=111+Math.floor(i/4)*9}
    <g transform="translate({mix(mix(ox,goX,take),dx,release)} {mix(mix(oy,goY,take),dy,release*release)}) rotate({s.a-18*take*(1-release)}) scale({mix(k,.69,release)})">{@render bite(s.kind,s.i)}</g>
  {/each}
  {#if lift>0 && across<.82}
    {#each [-7,3,9] as dx,i (dx)}
      {@const fall=part(f,.3+i*.068,.46+i*.068)}
      {#if fall>0 && fall<1}<path transform="translate({lx+dx} {ly+7+(py-ly-7)*fall*fall})" d="M0 -3q3 4 1 5 -3 1 -1 -5Z" fill={seasoned} stroke="#bbac92" stroke-width=".7"/>{/if}
    {/each}
  {/if}
{:else if step===15}
  {@const set=ease(p,0,.15)}
  {@const exit=ease(p,.91,.995)}
  {@const px=mix(204,85,set)}
  {@const py=mix(117,111,set)}
  {@const k=mix(.80,.68,set)}
  {@const time=4*part(p,.15,.916)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const target=dishes[Math.floor(n/2)]}
  {@const dip=ease(f,0,.14)}
  {@const pickup=ease(f,.14,.23)}
  {@const lift=ease(f,.23,.40)}
  {@const across=ease(f,.36,.63)}
  {@const empty=ease(f,.65,.82)}
  {@const back=n===3?0:ease(f,.83,1)}
  {@const level=1-.145*(n+pickup)}
  {@const ly0=py+19*(1-level)*k}
  {@const lx=mix(mix(px+k*centers[n],target.x-7,across),px+k*centers[Math.min(n+1,3)],back)}
  {@const ly=mix(mix(ly0-26+26*dip-34*lift,target.y-29,across),ly0-26,back)-12*Math.sin(Math.PI*across)-17*Math.sin(Math.PI*back)}
  {@const tilt=47*(ease(f,.60,.69)-ease(f,.82,.96))}
  <g opacity={1-exit}>{@render pan(px,py,k,level,.35*(1-set))}</g>
  {#each dishes as b,i (b)}
    {@const amount=part((n+empty)/2-i)}
    <g transform="translate({b.x} {b.y}) scale({b.s})" opacity={set}>{@render soupBowl(amount,seasoned)}</g>
  {/each}
  {#if p>=.15 && p<.96}
    {@render jet(f,.635,.755,lx+9,ly+6,target.x+3,target.y+4,seasoned,5.3)}
    <g transform="translate({lx} {ly}) rotate({tilt}) scale(.94) translate(11 1)" opacity={ease(p,.15,.17)*(1-ease(p,.90,.96))}><KitchenLadle full={pickup*(1-empty)} liquid={seasoned}/></g>
  {/if}
  {#each food as item (item.s)}
    {@const s=item.s}
    {@const old=item.n>=0 && item.n<n}
    {@const take=old?1:item.n===n?pickup:0}
    {@const land=old?1:item.n===n?empty:0}
    {@const ox=px+k*s.x*Math.sqrt(level)}
    {@const oy=ly0+k*level*s.y}
    {@const b=dishes[Math.max(0,item.b)]}
    {@const amount=part((n+empty)/2-item.b)}
    {@const dx=b.x+b.s*item.tx}
    {@const dy=b.y+b.s*(14*(1-amount)+item.ty*amount)}
    <g transform="translate({mix(mix(ox,lx+(s.i%3-1)*3,take),dx,land)} {mix(mix(oy,ly-1+(s.i%2)*2,take),dy,land*land)}) rotate({s.a+tilt*take*(1-land)}) scale({mix(mix(k,.52,take),b.s,land)})" opacity={item.n<0?1-exit:1}>{@render bite(s.kind,s.i)}</g>
  {/each}
{:else if step===16}
  {@const set=ease(p,0,.2)}
  {@const rice=ease(p,.72,.95)}
  {@const time=2*part(p,.22,.78)}
  {#each dishes as from,i (from)}
    {@const b=dressed[i]}
    {@const x=mix(from.x,b.x,set)}
    {@const y=mix(from.y,b.y,set)}
    {@const k=mix(from.s,b.s,set)}
    <g transform="translate({x} {y}) scale({k})">
      {@render soupBowl(1,seasoned)}
      {#each food.filter(v=>v.b===i) as item (item.s)}<g transform="translate({item.tx} {item.ty}) rotate({item.s.a})">{@render bite(item.s.kind,item.s.i)}</g>{/each}
    </g>
  {/each}
  {#each dressed as b,i (b)}
    {@const f=part(time-i)}
    {@const lip={x:b.x-22,y:b.y-33,r:67,s:.49}}
    {#if time>=i && f<1}<g transform={tipped(f,lip)} opacity={ease(p,.19,.23)*(1-ease(f,.81,1))}>{@render plate()}</g>{/if}
    {#if time>=i}{#each leafSites as xy,j (xy)}
      {@const pos=transfer(f,lip,xy[0],xy[1],b.x+b.s*xy[0],b.y+b.s*xy[1],j)}
      <g transform="translate({pos.x} {pos.y}) rotate({xy[0]+pos.turn}) scale({.75+.28*pos.fall})" opacity={ease(p,.19,.23)}>{@render cilantro(j,0)}</g>
    {/each}{/if}
  {/each}
  <g transform="translate({mix(342,250,rice)} {mix(150,135,rice)}) scale(.65)" opacity={rice}>{@render bowl()}{@render riceMound(63,17,1)}<g opacity=".52">{@render steam(0,-15,p)}</g></g>
{:else if step===17}
  {@const chill=part(p,.22,.98)}
  <clipPath id="{id}-cabinet"><path d="M0 104H150V0H320V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)"><ColdStorage step={6} progress={chill}>
    {#snippet leftovers()}
      <ellipse rx="47" ry="10" fill={seasoned} stroke="#baac8f" stroke-width="1"/>
      {#each [chicken[1],mushrooms[1],peppers[1]] as s,i (s)}<g transform="translate({(i-1)*25} {i%2?2:-2}) rotate({s.a}) scale(.80)">{@render bite(s.kind,s.i)}</g>{/each}
    {/snippet}
  </ColdStorage></g>
  <g opacity={.70*(1-ease(p,.03,.24))}>{@render steam(76,132,p)}</g>
  {#if p>.58}<g opacity={ease(p,.58,.73)} transform="translate(60 62) scale(1.29) translate(-60 -62)">{@render clock(60,62,'≤ 3 d',ease(p,.61,.97))}</g>{/if}
{/if}
