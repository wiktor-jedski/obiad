<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { mince } from './CabbageRollFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { carrotDie } from './PoultryHeartGoulashFood.svelte';
  import { crumbles, meats, stirring, seasoningBit } from './ChiliConCarneFood.svelte';
  import { paste, bubbles } from './OssobucoFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  let {step, progress:p}: {step:number;progress:number}=$props();
  const clumps = [[101,120],[129,109],[159,132],[194,118]];
  const veg = sites(31);
  const pinches = sites(12);
  const herbX=[99,151,192];
  const oil='#e9c363';
  const cooking = $derived(step===11?ease(p,.52,.89):0);
  const stirringTime = $derived(step===9?part(p,.40,.96):step===11?part(p,.45,.95):0);
</script>

{#snippet fat(level:number,hot:number)}
  {#if level>0}
    <g transform="translate({155-9*level} 120) scale({Math.sqrt(level)})">
      <ellipse rx={57+29*hot} ry={15+8*hot} fill="#bc9a43" fill-opacity=".69" stroke="#b59d57" stroke-width="1" />
      <path d="M-48 -5q17-7 32-6m25 22q18 .5 32-5" fill="none" stroke="#f3d87c" stroke-width="2" />
      {#if hot>0}<g opacity={hot} fill="none" stroke="#f8eab0" stroke-width="1.3"><path d="M-60 2q8-2 15-1m27-5q10-2 21-1m34 6q8-2 16-2" transform="translate({Math.sin(p*15)*2} 0)" /></g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet vegetables(load:number,spread:number)}
  {#if step===9 && load<1}<g transform={tipPose(load,133,61,40,71)}>{@render bowl()}</g>{/if}
  {#each veg as s (s.i)}
    {@const push = 7*Math.sin(Math.PI*spread)*Math.sin(s.i*.6+10*spread)}
    {@const x = mix(130+s.x*28,146+79*s.y,spread)+push}
    {@const y = mix(119+s.y*7,120-21*s.x,spread)+push*.33}
    <g transform={feedPose(load,133,61,40,s.x,s.y,s.i/30,x,y)}>
      <g transform="rotate({s.angle+push}) scale({s.i%7===0?.34:.69})" opacity={1-.2*spread}>
        {#if s.i%7===0}{@render garlicMash()}{:else if s.i%3===0}{@render carrotDie()}{:else}{@render onionDie()}{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet herbs(t:number,k:number)}
  {@const x=herbX[k]}
  {@const leave=ease(t,.75,.98)}
  {@const tilt=ease(t,.07,.30)}
  {#if t>0 && leave<1}<g transform="translate({x-9*leave} {65-26*leave}) rotate({-37*tilt}) scale(.89)" opacity={1-leave}>
    {@render spoon()}
    {#each pinches as s (s.i)}<g opacity={1-ease(t,.23+s.i*.022,.31+s.i*.022)} transform="translate({s.x*9} {-2+s.y*3}) rotate({s.angle})">{@render seasoningBit(2)}</g>{/each}
  </g>{/if}
  {#each pinches as s (s.i)}
    {@const at=.24+s.i*.022}
    {@const fall=part(t,at,at+.24)}
    {#if fall>0}<g transform="translate({mix(x+s.x*6,x+s.x*26,fall)} {mix(65,118+s.y*15,fall*fall)}) rotate({s.angle+43*k}) scale({1-.10*k})">{@render seasoningBit(2)}</g>{/if}
  {/each}
{/snippet}

{@render burner(146,169,step===7?.74*ease(p,.55,.72):.74)}
<Skillet metalHandle />
{#if step===7}
  {@const reserve=ease(p,.12,.19)}
  {@const move=ease(p,.24,.45)}
  {@const go=ease(p,.67,.85)}
  {@const sx=mix(59,155,move)+47*go}
  {@const sy=mix(42,65,move)-44*go}
  {@const pool=ease(p,.48,.65)}
  <g transform="translate(55 82) scale(.43)">{@render bowl()}
    <ellipse rx={42*Math.sqrt(reserve)} ry={8*Math.sqrt(reserve)} fill={oil} stroke="none" />
  </g>
  {@render fat(pool,ease(p,.66,.97))}
  {#if go<1}<g transform="translate({sx} {sy}) rotate({34*(ease(p,.04,.12)-ease(p,.19,.24))+55*(ease(p,.43,.50)-ease(p,.65,.73))})" opacity={1-go}>
    {@render spoon()}<ellipse rx={(11.7-2.2*reserve)*(1-pool)} ry={3.1*(1-pool)} fill={oil} stroke="none" />
  </g>{/if}
  {#if p>.09 && p<.21}<path d="M55 44Q51 56 55 82" pathLength="1" stroke-dasharray="{part(p,.09,.13)-part(p,.175,.21)} 2" stroke-dashoffset={-part(p,.175,.21)} fill="none" stroke={oil} stroke-width="2.7" />{/if}
  {#if p>.45 && p<.68}<path d="M149 66Q149 79 155 120" pathLength="1" stroke-dasharray="{part(p,.45,.49)-part(p,.64,.68)} 2" stroke-dashoffset={-part(p,.64,.68)} fill="none" stroke={oil} stroke-width="4" />{/if}
{:else if step===8}
  {@const load=part(p,0,.33)}
  {@const smash=4*part(p,.30,.86)}
  {@const n=Math.min(3,Math.floor(smash))}
  {@const f=smash-n}
  {@const down=ease(f,.06,.36)-ease(f,.63,.82)}
  {@const transit=ease(f,.78,1)}
  {@const leave=ease(p,.86,.97)}
  {@render fat(1,1)}
  {#if load<1}<g transform={tipPose(load,125,62,47,78)}>{@render plate()}</g>{/if}
  {#each meats as s (s.i)}
    {@const g=s.i%4}
    {@const split=ease(smash,g+.33,g+.84)}
    {@const brown=ease(p,.27+g*.037,.65+g*.082)}
    {@const dx=mix(clumps[g][0]+s.x*10,146+s.x*79,split)}
    {@const dy=mix(clumps[g][1]+s.y*5,120+s.y*22,split)}
    <g transform={feedPose(load,125,62,47,(g-1.5)*.49+.12*s.x,(g%2-.5)*.54+.19*s.y,s.i/39,dx,dy)}><g transform="rotate({s.angle*split}) scale(.92)">
      {@render mince(brown)}
      {#if brown<1}<path d="M-7 0q1-4 4-2l5 3q3 2 5-1m-13 2q1-2 4 0" fill="none" stroke="#ecaaa2" stroke-width="2.1" opacity={1-brown} />{/if}
    </g></g>
  {/each}
  {#if p>.265 && leave<1}<g opacity={ease(p,.265,.30)*(1-leave)}><WoodenSpoon x={mix(clumps[n][0],clumps[Math.min(3,n+1)][0],transit)+9*ease(f,.35,.64)*down} y={mix(clumps[n][1],clumps[Math.min(3,n+1)][1],transit)-27*(1-down)-24*leave} angle={19+16*down} /></g>{/if}
  {#if p>.36}<g opacity={ease(p,.36,.51)}>{@render clock(263,173,'6–7 min',part(p,.36,.92))}</g>{/if}
{:else}
  {@const sauce=step===11?ease(p,.06,.25):0}
  {@render fat(1,1)}
  {#if sauce>0}<ellipse cx={mix(148,146,cooking)} cy="120" rx={(32+57*cooking)*Math.sqrt(sauce)} ry={(9+16*cooking)*Math.sqrt(sauce)} fill="#b85836" stroke="none" />{/if}
  {@render crumbles(stirringTime,cooking)}
  {@render vegetables(step===9?part(p,0,.54):1,step===9?ease(p,.43,.88):1)}
  {#if step>=10}
    {@render seasoning(step===10?part(p,0,.25):1,'salt',124,119,38)}
    {#if step===11 || p>.18}{@render seasoning(step===10?part(p,.18,.42):1,'pepper',170,120,34)}{/if}
    {#each herbX as x,k (x)}{@render herbs(step===10?part(p,.37+k*.19,.596+k*.19):1,k)}{/each}
  {/if}
  {#if step===11}
    {#if p<.36}{@render cupPour(part(p,0,.36),154,120,'#bf5033',.73,58)}{/if}
    {#each [0,1] as i (i)}
      {@const t=part(p,.22+i*.13,.43+i*.13)}
      {@const fall=ease(t,.35,.71)}
      {@const mixIn=ease(p,.51+i*.05,.75+i*.06)}
      {#if t>0 && t<1}<g transform="translate({126+22*i-62*(1-ease(t,0,.24))+42*ease(t,.74,1)} {71-30*ease(t,.73,1)}) rotate({-35*ease(t,.23,.49)}) scale(.77)" opacity={1-ease(t,.73,1)}>{@render spoon()}{#if fall===0}<g transform="scale(.60)">{@render paste()}</g>{/if}</g>{/if}
      {#if fall>0 && mixIn<1}<g transform="translate({126+22*i+8*mixIn} {mix(69,118+i*6,fall*fall)}) scale({.49+.6*mixIn} {.49-.27*mixIn})" opacity={1-mixIn}>{@render paste()}</g>{/if}
    {/each}
    {@render bubbles(p,146,120,79,21,.75*cooking)}
    {#if p>.53}<g opacity={ease(p,.53,.61)}>{@render clock(263,173,'2–3 min',part(p,.53,.95))}</g>{/if}
  {/if}
  {@render stirring(stirringTime)}
{/if}
{#if step>=8}<g transform="translate(149 93)">{@render steam(p,step===8?.55*ease(p,.33,.79):.44)}</g>{/if}
