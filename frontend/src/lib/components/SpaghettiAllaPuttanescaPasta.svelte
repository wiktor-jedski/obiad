<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, spaghetti, stream } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { nest, parsley, sauce } from './SpaghettiAllaPuttanescaFood.svelte';
  import { bowl, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const coat = $derived(step===13 ? ease(p,.60,.845) : 1);
</script>

{#snippet boil()}
  {@const lower = ease(p,.07,.35)}
  {@const soften = ease(p,.29,.88)}
  <g transform="translate(160 115) scale(1.34 1.15) translate(-160 -112)">
    {@render burner(160,168,.89)}<SoupVessel fill="#a1c6c6" />
    <g transform="translate(160 {88+24*lower}) scale(.85)">{@render spaghetti(soften)}</g>
    <g transform="translate(160 112)">{@render ripples(p,.96)}</g>
    <g transform="translate(187 97)">{@render steam(p,.82)}</g>
  </g>
{/snippet}

{#snippet sink()}
  <ellipse cx="164" cy="172" rx="85" ry="13" fill="#93aeac" stroke="#628784" stroke-width="2" />
  <ellipse cx="162" cy="172" rx="16" ry="4.6" fill="#7d9595" stroke="#c5d2c4" stroke-width="1.3" />
{/snippet}

{#snippet drain()}
  {@const tilt = ease(p,.035,.23)-ease(p,.68,.86)}
  {@const empty = ease(p,.22,.62)}
  {@const leave = ease(p,.65,.95)}
  {@const turn = 40*tilt*Math.PI/180}
  {@const x = 81-7*leave}
  {@const y = 61-7*leave}
  {@const lipX = x+49*Math.cos(turn)}
  {@const lipY = y+49*Math.sin(turn)}
  {@const slide = ease(p,.12,.32)}
  {@const drop = ease(p,.30,.62)}
  {@render sink()}
  {#if leave<1}
    <g transform="translate({x} {y}) rotate({40*tilt}) scale(.76) translate(-160 -112)" opacity={1-leave}>
      <SoupVessel fill="#90776b" />
      {#if empty<1}
        <clipPath id={id+'-pot'}><ellipse cx="160" cy="112" rx="60.6" ry="15" /></clipPath>
        <rect x={99+123*empty} y="96" width="124" height="33" fill="#adcccc" stroke="none" clip-path={'url(#'+id+'-pot)'} />
      {/if}
    </g>
  {/if}
  {@render stream(`M${lipX} ${lipY}Q${lipX+13} ${lipY+6} 154 110`,.19,.67,p,'#a4ced0',7)}
  {#each [-27,-14,0,13,26] as dx,i (dx)}
    {@render stream(`M${164+dx} ${143-Math.abs(dx)*.14}q0 11 ${dx*.09} 28`,.27+.024*i,.83-.021*i,p,'#9cc8c9',2.2)}
  {/each}
  <g transform="translate(164 110) scale(.98)">{@render sieve()}</g>
  <g transform="translate({mix(x+39*slide*Math.cos(turn),164,drop)} {mix(y+39*slide*Math.sin(turn),109,drop*drop)}) rotate({40*tilt*(1-drop)}) scale({mix(.71,.95,drop)} {.8+Math.sin(drop*Math.PI)*.74})">{@render spaghetti()}</g>
{/snippet}

{#snippet servingBowl(x: number,y: number,s = 1)}
  <g transform="translate({x} {y}) scale({1.34*s} {1.06*s})">{@render bowl()}</g>
{/snippet}

{#snippet layer(x: number, y: number, s: number, angle = 0, stretch = 1)}
  <g transform="translate({x} {y}) rotate({angle}) scale({s} {s*stretch})"><use href={'#'+id+'-nest'} /></g>
{/snippet}

{#snippet coatNoodles()}
  {@const move = ease(p,.012,.19)}
  {@const tip = ease(p,.16,.28)-ease(p,.36,.48)}
  {@const fall = ease(p,.26,.40)}
  {@const clear = ease(p,.38,.53)}
  {@const sx = 164-61*move-9*clear}
  {@const sy = 110-53*move-7*clear}
  {@const slide = ease(p,.16,.26)}
  {@const a = tip*.71}
  {@const x = mix(sx+39*slide*Math.cos(a),164,fall)}
  {@const y = mix(sy+39*slide*Math.sin(a)-1,124,fall*fall)}
  {@const panIn = ease(p,.40,.55)-ease(p,.82,.95)}
  {@const pour = ease(p,.545,.79)}
  {@const panAngle = ease(p,.47,.545)-ease(p,.80,.91)}
  {#if move>0}<g opacity={move}>{@render servingBowl(183-19*move,129)}</g>{/if}
  {#if clear<1}<g transform="translate({sx} {sy}) rotate({tip*41}) scale(.98)" opacity={1-clear}>{@render sieve()}</g>{/if}
  {@render layer(x,y,mix(.95,1.22,fall),41*tip*(1-fall),.87+.28*fall+.61*Math.sin(Math.PI*fall))}
  {#if fall>0}<g opacity={fall}>{@render layer(x-3*fall,y-6*fall,.87*fall)}</g>{/if}
  {#if coat>0 && coat<1}
    <ellipse cx="148" cy="119" rx={6*Math.sin(coat*Math.PI)} ry={2.2*Math.sin(coat*Math.PI)} fill="#d26949" stroke="none" />
  {/if}
  {@render stream('M149 82Q143 100 148 119',.545,.845,p,'#b44b35',7.4)}
  {#if panIn>0}
    <g transform="translate({149+23*(1-panIn)} {82-6*(1-panIn)}) rotate({-27*panAngle}) scale(.49) translate(-43 -120)" opacity={panIn}>
      <Skillet />
      {#if pour<1}<g transform="translate({146-15*panAngle-87*pour} 120) scale({1-pour} {Math.sqrt(1-pour)})">{@render sauce(1)}</g>{/if}
    </g>
  {/if}
  <g transform="translate(201 104)" opacity={fall}>{@render steam(p,.78)}</g>
{/snippet}

{#snippet parsleyBit(i: number, x: number, y: number, mixed = 0, scale = 1)}
  <g transform="translate({x} {y}) rotate({parsley[i].angle+25*mixed}) scale({.59*scale})" opacity={1-.41*(i%3===0?mixed:0)}>{@render garnish(1)}</g>
{/snippet}

{#snippet sprinkle()}
  {@const tip = ease(p,.035,.23)-ease(p,.79,.92)}
  {@const leave = ease(p,.80,.99)}
  {@const a = 34*tip*Math.PI/180}
  {@render servingBowl(164,129)}
  {@render layer(164,124,1.22,0,1.15)}{@render layer(161,118,.87)}
  <g transform="translate(205 106)">{@render steam(p,.73)}</g>
  {#if leave<1}<g transform="translate({155-171*leave} {61-33*leave}) rotate({34*tip}) scale(.55 .68) translate(-65 0)">{@render plate()}</g>{/if}
  {#each parsley as s (s.i)}
    {@const release = .24+.42*s.i/(parsley.length-1)}
    {@const slide = 1-ease(p,release-.17,release)}
    {@const fall = ease(p,release,release+.17)}
    {@const lx = (-35+24*s.x)*slide}
    {@const ly = 6*s.y*slide}
    {@render parsleyBit(s.i,mix(155+lx*Math.cos(a)-ly*Math.sin(a),163+54*s.x,fall),mix(61+lx*Math.sin(a)+ly*Math.cos(a),119+11*s.y,fall*fall))}
  {/each}
{/snippet}

{#snippet tossAndServe()}
  {@const toss = part(p,.095,.46)}
  {@const lift = Math.sin(toss*2*Math.PI)**2}
  {@const mixed = ease(p,.18,.46)}
  {@const arrange = ease(p,.43,.63)}
  {@const take = ease(p,.62,.86)}
  {@const bowX = 164-79*arrange}
  {@const bowY = 129-3*arrange}
  {@const size = 1-.22*arrange}
  {@const plateX = 237-8*arrange}
  {@const topX = mix(bowX-3*size+14*Math.sin(toss*2*Math.PI),plateX,take)}
  {@const topY = mix(bowY-11*size-23*lift,146,take)-43*Math.sin(take*Math.PI)}
  {@const topSize = mix(.87*size,1.04,take)}
  {@const lean = 14*Math.sin(toss*2*Math.PI)+7*Math.sin(take*Math.PI)}
  {@const reach = ease(p,.01,.095)-ease(p,.88,.99)}
  {#if arrange>0}<g transform="translate({plateX} 148) scale(1.12 1.18)" opacity={arrange}>{@render plate()}</g>{/if}
  {@render servingBowl(bowX,bowY,size)}
  {@render layer(bowX,bowY-5*size,1.22*size,0,1.15)}
  {#each parsley as s (s.i)}
    {#if s.i%2===0}{@render parsleyBit(s.i,bowX+(-1+s.x*(54+3*mixed))*size,bowY+(-10+s.y*(11+2*mixed)+3*mixed)*size,mixed,size)}{/if}
  {/each}
  {@render layer(topX,topY,topSize,lean,1+.32*lift+.37*Math.sin(take*Math.PI))}
  {#each parsley as s (s.i)}
    {#if s.i%2===1}{@render parsleyBit(s.i,topX+(2+s.x*(54-11*mixed))*topSize/.87,topY+(1+s.y*11)*topSize/.87,mixed,topSize/.87)}{/if}
  {/each}
  {#if reach>0}
    <g transform="translate({topX+46*(1-reach)} {topY-2-75*(1-reach)}) rotate({lean-8}) scale(.91)" opacity={Math.min(1,reach*4)}>{@render tongs(1-reach+.66*ease(p,.845,.885))}</g>
  {/if}
  <g transform="translate({bowX+36*size} {bowY-25*size})">{@render steam(p,.72)}</g>
  {#if take>0}<g transform="translate({topX+7} {topY-14})">{@render steam(p,.85*take)}</g>{/if}
{/snippet}

{#if step>=13}
  <defs>
    <filter id={id+'-tomato'} color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".92 0 0 0 .025  0 .64 0 0 .015  0 0 .46 0 .013  0 0 0 1 0" /></filter>
    <g id={id+'-nest'}>{@render nest(id,coat)}</g>
  </defs>
{/if}
{#if step===10}{@render boil()}
{:else if step===12}{@render drain()}
{:else if step===13}{@render coatNoodles()}
{:else if step===14}{@render sprinkle()}
{:else if step===15}{@render tossAndServe()}{/if}
