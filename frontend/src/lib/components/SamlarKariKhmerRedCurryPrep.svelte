<svelte:options namespace="svg" />
<script lang="ts">
  import { onionHalf } from './MejadraOnion.svelte';
  import { crescent } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import Pepper from './BahiaStyleMoquecaPrawnStewVegetables.svelte';
  import Garlic from './BahiaStyleMoquecaPrawnStewPrep.svelte';
  import { lime, limeHalf } from './ThaiSteamedFishFood.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { gingerGrater } from './ChickenCouscousTools.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { shoot, tin } from './SamlarKariKhmerRedCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const shreds=sites(39), shoots=sites(14);
  const thighs=[103,216], rows=[-1,1], edges=[-52,-13,15,51];
  const onionStarts=[71,184], slices=[0,1,2,3,4,5,6,7];
  const limeCuts=[[.04,.23],[.41,.57],[.69,.85]];
  const fillet='M-47 -4 Q-48 -16 -37 -20 Q-27 -25 -18 -21 Q-9 -18 -1 -20 Q15 -25 28 -19 Q42 -18 46 -7 Q50 4 41 13 Q34 21 24 20 Q12 18 2 21 Q-11 25 -22 18 Q-28 15 -35 15 Q-44 13 -47 5Z';
</script>

{#snippet slicedOnion(t:number)}
  {@const time=14*part(t,.02,.94)}
  {@const cut=Math.min(13,Math.floor(time))}
  {@const f=time-cut}
  {@const down=ease(f,.04,.52)-ease(f,.59,.86)}
  {@const knifeX=(k:number)=>onionStarts[Math.floor(k/7)]+9*(1+k%7)}
  {@render board()}
  {#each onionStarts as x,h (x)}
    {@const count=Math.max(0,Math.min(7,Math.floor(time-h*7+.48)))}
    <g transform="translate({x} 135)">
      {#if count<7}
        <clipPath id="{id}-onion-{h}"><rect x={count?count*9:-2} y="-51" width="79" height="60"/></clipPath>
        <g clip-path="url(#{id}-onion-{h})">{@render onionHalf()}</g>
      {/if}
      {#each slices as i (i)}
        {#if i<count || count===7}
          {@const away=ease(time,h*7+Math.min(i,6)+.52,h*7+Math.min(i,6)+.99)}
          {@const height=.72+.40*Math.sin(Math.PI*(i+.5)/8)}
          <g transform="translate({mix(i*9+5,i*11-6,away)} {-3+8*(i%2)*away}) rotate({(-26+5*i)*away}) scale({height*(.18+1.02*away)} {height*(2.1-.9*away)})">
            {@render crescent()}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t<.99}<g opacity={1-ease(t,.94,.99)}>
    <ChefKnife transform="translate({mix(knifeX(cut),knifeX(Math.min(cut+1,13)),ease(f,.80,1))} {101+35*down}) rotate(-89) scale(.67) translate(48 22)"/>
  </g>{/if}
{/snippet}

{#snippet vegetables()}
  {@const swap=ease(p,.38,.48)}
  {@const balance=ease(p,.92,1)}
  <!-- Separate boards, with the working board nearest the viewer. -->
  <g transform="translate({110-44*swap+14*balance} {120-29*swap+18*balance}) scale({.73-.32*swap+.15*balance}) translate(-160 -117)">
    {@render slicedOnion(part(p,.01,.40))}
  </g>
  <g transform="translate({256-48*swap+28*balance} {90+31*swap-12*balance}) scale({.39+.34*swap-.17*balance}) translate(-160 -117)">
    <Pepper step={5} progress={part(p,.46,.95)} />
  </g>
{/snippet}

{#snippet gratedGinger()}
  <g transform="translate(166 152) scale(1.18 .96)">{@render plate()}</g>
  <g transform="translate(12 17) scale(1.12)">{@render gingerGrater(p)}</g>
  {#each shreds as s (s.i)}
    {@const pass=Math.floor(s.i/13)}
    {@const start=.07+(.15+pass+(s.i%13)*.025)*.25}
    {@const fall=part(p,start,start+.058)}
    {#if fall>0}
      <g transform="translate({mix(166+7*s.x,159+22*s.x,fall)} {mix(115+12*((s.i%13)/13),151+6*s.y-4*(1-s.x*s.x),fall*fall)}) rotate({s.angle-15*fall})">
        <path d="M-5 1 q2 -3 4 -.6 t5 -2" fill="none" stroke="#bd9249" stroke-width="2.6"/><path d="M-5 0 q2 -3 4 -.6 t5 -2" fill="none" stroke="#f2d594" stroke-width="1.7"/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet rinsedShoots()}
  {@const tilt=ease(p,.03,.16)-ease(p,.38,.5)}
  {@const leave=ease(p,.38,.52)}
  {@const brine=ease(p,.12,.17)-ease(p,.35,.42)}
  {@const water=ease(p,.51,.58)-ease(p,.80,.87)}
  {@const drain=ease(p,.16,.24)-ease(p,.43,.50)+ease(p,.54,.63)-ease(p,.86,.96)}
  {@const shake=3*Math.sin(p*70)*(ease(p,.82,.86)-ease(p,.94,.99))}
  {@render basin()}
  <g transform="translate({164+shake} 106) rotate({shake*.58})">{@render colander()}</g>
  {#if leave<1}
    <g transform="translate({106-65*leave} {53-18*leave}) rotate({110*tilt}) scale(1.09) translate(-19 0)" opacity={1-leave}>{@render tin('bamboo',1-ease(p,.13,.37))}</g>
    {#if brine>0}<path d="M106 53 Q128 63 143 105" fill="none" stroke="#d5c9a1" stroke-width={5*brine}/>{/if}
  {/if}
  {#each shoots as s (s.i)}
    {@const t=part(p,.145+s.i*.011,.222+s.i*.011)}
    {#if t>0}<g transform="translate({mix(106,164+36*s.x+shake,t)} {mix(53,104+6*s.y,t*t)}) rotate({s.angle-52*(1-t)}) scale(.83)">{@render shoot(s.i)}</g>{/if}
  {/each}
  {@render shower(170,37,55,water)}
  {#each [-33,-22,-9,4,19,30] as x,i (x)}
    {@const f=(p*7+i*.37)%1}
    <path d="M0 -3 Q-3 1 -1 3 Q3 4 2 .3Z" transform="translate({164+x+shake} {140+27*f})" fill="#9ccdd3" stroke="#7197a0" stroke-width=".65" opacity={drain*(1-f*.65)}/>
  {/each}
{/snippet}

{#snippet limeWedges()}
  {@const split=ease(p,.23,.39)}
  {@render board()}
  <defs>
    <g id="{id}-lime"><g transform="scale(1.36 .83)">{@render lime()}</g></g>
    <g id="{id}-half-lime"><g transform="scale(1.50 1.19)">{@render limeHalf()}</g></g>
    {#each rows as side (side)}<clipPath id="{id}-lime-{side}"><rect x="-40" y={side<0?-32:0} width="80" height="32"/></clipPath>{/each}
  </defs>
  {#each rows as side,h (side)}
    {@const apart=ease(p,h?.85:.57,h?.98:.68)}
    <g transform="translate({160+side*50*split} {119+side*3*split})">
      {#if split<1}<g transform="scale(1 {1-split})"><use href="#{id}-lime" clip-path="url(#{id}-lime-{side})"/></g>{/if}
      {#if split>0}<g transform="scale(1 {split})">
        {#each rows as quarter (quarter)}
          <g transform="translate({quarter*5*apart} {quarter*9*apart}) rotate({quarter*10*apart})">
            <use href="#{id}-half-lime" clip-path="url(#{id}-lime-{quarter})"/>
            {#if quarter<0 && apart>0}
              <path d="M-32 0 A32 16 0 0 1 32 0 A32 20 0 0 0 -32 0Z" fill="#79a248" stroke="#59783e" stroke-width="1.2" opacity={apart}/>
            {/if}
          </g>
        {/each}
      </g>{/if}
    </g>
  {/each}
  {#each limeCuts as interval,n (interval)}
    {#if p>=interval[0]-.04 && p<interval[1]+.065}
      {@const cut=part(p,interval[0],interval[1])}
      {@const up=1-ease(p,interval[0]-.04,interval[0])+ease(p,interval[1],interval[1]+.065)}
      <g opacity={1-ease(p,interval[1],interval[1]+.065)}>
        <ChefKnife transform="translate({160+(n===0?0:n===1?-50:50)-35+70*cut} {119+(n===0?0:n===1?-3:3)-19*up}) rotate(179) scale(.60) translate(48 22)"/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet chickens()}
  {@const along=2*part(p,.055,.38)}
  {@const across=4*part(p,.41,.94)}
  {@render board()}
  <defs>
    <g id="{id}-thigh">
      <path d={fillet} fill="#de948a" stroke="#a1655c" stroke-width="1.7"/>
      <path d="M-38 -8 Q-31 -20 -19 -15 Q-11 -7 -4 -10 Q10 -20 19 -15 Q29 -11 38 -10 M-37 5 Q-23 0 -19 6 Q-9 16 4 9 Q17 1 32 6" fill="none" stroke="#eeb6a6" stroke-width="3.4"/>
      <path d="M-34 -11 q7 -5 13 -1 M-2 0 Q7 -11 18 -8 M16 12 q9 -6 15 -3" fill="none" stroke="#c37b72" stroke-width="1.7"/>
      <path d="M-28 14 Q-20 11 -16 16 Q-9 21 1 19 M29 -17 q4 4 8 4" fill="none" stroke="#f6cfb2" stroke-width="2.5"/>
    </g>
    <clipPath id="{id}-flesh"><path d={fillet}/></clipPath>
    {#each rows as side,r (side)}{#each edges.slice(0,-1) as left,c (left)}
      <clipPath id="{id}-piece-{r}-{c}"><rect x={left} y={side<0?-28:0} width={edges[c+1]-left} height="28"/></clipPath>
    {/each}{/each}
  </defs>
  {#each thighs as x,h (x)}
    <g transform="translate({x} 122)">
      {#each rows as side,r (side)}{#each edges.slice(0,-1) as left,c (left)}
        {@const split=ease(along,h+.68,h+.98)}
        {@const cut=h*2+Math.min(c,1)}
        {@const loose=ease(across,cut+(r?.67:.41),cut+(r?.95:.70))}
        <g transform="translate({(c-1)*11*loose} {side*(4*split+loose)})">
          <g clip-path="url(#{id}-piece-{r}-{c})"><use href="#{id}-thigh"/>
            <g clip-path="url(#{id}-flesh)" fill="none" stroke="#edb6aa" stroke-width="2.3">
              <path d="M-49 {side*.8} H49" opacity={split}/>
              <path d="M{left+.7} -23 V23 M{edges[c+1]-.7} -23 V23" opacity={loose}/>
            </g>
          </g>
        </g>
      {/each}{/each}
    </g>
  {/each}
  {#if p<.4}
    {@const h=Math.min(1,Math.floor(along))}
    {@const f=along-h}
    <g opacity={ease(p,0,.05)-ease(f,.72,1)}><ChefKnife transform="translate({thighs[h]+mix(-50,50,part(f,.08,.68))} {122-18*(1-ease(f,0,.08))-18*ease(f,.72,1)}) rotate(174) scale(.67) translate(48 22)"/></g>
  {:else if p<.98}
    {@const k=Math.min(3,Math.floor(across))}
    {@const f=across-k}
    {@const next=Math.min(3,k+1)}
    {@const x=(n:number)=>thighs[Math.floor(n/2)]+edges[1+n%2]}
    {@const down=part(f,.10,.67)-ease(f,.75,.93)}
    <g opacity={ease(p,.4,.42)-ease(p,.94,.98)}><ChefKnife transform="translate({mix(x(k),x(next),ease(f,.77,1))} {89+66*down}) rotate(-98) scale(.65) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}{@render vegetables()}
{:else if step===2}<Garlic step={1} progress={p}/>
{:else if step===3}{@render gratedGinger()}
{:else if step===4}{@render rinsedShoots()}
{:else if step===5}{@render limeWedges()}
{:else if step===6}{@render chickens()}{/if}
