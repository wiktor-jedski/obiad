<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { anchovyMash, bubbles } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { cutPiece, sauce, tomatoJar, toppings } from './SpaghettiAllaPuttanescaFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const aromatics = sites(24);
  const grains = sites(8);
</script>

{#snippet pan(heat: number)}
  {@render burner(146,176,heat)}<Skillet />
{/snippet}

<!-- The dish tips around its near lip; each piece slides there before dropping. -->
{#snippet feeder(t: number)}
  {@const leave = ease(t,.84,1)}
  <g transform="translate({123-145*leave} {63-35*leave}) rotate({29*ease(t,.03,.24)}) scale(.69 .85) translate(-65 0)">{@render plate()}</g>
{/snippet}

{#snippet aromaticsOnPan(t: number, heat: number)}
  {#each aromatics as s (s.i)}
    {@const release = .24+.34*s.i/(aromatics.length-1)}
    {@const slide = 1-ease(t,release-.16,release)}
    {@const fall = ease(t,release,release+.19)}
    {@const a = 29*ease(t,.03,.24)*Math.PI/180}
    {@const lx = (-45+29*s.x)*slide}
    {@const ly = 9*s.y*slide}
    {@const theta = .4*Math.sin(heat*Math.PI*2)}
    {@const x = 145+72*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const y = 120+19*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
    <g transform="translate({mix(123+lx*Math.cos(a)-ly*Math.sin(a),x,fall)} {mix(63+lx*Math.sin(a)+ly*Math.cos(a),y,fall*fall)}) rotate({s.angle})">
      {#if s.i%4===0}
        <g transform="scale({.55-.28*heat} {.56-.27*heat})">{@render anchovyMash()}</g>
        {#if heat>0}
          <path d="M-3 -1q3 -2 6 0q1 2 -4 3Z" fill="#946f50" stroke="none" transform="translate({-9*heat} {3*heat})" opacity={heat} />
          <ellipse cx={8*heat} cy={-2*heat} rx="2.8" ry="1.7" fill="#976f50" stroke="none" opacity={heat} />
        {/if}
      {:else}{@render cutPiece('garlic',s.i)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet oil(amount: number, warm = 0)}
  <ellipse cx={159-13*amount} cy="120" rx={90*Math.sqrt(amount)} ry={27*Math.sqrt(amount)} fill={`hsl(${42-6*warm} 47% ${55-3*warm}%)`} stroke="#d7bd75" stroke-width="1.3" />
{/snippet}

{#snippet stir(t: number)}
  {@const inPan = ease(t,0,.12)-ease(t,.84,.99)}
  {#if inPan>0}
    {@const a = part(t,.09,.89)*Math.PI*3.4}
    <g opacity={Math.min(1,3*inPan)}><WoodenSpoon x={146+46*Math.sin(a)+50*(1-inPan)} y={121-11*Math.cos(a)-61*(1-inPan)} angle={27+19*Math.sin(a)} /></g>
  {/if}
{/snippet}

{#snippet warm()}
  {@const oilIn = ease(p,.054,.21)}
  {@const addition = part(p,.19,.64)}
  {@const warm = ease(p,.61,.93)}
  {@render pan(.53)}{@render oil(oilIn,warm)}
  {#if addition<1}{@render feeder(addition)}{/if}
  {@render aromaticsOnPan(addition,warm)}
  <g opacity={1-ease(p,.215,.27)}>{@render oilBottle(p)}</g>
  {@render bubbles(p,146,120,75,18,.4*warm)}
  {@render stir(part(p,.59,.98))}
{/snippet}

{#snippet add()}
  {@const dry = part(p,.015,.50)}
  {@const pour = ease(p,.48,.685)}
  {@const received = ease(p,.535,.74)}
  {@const tip = (.24*ease(p,.40,.48)+.76*pour)*(1-ease(p,.70,.79))}
  {@const enter = ease(p,.36,.44)-ease(p,.71,.79)}
  {@const turn = part(p,.79,.99)}
  {@render pan(.53)}{@render oil(1,1)}{@render aromaticsOnPan(1,1)}
  {#if received>0}<g transform="translate({mix(172,146,received)} 120) scale({Math.sqrt(received)})">{@render sauce(0,0,false)}</g>{/if}
  {#if dry<1}{@render feeder(dry)}{/if}
  {#each toppings as s (s.i)}
    {@const release = .24+.35*s.i/(toppings.length-1)}
    {@const slide = 1-ease(dry,release-.2,release)}
    {@const fall = ease(dry,release,release+.21)}
    {@const a = 29*ease(dry,.03,.24)*Math.PI/180}
    {@const lx = (-45+31*s.x)*slide}
    {@const ly = 9*s.y*slide}
    {@const angle = .36*Math.sin(turn*Math.PI*4)}
    {@const x = 146+76*(s.x*Math.cos(angle)-s.y*Math.sin(angle))}
    {@const y = 120+20*(s.y*Math.cos(angle)+s.x*Math.sin(angle))}
    <g transform="translate({mix(123+lx*Math.cos(a)-ly*Math.sin(a),x,fall)} {mix(63+lx*Math.sin(a)+ly*Math.cos(a),y,fall*fall)}) rotate({s.angle+21*Math.sin(turn*12)}) scale(.72)">{@render cutPiece(s.i%6<3?'olive':s.i%6<5?'caper':'chilli',s.i)}</g>
  {/each}
  {@render stream('M173 69Q168 92 172 120',.48,.74,p,'#d15d45',8)}
  {#if enter>0}
    <g transform="translate({173+24*(1-enter)} {69-6*(1-enter)}) rotate({-80*tip}) scale(.72) translate(40 45)" opacity={enter}>
      {@render tomatoJar(0,1)}
      {#if pour<1}
        <clipPath id={id+'-jug'}><path d="M-38 -44L27 -42L21 33Q1 39 -19 33L-28 -31Z" /></clipPath>
        <g clip-path={'url(#'+id+'-jug)'}><g transform="translate(-40 -45) rotate({80*tip})">
          <rect x="-100" y={21*(1-Math.min(1,tip/.24))} width="220" height="135" fill="#c75842" />
          <path d="M-96 {21*(1-Math.min(1,tip/.24))}h202" stroke="#de7457" stroke-width="3" />
        </g></g>
      {/if}
    </g>
  {/if}
  {@render stir(turn)}
{/snippet}

{#snippet saltAndStir()}
  {@const high = ease(p,.035,.23)}
  {@const turn = part(p,.36,.95)}
  {@const cellar = ease(p,.04,.12)-ease(p,.63,.73)}
  {@render pan(.53+.47*high)}
  <g transform="translate(146 120)">{@render sauce(0,turn)}</g>
  {@render bubbles(p,146,120,71,20,.25+.67*high)}
  {#if cellar>0}<g transform="translate(86 58) scale(.44 .50)" opacity={cellar}>{@render plate()}</g>{/if}
  {#each [0,1,2] as pinch (pinch)}
    {@const lift = ease(p,.12+pinch*.15,.22+pinch*.15)}
    {#each grains as g (g.i)}
      {@const fall = part(p,.22+pinch*.15+.003*g.i,.32+pinch*.15+.003*g.i)}
      {#if cellar>0 && fall<1}
        <path d="m-1.6 -1l2.4 -.8l.8 2.9l-2.6 .1Z" transform="translate({mix(72+pinch*13+4.7*g.x,141+pinch*4+(4+8*fall)*g.x,lift)} {mix(mix(57+2.6*g.y,48+2*g.y,lift)-8*Math.sin(lift*Math.PI),119+6*g.y,fall*fall)})" fill="#fff5de" stroke="#ac9a7e" stroke-width=".8" opacity={cellar} />
      {/if}
    {/each}
  {/each}
  {@render stir(turn)}
{/snippet}

{#snippet simmer()}
  {@const low = ease(p,.045,.30)}
  {@const reduce = ease(p,.24,.92)}
  {@render pan(1-.72*low)}
  <g transform="translate(146 120)">{@render sauce(reduce)}</g>
  {@render bubbles(p*(1-.38*low),146,120,71,20,.94-.49*low)}
  <g transform="translate(148 96)">{@render steam(p,.75)}</g>
  {@render timer('15–20 min',part(p,.19,.92))}
{/snippet}

{#if step===6}{@render warm()}
{:else if step===7}{@render add()}
{:else if step===8}{@render saltAndStir()}
{:else if step===9}{@render simmer()}{/if}
