<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { yolk } from './CarbonaraEggs.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { shavings } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { filling, piece, packed, cheese, eggSurface } from './CabbageAndMincedMeatCasseroleFood.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const eggColor = '#f0bf5b';
  const toast = cheese.filter(s => s.i % 3 === 1);
</script>

{#snippet greased()}
  {@render tin()}
  <ellipse rx="93" ry="31.5" fill="#f8e4ae" opacity=".48" stroke="none" />
  <path d="M-67 -12 Q-42 -19 -15 -19 M21 12 Q50 12 69 5" fill="none" stroke="#fff4cc" stroke-width="1.8" opacity=".65" />
{/snippet}

{#snippet strands()}
  {#each cheese as s (s.i)}
    <g transform="translate({83*s.x} {26*s.y}) rotate({s.angle})">{@render shavings(s.i)}</g>
  {/each}
{/snippet}

{#snippet topped(egg: number, set = 0, browned = 0)}
  {@render greased()}{@render packed()}
  {#if egg > 0}
    <clipPath id="{id}-wetted"><ellipse rx="91" ry="29" /></clipPath>
    <g clip-path="url(#{id}-wetted)">
      <ellipse cx={mix(-82,0,egg)} rx={100*egg} ry={34*Math.sqrt(egg)} fill={eggColor} fill-opacity=".49" stroke="#f5d992" stroke-width="1.8" />
    </g>
  {/if}
  <g opacity={1-set*.88}>{@render strands()}</g>
  {#if set > 0}
    <ellipse rx="91" ry="29" fill={`hsl(${44-10*browned} ${72+4*browned}% ${73-14*browned}%)`} opacity={set*.89} stroke="#bb8d50" stroke-width="1.5" />
    {#each toast as s (s.i)}
      <g transform="translate({82*s.x} {24*s.y}) rotate({s.angle*.44})" opacity={set*(.28+.72*browned)}>
        <path d="M-7 0 q2 -3 5 -2 q2 -3 6 -1 l3 2 q-3 2 -6 1 q-6 3 -8 0Z" fill={s.i%2?'#ac6238':'#c37c3a'} stroke="none" />
        <path d="M-4 -1 q3 -1 5 -1" fill="none" stroke="#f9d888" stroke-width="1" />
      </g>
    {/each}
    <path d="M-68 5 q4 2 9 0 m8 -15 7 -3 m56 29 6 -2 m17 -24 9 -1 m-55 1 4 -2" fill="none" stroke="#81905a" stroke-width="2.1" opacity={set} />
  {/if}
{/snippet}

{#snippet ovenDish(x: number, y: number, size: number, cover: number, set: number, brown: number)}
  <g transform="translate({x} {y}) scale({size})">
    {@render topped(1,set,brown)}
    {#if brown > .75}<g opacity={.8*brown}>{@render steam(1,-26,t)}</g>{/if}
    {#if cover > 0}<g transform="translate({-370*(1-cover)} {3-106*(1-cover)}) rotate({-17*(1-cover)}) scale(1 1.44)">{@render lid()}</g>{/if}
  </g>
{/snippet}

{#if step === 9}
  {@const tilt = .54*ease(t,.02,.20)}
  {@const away = ease(t,.57,.72)}
  {@const spread = ease(t,.57,.92)}
  {@const push = part(t,.49,.98)}
  {@const down = ease(push,0,.13)-ease(push,.85,1)}
  {@const pile = ease(t,.24,.53)}
  <g transform="translate(160 120)">
    {@render greased()}
    <ellipse cx={-19*(1-spread)} rx={pile*mix(35,91,spread)} ry={pile*mix(14,29,spread)} fill="#b5a274" stroke="#99865d" stroke-width={1.2*pile} />
  </g>
  {#if away < 1}<g transform="translate({129-189*away} {70-48*away}) rotate({tilt*180/Math.PI}) scale(.61) translate(-71 0)">{@render bowl()}</g>{/if}
  {#each filling as s (s.kind+s.i)}
    {@const at = .18+.24*(1-s.x)/2 + .02*(s.i%3)}
    {@const slide = ease(t,at-.105,at)}
    {@const fall = part(t,at,at+.13)}
    {@const dx = (54*s.x-71)*(1-slide)*.61}
    {@const dy = 10*s.y*(1-slide)*.61}
    {@const landX = mix(141+28*s.x,160+81*s.x,spread)}
    {@const landY = mix(117+11*s.y,120+24*s.y,spread)}
    <g transform="translate({mix(129+dx*Math.cos(tilt)-dy*Math.sin(tilt),landX,fall)} {mix(70+dx*Math.sin(tilt)+dy*Math.cos(tilt),landY,fall*fall)}) rotate({s.angle*.65+tilt*180/Math.PI*(1-fall)}) scale({mix(.54,.9,fall)})">
      {@render piece(s)}
    </g>
  {/each}
  {#if down > 0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={144+73*Math.sin(push*2.9*Math.PI)*down} y={117+9*Math.sin(push*Math.PI)-42*(1-down)} angle={33+15*Math.sin(push*Math.PI*3)} /></g>{/if}
{:else if step === 11}
  {@const sweep = part(t,.12,.79)}
  {@const retreat = ease(t,.88,.99)}
  {@const lipX = 160 + 82 * mix(-1,1,sweep) + 184*retreat}
  {@const lipY = 78 - 65*retreat}
  {@const angle = .54 * (ease(t,0,.12)-ease(t,.84,.97))}
  <g transform="translate(160 120)">{@render greased()}{@render packed()}</g>
  <g transform="translate({lipX} {lipY}) rotate({angle*180/Math.PI}) scale(.49) translate(-71 0)">{@render bowl()}</g>
  {#each cheese as s (s.i)}
    {@const at = .12+.67*(1+s.x)/2}
    {@const slide = ease(t,at-.09,at)}
    {@const fall = part(t,at,at+.11)}
    {@const dx = (51*Math.cos(s.i*2.4)*Math.abs(s.y)-71)*(1-slide)*.49}
    {@const dy = 10*s.y*(1-slide)*.49}
    {@const startX = fall === 0 ? lipX+dx*Math.cos(angle)-dy*Math.sin(angle) : 160+82*s.x}
    <g transform="translate({mix(startX,160+83*s.x,fall)} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),120+26*s.y,fall*fall)}) rotate({s.angle+angle*180/Math.PI*(1-fall)}) scale({mix(.49,1,fall)})">
      {@render shavings(s.i)}
    </g>
  {/each}
{:else if step === 12}
  {@const mixed = ease(t,.21,.85)}
  {@const lap = 8*Math.PI*t}
  <g transform="translate(160 122)">
    {@render bowl()}{@render eggSurface(1,mixed)}
    {#each [-33,0,33] as x,i (x)}
      {@render yolk(x*(1-.35*mixed) + mixed*6*Math.sin(lap+i), i===1?-4:1, 1.24*(1-mixed))}
    {/each}
    {#if mixed > 0 && mixed < 1}<path d="M-39 0 Q-16 -12 12 -6 Q44 1 24 6 Q1 11 -14 5" transform="translate({5*Math.sin(lap)} 0)" stroke="#ffe49b" stroke-width="2.6" fill="none" opacity={Math.sin(Math.PI*mixed)} />{/if}
  </g>
  {@render beat(160,121,t)}
{:else if step === 13}
  {@const wet = part(t,.235,.83)}
  {@const drained = part(t,.18,.775)}
  {@const x = mix(78,242,wet)}
  {@const retreat = ease(t,.84,.99)}
  {@const tip = ease(t,.03,.18)-ease(t,.78,.94)}
  <g transform="translate(160 120)">{@render topped(wet)}</g>
  {@render stream(`M${x} 74 Q${x+6} 86 ${x} 120`,.18,.83,t,eggColor,5)}
  <g transform="translate({x+18*(1-tip)-220*retreat} {74-140*retreat}) rotate({35*tip}) scale(.58) translate(-71 0)">
    {@render bowl()}
    <g transform="translate({57*drained} 0)">{@render eggSurface(1-drained)}</g>
  </g>
{:else if step === 14}
  {@const cover = ease(t,0,.25)}
  {@const approach = ease(t,.26,.45)}
  {@const inside = ease(t,.46,.66)}
  {@const closed = ease(t,.67,.78)}
  {@const ovenX = 342*(1-approach)}
  <g transform="translate({ovenX} 0)">
    <KitchenOven door={1-closed} heat={1} setting="200°C" timing="20–30 min">
      {@render ovenDish(160-ovenX,120+24*approach-44*inside,1-.23*approach-.21*inside,cover,ease(t,.79,.98),0)}
    </KitchenOven>
  </g>
{:else if step === 15}
  {@const open = ease(t,.025,.115)-ease(t,.49,.57)+ease(t,.81,.88)}
  {@const front = ease(t,.12,.21)-ease(t,.39,.48)+ease(t,.89,.98)}
  {@const cover = 1-ease(t,.22,.38)}
  {@const browned = ease(t,.57,.80)}
  {@const display = t > .88 ? 'Total 30–40m' : '10 min'}
  <KitchenOven door={open} heat={1} setting="200°C" timing={display}>
    {@render ovenDish(160,100+45*front,.56+.24*front,cover,1,browned)}
  </KitchenOven>
{/if}
