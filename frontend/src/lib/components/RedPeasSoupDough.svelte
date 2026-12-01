<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board,bowl,part,mix,ease } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { cloth } from './PierogiFood.svelte';
  import { dough } from './PierogiDough.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { quantity } from './MolassesBakedBeansFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { stovetop,activity,finalSoup } from './RedPeasSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dust=sites(35), salt=sites(10), portions=[0,1,2,3,4];
  const targets=[[155,141,-12],[201,147,-7],[246,142,8],[181,157,6],[228,158,-7]];
</script>

{#snippet mound(amount:number,wet:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)})">
    <path d="M-50 4Q-44 -1 -36 -3Q-24 -14 -15 -15Q-7 -26 2 -25Q13 -16 21 -15Q34 -9 36 -4Q45 -1 51 3Q40 11 15 10Q-13 13 -40 8Z" fill="#faf1d9" stroke="#bca98b" stroke-width="1.55"/>
    <path d="M-34 -2l10 -4m10 -8 12 -6m18 13 9 2" fill="none" stroke="#e1d2b7" stroke-width="1.6"/>
    {#if wet>0}<path transform="scale({wet})" d="M-31 1Q-33 -5 -18 -9Q-14 -14 -2 -11Q8 -21 19 -11Q32 -8 32 -1Q20 5 5 3Q-20 8 -31 1Z" fill="#cfc8ad" stroke="#bdaf8f" stroke-width="1.25"/>{/if}
  </g>{/if}
{/snippet}
{#snippet rested()}
  <g transform="translate(148 114) scale(1.13 1.05)">{@render bowl()}<g transform="scale(.86 .77)">{@render dough(0)}</g></g>
{/snippet}
{#snippet backgroundPot()}
  <g transform="translate(255 42) scale(.41) translate(-160 -102)">{@render stovetop(.37)}<g transform="translate(160 103)">{@render finalSoup(-1)}</g>{@render activity(p,.23)}</g>
{/snippet}

{#if step===15}
  {@const flourT=part(p,.015,.29)}
  {@const tip=ease(flourT,.03,.20)-ease(flourT,.78,.96)}
  {@const poured=ease(flourT,.20,.78)}
  {@const waterT=part(p,.29,.49)}
  {@const wet=ease(waterT,.22,.79)}
  {@const pinch=part(p,.45,.58)}
  {@const fold=part(p,.55,.95)}
  {@const combine=ease(fold,.07,.82)}
  {@const circle=5*Math.PI*fold}
  {@const dip=ease(p,.53,.61)-ease(p,.89,.98)}
  {@render backgroundPot()}
  <g transform="translate(148 114) scale(1.13 1.05)">
    {@render bowl()}
    {#if combine<1}<g opacity={1-combine} transform="translate({3*dip*Math.cos(circle)} 0) scale({1-.10*combine})">{@render mound(poured,wet)}</g>{/if}
    {#if combine>0}<g transform="translate({4*dip*Math.cos(circle)} 0) scale(.86 .77)" opacity={combine}>{@render dough(1-combine,dip*Math.abs(Math.sin(circle))*.52,dip*(1-combine)*Math.abs(Math.sin(circle)))}</g>{/if}
  </g>
  {#if flourT<1}<g opacity={1-ease(flourT,.83,1)}>
    <g transform="translate(110 63) rotate({-68*tip}) scale(.78) translate(27 25)">{@render measuringCup(1-poured,'#faf1dc')}</g>
    {@render quantity(65,64,'1 cup')}
    {#if flourT>.15 && flourT<.85}
      {#each dust as d (d.i)}
        {@const drop=(flourT*4+.024*d.i)%1}
        <ellipse cx={mix(110,146,drop)+d.x*(2+9*drop)} cy={mix(64,112-21*poured,drop*drop)+d.y*2} rx={1.4+(d.i%3)*.65} ry="1.6" fill="#f2e7cb" stroke="#c9b89d" stroke-width=".45" opacity={ease(flourT,.15,.23)-ease(flourT,.77,.85)}/>
      {/each}
    {/if}
  </g>{/if}
  {#if waterT>0 && waterT<1}<g opacity={ease(waterT,0,.10)-ease(waterT,.90,1)}>{@render cupPour(waterT,160,63,148,104,'#acd5d6',.25,.78)}{@render quantity(90,63,'¼ cup')}</g>{/if}
  {#if pinch>0 && pinch<1}<g opacity={ease(pinch,0,.14)-ease(pinch,.85,1)}>{@render shaker(147,false,pinch)}
    {#each salt as grain (grain.i)}{@const drop=part(pinch,.18+.026*grain.i,.55+.026*grain.i)}{#if drop>0}<circle cx={147+grain.x*(2+8*drop)} cy={mix(64,103+grain.y*2,drop*drop)} r="1.15" fill="#fff7e2" stroke="#a99c81" stroke-width=".5"/>{/if}{/each}
  </g>{/if}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={148+29*Math.cos(circle)*dip} y={109+6*Math.sin(circle)-32*(1-dip)} angle={22+16*Math.sin(circle)}/></g>{/if}
{:else if step===16}
  {@const cover=ease(p,.02,.22)-ease(p,.78,.96)}
  {@const time=ease(p,.22,.78)}
  {@render backgroundPot()}{@render rested()}
  {#if cover>0}<g transform="translate(148 {62+45*cover}) scale(1.27 1.08)" opacity={Math.min(1,cover*2)}>{@render cloth()}</g>{/if}
  {@render clock(70,56,'5 min',time)}
{:else if step===17}
  {@const pour=ease(p,.025,.16)}
  {@const out=ease(p,.16,.25)}
  {@const clock=5*part(p,.25,.965)}
  {@const k=Math.min(4,Math.floor(clock))}
  {@const phase=clock-k}
  {@const consume=k+ease(phase,.07,.29)}
  {@const size=Math.cbrt(Math.max(0,1-consume/5))}
  {@const cx=mix(148,88,pour)}
  {@const cy=mix(114,120,pour)-16*Math.sin(Math.PI*pour)}
  {@render board()}
  {#if out<1}<g transform="translate({148-78*pour-65*out} {114-48*pour-19*out}) rotate({-39*pour}) scale(1.13 1.05)" opacity={1-out}>{@render bowl()}</g>{/if}
  {#if size>0}<g transform="translate({cx} {cy}) scale({.97*size} {.81*size})">{@render dough(0,.1*Math.sin(pour*Math.PI))}</g>{/if}
  {#each portions as i (i)}
    {@const f=clock-i}
    {@const pinch=ease(f,.045,.29)}
    {@const separate=ease(f,.29,.46)}
    {@const roll=ease(f,.42,.78)}
    {@const park=ease(f,.78,.99)}
    {@const attach=88+33*Math.cbrt((5-i)/5)}
    {@const x=mix(mix(attach,179,separate)+13*Math.sin(roll*4*Math.PI),targets[i][0],park)}
    {@const y=mix(116-7*Math.sin(separate*Math.PI)+2*Math.cos(roll*4*Math.PI),targets[i][1],park)}
    {#if f>.045}
      {#if pinch>0 && separate===0 && i!==4}<path d="M{attach-11} 117 Q{attach-3} {114+2*pinch} {x} {y} M{attach-11} 120 Q{attach-4} 118 {x} {y}" stroke="#dcc39b" stroke-width={5*(1-pinch)} fill="none"/>{/if}
      <g transform="translate({x} {y}) rotate({targets[i][2]*park+9*Math.sin(roll*4*Math.PI)}) scale({Math.sqrt(pinch)})" stroke-width="1.6">
        <path d="M{-10-12*roll} {3+2*roll} C{-13-4*roll} {-4+5*roll} {-8-2*roll} {-10+6*roll} {-2-roll} {-10+5*roll} Q{9+3*roll} {-10+4*roll} {10+11*roll} {-2-roll} Q{12+8*roll} {3-4*roll} {8+6*roll} {7-6*roll} Q{-5-4*roll} {12-5*roll} {-10-12*roll} {3+2*roll}Z" fill="#f1dab0" stroke="#ad8969"/>
        <path d="M{-6-5*roll} {0+2*roll} Q-3 {-6+4*roll} {3+roll} {-6+4*roll}" fill="none" stroke="#fff0cf"/>
      </g>
      {#if roll>0 && roll<1}<path d="M{x-20} {y-9}q-5 2 -5 5m52 3q4 -3 3 -6" stroke="#bb9065" fill="none" stroke-width="1.4" opacity={Math.sin(roll*Math.PI)}/>{/if}
    {/if}
  {/each}
{/if}
