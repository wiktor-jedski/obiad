<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { waterPour, point, quantity } from './MolassesBakedBeansFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { spoon,bowl,part,mix,ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pieces,morsel,contents,stovetop,activity,finalSoup,wedge,spinner,potatoes,dumplings,swirl } from './RedPeasSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const groupsX=[32,57,79,91,102,115,126,207,229,264];
  const foamPatches=[[-42,-3],[-19,-5],[6,-4],[31,-4]];
</script>

{#snippet foam()}
  <path d="M-10 2Q-13 -2 -8 -4Q-7 -8 -3 -5Q0 -8 3 -5Q6 -8 8 -4Q13 -4 12 0Q15 4 9 5Q6 8 2 5Q-4 8 -6 5Q-12 6 -10 2Z" fill="#d5b9a2" stroke="#ac8c7c" stroke-width="1"/>
  <g stroke="#f5ddc3" fill="none" stroke-width="1.2"><ellipse cx="-5.3" cy="-.5" rx="2.4" ry="1.6"/><circle cx="2" cy="-2" r="1.8"/><ellipse cx="6.5" cy="1.5" rx="2.6" ry="1.7"/></g>
{/snippet}
{#snippet fillPot()}
  {@const tilt=27*(ease(p,.04,.16)-ease(p,.56,.67))}
  {@const empty=ease(p,.58,.68)}
  {@const spiceTip=-28*(ease(p,.57,.67)-ease(p,.81,.91))}
  {@const spicesOut=ease(p,.81,.92)}
  {@const over=ease(p,.70,.79)}
  {@const groundOut=ease(p,.88,.98)}
  {@const sx=mix(265,175,over)}
  {@const sy=mix(61,56,over)}
  {@render stovetop(0)}
  {#if empty<1}<g transform="translate(140 66) rotate({tilt}) translate(-64 0) scale(1.02 .70)" opacity={1-empty}>{@render plate()}</g>{/if}
  {#if spicesOut<1}<g transform="translate(192 63) rotate({spiceTip}) translate(28 0) scale(.47 .57)" opacity={1-spicesOut}>{@render plate()}</g>{/if}
  {#if groundOut<1}<g transform="translate({sx} {sy-22*groundOut}) rotate({-17+34*over}) scale(.65)" opacity={1-groundOut}>{@render spoon()}</g>{/if}
  {#each pieces as s (s.key)}
    {@const spice=s.g>=7}
    {@const powder=s.g===9}
    {@const at=powder?.79+.055*s.i/16:spice?.65+(s.g-7)*.055+s.i*.004:.13+.049*s.g+.075*s.i/(s.g===1?20:7)}
    {@const slide=ease(p,at-.075,at)}
    {@const fall=part(p,at,at+(powder?.10:.135))}
    {@const lip=spice?192:140}
    {@const from=point(lip,spice?63:66,1,spice?spiceTip:tilt,(groupsX[s.g]+9*Math.cos(s.i*2.4)*Math.sqrt((s.i+1)/(s.i+4))-lip)*(1-slide),(4*Math.sin(s.i*2.4)-2)*(1-slide))}
    {@const x=mix(powder?sx+4.4*Math.cos(s.i*2.4):from[0],160+s.x,fall)}
    {@const y=mix(powder?sy-2+Math.sin(s.i*2.4):from[1],103+s.y,fall*fall)}
    <g transform="translate({x} {y}) rotate({s.angle+(powder?0:(spice?spiceTip:tilt)*(1-fall))}) scale({mix(powder?1.26:.87,1,fall)})">{@render morsel(s)}</g>
  {/each}
{/snippet}

{#snippet skim()}
  {@const dip=ease(p,.03,.20)}
  {@const sweep=part(p,.19,.53)}
  {@const carry=ease(p,.53,.73)}
  {@const dump=ease(p,.74,.85)}
  {@const out=ease(p,.86,.98)}
  {@const x=mix(109+90*sweep,263,carry)+30*out}
  {@const y=mix(73+28*dip,117,carry)-32*Math.sin(Math.PI*carry)-36*out}
  {@render stovetop(.77)}
  <g transform="translate(160 103)">{@render contents(1,.24,0)}</g>{@render activity(p,.54)}
  <g transform="translate(268 144) scale(.54 .58)">{@render bowl()}</g>
  {#if out<1}<g transform="translate({x} {y}) rotate({-18-29*dump}) scale(.74)" opacity={1-out}>{@render slotted()}</g>{/if}
  {#each foamPatches as patch,i (patch)}
    {@const gather=ease(sweep,(patch[0]+38)/90,(patch[0]+54)/90)}
    {@const xx=mix(160+patch[0],x-6+i*3.6,gather)}
    {@const yy=mix(103+patch[1],y-2-i%2,gather)}
    <g transform="translate({mix(xx,260+i*4.6,dump)} {mix(yy,143+i%2*2,dump*dump)}) scale({1-.4*gather} {.88-.29*gather})">{@render foam()}</g>
  {/each}
{/snippet}

{#snippet potatoMilk()}
  {@const angle=27*(ease(p,.025,.11)-ease(p,.36,.44))}
  {@const trayOut=ease(p,.37,.45)}
  {@const pour=part(p,.39,.73)}
  {@const milk=ease(pour,.24,.82)}
  {@const cooked=ease(p,.69,.97)}
  {@render stovetop(.39)}
  <g transform="translate(160 103)">{@render contents(1,1,milk)}</g>
  {#if trayOut<1}<g transform="translate(122 62) rotate({angle}) translate(-36 0) scale(.65 .58)" opacity={1-trayOut}>{@render plate()}</g>{/if}
  {#each potatoes as sp,i (sp)}
    {@const at=.11+.024*i}
    {@const slide=ease(p,at-.07,at)}
    {@const fall=part(p,at,at+.135)}
    {@const q=point(122,62,1,angle,(-63+17*(i%4))*(1-slide),(-4+8*Math.floor(i/4))*(1-slide))}
    <g transform="translate({mix(q[0],160+sp[0],fall)} {mix(q[1],103+sp[1],fall*fall)}) rotate({sp[2]+angle*(1-fall)}) scale({mix(.78,.65,fall)} {mix(.79,.58,fall)})">{@render wedge(cooked)}</g>
  {/each}
  {#if pour>0 && pour<1}<g opacity={ease(pour,0,.13)-ease(pour,.86,1)}>{@render cupPour(pour,183,57,155,105,'#fcf5e1',1,.72)}{@render quantity(258,65,'1 cup')}</g>{/if}
  {#if milk>0 && cooked<1}<g transform="translate(155 105) scale({.22+.78*milk})" opacity={Math.sin(Math.PI*milk)*.9+(1-cooked)*milk*.5} fill="none" stroke="#f3d9bd" stroke-width="2.3"><path d="M-3 -1C-24 -5 -27 4 -12 7Q6 11 25 4Q38 -1 55 2M0 0Q12 -3 26 -2"/></g>{/if}
  {@render activity(p,.28)}
  {#if cooked>0}<g opacity={ease(cooked,0,.19)}>{@render clock(245,53,'15 min',cooked)}</g>{/if}
{/snippet}

{#snippet stirIn()}
  {@const tip=31*(ease(p,.015,.15)-ease(p,.48,.60))}
  {@const out=ease(p,.49,.62)}
  {@const stir=ease(p,.51,.91)}
  {@const a=stir*2*Math.PI}
  {@const dip=ease(p,.43,.53)-ease(p,.91,.98)}
  {@render stovetop(.40)}
  <g transform="translate(160 103)">{@render finalSoup(-1,a)}</g>
  {#if out<1}<g transform="translate(133 67) rotate({tip}) translate(-51 0) scale(.85 .86)" opacity={1-out}>{@render plate()}</g>{/if}
  {#each dumplings as d,i (d)}
    {@const at=.15+.056*i}
    {@const slide=ease(p,at-.10,at)}
    {@const fall=part(p,at,at+.118)}
    {@const from=point(133,67,1,tip,(-78+15.2*i)*(1-slide),(-3+i%2*7)*(1-slide))}
    {@const to=swirl(d[0],d[1],a)}
    <g transform="translate({mix(from[0],160+to[0],fall)} {mix(from[1],103+to[1],fall*fall)}) rotate({mix(-54+tip,d[2],fall)+15*Math.sin(a)}) scale({mix(.83,.69,fall)} {mix(.82,.72,fall)})">{@render spinner()}</g>
  {/each}
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={160+43*Math.cos(a)} y={105+9*Math.sin(a)-33*(1-dip)} angle={27+17*Math.cos(a)}/></g>{/if}
  {@render activity(p,.26)}
{/snippet}

{#if step===8}{@render fillPot()}
{:else if step===9}
  {@const pour=part(p,0,.54)}
  {@const level=ease(pour,.23,.80)}
  {@const hot=ease(p,.43,.94)}
  {@render stovetop(hot)}
  <g transform="translate(160 103)">{@render contents(level,.24*hot,0)}</g>
  {@render waterPour(pour,169,103,'2 L')}
  {#if hot>0}<g opacity={hot}>{@render activity(p,.85*hot)}</g>{/if}
  {#each foamPatches as patch,i (patch)}{@const rise=ease(hot,.48+.055*i,.89+.031*i)}{#if rise>0}<g transform="translate({160+patch[0]} {103+patch[1]}) scale({rise} {.88*rise})">{@render foam()}</g>{/if}{/each}
{:else if step===10}{@render skim()}
{:else if step===11 || step===12}
  {@const rolling=step===11}
  {@const simmer=ease(p,.035,.28)}
  {@const time=ease(p,rolling?.025:.23,.96)}
  {@const soft=rolling?.24+.26*time:.50+.50*time}
  {@const heat=rolling?1:1-.63*simmer}
  {@render stovetop(heat)}
  <g transform="translate(160 103)">{@render contents(1,soft,0)}</g>{@render activity(p,rolling?1:1-.76*simmer)}
  <g class="clock" class:total={!rolling}>{@render clock(246,51,rolling?'≥10 min':'≈75 min total',time)}</g>
{:else if step===14}{@render potatoMilk()}
{:else if step===18}{@render stirIn()}
{:else if step===19}
  {@const cooked=ease(p,.22,.95)}
  {@const high=ease(p,.02,.22)}
  {@render stovetop(.40+.60*high)}
  <g transform="translate(160 103)">{@render finalSoup(cooked)}</g>{@render activity(p,.28+.72*high)}
  {@render clock(243,53,'15 min',cooked)}
{/if}

<style>
  .clock :global(rect) { width: 70px; }
  .clock :global(text) { transform: translateX(4px); }
  .total :global(rect) { width: 99px; }
  .total :global(text) { transform: translateX(19px); }
</style>
