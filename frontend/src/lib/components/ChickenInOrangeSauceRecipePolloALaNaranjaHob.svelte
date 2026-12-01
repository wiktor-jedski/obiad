<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './RisottoPot.svelte';
  import { clock, orange } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilBottle, cover, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { defs, legs, pan, quarter, vegetables, simmer } from './ChickenInOrangeSauceRecipePolloALaNaranjaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const place = $derived(4*part(p,.015,.54));
  const flip = $derived(4*part(p,.19,.80));
  const salt = $derived(4*part(p,.54,.75));
  const pepper = $derived(4*part(p,.75,.98));
  const broth = $derived(part(p,0,.29));
  const juice = $derived(part(p,.30,.58));
  const stir = $derived(part(p,step===5?.49:step===8?.59:.51,.955));
  const fats = $derived(step===4?.54*ease(p,.09,.26)+.46*ease(p,.56,.95):1);
  const stock = $derived(step<8?0:step===8?.78*ease(broth,.32,.72)+.22*ease(juice,.32,.72):1);
  const orangeAmount = $derived(step<8?0:step===8?ease(juice,.32,.75):1);
  const sugar = $derived(step<9?0:step===9?ease(stir,.02,.84):1);
  const sugarGrains = Array.from({length:15},(_,i)=>({i, x:(i*17%19)-9,y:(i*7%11)-5}));
  const crust = [[-59,-1],[-45,2],[-28,-2],[-7,1],[9,0],[28,2],[49,1],[62,-2]];
</script>

{#snippet cup(t: number, citrus: boolean)}
  {@const tilt = ease(t,.06,.27)-ease(t,.74,.92)}
  {@const leave = ease(t,.82,1)}
  {@const head = part(t,.24,.34)}
  {@const tail = part(t,.68,.77)}
  {@const color = citrus?'#f4a323':'#ddc180'}
  {#if leave<1}
    <g transform="translate({155+35*leave} 50) rotate({-64*tilt}) scale(.72) translate(27 25)" opacity={1-leave}>
      {@render measuringCup((citrus?.50:1)*(1-ease(t,.24,.71)),color)}
      {#if citrus}<g transform="translate(-5 12) scale(.47)">{@render orange()}</g>{/if}
    </g>
    {#if head>tail}<path d="M155 50 Q154 72 148 99" fill="none" stroke={color} stroke-width="4.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/if}
{/snippet}

{#snippet loadLegs()}
  {#if place<4}
    <g opacity={1-ease(place,3.8,4)}>
      <rect x="11" y="24" width="95" height="40" rx="8" fill="#6e8384" stroke="#455457" />
      <rect x="15" y="25" width="87" height="34" rx="6" fill="#c6d3cd" stroke="#879b99" />
    </g>
  {/if}
  {#each legs as l,i (l)}
    {@const f = place-i}
    {@const carry = ease(f,.15,.74)}
    {@const open = 1-ease(f,0,.15)+ease(f,.75,.91)}
    {@const x = mix(40+39*(i%2),l.x,carry)}
    {@const y = mix(i<2?36:50,l.y,carry)-9*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({l.a*carry})">
      <g transform="scale({mix(.49,1,carry)})">{@render quarter(id,0,0,ease(salt-i,.28,.96),ease(pepper-i,.28,.96))}</g>
      {#if f>=0 && f<1}<g transform="translate({5+9*open} {-1-5*open}) rotate(19) scale(.67)" opacity={(i===0?1:ease(f,0,.09))*(1-ease(f,.89,1))}>{@render tongs(open)}</g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet season(t: number, dark: boolean)}
  {@const i = Math.min(3,Math.floor(t))}
  {@const f = t-i}
  {@const l = legs[i]}
  {@const next = legs[Math.min(i+1,3)]}
  {@const x = mix(l.x-15,next.x-15,ease(f,.71,1))}
  <g transform="translate(0 {-12*(1-ease(t,0,.18))+2*Math.sin(f*12)})" opacity={ease(t,0,.17)*(1-ease(t,3.83,4))}>
    {@render shaker(x,dark,t)}
  </g>
  {#each [0,1,2,3,4] as n (n)}
    {@const fall = part(f,.1+n*.082,.34+n*.082)}
    {#if fall>0 && fall<1}<path d="m-1.6 -.9 2.2 -.8 1.1 1.9 -2.1 1Z" transform="translate({mix(x,l.x-30+n*9,fall)} {mix(64,l.y-2,fall*fall)}) rotate({n*31})" fill={dark?'#4b4035':'#fff7dd'} stroke={dark?'none':'#b8aa96'} stroke-width=".6" />{/if}
  {/each}
{/snippet}

{#snippet turnLegs()}
  {#each legs as l,i (l)}
    {@const f = flip-i}
    {@const roll = ease(f,.35,.74)}
    {@const lift = Math.sin(Math.PI*ease(f,.21,.81))}
    {@const grasp = ease(f,.03,.22)-ease(f,.81,.97)}
    <g transform="translate({l.x} {l.y-13*lift}) rotate({l.a-7*lift})">
      {@render quarter(id,mix(.07*ease(p,.02,.17),.47,roll),roll,1,1)}
      {#if f>0 && f<1}<g transform="translate({10+8*(1-grasp)} {-3-22*(1-grasp)}) rotate({lift*12}) scale(.74)" opacity={ease(f,0,.09)-ease(f,.91,1)}>{@render tongs(1-grasp)}</g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet addSugar()}
  {@const dose = part(p,.01,.49)*3}
  {@const k = Math.min(2,Math.floor(dose))}
  {@const f = dose-k}
  {@const x = 119+24*k}
  {@const y = 61}
  {#if dose<3}
    {@const from = 1-ease(f,0,.18)}
    {@const exit = ease(f,.76,1)}
    <g transform="translate({x+18*(from+exit)} {y-5*(from+exit)}) rotate({15-40*(ease(f,.18,.38)-exit)}) scale(.78)" opacity={1-exit}>
      {@render spoon()}
      {#if f<.67}<g transform="scale({1-ease(f,.32,.67)})"><path d="M-13 1 Q-12 -4 -8 -5 Q-7 -10 -3 -9 Q0 -13 3 -8 Q8 -8 10 -5 L12 -2 Q3 5 -11 4Z" fill="#a96e40" stroke="#885830" stroke-width="1.2" /><path d="M-6 -5 l2 -2 m6 2 2 1 m-14 3 2 -1" stroke="#e1ae6e" stroke-width="1.8" /></g>{/if}
    </g>
  {/if}
  {#each [0,1,2] as d (d)}
    {#each sugarGrains as g (g.i)}
      {@const fall = part(dose-d,.31+g.i*.016,.55+g.i*.016)}
      {@const dissolved = ease(stir,.02+g.i*.014,.46+g.i*.014)}
      {#if fall>0 && dissolved<1}
        <path d="m-1.8 -.8 2 -1.5 2 1 -.3 2 -2.3 .8Z" transform="translate({119+24*d+g.x*mix(.27,.75,fall)+12*dissolved} {mix(y,99+g.y*.7,fall*fall)}) scale({1-.72*dissolved})" opacity={1-dissolved} fill={g.i%3?'#ac7748':'#d19759'} stroke="#946541" stroke-width=".4" />
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet braisingLegs(from: number, to: number)}
  {#each legs as l,i (l)}
    {#if i>=from && i<to}<g transform="translate({l.x} {l.y}) rotate({l.a})">{@render quarter(id,step===10?.47+.46*ease(p,.17,.48):.47,1,1,1)}</g>{/if}
  {/each}
{/snippet}

{@render defs(id)}
<g transform="translate(145 186) scale(1.13 .90)">{@render burner(step!==4 || p>.035)}</g>
{@render pan(id,fats,stock,orangeAmount,sugar)}
{#if step===4}
  {@const f = part(p,.29,.61)}
  {@const fall = ease(f,.36,.78)}
  {@const out = ease(f,.65,1)}
  {@const melt = ease(p,.55,.95)}
  {@const enter = ease(f,0,.22)}
  {@const x = 122-25*(1-enter)+27*out}
  {@const y = 59+5*enter-5*out}
  <g transform="translate(20 9) scale(.8)">{@render oilBottle(.30*part(p,0,.32))}</g>
  {#if p>=.29 && out<1}<g transform="translate({x} {y}) rotate({12-35*(ease(f,.21,.48)-out)}) scale(.83)" opacity={1-out}>{@render spoon()}</g>{/if}
  {#if p>=.29 && melt<1}<g transform="translate({mix(x,116,fall)} {mix(y-3,99,fall*fall)}) rotate({-15*Math.sin(Math.PI*fall)}) scale({.78*(1-melt)} {.77*(1-melt)})">{@render butter()}</g>{/if}
  {#if melt>0}{@render simmer(p*3,.42*melt)}{/if}
{:else}
  {#if step===5}
    {@const leave = ease(p,.35,.49)}
    {#if leave<1}<g transform="translate({57-60*leave} {40-23*leave}) rotate({58*ease(p,.02,.22)}) scale(.43)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {/if}
  {@render vegetables(step===5?ease(stir,.13,.92):1,step===5?stir*4*Math.PI:0,step===5?p:1)}
  {#if step===7 || step===8}
    {#each crust as c,i (c)}
      {@const hit = .13+.77*Math.acos(-c[0]/62)/(3*Math.PI)}
      {@const scrape = step===8?ease(stir,hit,hit+.09):0}
      <path d="M-4 0 q2 -3 5 -2 l3 1 -2 2 -5 1Z" transform="translate({145+c[0]+8*scrape} {99+c[1]-3*scrape}) rotate({i*21}) scale({1-.72*scrape})" fill="#855333" stroke="none" opacity={step===7?ease(p,.15,.96):1-.67*scrape} />
    {/each}
  {/if}
  {#if step>=8}{@render simmer(p*4,step===8?.62*stock:step===10?.9:.63)}{/if}
  {#if step===6}
    {@render loadLegs()}
    {#if p>=.54 && p<.75}{@render season(salt,false)}{:else if p>=.75}{@render season(pepper,true)}{/if}
  {:else if step===7}
    {@render turnLegs()}
  {:else if step>=8}
    {@render braisingLegs(0,step===10?4:2)}
  {/if}

  {#if step===5 || step===8 || step===9}
    {#if step===8}
      {#if p<.30}{@render cup(broth,false)}{:else if p<.59}{@render cup(juice,true)}{/if}
    {:else if step===9}{@render addSugar()}{/if}
    {#if stir>0 && stir<1}
      {@const enter = ease(stir,0,.13)}
      {@const leave = ease(stir,.90,1)}
      {@const sweep = 2*Math.PI*part(stir,.13,.90)}
      {@const x = step===5?145+55*Math.sin(sweep*2):145-62*Math.cos(sweep*(step===8?1.5:2))}
      {@const y = step===5?99+12*Math.cos(sweep*2):99+2.5*Math.sin(sweep)}
      <g opacity={enter*(1-leave)}><WoodenSpoon x={x} y={y-26*(1-enter+leave)} angle={33+10*Math.sin(sweep)} /></g>
    {/if}
    {#if step>=8}{@render braisingLegs(2,4)}{/if}
    {#if step!==9}<g opacity={step===5?ease(stir,.12,.34):ease(stir,.05,.22)}>{@render clock(263,19,step===5?'3 min':'2 min',stir)}</g>{/if}
  {:else if step===7}
    {@render clock(260,34,'1 min',p<.80?part(p,0,.19):part(p,.8,.99))}
  {:else if step===10}
    {@const lift = 1-ease(p,.02,.15)+ease(p,.46,.58)}
    {@const tests = 4*part(p,.57,.99)}
    {@const k = Math.min(3,Math.floor(tests))}
    {@const f = tests-k}
    {@const l = legs[k]}
    {@const insert = ease(f,.02,.42)-(k===3?0:ease(f,.74,.99))}
    {@const tx = l.x-26*Math.cos(l.a*Math.PI/180)}
    {@const ty = l.y-26*Math.sin(l.a*Math.PI/180)}
    {#if p>.2 && p<.58}<g opacity={ease(p,.20,.30)-ease(p,.52,.58)}>{@render steam(170,67,p*1.6)}</g>{/if}
    <g transform="translate(145 {99+69*lift}) scale(.99 .86) translate(-146 -120)">{@render cover(lift,ease(p,.16,.44))}</g>
    {@render clock(261,35,'45 min',part(p,.15,.46))}
    {#if insert>0}<g transform="translate({tx+14*(1-insert)} {ty-18*(1-insert)}) scale(.97) translate(-171 -134)" opacity={ease(insert,0,.35)}>{@render thermometer(.87,insert>.92?'74°C':'– –')}</g>{/if}
  {/if}
{/if}
