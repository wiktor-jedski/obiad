<svelte:options namespace="svg" />
<script lang="ts">
  import Jar from './VenezuelanCoconutChickenJar.svelte';
  import { pan,onion,groups,pieces,arc,spice,spicePos,pitcherLiquid,sauce } from './VenezuelanCoconutChickenFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onionX=(i:number)=>[-12,5,-4,12][i%4]+(Math.floor(i/4)%2?2:-2);
  const onionY=(i:number)=>28-Math.floor(i/4)*4.4+(i%2?1:-.7);
  const tomatoStarts=[[-47,-6],[-22,-4],[-34,-16]];
  const tomatoEnds=[[-11,7],[10,4],[-3,-7]];
  const garlic=Array.from({length:12},(_,i)=>({x:i%4*3.1-5,y:Math.floor(i/4)*2.7-3,i}));
</script>

{#snippet transfer()}
  {@const set=ease(p,0,.13)}
  {@const time=4*part(p,.13,.965)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const scale=mix(1,.70,set)}
  {@const cx=mix(146,90,set)}
  {@const cy=mix(120,130,set)}
  {@const jx=247+105*(1-set)}
  {@const jy=113}
  {@const js=.85}
  {@const lip=jy-45*js}
  {@const move=ease(f,.23,.70)}
  {@const drain=ease(f,.22,.35)-ease(f,.49,.59)}
  {@const tip=ease(f,.69,.82)}
  {@const back=ease(f,.87,1)}
  {@const startX=cx+(groups[k][0]-146)*scale}
  {@const startY=cy+(groups[k][1]-120)*scale}
  {@const sx=mix(startX,jx,move)}
  {@const sy=mix(startY,lip-6,move)-29*arc(move)}
  {@const next=groups[Math.min(3,k+1)]}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-146 -120)">{@render pan(1,.5,p)}
    {#each pieces as s (s.i)}{#if s.g>k || (s.g===k && f<=.23)}<g transform="translate({s.x} {s.y}) rotate({s.a}) scale(.78)">{@render onion(1)}</g>{/if}{/each}
  </g>
  <g transform="translate({jx} {jy}) scale({js})"><Jar>
    {#each pieces as s (s.i)}{#if s.g<k || (s.g===k && f>=.88)}
      <g transform="translate({onionX(s.i)} {onionY(s.i)}) rotate({s.a/2}) scale(.63)">{@render onion(1)}</g>
    {/if}{/each}
  </Jar></g>
  {#if p>=.10 && p<.995}
    {@const retreat=ease(p,.94,.995)}
    {@const x=mix(sx,cx+(next[0]-146)*scale,back)}
    {@const y=mix(sy,cy+(next[1]-120)*scale-21,back)-20*(1-ease(f,.02,.22))*(1-move)-30*retreat}
    <g transform="translate({x} {y}) rotate({-17+65*tip*(1-back)}) scale(.88)" opacity={ease(p,.10,.135)*(1-retreat)}>{@render slotted()}</g>
    {#if drain>0}{#each [-5,1,7] as dx,i (dx)}
      {@const fall=(f*6+i*.31)%1}
      <ellipse cx={sx+dx} cy={mix(sy+5,startY+1,fall)} rx="1.3" ry="2.3" fill="#d5b459" stroke="none" opacity={drain*(1-fall)}/>
    {/each}{/if}
  {/if}
  {#if f>.23 && f<.88}
    {#each pieces.filter(s=>s.g===k) as s (s.i)}
      {@const drop=part(f,.70,.88)}
      <g transform="translate({mix(sx+s.dx*scale,jx+onionX(s.i)*js,drop)} {mix(sy+s.dy*scale,jy+onionY(s.i)*js,drop*drop)}) rotate({s.a*(1-.5*drop)}) scale({mix(.78*scale,.63*js,drop)})">{@render onion(1)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet blend()}
  {@const jx=163}
  {@const jy=113}
  {@const feed=part(p,.025,.40)}
  {@const plateTilt=ease(feed,0,.27)}
  {@const leave=ease(feed,.84,1)}
  {@const lipX=139+9*plateTilt-145*leave}
  {@const lipY=56-13*plateTilt-10*leave}
  {@const milk=part(p,.39,.59)}
  {@const water=part(p,.57,.72)}
  {@const m=ease(milk,.25,.77)}
  {@const w=ease(water,.25,.77)}
  {@const seal=ease(p,.71,.785)}
  {@const run=ease(p,.786,.82)-ease(p,.941,.982)}
  {@const fine=ease(p,.798,.96)}
  {@const wave=run*Math.sin(p*178)}
  {@const y=32-48*m-9*w}
  {@const theta=plateTilt*25*Math.PI/180}
  {#snippet additions()}
    {#each tomatoStarts as xy,i (xy)}
      {@const slide=ease(feed,.14+i*.085,.31+i*.085)}
      {@const drop=part(feed,.31+i*.085,.51+i*.085)}
      {@const dx=mix(xy[0],0,slide)}
      {@const dy=xy[1]*(1-slide)}
      {@const x=mix(139+9*plateTilt+dx*Math.cos(theta)-dy*Math.sin(theta),jx+tomatoEnds[i][0]+wave*4,drop)}
      {@const ty=mix(56-13*plateTilt+dy*Math.cos(theta)+dx*Math.sin(theta)-7,jy+tomatoEnds[i][1]+wave*2,drop*drop)}
      <g transform="translate({x} {ty}) rotate({i*11+45*drop+wave*21}) scale({.37*(1-fine)})">{@render whole('tomato')}</g>
    {/each}
    {#each spicePos as xy,i (xy)}
      {@const slide=ease(feed,.37+i*.025,.55+i*.025)}
      {@const drop=part(feed,.55+i*.025,.72+i*.025)}
      {@const dx=(-46+xy[0]*.39)*(1-slide)}
      {@const dy=(6+xy[1]*.45)*(1-slide)}
      <g transform="translate({mix(139+9*plateTilt+dx*Math.cos(theta)-dy*Math.sin(theta),jx+(i%3-1)*11+wave*3,drop)} {mix(56-13*plateTilt+dy*Math.cos(theta)+dx*Math.sin(theta),jy-6+(i%2)*8,drop*drop)}) rotate({wave*23}) scale({.62*(1-fine)})">{@render spice(i)}</g>
    {/each}
    {#each garlic as s (s.i)}
      {@const slide=ease(feed,.38+s.i*.01,.56+s.i*.01)}
      {@const drop=part(feed,.56+s.i*.01,.73+s.i*.009)}
      {@const dx=(-11+s.x)*(1-slide)}
      {@const dy=(2+s.y)*(1-slide)}
      <path d="M-1.6 -1 l2.2 -.5 1.3 1.8 -2.2 1.1Z" transform="translate({mix(139+9*plateTilt+dx*Math.cos(theta)-dy*Math.sin(theta),jx+s.x+9+wave*4,drop)} {mix(56-13*plateTilt+dy*Math.cos(theta)+dx*Math.sin(theta),jy+7+s.y,drop*drop)})" fill="#ffefcb" stroke="#b79e75" stroke-width=".65" opacity={1-fine}/>
    {/each}
  {/snippet}
  <g transform="translate({jx+.8*wave} {jy})"><Jar closed={seal} {run}>
    {#if m>0}<path d="M-40 {y} Q-3 {y+5} 29 {y} V38 H-40Z" fill="#faefd7" stroke="none"/>{/if}
    {#each pieces as s (s.i)}<g transform="translate({onionX(s.i)+wave*4} {onionY(s.i)}) rotate({s.a/2+wave*37}) scale({.63*(1-fine)})">{@render onion(1)}</g>{/each}
    <g transform="translate({-jx} {-jy})">{@render additions()}</g>
    <g opacity={fine}>{@render pitcherLiquid(.95)}</g>
    {#if run>0}<path d="M-22 -23 Q-5 -14 20 -23 M-15 -15 q14 5 25 0 m-19 7 q7 3 12 0" transform="translate({wave*1.6} 0)" stroke="#f8d7a5" stroke-width="1.9" fill="none" opacity={run}/>{/if}
  </Jar></g>
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({25*plateTilt}) scale(.62 .70) translate(-64 0)">{@render plate()}</g>{/if}
  <clipPath id="{id}-above"><rect x="0" y="-50" width="320" height={jy-42+50}/></clipPath>
  {#if feed<1}<g clip-path="url(#{id}-above)">{@render additions()}</g>{/if}
  {#each [milk,water] as t,i (i)}
    {#if (i===0?p>=.38 && milk<1:p>=.565 && water<1)}
      {@const enter=ease(t,0,.17)}
      {@const out=ease(t,.78,1)}
      {@const tilt=ease(t,.08,.28)-ease(t,.78,.97)}
      {@const x=170+70*(1-enter+out)}
      {@const sy=44-14*(1-enter+out)}
      {@const color=i?'#b3d2d7':'#fff4d9'}
      {@render stream(x,sy,jx+1,jy+y,color,i?3.8:6.0,ease(t,.23,.31)-ease(t,.72,.81))}
      <g transform="translate({x} {sy}) rotate({-(i?76:109)*tilt}) scale(.82)" opacity={1-out}>
        {#if i}<g transform="translate(27 25)">{@render measuringCup(.5*(1-w),color)}</g>
        {:else}<g transform="translate(18 0)">{@render tin('coconut',1-m)}</g>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#if step===7}{@render transfer()}{:else if step===8}{@render blend()}{/if}
