<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { timer } from './PadThai.svelte';
  import Rack from './TonkatsuPorkRack.svelte';
  import Fry from './ExtraCrispyChickenWingsFry.svelte';
  import { definitions, wing, wings, paper, grip } from './ExtraCrispyChickenWingsFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id = $props.id();
  const boardSites=[[91,117],[220,105],[165,145]];
  const spices=['#514438','#e8d4a9','#d5a12f'];
  const flourMarks=Array.from({length:29},(_,i)=>({x:.9*Math.cos(i*2.39996)*Math.sqrt(i/29),y:.78*Math.sin(i*2.39996)*Math.sqrt(i/29)}));
</script>

{#snippet bowlful(season:number)}
  {@render bowl()}
  {#each wings as w (w)}<g transform="translate({w.bx} {w.by}) rotate({w.a}) scale(.79)">{@render wing(id,season)}</g>{/each}
{/snippet}

{#snippet flourMound(amount:number,spread:number)}
  {#if amount>0}
    {@const r=Math.sqrt(amount)}
    <g transform="scale({r*mix(34,75,spread)} {r*mix(24,22,spread)})" stroke="none">
      <path d="M-1 .08 Q-.84 -.17 -.68 -.31 Q-.45 -.39 -.23 -.74 Q-.05 -1.08 .15 -.88 Q.43 -.73 .55 -.43 Q.80 -.26 .98 .03 Q1.06 .35 .59 .66 Q.13 .98 -.40 .76 Q-.83 .68 -1 .30Z" fill="#d5c6a9"/>
      <path d="M-1 .08 Q-.84 -.17 -.68 -.31 Q-.45 -.39 -.23 -.74 Q-.05 -1.08 .15 -.88 Q.43 -.73 .55 -.43 Q.80 -.26 .98 .03 Q.91 .43 .48 .62 Q-.16 .88 -.76 .49 Q-.96 .39 -1 .08Z" fill="#f5edda"/>
    </g>
    <g transform="scale({r})" fill="none" stroke="#cfc3a9" stroke-width="1.3">
      {#each flourMarks as m (m)}<path d="M{m.x*mix(28,66,spread)} {m.y*16}l{1.6+spread} -.4"/>{/each}
      <path d="M-17 1q8 -3 13 -9 m9 2 6 3" opacity={1-spread}/><path d="M-54 0q13 -5 31 -6m36 18q18 -2 31 -7" opacity={spread}/>
    </g>
  {/if}
{/snippet}

{#snippet flourPlate(amount:number,spread:number)}
  <g transform="scale(1.13 1.57)">{@render plate()}</g>
  {@render flourMound(amount,spread)}
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {@render definitions(id)}
  {#if step===1}
    {@const time=3*part(p,.035,.94)}
    {@const i=Math.min(2,Math.floor(time))}
    {@const f=time-i}
    {@const next=boardSites[Math.min(2,i+1)]}
    {@const travel=ease(f,.69,1)}
    {@const press=ease(f,.06,.36)-ease(f,.51,.73)}
    {@render board()}
    {#each wings as w,k (w)}
      <g transform="translate({boardSites[k][0]} {boardSites[k][1]}) rotate({w.a}) scale(1.4)">
        {@render wing(id)}
        <g opacity={1-ease(time,k+.34,k+.53)} fill="#d3e2dd" stroke="#98b1ad" stroke-width=".65"><ellipse cx="-16" cy="-4" rx="2.6" ry="1.25"/><ellipse cx="-6" cy="0" rx="1.8" ry="1.1"/><ellipse cx="5" cy="3" rx="1.6" ry="1"/></g>
      </g>
    {/each}
    <g transform="translate({mix(boardSites[i][0],next[0],travel)} {mix(boardSites[i][1],next[1],travel)-38+36*press-20*ease(p,.94,1)}) scale(.75 {.91-.24*press})" opacity={1-ease(p,.94,1)}>{@render paper(.29*(i+ease(f,.35,.53)))}</g>
  {:else if step===2}
    {@const measures=4*part(p,.025,.59)}
    {@const toss=part(p,.60,.96)*3}
    {@const cycle=Math.min(2,Math.floor(toss))}
    {@const hop=Math.sin(Math.PI*(toss-cycle))**2}
    {@const rock=Math.sin(2*Math.PI*toss)}
    <g transform="translate({158+4*rock} {117-3*hop}) rotate({4*rock}) scale(1.35)">
      {@render bowl()}
      {#each wings as w,i (w)}
        {@const turn=i===cycle?hop:.18*hop}
        <g transform="translate({w.bx+5*rock} {w.by-21*turn}) rotate({w.a+29*turn}) scale(.79 {.79*(1-.45*turn)})">{@render wing(id,part(measures,.39,3.8))}</g>
      {/each}
    </g>
    {#each spices as c,i (c)}
      {@const f=measures-i}
      {#if f>=0 && f<1}<g opacity={ease(f,0,.09)*(1-ease(f,.84,1))}>{@render powder(f,128+31*i,113,c,i===2)}</g>{/if}
    {/each}
    {#if measures>3 && measures<4}
      {@const f=measures-3}
      <g opacity={ease(f,0,.12)-ease(f,.85,1)}>{@render shaker(155,false,f)}
        {#each [0,1,2,3,4,5,6,7] as j (j)}
          {@const fall=(f*2.5+j*.127)%1}
          <circle cx={155+4*Math.sin(f*21)+fall*(j-3.5)*5} cy={66+47*fall*fall} r="1.15" fill="#f6f1dc" stroke="none" opacity={Math.sin(Math.PI*fall)}/>
        {/each}
      </g>
    {/if}
    {#if p>.59 && p<.975}
      {@const w=wings[cycle]}
      {@const carry=ease(toss-cycle,.06,.25)-ease(toss-cycle,.74,.96)}
      {@render grip(158+1.35*w.bx+9*rock,117+1.35*(w.by-21*hop),carry)}
    {/if}
  {:else if step===3}
    {@const cover=ease(p,.055,.27)}
    {@const frame=ease(p,.27,.46)}
    {@const store=ease(p,.45,.67)}
    {@const close=ease(p,.67,.85)}
    {@const edge=mix(310,158,close)}
    <defs><clipPath id="{id}-cabinet"><rect x="149" width="128" height="194"/></clipPath></defs>
    <g transform="translate({165*(1-frame)} 0)"><g clip-path="url(#{id}-cabinet)">{@render fridge()}</g></g>
    <g transform="translate({mix(mix(158,80,frame),217,store)} {mix(117,121,store)-18*Math.sin(Math.PI*store)}) scale({mix(mix(1.35,1,frame),.32,store)})">
      {@render bowlful(1)}
      <g opacity={ease(p,.005,.075)} transform="translate(0 {-53*(1-cover)})">{@render film()}</g>
    </g>
    <g transform="translate({165*(1-frame)} 0)">
      <path d="M276 60 L{edge} {72-12*close} V{184-11*close} L276 173Z" fill={edge>276?'#dce7dc':'#cbd7cd'} stroke="#809895"/>
      {#if edge>276}{#each [103,139] as y (y)}<path d="M277 {y} l{edge-278} {12*(1-close)} v7 l{278-edge} {-12*(1-close)}Z" fill="#b9cebf" stroke="#9bafa3" stroke-width="1"/>{/each}
      {:else}<path d="M{edge+.08*(276-edge)} {77+12*(1-close)}h{.27*(276-edge)}" stroke="#768d89" stroke-width="4"/>{/if}
    </g>
    <g opacity={ease(p,.80,.88)} transform="translate(34 46)">{@render timer('≥ 1 h',part(p,.84,.99))}</g>
  {:else if step===4}
    {@const tip=ease(p,.04,.16)-ease(p,.39,.51)}
    {@const amount=ease(p,.17,.415)}
    {@const spread=ease(p,.55,.92)}
    {@const motion=part(p,.51,.93)}
    <g transform="translate(65 89) scale(.73)">{@render bowlful(1)}</g>
    <g transform="translate(203 133)">{@render flourPlate(amount,spread)}</g>
    {#if p<.53}
      <g transform="translate({202+34*ease(p,.40,.53)} {67-38*ease(p,.40,.53)}) rotate({52*tip}) scale(.59) translate(-70 0)" opacity={1-ease(p,.41,.53)}>
        {@render bowl()}
        {#if amount<1}<g transform="translate({47*amount} 0) scale({1.22*(1-amount)} {.65*(1-amount)})">{@render flourMound(1,0)}</g>{/if}
      </g>
      {#if p>.13 && p<.416}
        {@const head=part(p,.13,.177)}
        {@const tail=part(p,.376,.416)}
        <path d="M202 67 Q207 87 203 {130-12*amount}" fill="none" stroke="#e9ddc6" stroke-width="5.1" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>
        {#each [-3,-1,1,3] as j (j)}
          {@const drop=(p*17+j*.26+3)%1}
          {#if drop<head && drop>tail}<circle cx={203+j+drop*2} cy={67+drop*(60-11*amount)} r="1.25" fill="#fbf4df" stroke="none"/>{/if}
        {/each}
      {/if}
    {/if}
    {#if motion>0 && p<.985}
      {@const down=ease(p,.51,.55)-ease(p,.925,.985)}
      <g transform="translate({203+mix(19,56,spread)*Math.sin(4*Math.PI*motion)} {129+6*Math.cos(4*Math.PI*motion)-36*(1-down)}) rotate({-14+14*Math.sin(4*Math.PI*motion)}) scale(.69)" opacity={Math.min(1,3*down)}>{@render spoon()}</g>
    {/if}
  {:else if step===5}
    {@const time=3*part(p,.02,.97)}
    <g transform="translate(65 89) scale(.73)">{@render bowl()}</g>
    <g transform="translate(203 133)">{@render flourPlate(1,1)}</g>
    {#each wings as w,i (w)}
      {@const f=part(time-i)}
      {@const load=ease(f,.09,.38)}
      {@const turn=ease(f,.43,.74)}
      {@const shake=Math.sin(Math.PI*part(f,.78,.95))}
      {@const x=mix(65+.73*w.bx,203+w.fx,load)}
      {@const y=mix(89+.73*w.by,133+w.fy,load)-28*Math.sin(Math.PI*load)-7*Math.sin(Math.PI*turn)-7*shake}
      <g transform="translate({x} {y}) rotate({w.a+10*Math.sin(Math.PI*turn)+5*shake}) scale({mix(.577,.95,load)} {mix(.577,.95,load)*(1-.91*Math.sin(Math.PI*turn))})">{@render wing(id,1,.12*ease(f,.37,.45)+.88*ease(turn,.48,.72))}</g>
      {#if f>0 && f<1}{@render grip(x,y,ease(f,.01,.09)-ease(f,.945,1))}{/if}
      {#if shake>0}{#each [-6,0,5] as dx,k (dx)}
        {@const fall=part(f,.8+.017*k,.89+.017*k)}
        {#if fall>0 && fall<1}<circle cx={x+dx} cy={y+4+fall*8} r="1" fill="#e6d9bf" stroke="none"/>{/if}
      {/each}{/if}
    {/each}
  {:else if step===6}
    {@const frame=ease(p,0,.2)}
    {@const time=3*part(p,.20,.75)}
    {@const x0=mix(203,78,frame)}
    {@const y0=mix(133,75,frame)}
    {@const z=mix(1,.74,frame)}
    <g transform="translate({65-165*frame} 89) scale(.73)">{@render bowl()}</g>
    <g transform="translate({x0-170*ease(p,.75,.91)} {y0}) scale({z})">{@render flourPlate(1,1)}</g>
    <g transform="translate({175+270*(1-frame)} 142)"><Rack/></g>
    {#each wings as w,i (w)}
      {@const f=part(time-i)}
      {@const carry=ease(f,.10,.9)}
      {@const x=mix(x0+w.fx*z,175+w.rx,carry)}
      {@const y=mix(y0+w.fy*z,142+w.ry,carry)-26*Math.sin(Math.PI*carry)}
      <g transform="translate({x} {y}) rotate({w.a}) scale({mix(.95*z,1.08,carry)})">{@render wing(id,1,1,ease(p,.76,.98))}</g>
      {#if f>0 && f<1}{@render grip(x,y,ease(f,0,.10)-ease(f,.90,1))}{/if}
    {/each}
    <g opacity={ease(p,.74,.83)} transform="translate(27 4)">{@render timer('30–60 min',part(p,.79,.99))}</g>
  {:else if step>=7 && step<=11}
    <Fry {step} progress={p} {id}/>
  {/if}
</g>
