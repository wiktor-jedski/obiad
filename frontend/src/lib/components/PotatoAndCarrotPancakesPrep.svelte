<svelte:options namespace="svg" />

<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import PorkGyozaPrep from './PorkGyozaPrep.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { root, roots, ribbon, ribbons } from './PotatoAndCarrotPancakesFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id = $props.id();
  const queue = [[37,100],[81,108],[47,129],[66,151],[67,173]];
  const clock = $derived(part(t,.025,.94) * roots.length);
  const current = $derived(Math.min(roots.length - 1, Math.floor(clock)));
  const local = $derived(clock - current);
  const next = $derived(Math.min(roots.length - 1, current + 1));
  const change = $derived(ease(local,.78,1));
</script>

{#snippet drops()}
  <path d="M-12 -7 q-4 5 -2 6 q5 2 2 -6Z M9 -4 q-4 5 -2 6 q4 1 2 -6Z M0 4 q-3 4 -.6 5 q3 .3 .6 -5Z" fill="#b7e5ef" stroke="#5d979f" stroke-width="1" />
{/snippet}

{#snippet peel()}
  {@render board()}
  {#each roots as r,i (r)}
    {@const passes = 2*part(clock-i,.04,.84)}
    {@const h = i < 3 ? 25 : 14}
    <g transform="translate({r.x} {r.y}) rotate({r.a}) scale({r.size})">
      {@render root(i)}
      {#each [0,1] as lane (lane)}
        {@const sweep = ease(passes-lane,.07,.72)}
        {@const drop = ease(passes-lane,.70,.99)}
        {@const edge = mix(r.half+1,-r.half-1,sweep)}
        {@const cy = (lane ? 1 : -1)*h*.38}
        {#if sweep < 1}
          <clipPath id="{id}-skin-{i}-{lane}"><rect x={-r.half-2} y={lane ? 0 : -h} width={edge+r.half+2} height={h} /></clipPath>
          <g clip-path="url(#{id}-skin-{i}-{lane})">{@render root(i,true)}</g>
        {/if}
        {#if sweep > 0}
          <g transform="translate({edge+9*drop} {mix(cy,h+4+lane*5,drop)}) scale({sweep} {Math.sqrt(sweep)})">
            <path d="M0 0 q8 -1 13 3 t13 1 q3 -4 9 -3 q4 0 7 3" fill="none" stroke={i < 3 ? '#aa784b' : '#c16d32'} stroke-width="4.2" />
            <path d="M2 0 q6 -.5 11 2.8 t12.5 1" fill="none" stroke={i < 3 ? '#ddc18d' : '#eba45b'} stroke-width="1.5" />
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t < .96}
    {@const r = roots[current]}
    {@const passes = 2*part(local,.04,.84)}
    {@const lane = Math.min(1,Math.floor(passes))}
    {@const phase = passes-lane}
    {@const sweep = ease(phase,.07,.72)}
    {@const lift = ease(phase,.74,1)}
    {@const carry = ease(local,.84,1)}
    {@const h = current < 3 ? 25 : 14}
    {@const x = mix(r.half,-r.half,sweep) + (lane ? 0 : 2*r.half*lift)}
    {@const y = (lane ? 1 : -1)*h*.38 - 9*Math.sin(Math.PI*lift)}
    <g transform="translate({mix(r.x,roots[next].x,carry)} {mix(r.y,roots[next].y,carry)-17*Math.sin(Math.PI*carry)}) rotate({mix(r.a,roots[next].a,carry)}) scale({mix(r.size,roots[next].size,carry)})">
      <g transform="translate({mix(x,roots[next].half,carry)} {mix(y,-8,carry)}) rotate(76) scale(1.4)" opacity={1-ease(t,.925,.96)}>{@render peeler()}</g>
    </g>
  {/if}
{/snippet}

{#snippet greens()}
  <linearGradient id="{id}-stalk" x1="0" x2="1" y1="0" y2="0" gradientUnits="objectBoundingBox"><stop stop-color="#54854a"/><stop offset=".47" stop-color="#87aa60"/><stop offset=".81" stop-color="#c6d99b"/><stop offset="1" stop-color="#f3ebc8"/></linearGradient>
  {#each [-9,0,9] as offset,i (offset)}
    <g transform="translate({i*1.6} {offset}) rotate({i*2-2} 155 122)">
      <path d="M81 111 Q118 112 155 118 Q177 123 198 122 Q217 117 225 123 Q230 131 218 131 Q207 132 195 127 Q169 125 153 123 Q118 118 81 115Z" fill="url(#{id}-stalk)" stroke="#668454" stroke-width="1.4" />
      <path d="M85 114 Q119 109 141 116 L163 121 Q148 120 138 119 Q119 115 85 115Z" fill="#81a75e" stroke="#648c51" stroke-width="1" />
      <path d="M202 125 q12 -3 17 -1" fill="none" stroke="#f7f1cf" stroke-width="1.2" />
    </g>
  {/each}
{/snippet}

{#snippet rinseDry(green: boolean, rinse: boolean)}
  {@const slide = mix(roots[current].x,roots[next].x,change)}
  {@const line = mix(roots[current].y,roots[next].y,change)}
  {@const dx = green ? mix(83,224,ease(t,.08,.83)) : slide}
  {@const dy = green ? 119 : 117+(line-121)*.47}
  {#if rinse}
    <ellipse cx="154" cy="178" rx="103" ry="8" fill="#d5ded2" stroke="none" />
    <g transform="translate(150 118) scale(1.86 1.48)">{@render sieve()}</g>
  {:else}{@render board()}{/if}
  {#if green}
    {@render greens()}
    {#each [91,114,139,164,188,213] as x,i (x)}
      {@const wet = rinse ? ease(dx,x-13,x+3)*ease(t,0,.13) : 1-ease(t,i<3 ? .23 : .61,i<3 ? .33 : .71)}
      <g transform="translate({x} {115+(i%3)*6}) scale(.7)" opacity={wet}>{@render drops()}</g>
    {/each}
  {:else}
    {#each roots as r,i (r)}
      {@const wet = rinse ? ease(clock-i,.1,.56) : 1-ease(clock-i,.32,.49)}
      <g transform="translate({r.x} {rinse ? 117+(r.y-121)*.47 : r.y}) rotate({r.a}) scale({r.size*(rinse ? .87 : 1)})">
        {@render root(i)}<g opacity={wet}>{@render drops()}</g>
      </g>
    {/each}
  {/if}
  {#if rinse}
    {@const water = ease(t,.015,.11)-ease(t,.86,.96)}
    <path d="M31 34 C43 11 {dx-58} 17 {dx-35} 35" fill="none" stroke="#718584" stroke-width="5" />
    <circle cx="31" cy="34" r="5" fill="#a8b9b8" />
    {@render shower(dx+4,42,dy-46,water)}
    {#each [-38,-7,26] as o,i (o)}
      {@const fall = (t*7+.3*i)%1}
      <path d="M0 0 q-4 6 -1 7 q4 1 1 -7Z" transform="translate({151+o} {168+15*fall}) scale(.7)" fill="#a4d8df" stroke="none" opacity={water*Math.sin(fall*Math.PI)} />
    {/each}
  {:else}
    {@const segment = Math.min(1,Math.floor(t*2))}
    {@const f = green ? 2*t-segment : local}
    {@const touch = ease(f,.02,.31)-ease(f,.63,.87)}
    {@const x = green ? mix(118,193,segment || ease(f,.74,1)) : slide}
    {@const y = green ? 123 : line}
    <g transform="translate({x+29*ease(t,.93,1)} {y-34+34*touch-22*ease(t,.94,1)}) rotate({green ? 3 : roots[current].a}) scale({green ? .79 : .65} {.84-.20*touch})" opacity={1-ease(t,.94,1)}>{@render towel(ease(t,.05,.86)*.85)}</g>
  {/if}
{/snippet}

{#snippet grate()}
  {@const work = part(local,.19,.91)*2}
  {@const pass = Math.min(1,Math.floor(work))}
  {@const cycle = work-pass}
  {@const grind = ease(cycle,.02,.7)}
  {@const slide = grind*(1-ease(cycle,.7,1))}
  {@const approach = ease(local,.015,.19)}
  {@const r = roots[current]}
  {@const end = mix(r.half,-r.half,(pass+grind)/2)}
  <g transform="translate(0 {-13*ease(t,.94,1)})" opacity={1-ease(t,.94,1)}><BoxGrater /></g>
  {#each roots as veg,i (veg)}
    {#if i>current}<g transform="translate({queue[i][0]} {queue[i][1]}) scale(.66)">{@render root(i)}</g>{/if}
  {/each}
  {#if end > -r.half}
    <clipPath id="{id}-grating"><rect x={-r.half-1} y="-30" width={end+r.half+1} height="60" /></clipPath>
    <g transform="translate({mix(queue[current][0],172-14*slide-.66*end,approach)} {mix(queue[current][1],62+55*slide,approach)}) scale(.66)"><g clip-path="url(#{id}-grating)">{@render root(current)}</g></g>
  {/if}
  <g transform="translate(177 145) scale(1.15 .91)">{@render bowl()}</g>
  {#each ribbons as s (s.i)}
    {@const when = s.source+.19+.36*(Math.floor(s.pass*2)+.08+.55*((s.pass*2)%1))}
    {@const f = part(clock,when,when+.18)}
    {#if f>0}<g transform="translate({mix(162+s.i%4*3,177+66*s.x,f)} {mix(115+s.i%5,142+11*s.y-7*(1-s.x*s.x),f*f)}) rotate({mix(72,s.angle,f)})"><g transform="scale(.86)">{@render ribbon(s.i)}</g></g>{/if}
  {/each}
{/snippet}

{#if step===1}{@render peel()}
{:else if step===2 || step===5}<g transform="translate(12 17) scale(.82)">{@render rinseDry(step===5,true)}</g>
{:else if step===3 || step===6}{@render rinseDry(step===6,false)}
{:else if step===4}{@render grate()}
{:else if step===7}<PorkGyozaPrep step={1} progress={t} />{/if}
