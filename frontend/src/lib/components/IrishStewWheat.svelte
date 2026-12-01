<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { vapour } from './BeefPumpkinStewFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { water, waterPour } from './MolassesBakedBeansFood.svelte';
  import { kernel, grains, grainSites } from './IrishStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet night(t:number)}
  <g transform="translate(55 36)">
    <rect width="71" height="39" rx="6" fill={`hsl(${224-23*t} ${32+16*t}% ${25+38*t}%)`} stroke="#687677"/>
    <g opacity={1-ease(t,.43,.83)}><path d="M22 6a9 9 0 1 0 7 11q-12 1 -7 -11Z" fill="#f2d89b" stroke="none"/><path d="M42 8v4m-2 -2h4m10 5v3m-1.5 -1.5h3" stroke="#e9deb5" stroke-width="1.2"/></g>
    <circle cx="49" cy={34-17*t} r="7" fill="#f8cc79" stroke="none" opacity={ease(t,.41,.81)}/><path d="M2 32q15 -7 33 -3t34 -3v8q0 3 -5 3H7q-5 0 -5 -5Z" fill="#708a79" stroke="none"/>
  </g>
{/snippet}
{#snippet soak()}
  {@const fill=ease(p,.10,.41)}
  {@const rest=ease(p,.43,.93)}
  <g transform="translate(151 117) scale(1.43 1.28)">{@render bowl()}{@render grains(57,10.8,rest,.76)}
    <ellipse rx={63*Math.sqrt(fill)} ry={13.5*Math.sqrt(fill)} fill={water} stroke="none" opacity=".48"/>
    {#if fill>0}<path d="M-48 -4q9 -4 21 -3m49 15q12 1 21 -3" fill="none" stroke="#d7e8df" stroke-width="1.5" opacity={fill}/>{/if}
  </g>
  {#if p<.48}{@render waterPour(part(p,0,.48),177,117)}{/if}
  {#if rest>0}<g opacity={ease(p,.43,.51)}>{@render night(rest)}</g>{/if}
{/snippet}
{#snippet drain(cooked:boolean)}
  {@const t=part(p,.02,cooked?.70:.57)}
  {@const tilt=(cooked?22:30)*(ease(t,.07,.29)-ease(t,.79,1))}
  {@const rad=tilt*Math.PI/180}
  {@const leave=ease(t,.79,1)}
  {@const empty=ease(t,.27,.77)}
  {@const scale=cooked?.72:.83}
  {@const lipX=mix(cooked?160:147,171,ease(t,.01,.23))-7*leave}
  {@const lipY=mix(78,82,ease(t,.01,.23))-6*leave}
  {@const aside=cooked?ease(p,.69,.97):0}
  {@const basketX=178-24*aside}
  {@const basketY=115-13*Math.sin(Math.PI*aside)+4*aside}
  {@const rinse=cooked?0:part(p,.55,.96)}
  {@const drainFlow=ease(t,.28,.36)-ease(t,.74,.87)}
  {@const drops=ease(t,.33,.41)-ease(t,.79,.98)+ease(rinse,.25,.34)-ease(rinse,.75,.98)}
  {#if aside<1}<g transform="translate({94*aside} 0)" opacity={1-aside}>{@render basin()}</g>{/if}
  {#if aside>0}<g transform="translate({basketX} {basketY+37+16*(1-aside)}) scale(.93 .83)" opacity={aside}>{@render plate()}</g>{/if}
  <g transform="translate({basketX} {basketY}) scale(.92)">{@render sieve()}</g>
  {#if leave<1}<g transform="translate({lipX} {lipY}) rotate({tilt}) scale({scale}) translate(-64 0)" opacity={1-leave}>
    {#if cooked}<g transform="scale(-1 1)">{@render saucepan(id+'-drain',0,water)}</g>{:else}{@render bowl()}{/if}
    <ellipse cx={53*empty} rx={58*(1-empty)} ry={12*(1-empty)} fill={water} stroke="none" opacity=".83"/>
  </g>{/if}
  {@render stream(lipX,lipY,basketX-7,basketY,water,6,drainFlow)}
  {#each grainSites as b (b.i)}
    {@const at=.31+b.i*.0046}
    {@const slide=ease(t,at-.14,at)}
    {@const f=part(t,at,at+.15)}
    {@const dx=(-64+54*b.x)*scale*(1-slide)}
    {@const dy=10*b.y*scale*(1-slide)}
    <g transform="translate({mix(lipX+dx*Math.cos(rad)-dy*Math.sin(rad),basketX+47*b.x,f)} {mix(lipY+dx*Math.sin(rad)+dy*Math.cos(rad),basketY+7*b.y,f*f)}) rotate({b.angle+tilt*(1-f)}) scale(.85)">{@render kernel(b.i,cooked?1:.52)}</g>
  {/each}
  {#if !cooked && rinse>0}{@render waterPour(rinse,basketX+4,basketY)}{/if}
  {#if drops>0}<g fill="none" stroke={water} stroke-width="2.5" opacity={drops}>{#each [-13,-5,5,14] as x (x)}<path d="M{basketX+x} {basketY+32}l{x*.36} 23" stroke-dasharray="3 5" stroke-dashoffset={-p*170}/>{/each}</g>{/if}
{/snippet}
{#snippet cook()}
  {@const tip=31*ease(p,.015,.11)}
  {@const a=tip*Math.PI/180}
  {@const exit=ease(p,.25,.33)}
  {@const sx=132-70*exit}
  {@const sy=66-30*exit}
  {@const fill=ease(p,.37,.57)}
  {@const boil=ease(p,.56,.67)}
  {@const lower=ease(p,.71,.79)}
  {@const heat=boil-.68*lower}
  {@const simmer=part(p,.73,.96)}
  {@render burner(150,174,heat)}
  <g transform="translate(150 109) scale(1.15)">{@render saucepan(id+'-boil',fill,water)}</g>
  {#if exit<1}<g transform="translate({sx} {sy}) rotate({tip}) scale(.71) translate(-60 0)" opacity={1-exit}>{@render sieve()}</g>{/if}
  {#each grainSites as b (b.i)}
    {@const at=.075+.0019*b.i}
    {@const s=ease(p,at-.06,at)}
    {@const f=part(p,at,at+.085)}
    {@const x=.71*(-60+51*b.x)*(1-s)}
    {@const y=.71*8*b.y*(1-s)}
    <g transform="translate({mix(sx+x*Math.cos(a)-y*Math.sin(a),150+59*b.x,f)} {mix(sy+x*Math.sin(a)+y*Math.cos(a),109+12*b.y+heat*Math.sin(p*38+b.i),f*f)}) rotate({b.angle}) scale(.88)">{@render kernel(b.i,.52+.48*simmer)}</g>
  {/each}
  {#if fill>0}<ellipse cx="150" cy="109" rx={69*Math.sqrt(fill)} ry={17*Math.sqrt(fill)} fill={water} opacity=".52" stroke="none"/>{/if}
  {#if p>=.31 && p<.64}{@render waterPour(part(p,.31,.64),165,109)}{/if}
  {#if heat>0}{@render bubbles(p,150,109,60,14,heat)}<g transform="translate(150 104) scale(.8)">{@render vapour(p,.78*heat)}</g>{/if}
  {#if lower>0}<g opacity={lower}>{@render clock(242,49,'1 h',simmer)}</g>{/if}
{/snippet}
{#if step===1}{@render soak()}{:else if step===3}{@render drain(false)}{:else if step===4}{@render cook()}{:else if step===5}{@render drain(true)}{/if}
