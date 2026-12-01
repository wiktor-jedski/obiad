<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChickenBreast from './ChickenBreast.svelte';
  import ChickenPrep from './ChickenCouscousPrep.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { arc, spice, spicePos } from './VenezuelanCoconutChickenFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-60,-25,0,25,60];
  const faces=[91,219];
  const cols=[-25,-14,-6,2,10,17,25], rows=[-33,-15,-7,1,9,20];
  const bowls=[[49,69],[109,69],[169,69],[49,122],[109,122],[169,122]];
  const skin=['M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z','M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'];
  function cutGap(clock:number,from:number,to:number,contact:number,spacing:number){
    let gap=0;
    for(let i=from;i<to;i++) gap-=spacing*ease(clock,i+contact,i+contact+.2);
    return gap;
  }
</script>

{#snippet blade(x:number,y:number,a:number,s:number)}
  <ChefKnife transform="translate({x} {y}) rotate({a}) scale({s}) translate(48 22)"/>
{/snippet}
{#snippet bulbFace()}
  <path d="M0 -37 Q-1 -26 -16 -19 C-39 -8 -44 14 -30 25 Q-18 35 0 32 C23 35 41 22 38 6 Q36 -11 18 -20 Q6 -25 4 -37Z" fill="#f6ebc9" stroke="#aa946c"/>
  <path d="M0 -27 C-4 -14 -29 -10 -28 9 Q-27 28 -2 29 M5 -25 C12 -11 31 -10 29 9 Q27 24 6 29 M0 -17 C-4 -6 -19 -5 -18 10 Q-16 20 -2 27 M4 -17 C10 -5 20 -4 19 9 Q17 20 3 27 M1 -7 Q-11 7 0 23 Q10 13 1 -7Z" stroke="#cabb91" stroke-width="1.7" fill="none"/>
{/snippet}
{#snippet wedges(t:number,n:number)}
  {@const open=ease(t,.43,.54)}
  {@const clock=6*part(t,.54,.97)}
  <defs>
    <g id="{id}-bulb{n}" transform="translate(-148 -115)">{@render peeledOnion()}</g>
    <g id="{id}-face{n}">{@render bulbFace()}</g>
  </defs>
  {@render board()}
  {#each faces as x,h (x)}
    <g transform="translate({mix(148,x,open)} 115)">
      {#if open<1}<clipPath id="{id}-half{n}{h}"><rect x={h?0:-46} y="-47" width="46" height="88"/></clipPath>
        <use href="#{id}-bulb{n}" clip-path="url(#{id}-half{n}{h})" opacity={1-open}/>{/if}
      {#if open>0}
        {#each edges.slice(0,-1) as left,c (left)}
          {@const pull=ease(clock,h*3+Math.min(c,2)+.58,h*3+Math.min(c,2)+.91)}
          {@const d=[-24,-10,5,21][c]*pull}
          <clipPath id="{id}-sector{n}{h}{c}"><path d="M{left} -45 H{edges[c+1]} L{c===3?60:0} 31 L{c===3?60:0} 41 H{c===0?-60:0} V31Z"/></clipPath>
          <g transform="scale({open} 1) translate({d} {(c%2?3:-3)*pull}) rotate({d*.34} 0 31)">
            <use href="#{id}-face{n}" clip-path="url(#{id}-sector{n}{h}{c})"/>
            {#if pull>0}<path d="M0 30 Q{(c-1.6)*6} 12 {(c-1.6)*10} -10 Q{(c-1.6)*7} 11 0 30Z" stroke="#c6b388" stroke-width=".85" fill="#e6d9ac" opacity={pull}/>{/if}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if t>=.32 && t<.54}
    {@const cut=ease(t,.33,.43)-ease(t,.445,.53)}
    <g opacity={ease(t,.32,.34)-ease(t,.49,.54)}>{@render blade(148,78+65*cut,-101,.66)}</g>
  {:else if t>=.54 && t<.995}
    {@const k=Math.min(5,Math.floor(clock))}
    {@const f=clock-k}
    {@const press=part(f,.08,.58)-ease(f,.63,.82)}
    {@const start=faces[Math.floor(k/3)]+edges[1+k%3]}
    {@const next=Math.min(5,k+1)}
    <g opacity={ease(t,.54,.55)-ease(t,.97,.995)}>{@render blade(mix(start,faces[Math.floor(next/3)]+edges[1+next%3],ease(f,.83,1))-edges[1+k%3]*press,70+76*press,-101+Math.atan(edges[1+k%3]/76)*180/Math.PI,.56)}</g>
  {/if}
{/snippet}
{#snippet boardGrips(vegetables:boolean)}
  <g fill={vegetables?'#4f9382':'#b85c50'} stroke={vegetables?'#366c61':'#88483f'} stroke-width="1.25">
    <path d="M37 127 l5 1 -8 29 q-1 6 6 6 h17 l-1 8 H38 q-13 0 -10 -12Z"/>
    <path d="M278 126 l5 -1 11 31 q4 15 -10 15 h-17 l-1 -8 h17 q7 0 5 -6Z"/>
  </g>
{/snippet}
{#snippet station(t:number,n:number)}
  {#if step===1}
    {#if t===0}{@render board()}<ChickenBreast/>{:else}<ChickenPrep step={3} progress={t}/>{/if}
  {:else}
    {#if t>=.27}{@render wedges(t,n)}{/if}
    {#if t<.33}<g opacity={1-ease(t,.27,.33)}><OnionPrep action="peel" progress={part(t,0,.27)}/></g>{/if}
  {/if}
  {@render boardGrips(step!==1)}
{/snippet}

{#snippet clove()}
  {@const slit=4*part(p,.33,.52)}
  {@const cross=5*part(p,.55,.81)}
  {@const sweep=ease(p,.84,.96)}
  {@render board()}
  {@render boardGrips(true)}
  <defs>
    <g id="{id}-clove">{@render whole('garlic')}</g>
    <mask id="{id}-flesh" maskUnits="userSpaceOnUse" x="-26" y="-35" width="54" height="57" style="mask-type:alpha"><use href="#{id}-clove"/></mask>
  </defs>
  <g transform="translate(146 123) scale(1.34)">
    {#each rows.slice(0,-1) as top,r (top)}{#each cols.slice(0,-1) as left,c (left)}
      {@const right=cols[c+1]}
      {@const bottom=rows[r+1]}
      {@const rowGap=cutGap(slit,r,4,.12+.49*(right+27)/54,3)}
      {@const hit=.1+.56*(bottom+rowGap+43)/64}
      {@const dx=cutGap(cross,c,5,hit,3.6)}
      {@const cx=(left+right)/2}
      {@const cy=(top+bottom)/2}
      {@const freed=ease(cross,Math.min(c,4)+hit,Math.min(c,4)+hit+.23)}
      {@const loose=((r*7+c*11)%17-8)*freed}
      {@const gather=part(sweep,(cx+dx+52)/98,1)}
      {@const gatheredX=19+.73*cx+((r*3+c)%5-2)}
      {@const gatheredY=.80*cy+((r+c*2)%5-2)}
      <clipPath id="{id}-gar{r}{c}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
      <g transform="translate({mix(dx,gatheredX-cx,gather)} {mix(rowGap,gatheredY-cy,gather)}) rotate({loose*(1+3*gather)} {cx} {cy})" clip-path="url(#{id}-gar{r}{c})" stroke="#af976d" stroke-width="1.3">
        <use href="#{id}-clove"/>
        <g mask="url(#{id}-flesh)">
          {#if r<4 && slit>r+.65}<path d="M{left} {bottom-.6} H{right}" stroke="#c3a881" stroke-width="1.2"/>{/if}
          {#if c<5 && cross>c+hit}<path d="M{right-.6} {top} V{bottom}" stroke="#bd9e75" stroke-width="1.2"/>{/if}
        </g>
      </g>
    {/each}{/each}
    {#each skin as d,i (d)}
      {@const peel=ease(p,.025+i*.105,.17+i*.105)}
      {@const discard=ease(p,.265,.325)}
      <g transform="translate({(i?51:-47)*peel+(i?48:-48)*discard} {(i?-15:8)*peel-10*arc(peel)-10*discard}) rotate({(i?53:-42)*peel})" opacity={1-discard}>
        <path {d} fill={i?'#ccb39e':'#b69483'} stroke="#987665" stroke-width="1.3"/><path d={i?'M-1 -24 Q14 -10 12 4 M3 -17 Q14 -4 13 3 M2 -12 Q9 0 6 10':'M-10 -15 Q-22 -1 -14 10 M-14 -14 Q-26 -1 -18 6'} stroke="#f1d8be" fill="none"/>
      </g>
    {/each}
    {#if p<.31}
      {@const h=p<.14?0:1}
      {@const lift=ease(p,.025+h*.105,.17+h*.105)}
      <g opacity={1-ease(p,.275,.31)}>{@render blade((h?7:-12)+(h?29:-25)*lift,-14+6*lift,-43,.46)}</g>
    {:else if p<.54}
      {@const k=Math.min(3,Math.floor(slit))}
      {@const f=slit-k}
      {@const back=ease(f,.69,1)}
      <g opacity={ease(p,.31,.33)-ease(p,.52,.54)}>{@render blade(-27+54*(part(f,.12,.61)-back),mix(rows[k+1],rows[Math.min(4,k+2)],back)-12*arc(back),-154,.56)}</g>
    {:else if p<.83}
      {@const k=Math.min(4,Math.floor(cross))}
      {@const f=cross-k}
      <g opacity={ease(p,.54,.55)-ease(p,.81,.83)}>{@render blade(mix(cols[1+k],cols[Math.min(5,k+2)],ease(f,.82,1)),-43+64*(part(f,.10,.66)-ease(f,.70,.90)),-103,.55)}</g>
    {:else if p<.995}
      {@const lift=ease(p,.96,.995)}
      <g opacity={ease(p,.83,.84)*(1-lift)}>{@render blade(mix(-58,7,sweep),23-19*lift,-101,.77)}</g>
    {/if}
  </g>
{/snippet}

{#snippet portions()}
  {@const time=6*part(p,.02,.97)}
  {@const k=Math.min(5,Math.floor(time))}
  {@const f=time-k}
  {@const travel=ease(f,.23,.55)}
  {@const empty=ease(f,.59,.79)}
  {@const back=ease(f,.81,1)}
  {@const load=ease(f,.09,.22)*(1-empty)}
  {@const x=mix(mix(bowls[k][0],240+spicePos[k][0],travel),bowls[Math.min(5,k+1)][0],back)}
  {@const y=mix(mix(bowls[k][1],128+spicePos[k][1],travel)-41*arc(travel),bowls[Math.min(5,k+1)][1]-17,back)-17*(1-ease(f,0,.095))*(1-travel)}
  <g transform="translate(240 145) scale(.94 .94)">{@render plate()}</g>
  {#each bowls as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.36 .42)">{@render bowl()}</g>
    <g transform="translate({xy[0]} {xy[1]}) scale({(i<2?1.38:1.75)-.28*ease(time,i+.09,i+.22)} .96)">{@render spice(i)}</g>
    {#if time>i+.60}
      {@const fall=part(time,i+.60,i+.82)}
      <g transform="translate({240+spicePos[i][0]} {128+spicePos[i][1]+17*fall*fall}) scale({Math.sqrt(fall)})">{@render spice(i)}</g>
    {/if}
  {/each}
  <g transform="translate({x} {y}) rotate({-48*empty*(1-back)}) scale({k<2?.83:.55})" opacity={1-ease(p,.965,.995)}>
    {@render spoon()}{#if load>0}<g transform="scale({Math.sqrt(load)*(k<2?1.1:1.35)})">{@render spice(k)}</g>{/if}
  </g>
{/snippet}

{#if step===1 || step===2}
  {@const first=ease(p,0,.055)-ease(p,.44,.51)}
  {@const second=ease(p,.46,.54)-ease(p,.94,1)}
  {#each [0,1] as n (n)}
    {@const focus=n?second:first}
    {@const other=n?first:second}
    {@const x=n?239-36*focus+35*other:81+36*focus-35*other}
    <g transform="translate({x} {115-7*focus+10*other}) scale({.54+.29*focus-.23*other}) translate(-157 -115)">
      {@render station(part(p,n?.54:.045,n?.95:.455),n)}
    </g>
  {/each}
{:else if step===3}{@render clove()}{:else if step===4}{@render portions()}{/if}
