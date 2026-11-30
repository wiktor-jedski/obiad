<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { cloth } from './PierogiFood.svelte';
  import { greenJug, batterColor } from './SpinachPancakesBatter.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const pores = Array.from({length:18}, (_, i) => {
    const r = Math.sqrt((i+.5)/18), angle=i*2.4;
    return {i,x:72*r*Math.cos(angle),y:18*r*Math.sin(angle)};
  });
</script>

{#snippet pan()}
  <Skillet />
  <ellipse cx="146" cy="120" rx="93" ry="29" fill="#d2bb7d" opacity=".19" stroke="none" />
  <path d="M75 132q22 7 47 7m33 -37q27 -1 46 5" fill="none" stroke="#dac891" stroke-width="1.7" opacity=".64" />
{/snippet}

{#snippet pancake(brown:number, wet=0)}
  <g filter="url(#{id}-spinach)"><ThinPancake {brown} /></g>
  {#if wet>0}
    <ellipse rx={83*wet} ry={23*wet} fill={batterColor} stroke="none" opacity=".92" />
    <g transform="scale({wet})" fill="none" stroke="#c5dea0" stroke-width="2.3">
      <path d="M-67 -6q13 -8 34 -10m-13 25q9 4 25 4m34 -30q13 .2 23 3m17 16q9 -2 14 -5" />
    </g>
  {/if}
{/snippet}

{#snippet setting(t:number, curl:number)}
  {#each pores as s (s.i)}
    {@const born = ease(t,.11+.018*s.i,.19+.018*s.i)}
    {@const open = ease(t,.27+.022*s.i,.40+.024*s.i)}
    {#if born>0}<g transform="translate({s.x} {s.y})" opacity={born}>
      <ellipse rx={1.4+2.35*(1-open)} ry={.85+1.6*(1-open)} fill={open>.7?'#688947':'#abc675'} stroke="#7a9c51" stroke-width=".65" />
      {#if open<1}<path d="M-1.6 -.8q1 -1.3 2.4 -.8" stroke="#d7e5a1" opacity={1-open} stroke-width="1" fill="none" />{/if}
    </g>{/if}
  {/each}
  {#if curl>0}
    <path d="M46 21 Q68 {16-5*curl} 80 {3-7*curl} L86 {-3-6*curl} Q90 9 75 14 Q63 19 46 21Z" fill="#b58d50" stroke="#927239" stroke-width="1.2" opacity={curl} />
    <path d="M66 14l5 -3m4 -2 4 -4" fill="none" stroke="#956f3a" stroke-width="1.6" opacity={curl} />
  {/if}
{/snippet}

{#snippet warmth(t:number, strength:number)}
  <g fill="none" stroke="#cad3bd" stroke-width="1.6" opacity={strength}>
    {#each [-46,-14,32] as dx,i (dx)}
      {@const f=(t*2.8+.31*i)%1}
      <path d="M{146+dx} {99-20*f}q-5 -4 -2 -8t1 -7" opacity={.65*Math.sin(Math.PI*f)} />
    {/each}
  </g>
{/snippet}

<defs>
  <!-- Retain the shared crepe's blisters and its golden toast marks; the high-blue, pale dough becomes spinach green. -->
  <filter id="{id}-spinach" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".8 0 -.95 0 .28   0 .82 0 0 -.015   0 0 .45 0 .005   0 0 0 1 0" /></filter>
</defs>

{#if step===8}
  {@const panIn = ease(p,.71,.985)}
  {@const px = mix(196,146,panIn)}
  {@const py = mix(132,120,panIn)}
  {@const size = mix(.74,1,panIn)}
  {@const jugAway = ease(p,.68,.78)}
  {@const dip = ease(p,.03,.20)}
  {@const scoop = ease(p,.18,.27)}
  {@const travel = ease(p,.27,.46)}
  {@const tip = ease(p,.46,.54)-ease(p,.64,.73)}
  {@const pour = ease(p,.525,.657)}
  {@const exit = ease(p,.675,.79)}
  {@const turn = part(p,.635,.955)}
  {@const spread = ease(turn)}
  {@const tilt = 8.5*Math.sin(turn*2*Math.PI)}
  {@const tiltY = 3.2*Math.sin(turn*Math.PI)}
  {@const lx = mix(56,px-8,travel)-60*exit}
  {@const ly = mix(62+36*dip,73,travel)-33*Math.sin(travel*Math.PI)-19*exit}
  <g transform="translate({px} {py}) scale({size}) translate(-146 -120)">
    {@render burner(146,170,1)}
    <g transform="translate(0 {-tiltY}) rotate({tilt} 146 120) scale(1 {1-.06*Math.sin(turn*2*Math.PI)})">
      {@render pan()}
      {#if pour>0}
        {@const r = Math.sqrt(pour)}
        <g transform="translate({146+14*(1-spread)*Math.sin(turn*2*Math.PI)} {120+5*(1-spread)*Math.sin(turn*Math.PI)}) scale({r*(.35+.65*spread)} {r*(.41+.59*spread)})">{@render pancake(0,1)}</g>
      {/if}
    </g>
  </g>
  {#if jugAway<1}<g transform="translate(58 116) scale(.80)" opacity={1-jugAway}>{@render greenJug(.96-.12*scoop,batterColor)}</g>{/if}
  {#if exit<1}
    <g transform="translate({lx} {ly}) rotate({8*(1-travel)+45*tip}) scale(.78) translate(11 1)" opacity={1-exit}><KitchenLadle full={scoop*(1-pour)} liquid={batterColor} /></g>
  {/if}
  {#if p>.506 && p<.676}
    {@const head = part(p,.506,.528)}
    {@const tail = part(p,.639,.676)}
    {@const a = tip*Math.PI/4}
    <path d="M{lx+10*Math.cos(a)} {ly+10*Math.sin(a)} Q{px+1} {ly+21} {px} {py}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={batterColor} stroke-width="4.7" />
  {/if}
{:else if step===9}
  {@const set = ease(p,.035,.805)}
  {@const curl = ease(p,.52,.79)-.52*ease(p,.89,.985)}
  {@render burner(146,170,1)}{@render pan()}
  <g transform="translate(146 120)">
    {@render pancake(.03+.19*set,1-set)}
    {@render setting(p,curl)}
  </g>
  {@render warmth(p,.9*set)}
{:else if step===10}
  {@const slide = ease(p,.04,.235)}
  {@const lift = ease(p,.21,.38)-ease(p,.50,.65)}
  {@const turn = ease(p,.335,.60)}
  {@const away = ease(p,.63,.79)}
  {@const panY = 120-42*lift}
  {@render burner(146,170,1)}{@render pan()}
  {#if away<1}
    <g transform="translate({mix(249,175,slide)+64*away} {panY+6-18*(1-slide)-26*away}) rotate({-11+16*lift}) scale(.85)" opacity={slide*(1-away)}>{@render spatula()}</g>
  {/if}
  <g transform="translate(146 {panY}) rotate({-7*Math.sin(Math.PI*turn)}) scale(1 {Math.cos(Math.PI*turn)})">
    {@render pancake(turn<.5?.22:.78)}
    {#if turn<.5}{@render setting(1,.48)}{/if}
  </g>
  {@render warmth(p,.35+.65*ease(p,.60,.84))}
{:else if step===11}
  {@const frame = ease(p,0,.19)}
  {@const serve = ease(p,.77,.97)}
  {@const px = mix(146,75,frame)}
  {@const py = mix(120,115,frame)}
  {@const size = mix(1,.66,frame)}
  {@const plateX = mix(234,160,serve)}
  {@const plateScale = .79+.29*serve}
  {@const transfer = ease(p,.31,.61)}
  {@const covered = 1-ease(p,.15,.32)+ease(p,.64,.82)}
  {@const cx = mix(px,plateX,transfer)}
  {@const cy = mix(py,146-15*plateScale,transfer)-30*Math.sin(Math.PI*transfer)}
  {@const support = ease(p,.15,.30)-ease(p,.605,.72)}
  {#if serve<1}<g transform="translate({px} {py}) scale({size}) translate(-146 -120)" opacity={1-serve}>{@render burner(146,170,1)}{@render pan()}</g>{/if}
  <g transform="translate({plateX} 146) scale({plateScale})" opacity={frame}>
    {@render plate()}
    {#each [0,1,2,3] as i (i)}
      <g transform="translate({i%2?1.7:-1.7} {-3-i*3}) scale(.87 .63)">{@render pancake(.79-i*.05)}</g>
    {/each}
  </g>
  {#if support>0}<g transform="translate({cx+24+11*(1-support)} {cy+5-16*(1-support)}) rotate(-10) scale(.71)" opacity={support}>{@render spatula()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({mix(size,.87*plateScale,transfer)} {-mix(size,.63*plateScale,transfer)})">{@render pancake(.78)}</g>
  <g transform="translate({plateX-9*(1-covered)} {146-22*plateScale-74*(1-covered)}) rotate({-8*(1-covered)}) scale({1.22*plateScale} {.69*plateScale})" opacity={frame}>
    {@render cloth()}
  </g>
{/if}
