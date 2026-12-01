<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { beef, broth, bulb, chunk, shreds, seasoning } from './SeswaaFood.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const strikes = [0,1,2,3,4,9,8,7,6,5];
  const portions = [[178,144],[213,142],[195,149]];
  const broccoli = [[206,118,-19,.72],[229,122,28,.66],[212,127,11,.70]];
</script>

{#snippet pound()}
  {@const t = part(p,.03,.94)*strikes.length}
  {@const k = Math.min(strikes.length-1,Math.floor(t))}
  {@const f = t-k}
  {@const here = beef[strikes[k]]}
  {@const to = beef[strikes[Math.min(9,k+1)]]}
  {@const down = ease(f,.05,.47)-ease(f,.55,.81)}
  {@const travel = ease(f,.63,.95)}
  {@const mashed = ease(t,2.44,2.91)}
  {@render burner(160,178,.12)}{@render broth(.12*(1-.83*part(t/10)),1)}
  {#each strikes as index,n (index)}
    {@const xy = beef[index]}
    {@const split = ease(t-n,.44,.77)}
    <g transform="translate({xy[0]} {xy[1]+.36})">
      {#if split<1}<g opacity={1-split} transform="scale({1+.09*split} {1-.38*split})">{@render chunk(index,1,.12,1)}</g>{/if}
      {#if split>0}<g opacity={Math.min(1,split*2.7)}>{@render shreds(index,split,0)}</g>{/if}
    </g>
  {/each}
  {#if mashed<1}<g transform="translate(150 90.5) scale({.89+.19*mashed} {.89-.48*mashed})" opacity={1-mashed}>{@render bulb(1,.12)}</g>{/if}
  <WoodenSpoon x={mix(here[0],to[0],travel)} y={mix(here[1],to[1],travel)-23*(1-down)-8*ease(p,.94,1)} angle={46+6*down-4*travel+12*ease(p,.94,1)} />
{/snippet}

{#snippet looseBeef(crust: number, heat: number, turn = 0, skip = -1, tasted = 0)}
  {@render broth(.02,1)}
  {#each beef as xy,i (xy)}
    {#if i!==skip}
      {@const wave = turn>0 ? Math.sin(Math.PI*turn)*Math.cos(2*Math.PI*turn+(i%5)*.8) : 0}
      <g transform="translate({xy[0]+7*wave} {xy[1]-3*Math.abs(wave)}) rotate({wave*9}) scale({i===7 ? 1-.37*tasted : 1})">
        {@render shreds(i,1,crust)}
      </g>
    {/if}
  {/each}
  <g transform="translate(159 82)">{@render steam(p,heat)}</g>
{/snippet}

{#snippet brownEdges()}
  {@const warm = ease(p,.02,.28)}
  {@const crisp = ease(p,.25,.93)}
  {@const turn = part(p,.16,.79)}
  {@const dip = ease(p,.06,.22)-ease(p,.79,.96)}
  {@render burner(160,178,.12+.71*warm)}{@render looseBeef(crisp,.16+.49*warm,turn)}
  <g opacity={1-ease(p,.88,1)}><WoodenSpoon x={166+55*Math.sin(turn*2*Math.PI)} y={96+9*Math.cos(turn*2*Math.PI)-29*(1-dip)} angle={34+16*Math.sin(turn*2*Math.PI)} /></g>
{/snippet}

{#snippet taste()}
  {@const dip = ease(p,.03,.18)}
  {@const lift = ease(p,.19,.41)}
  {@const clear = ease(p,.38,.49)}
  {@const x = 165-4*dip-44*lift-30*clear}
  {@const y = 70+35*dip-52*lift-11*clear}
  {@render burner(160,178,.17)}{@render looseBeef(1,.22,0,-1,lift)}
  {#if clear<1}
    <g transform="translate({x} {y}) rotate({16*lift}) scale(.79)" opacity={1-clear}>{@render spoon()}
      {#if dip>.9}<g transform="translate(-2 -3) scale({.50*ease(p,.16,.22)})">{@render shreds(7,1,1)}</g>{/if}
    </g>
  {/if}
  {@render seasoning(part(p,.43,.70),false,135)}
  {@render seasoning(part(p,.68,.96),true,180)}
{/snippet}

{#snippet pap()}
  <path d="M-36 4 Q-34 -3 -28 -6 Q-25 -14 -17 -16 Q-11 -24 0 -22 Q16 -25 24 -14 Q31 -12 32 -5 Q40 1 36 7 C27 15 -8 19 -29 12 Q-38 10 -36 4Z" fill="#efe3c1" stroke="#b69b74" stroke-width="1.7" />
  <path d="M-28 4 Q-25 -3 -16 -4 M-18 -9 Q-11 -17 -2 -17 M-12 9 Q-5 4 4 5 M4 -9 Q17 -13 22 -6 M14 7 Q24 4 26 -1" fill="none" stroke="#d7c49c" stroke-width="2.4" />
  <path d="M-24 0 q3 -4 7 -4 M-13 -13 q7 -5 13 -4 M0 4 q7 -3 13 -2" fill="none" stroke="#fff4d5" stroke-width="2.6" />
  <g fill="#d3bf91" stroke="none"><circle cx="-18" cy="4" r=".9"/><circle cx="-15" cy="2" r=".8"/><circle cx="1" cy="-7" r=".9"/><circle cx="7" cy="8" r=".9"/><circle cx="22" cy="-2" r=".8"/></g>
{/snippet}

{#snippet serve()}
  {@const clock = 3*part(p,.035,.94)}
  {@const k = Math.min(2,Math.floor(clock))}
  {@const f = clock-k}
  {@const scoop = ease(f,.02,.18)}
  {@const carry = ease(f,.18,.63)}
  {@const unload = ease(f,.64,.78)}
  {@const reset = ease(f,.79,1)}
  {@const dest = portions[k]}
  {@const sx = mix(68,dest[0],carry)}
  {@const sy = mix(60-13*(1-scoop),dest[1]-10,carry)-31*Math.sin(carry*Math.PI)}
  <g transform="translate(68 60) scale(.43) translate(-160 -93)">
    {@render broth(.02,1)}
    {#each beef as xy,i (xy)}
      {@const taken = i%3 < k || (i%3===k && scoop===1)}
      {#if !taken}<g transform="translate({mix(xy[0],160,i%3===k ? scoop : 0)} {mix(xy[1],93,i%3===k ? scoop : 0)})">{@render shreds(i,1,1)}</g>{/if}
    {/each}
  </g>
  <g transform="translate(181 135) scale(1.79 1.66)">{@render plate()}</g>
  <g transform="translate(139 129) rotate(-8)">{@render pap()}</g>
  {#each broccoli as g (g)}<g transform="translate({g[0]} {g[1]}) rotate({g[2]}) scale({g[3]})">{@render floret()}</g>{/each}
  {#each portions as xy,i (xy)}
    {#if i<k}<g transform="translate({xy[0]} {xy[1]}) scale(1.30 1.12)">{@render shreds(i,1,1)}</g>{/if}
  {/each}
  <g transform="translate({mix(sx,k===2 ? 244 : 68,reset)} {mix(sy,k===2 ? 72 : 47,reset)-24*Math.sin(reset*Math.PI)}) rotate({13+30*unload*(1-reset)}) scale(.89)" opacity={1-ease(p,.91,.98)}>{@render slotted()}</g>
  {#if scoop>0}
    <g transform="translate({sx} {sy-2+12*unload}) scale({scoop*(.67+.34*carry+.29*unload)} {scoop*(.58+.18*carry+.36*unload)})">{@render shreds(k,1,1)}</g>
  {/if}
  <g transform="translate(194 129) scale(.63)">{@render steam(p,.45*part(clock,0,1))}</g>
{/snippet}

{#if step===11}{@render pound()}
{:else if step===12}{@render brownEdges()}
{:else if step===13}{@render taste()}
{:else if step===14}{@render serve()}
{/if}
