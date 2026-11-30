<svelte:options namespace="svg" />

<script lang="ts">
  import ZucchiniPrep from './ZucchiniPrep.svelte';
  import ZucchiniDrain from './ZucchiniDrain.svelte';
  import ZucchiniFrying, { spatula } from './ZucchiniFrying.svelte';
  import Prep from './LowCarbZucchiniPancakesPrep.svelte';
  import Batter from './LowCarbZucchiniPancakesBatter.svelte';
  import { bowl, ease, mix, part, ribbons, shred, spoon } from './ZucchiniKitchen.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const sites = [{ x: 175, y: 111 }, { x: 118, y: 133 }];
  const spoonfulShreds = ribbons.filter((_, i) => i % 4 === 1);
  const toasted = [[-17,-1], [-9,5], [-6,-5], [3,0], [12,-5], [17,3]];
</script>

{#snippet spoonful(flat: number, golden = false, edge = 0)}
  <g transform="scale({mix(.62, 1, flat)} {mix(1.21, 1, flat)})">
    <path d="M-26 -1 Q-25 -7 -17 -8 Q-10 -13 -3 -10 Q7 -13 15 -9 Q23 -10 27 -4 Q31 3 24 7 Q20 12 11 11 Q3 15 -5 12 Q-15 15 -20 10 Q-28 9 -26 -1Z" fill={golden ? '#b47b37' : '#acac70'} />
    <path d="M-26 -2 Q-27 -7 -18 -9 Q-13 -14 -4 -11 Q3 -15 13 -11 Q22 -12 25 -6 Q32 -5 28 2 Q27 8 18 8 Q12 13 4 10 Q-4 14 -12 10 Q-22 11 -23 6 Q-29 5 -26 -2Z" fill={golden ? '#d99f4f' : '#d4ce95'} stroke={golden ? '#945e2e' : '#8a8959'} stroke-width="1.5" />
    {#if golden}
      {#each toasted as [x,y], i (x)}
        <path d="M{x-4} {y} q0 -3 5 -2 l2 2 q-3 2 -7 0Z" fill="#a76831" stroke="none" />
        <path d="M{x-3} {y+3} q2 -3 5 -2" fill="none" stroke={i % 2 ? '#829048' : '#739049'} stroke-width="2" />
      {/each}
    {:else}
      {#each spoonfulShreds as r, i (r)}
        <g transform="translate({r.x * .46} {r.y * .55}) rotate({r.angle * .65}) scale(.46)">{@render shred(i * 4 + 1)}</g>
      {/each}
    {/if}
    {#if edge > 0}
      <path d="M-23 7 Q-17 13 -11 11 Q-2 16 6 11 Q19 14 25 6" fill="none" stroke={golden ? '#b77532' : '#ce8c3b'} stroke-width="2.7" opacity={edge} />
    {/if}
  </g>
{/snippet}

{#snippet portion(x: number, y: number, p: number)}
  {@const reach = ease(p, .02, .25)}
  {@const drop = ease(p, .24, .45)}
  {@const flatten = ease(p, .60, .76)}
  {@const touch = ease(p, .46, .60) - ease(p, .77, .97)}
  {@const exit = ease(p, .77, .97)}
  {@const sx = mix(x - 34, x, reach) + 6 * flatten + 23 * exit}
  {@const sy = y - 54 + 31 * reach + 15 * touch - 29 * exit}
  {@const tilt = -42 * (ease(p, .17, .35) - ease(p, .43, .58)) - 8 * touch}
  {#if p < .45}
    <g transform="translate({sx} {sy}) rotate({tilt})">{@render spoon()}</g>
  {/if}
  <g transform="translate({mix(sx, x, drop)} {mix(sy - 4, y, drop * drop)}) scale({mix(.83, 1, drop)})">{@render spoonful(flatten)}</g>
  {#if p >= .45 && exit < 1}
    <g transform="translate({sx} {sy}) rotate({tilt})" opacity={1-exit}>{@render spoon()}</g>
  {/if}
  <path d="M{x-28} {y+3} q-5 -2 -1 -4 m48 -7 q4 -2 5 1 m-14 16 q4 2 7 -1" fill="none" stroke="#f2dfa0" stroke-width="1.4" opacity={drop * (.65 + .25 * Math.sin(t*35))} />
{/snippet}

{#snippet fry(x: number, y: number, i: number)}
  {@const flip = part(t, .21 + i*.24, .45 + i*.24)}
  {@const turn = ease(flip, .35, .68)}
  {@const up = ease(flip, .22, .43) - ease(flip, .6, .77)}
  {@const check = i === 1 ? part(t, .79, .98) : 0}
  {@const peek = ease(check, .22, .44) - ease(check, .55, .74)}
  {@const under = ease(flip, 0, .22) - ease(flip, .77, 1) + ease(check, 0, .22) - ease(check, .74, 1)}
  {@const face = Math.cos(Math.PI * turn)}
  {@const py = y - 28*up - 5*peek}
  {#if under > 0}
    <g transform="translate({x + 39*(1-under)} {py + 3 - 10*(1-under)}) rotate({-10*up - 7*peek})" opacity={Math.min(1, under*3)}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x - 3*up} {py}) rotate({-10*up})">
    {#if peek > 0}<path d="M-25 0 Q0 {9 + 21*peek} 26 0 Q10 -9 -25 0Z" fill="#b77936" />{/if}
    <g transform="scale(1 {Math.max(.06, Math.abs(face))*(1-.59*peek)})">
      {@render spoonful(1, face < 0, face < 0 ? ease(t,.68,.93) : ease(t,.035,.21))}
    </g>
  </g>
  <path d="M{x-28} {y+3} q-5 -2 -1 -4 m48 -7 q4 -2 5 1 m-14 16 q4 2 7 -1" fill="none" stroke="#f2dfa0" stroke-width="1.4" opacity={(1-up)*(.64+.25*Math.sin(t*35))} />
{/snippet}

<g stroke="#37372d" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}
    <!-- Both backgrounds frame the same zucchini in the same three positions. -->
    {#if t < .52}<g opacity={1-ease(t, .46, .52)}><ZucchiniPrep step={1} progress={part(t, 0, .47)} /></g>{/if}
    {#if t >= .46}<g opacity={ease(t, .46, .52)}><ZucchiniPrep step={2} progress={part(t, .52, 1)} /></g>{/if}
  {:else if step === 2 || step === 4}
    <Prep {step} progress={t} />
  {:else if step === 3}
    <ZucchiniPrep step={4} progress={t} />
  {:else if step === 5}
    <ZucchiniDrain step={t < .43 ? 6 : 7} progress={t < .43 ? part(t, 0, .43) : part(t, .43, 1)} />
  {:else if step === 6}
    <ZucchiniDrain step={8} progress={t} />
  {:else if step === 7 || step === 8}
    <Batter {step} progress={t} />
  {:else if step === 9}
    <ZucchiniFrying step={18} progress={t} />
  {:else if step === 10}
    <ZucchiniFrying step={18} progress={1} />
    {#each sites as site, i (site)}
      {#if 2*t >= i}{@render portion(site.x, site.y, part(2*t - i))}{/if}
    {/each}
  {:else if step === 11}
    <ZucchiniFrying step={18} progress={1} />
    {#each sites as site, i (site)}{@render fry(site.x, site.y, i)}{/each}
  {:else if step === 12}
    <g transform="translate({12*ease(t,0,.22)} 0)"><ZucchiniFrying step={24} progress={t} /></g>
  {:else if step === 13}
    <g transform="translate({mix(12,54,ease(t,.83,1))} 0)"><ZucchiniFrying step={25} progress={t} /></g>
    {@const serve = ease(t, .82, 1)}
    <g transform="translate({mix(-32,105,serve)} {mix(86,112,serve)}) scale(.38 .43)">
      {@render bowl()}
      <ellipse rx="61" ry="13" fill="#f8f6df" stroke="#dddcc7" stroke-width="2" />
      <path d="M-32 0 q-5 -7 18 -8 q29 -2 37 4 q7 6 -14 7 q-18 1 -21 -3 q-2 -3 10 -3" fill="none" stroke="#d7d4be" stroke-width="2.8" />
    </g>
  {/if}
</g>
