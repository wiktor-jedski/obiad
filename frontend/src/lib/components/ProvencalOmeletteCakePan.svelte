<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { bite, sites, omelette, jug } from './ProvencalOmeletteCakeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet chopped(i:number,soft:number)}
  <g transform="translate(-2 -1) scale(1.33)">{@render bite(false,i,soft)}</g>
  <g transform="translate(3 2) rotate(34) scale(1.15)">{@render bite(false,i+1,soft)}</g>
{/snippet}

{#snippet fry()}
  {@const turn=ease(p,.31,.89)*Math.PI*1.65}
  {@const soft=ease(p,.37,.9)}
  {@render burner(146,169,.48)}<Skillet metalHandle /><g opacity={.73-.52*ease(p,.12,.43)}>{@render pistoOil(1)}</g>
  {#if p<.48}<g opacity={1-ease(p,.35,.48)} transform="translate(127 {55-24*ease(p,.35,.48)}) rotate({15*ease(p,.02,.15)}) scale(.83 .98)">{@render plate()}</g>{/if}
  {#each sites as s (s.i)}
    {@const d=ease(p,.07+.0042*s.i,.19+.0042*s.i)}
    <g transform="translate({mix(127+53*s.x,146+79*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),d)} {mix(54+11*s.y+13*s.x*ease(p,.02,.15),120+22*(s.x*Math.sin(turn)+s.y*Math.cos(turn)),d*d)}) rotate({s.angle+turn*27}) scale({1.14-soft*.16})">{@render chopped(s.i,soft)}</g>
  {/each}
  {#if p>.31 && p<.96}
    {@const dip=ease(p,.31,.40)-ease(p,.88,.96)}
    <g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+37*Math.cos(turn)} y={120+12*Math.sin(turn)-30*(1-dip)} angle={15+17*Math.cos(turn)}/></g>
  {/if}
  <g opacity={.72*soft}>{@render steam(141,98,p)}</g>
{/snippet}

{#snippet cool()}
  {@const move=ease(p,.06,.52)}
  <g transform="translate(0 -8)">{@render counterBase(move,.48*(1-move))}</g>
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-19*Math.sin(Math.PI*move)})">
    <Skillet metalHandle/><g opacity=".21">{@render pistoOil(1)}</g>
    {#each sites as s (s.i)}
      {@const turn=Math.PI*1.65}
      <g transform="translate({146+79*(s.x*Math.cos(turn)-s.y*Math.sin(turn))} {120+22*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}) rotate({s.angle+turn*27}) scale(.98)">{@render chopped(s.i,1)}</g>
    {/each}
    <g opacity={.72*(1-ease(p,.35,.97))}>{@render steam(141,98,p)}</g>
  </g></g>
{/snippet}

{#snippet heatOil(t:number)}
  {@render burner(146,169,.75*ease(t,.01,.57))}<Skillet metalHandle/>
  {@render pistoOil(ease(t,.15,.55))}
  <g opacity={.8*ease(t,.47,.9)} stroke="#f3d982" stroke-width="1.1" fill="none"><path d="M134 116q8-2 17-2m4 8q7-.3 12-2 M118 122l6-1"/></g>
  {@render oilBottle(t*.48)}
{/snippet}

{#snippet pouring(red:boolean,t:number,left=1)}
  {@const tip=ease(t,.035,.23)-ease(t,.60,.77)}
  {@const sent=ease(t,.23,.62)}
  {@const spread=ease(t,.51,.95)}
  {@const leave=ease(t,.70,.9)}
  {@const roll=8*Math.sin(spread*Math.PI*2)}
  <g transform="rotate({roll} 146 120)">
    <Skillet metalHandle/>{@render pistoOil(1-sent)}
    {#if sent>0}<g transform="translate({mix(153,146,spread)} 120) scale({Math.sqrt(sent)*(.65+.35*spread)} {Math.sqrt(sent)*(.64+.36*spread)})">{@render omelette(red,0,0)}</g>{/if}
  </g>
  {#if t>.20 && t<.69}
    {@const head=ease(t,.20,.27)}
    {@const tail=ease(t,.60,.69)}
    <path d="M164 64Q157 86 153 120" pathLength="1" stroke-dasharray="{Math.max(0,head-tail)} 2" stroke-dashoffset={-tail} fill="none" stroke="#e9b65b" stroke-width="6"/>
    {#each [0,.5] as offset (offset)}
      {@const f=(part(t,.2,.69)*4+offset)%1}
      {#if f>=tail && f<=head}<g transform="translate({164-11*f} {64+56*f}) scale(.54)">{@render bite(red,2+Math.round(offset*4))}</g>{/if}
    {/each}
  {/if}
  {#if leave<1}<g transform="translate({206-42*tip+39*leave} {38+26*tip-8*leave}) rotate({-61*tip}) scale(.95) translate(27 25)" opacity={1-leave}>{@render jug(red,Math.max(0,left-sent/3))}</g>{/if}
{/snippet}

{#snippet setSide(t:number)}
  {@const set=ease(t,.04,.79)}
  {@const lift=ease(t,.64,.79)-ease(t,.88,.99)}
  <Skillet metalHandle/>
  {#if lift>0}<g transform="translate({237-25*lift} {121-9*lift}) scale(.85)" opacity={Math.min(1,3*lift)}>{@render spatula()}</g>{/if}
  <g transform="translate(146 120) skewY({-4*lift})">{@render omelette(false,set,0)}
    <path d="M-85 6 Q-55 39 18 27 Q70 25 86 5" fill="none" stroke="#bf8039" stroke-width={1+3.1*set}/>
    {#if lift>0}<path d="M55 19Q75 12 86 -1Q85 11 67 18Z" fill="#c28845" stroke="#a77439" stroke-width="1.1" opacity={lift}/>{/if}
  </g>
  <g opacity={.48*set}>{@render steam(140,97,t)}</g>
{/snippet}

{#snippet coverPlate()}
  <g transform="scale(1.33 1.77)">{@render plate()}</g>
{/snippet}

{#snippet flip(t:number,red=false)}
  {@const cover=ease(t,.035,.27)}
  {@const turn=ease(t,.32,.73)}
  {@const lift=ease(t,.74,.98)}
  {@const angle=Math.PI*turn}
  {@const c=Math.cos(angle)-1.45*Math.sin(angle)}
  {@const height=turn<1?25*Math.sin(angle):0}
  {@const y=120-30*Math.sin(angle)}
  <g transform="translate({-196*ease(t,.31,.72)} 0)">{@render burner(146,169,.52)}</g>
  {#if c>=0}
    <g transform="translate(146 {y})">
      {#if height>0}<path d="M-103 0H103Q95 {height} 77 {height+2}Q0 {height+8} -77 {height+2}Q-96 {height} -103 0Z" fill="#667579"/>{/if}
      <g transform="scale(1 {Math.max(.015,c)}) translate(-146 -120)"><Skillet metalHandle/><g transform="translate(146 120)">{@render omelette(red,1,.05)}</g></g>
    </g>
    <g transform="translate(146 {y-(1-cover)*82-5*c}) scale(1 {-Math.max(.015,c)})" opacity={ease(t,0,.065)}>
      {@render coverPlate()}<ellipse rx="77" ry="25" fill="#d2dacf" stroke="#9eaaa2"/><ellipse rx="70" ry="21" fill="none" stroke="#f6f7eb"/>
    </g>
  {:else}
    <g transform="translate(146 {y+5*(-c)}) scale(1 {Math.max(.025,-c)})">{@render coverPlate()}</g>
    <g transform="translate(146 {y}) scale(1 {Math.max(.025,-c)})">{@render omelette(red,1,.84)}</g>
    {#if lift<1}
      {#if height>0}<path transform="translate({146+28*lift} {y-95*lift})" d="M-101 0H101Q96 {height} 78 {height+1}Q0 {height+7} -78 {height+1}Q-96 {height} -101 0Z" fill="#637176" opacity={1-ease(lift,.45,1)}/>{/if}
      <g transform="translate({146+28*lift} {y-95*lift}) scale(1 {Math.max(.025,-c)})" opacity={1-ease(lift,.45,1)}>
        <g transform="scale(1 -1) translate(-146 -120)"><Skillet metalHandle/></g>
        <ellipse cy="-4" rx="99" ry="34" fill="#657579" stroke="#47575b"/>
        <ellipse cy="-11" rx="78" ry="27" fill="#95a7a5" stroke="#5d7173"/><ellipse cy="-11" rx="66" ry="20" fill="none" stroke="#acbab5"/>
      </g>
    {/if}
  {/if}
{/snippet}

{#snippet returnPan(t:number,red=false)}
  {@const move=ease(t,.02,.27)}
  {@const slide=ease(t,.30,.56)}
  {@const leave=ease(t,.57,.72)}
  {@const heat=ease(t,.61,.96)}
  <g transform="translate({-196*(1-move)} 0)" opacity={move}><Skillet metalHandle/></g>
  {#if leave<1}<g transform="translate({146+54*move+106*leave} {125-54*move-22*leave}) rotate({-13*move})" opacity={1-leave}>{@render coverPlate()}</g>{/if}
  <g transform="translate({146+54*move*(1-slide)} {120-54*move*(1-slide)}) rotate({-13*move*(1-slide)})">{@render omelette(red,1,.84)}
    <path d="M-84 7Q-44 37 22 27Q67 23 84 9" fill="none" stroke="#b77b35" stroke-width={1+2*heat}/>
  </g>
  <g opacity={.6*heat}>{@render steam(141,96,t)}</g>
{/snippet}

{#snippet stack(red:boolean)}
  {@const intro=red?0:.14}
  {@const count=red?3:2}
  {@const clock=count*part(p,intro,.98)}
  {@const i=Math.min(count-1,Math.floor(clock))}
  {@const f=clock-i}
  {@const first=red?0:ease(p,.01,intro)}
  {@const n=i+Number(!red && first===1)}
  {@const transfer=ease(f,.79,.98)}
  {@const destY=147-5*n}
  {#if red}<g transform="translate(75 60) scale(.57 .58)">{@render coverPlate()}{#each [0,1,2] as z (z)}<g transform="translate(0 {-2-z*6})">{@render omelette(false)}</g>{/each}</g>{/if}
  <g transform="translate(234 151) scale(.68 .83)">{@render coverPlate()}</g>
  {#each Array(n) as _,j (j)}<g transform="translate(234 {147-5*j}) scale(.67)">{@render omelette(red,1,.82)}</g>{/each}
  <g transform="translate(84 127) scale(.6) translate(-146 -120)">
    {#if (!red && first<1) || (f>=.16 && f<.52) || f>=.8}{@render burner(146,169,.67*(red&&i===count-1?1-ease(f,.80,.98):1))}{/if}
    {#if !red && p<intro}<Skillet metalHandle/>
    {:else if f<.16}{@render heatOil(part(f,0,.16))}
    {:else if f<.4}{@render pouring(red,part(f,.16,.4),1-(i+Number(!red))/3)}
    {:else if f<.52}<Skillet metalHandle/><g transform="translate(146 120)">{@render omelette(red,ease(f,.4,.51),.1*ease(f,.43,.52))}</g>
    {:else if f<.65}{@render flip(part(f,.52,.65),red)}
    {:else if f<.80}
      {@const back=part(f,.65,.79)}
      <g transform="translate({-196*(1-ease(back,.02,.27))} 0)">{@render burner(146,169,.65)}</g>{@render returnPan(back,red)}
    {:else}<Skillet metalHandle/>{/if}
  </g>
  {#if (!red && first<1) || (p>=intro && f>=.8)}
    {@const d=!red&&first<1?first:transfer}
    {@const y=mix(127,!red&&first<1?147:destY,d)-43*Math.sin(Math.PI*d)}
    {@const x=mix(84,234,d)}
    {#if d>0 && d<1}<g transform="translate({x+29} {y+6}) scale(.65)" opacity={Math.min(1,5*d,6*(1-d))}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(.60,.67,d)})">{@render omelette(red,1,.82)}</g>
  {/if}
{/snippet}

{#if step===5}{@render fry()}
{:else if step===6}{@render cool()}
{:else if step===13}{@render heatOil(p)}
{:else if step===15}{@render burner(146,169,.73)}{@render pouring(false,p)}
{:else if step===16}{@render burner(146,169,.73)}{@render setSide(p)}
{:else if step===17}{@render flip(p)}
{:else if step===18}<g transform="translate({-196*(1-ease(p,.02,.27))} 0)">{@render burner(146,169,.65)}</g>{@render returnPan(p)}
{:else if step===19 || step===20}{@render stack(step===20)}{/if}
