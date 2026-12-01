<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cream, dishes, frond, meat, pot, soupBowl, surface } from './PrawnFennelBisqueFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const prawns=[[-50,-12,8],[-14,-18,-13],[24,-14,9],[60,-6,-16],[-65,3,14],[-29,11,178],[11,11,15],[50,12,168]];
  const lip={x:119,y:78,r:67,s:.8};
  const sections=[0,10,21,32,49];
</script>

{#snippet butterPrawns()}
  {@const melt=ease(p,.025,.32)}
  {@const load=part(p,.19,.57)}
  {@const cook=ease(p,.52,.946)}
  {@const flip=part(p,.52,.85)}
  {@render burner(146,173,.64)}<Skillet/>
  {#if melt>0}<g transform="translate({mix(134,146,melt)} 120) scale({.12+.88*melt} {.20+.8*melt})"><path d="M-85 0 Q-89 -10 -60 -19 Q-36 -30 5 -25 Q36 -29 56 -20 Q89 -15 90 2 Q80 18 42 21 Q10 32 -32 23 Q-65 25 -85 0Z" fill="#d5ad59" stroke="#ae8d4e" stroke-width="1.3"/>
    <path d="M-72 -.7 q8 -8 19 -9 m75 27 q12 1 25 -4" stroke="#f9d984" fill="none" stroke-width="2"/>
  </g>{/if}
  {#if melt<1}<g transform="translate(134 120) scale({1-melt} {1-melt})">{@render butter()}</g>{/if}
  {#if load>0}<g opacity={Math.min(1,load*9)}>
    {#if load<1}<g transform={tipped(load,lip)} opacity={1-ease(load,.83,1)}>{@render plate()}</g>{/if}
    {#each prawns as s,i (s)}
      {@const loc=transfer(load,lip,s[0]*.78,s[1]*.70,146+s[0],120+s[1],i)}
      {@const turn=i===2?ease(flip,.23,.68):0}
      <g transform="translate({loc.x} {loc.y-13*Math.sin(turn*Math.PI)}) rotate({s[2]+loc.turn+turn*152}) scale({mix(.49,.57,loc.fall)} {mix(.48,.53,loc.fall)})">{@render meat(cook,true)}</g>
    {/each}
  </g>{/if}
  {#if flip>0 && flip<1}
    {@const grip=ease(flip,0,.22)-ease(flip,.72,.98)}
    <g transform="translate(169 {107-13*Math.sin(Math.PI*ease(flip,.23,.68))-28*(1-grip)}) scale(.61)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
  {/if}
  {#if cook>0}<g opacity={cook*.67}>{@render steam(141,88,p)}</g>{/if}
{/snippet}
{#snippet ladle()}
  {@const set=ease(p,.01,.17)}
  {@const time=part(p,.16,.962)*2}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const b=dishes[n]}
  {@const dip=ease(f,.025,.17)}
  {@const fill=ease(f,.15,.23)}
  {@const lift=ease(f,.225,.37)}
  {@const across=ease(f,.31,.59)}
  {@const back=n===0?ease(f,.83,1):0}
  {@const drain=ease(f,.63,.79)}
  {@const tilt=55*(ease(f,.56,.67)-ease(f,.81,.94))}
  {@const amount=1-.29*(n+fill)}
  {@const px=mix(160,85,set)}
  {@const py=mix(109,100,set)}
  {@const sz=mix(1,.70,set)}
  {@const x=mix(mix(85,b[0]-7,across),85,back)}
  {@const y=mix(mix(72+(28+6*n)*dip-34*lift,b[1]-27,across),72,back)}
  {@const xx=x+9*Math.cos(tilt*Math.PI/180)}
  {@const yy=y+9*Math.sin(tilt*Math.PI/180)}
  <g transform="translate({px} {py}) scale({sz}) translate(-160 -109)">
    {@render pot()}{@render surface(cream,amount)}
    <g opacity=".55">{@render steam(156,88,p)}</g>
  </g>
  {#each dishes as d,i (d)}<g transform="translate({d[0]+103*(1-set)} {d[1]}) scale({d[2]})" opacity={set}>{@render soupBowl(i<n?1:i===n?drain:0,cream)}</g>{/each}
  {#if p>=.15}
    {@render jet(f,.59,.77,xx,yy,b[0]+2,b[1]+2,cream,5.3)}
    <g transform="translate({x} {y}) rotate({tilt}) scale(.84) translate(11 1)" opacity={ease(p,.15,.18)*(1-ease(p,.918,.98))}><KitchenLadle full={fill*(1-drain)} liquid={cream}/></g>
  {/if}
{/snippet}
{#snippet shears(open:number)}
  {#each [-1,1] as side (side)}
    <g transform="rotate({side*(3+18*open)})" stroke-width="1.45">
      <path d="M0 0 L{side*1.6} -20 Q{side*1.3} -28 {side*2.7} -33 L{side*5.1} -6 Q{side*5.4} 0 {side*2} 2 L{side*-4} 14 L{side*-8} 12Z" fill="#c5d3d0" stroke="#596e70"/>
      <ellipse cx={-side*6.8} cy="17" rx="4.7" ry="7.6" transform="rotate({side*14} {-side*6.8} 17)" fill="none" stroke="#816349" stroke-width="4.2"/>
    </g>
  {/each}<circle r="2.35" fill="#778e8e" stroke="#4e6263" stroke-width="1"/>
{/snippet}
{#snippet snip(i:number,t:number,bx:number,by:number,ds:number,hero:number)}
  {@const time=part(t,.095,.85)*3}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const size=1.04}
  {@const x=bx-22}
  {@const y=by-38}
  {#each sections.slice(0,4) as left,j (left)}
    {@const event=2-Math.max(0,j-1)+.46}
    {@const fall=ease(time,event,event+.52)}
    {@const mid=(left+sections[j+1])*.5}
    {@const dx=mix(x+mid*size,bx+(-24+j*15)*ds,fall)}
    {@const dy=mix(y,by+(-5+(j%2)*12)*ds,fall*fall)}
    <clipPath id="{id}-frond-{i}-{j}"><rect x={left} y="-24" width={sections[j+1]-left} height="40"/></clipPath>
    <g transform="translate({dx} {dy}) rotate({fall*(j%2?34:-18)}) scale({mix(size,.78*ds,fall)}) translate({-mid} 0)"><g clip-path="url(#{id}-frond-{i}-{j})">{@render frond()}</g></g>
  {/each}
  {#if t<.96 && hero===0}
    {@const k=3-n}
    {@const edge=mix(sections[k],sections[Math.max(1,k-1)],ease(f,.77,1))}
    {@const closed=ease(f,.15,.46)-ease(f,.55,.72)}
    <g transform="translate({x+edge*size} {y+13-edge*.12}) scale(.69)" opacity={ease(t,0,.115)*(1-ease(t,.83,.96))}>{@render shears(1-closed)}</g>
  {/if}
{/snippet}
{#snippet garnish()}
  {@const time=8*part(p,.01,.62)}
  {@const hero=ease(p,.924,.992)}
  {@const srcX=67-136*hero}
  <g transform="translate({srcX} 116) scale(.83 .95)">{@render plate()}</g>
  {#each dishes as d,i (d)}<g transform="translate({d[0]-(i?43:53)*hero} {d[1]+(i?2:-5)*hero}) scale({d[2]*(1+.17*hero)})">{@render soupBowl(1,cream)}</g>{/each}
  {#each prawns as s,i (s)}
    {@const d=dishes[i%2]}
    {@const f=part(time-i)}
    {@const grip=ease(f,.02,.22)-ease(f,.75,.93)}
    {@const carry=ease(f,.26,.74)}
    {@const ds=d[2]*(1+.17*hero)}
    {@const pair=Math.floor(i/2)}
    {@const dx=d[0]-(i%2?43:53)*hero+(-37+pair*24)*ds}
    {@const dy=d[1]+(i%2?2:-5)*hero+(pair%2?3:-3)*ds}
    {@const x=mix(srcX+s[0]*.63,dx,carry)}
    {@const y=mix(116+s[1]*.76,dy,carry)-32*Math.sin(carry*Math.PI)}
    <g transform="translate({x} {y}) rotate({mix(s[2],pair%2?155:-15,carry)}) scale({mix(.48,ds*.49,carry)})">{@render meat(1,true)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-24*(1-grip)}) scale(.62)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
  {#each dishes as d,i (d)}
    {@const t=part(p,.615+i*.157,.777+i*.157)}
    {@const bx=d[0]-(i?43:53)*hero}
    {@const by=d[1]+(i?2:-5)*hero}
    {#if t>0}<g opacity={ease(t,0,.085)}>{@render snip(i,t,bx,by,d[2]*(1+.17*hero),hero)}</g>{/if}
  {/each}
{/snippet}
{#if step===17}{@render butterPrawns()}{:else if step===18}{@render ladle()}{:else if step===19}{@render garnish()}{/if}
