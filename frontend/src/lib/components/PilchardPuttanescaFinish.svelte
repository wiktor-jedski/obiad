<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { shavings } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { part, ease, mix, spoon, sieve } from './ZucchiniKitchen.svelte';
  import { boilingPot, reservedBowl, water, tomato, fishDefs, fishInPan, olivesInPan, noodleDefs, serving } from './PilchardPuttanescaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const shaves = sites(9);
  const portions = [[121,116,.83],[166,123,.85]];
  const plates = [[80,146],[237,151]];
</script>

{#snippet reserveWater()}
  {@const t = part(p,.03,.87)*3}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const inWater = ease(f,.015,.19)}
  {@const fill = ease(f,.15,.22)}
  {@const lift = ease(f,.23,.55)}
  {@const empty = ease(f,.59,.78)}
  {@const reset = k<2 ? ease(f,.80,1) : 0}
  {@const slide = ease(p,.88,.98)}
  {@const x = mix(145,mix(146,233,lift),inWater)-88*reset}
  {@const y = mix(69,mix(110,95,lift)-29*Math.sin(Math.PI*lift),inWater)-26*reset}
  {@const tilt = 42*(ease(f,.55,.65)-ease(f,.78,.85))}
  <g transform="translate(100 111) scale(1.02) translate(-160 -112)">{@render boilingPot(p)}</g>
  <g transform="translate({238+28*slide} 145) scale(1.26)">{@render reservedBowl((k+ease(f,.63,.79))/3)}</g>
  {@render stream('M242 99 Q244 115 239 144',.585,.796,f,water,3.8)}
  {#if slide<1}
    <g transform="translate({x+32*slide} {y-46*slide}) rotate({tilt}) scale(.92)" opacity={1-slide}>
      {@render spoon()}
      {#if fill>0 && empty<1}<ellipse rx={12*Math.sqrt(fill*(1-empty))} ry={5.3*Math.sqrt(fill*(1-empty))} transform="rotate(-21)" fill={water} stroke="#f3efd6" stroke-width="1" />{/if}
    </g>
  {/if}
{/snippet}

{#snippet tossPasta()}
  {@const tip = ease(p,.04,.16)-ease(p,.31,.40)}
  {@const sieveAway = ease(p,.33,.45)}
  {@const shift = ease(p,.105,.23)}
  {@const fall = ease(p,.2,.365)}
  {@const waterTip = ease(p,.36,.46)-ease(p,.62,.7)}
  {@const pour = ease(p,.455,.605)}
  {@const bowlAway = ease(p,.65,.76)}
  {@const toss = part(p,.66,.97)}
  {@const hop = Math.sin(toss*2*Math.PI)**2}
  {@const pull = Math.sin(toss*4*Math.PI)}
  {@const coat = ease(p,.67,.95)}
  {@const turn = -6.5*pull}
  {@render fishDefs(id)}{@render noodleDefs(id)}
  {@render burner(146,169,.7)}
  <g transform="translate({-8*pull} {-7*hop}) rotate({turn} 146 120)">
    <Skillet metalHandle />
    <g transform="translate(146 120) scale({1-.23*coat} {1-.30*coat}) translate(-146 -120)">{@render tomato(1)}</g>
    {#if coat<1}<g opacity={1-coat}>{@render fishInPan(id,6,toss)}{@render olivesInPan(1,toss)}</g>{/if}
    {#if pour>0 && coat<1}
      <ellipse cx={190-9*pour} cy="120" rx={28*pour} ry={5*pour} fill={water} opacity={.75*(1-coat)} stroke="none" />
      <ellipse cx="190" cy="119" rx={2+11*pour} ry={1+3*pour} stroke="#f2dfb6" opacity={(1-coat)*.7} stroke-width="1.3" fill="none" />
    {/if}
    {#if sieveAway<1}
      <g transform="translate({116-126*sieveAway} {70-36*sieveAway}) rotate({37*tip}) scale(.65) translate(-60 0)" opacity={1-sieveAway}>{@render sieve()}</g>
    {/if}
    {#each portions as pos,i (pos)}
      {@const a = tip*37*Math.PI/180}
      {@const sx = 116+(-40+(i?10:-10))*(1-shift)*Math.cos(a)}
      {@const sy = 69+(-40+(i?10:-10))*(1-shift)*Math.sin(a)}
      <g transform="translate({mix(sx,pos[0],fall)+6*pull} {mix(sy,pos[1],fall*fall)-(i?25:17)*hop}) rotate({37*tip*(1-fall)+7*pull}) scale({mix(.49,pos[2],fall)} {mix(.70,pos[2],fall)+.43*Math.sin(fall*Math.PI)+.27*hop})">
        {@render serving(id,coat,coat)}
      </g>
    {/each}
  </g>
  {@render stream('M204 67 Q199 88 190 120',.45,.64,p,water,5)}
  {#if bowlAway<1}<g transform="translate({204+99*bowlAway} {67-32*bowlAway}) rotate({-49*waterTip}) translate(24 0)" opacity={1-bowlAway}>{@render reservedBowl(1-pour)}</g>{/if}
  <g transform="translate(163 92)">{@render steam(p,.67)}</g>
{/snippet}

{#snippet platePasta()}
  {@const arrange = ease(p,.01,.14)}
  {@const away = ease(p,.65,.745)}
  {@const size = 1-.34*arrange}
  {@const panX = 146-24*arrange}
  {@const panY = 120-44*arrange-120*away}
  {@const cheeseIn = ease(p,.655,.73)}
  {@const cheeseMove = ease(p,.825,.873)}
  {@const cheeseOut = ease(p,.963,1)}
  {@const sx = mix(81,233,cheeseMove)}
  {@const sy = 85-65*(1-cheeseIn)-38*cheeseOut}
  {@const angle = 29*(ease(p,.716,.757)-ease(p,.813,.84)+ease(p,.86,.89)-ease(p,.955,.985))}
  {@const served = (ease(p,.195,.35)+ease(p,.445,.60))/2}
  {@render noodleDefs(id)}
  <g transform="translate({panX} {panY}) scale({size}) translate(-146 -120)">
    <Skillet metalHandle />
    <g transform="translate({146+20*(ease(p,.195,.35)-ease(p,.445,.60))} 120) scale({.77-.54*served} {.70-.52*served}) translate(-146 -120)" opacity={1-.76*served}>{@render tomato(1)}</g>
  </g>
  {#each plates as loc,i (loc)}
    <g transform="translate({loc[0]+(i?90:-90)*(1-arrange)} {loc[1]+50*(1-arrange)}) scale(1.11 1.44)" opacity={arrange}>{@render plate()}</g>
  {/each}
  {#each portions as pos,i (pos)}
    {@const start = .15+.25*i}
    {@const take = ease(p,start+.045,start+.20)}
    {@const inPanX = panX+(pos[0]-146)*size}
    {@const inPanY = panY+(pos[1]-120)*size}
    {@const ts = mix(pos[2]*size,1.02,take)}
    {@const x = mix(inPanX,plates[i][0],take)}
    {@const y = mix(inPanY,plates[i][1]-3,take)-39*Math.sin(Math.PI*take)}
    <g transform="translate({x} {y}) rotate({(i?7:-9)*Math.sin(Math.PI*take)}) scale({ts} {ts+.49*Math.sin(Math.PI*take)})">{@render serving(id,1,1)}</g>
    {#if p>=start && p<start+.25}
      {@const grip = ease(p,start,start+.045)}
      {@const release = ease(p,start+.20,start+.25)}
      <g transform="translate({x+12*(1-grip)+14*release} {y-34*(1-grip)-33*release}) scale(.85)" opacity={grip-release}>{@render tongs(1-grip+release)}</g>
    {/if}
  {/each}
  {#if cheeseIn>0}
    {#if cheeseOut<1}<g transform="translate({sx} {sy}) rotate({angle}) translate(-28 0) scale(.42 .6)" opacity={cheeseIn-cheeseOut}>{@render plate()}</g>{/if}
    {#each plates as dish,i (dish)}
      {#each shaves as s (s.i)}
        {@const at = (i?.884:.743)+s.i*.0043}
        {@const slide = ease(p,at-.029,at)}
        {@const fall = part(p,at,at+.049)}
        {@const a = angle*Math.PI/180}
        {@const dx = (-28+12*s.x+(i?5:-5))*(1-slide)}
        {@const dy = 4*s.y*(1-slide)}
        <g transform="translate({mix(sx+dx*Math.cos(a)-dy*Math.sin(a),dish[0]+42*s.x,fall)} {mix(sy+dx*Math.sin(a)+dy*Math.cos(a),dish[1]-4+9*s.y,fall*fall)}) rotate({s.angle+32*Math.sin(Math.PI*fall)}) scale({.78+.22*fall} {1.15+.16*fall})" opacity={cheeseIn}>{@render shavings(s.i)}</g>
      {/each}
    {/each}
  {/if}
{/snippet}

{#if step===12}{@render reserveWater()}{:else if step===14}{@render tossPasta()}{:else if step===15}{@render platePasta()}{/if}
