<svelte:options namespace="svg" />

<script module lang="ts">
  import { jug } from './AjiFood.svelte';
  import { eggContents } from './CrackedEgg.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  const grains = sites(34);
  const pinch = grains.slice(0, 8);
  const eggs = [[-12, 4], [9, 6], [-8, 24], [11, 23]];
  export { batterJug };
</script>

<script lang="ts">
  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
</script>

{#snippet batterJug(level: number, slope = 0, cream = 1, blended = 1, gelatin = 1, dispersed = 1, phase = 0)}
  {@const y = 31 - 57 * level}
  <!-- Intersect the level surface with the two jar walls, including the flared spout. -->
  {@const wall = (-17 + (y - 31) * 11 / 63) / (1 - slope * 11 / 63)}
  {@const left = wall < -28 ? (-28 + (y + 32) * 12 / 13) / (1 - slope * 12 / 13) : wall}
  {@const right = (20 - (y - 31) * .08) / (1 + slope * .08)}
  {@render jug(0, 0, 0)}
  <path d="M{left} {y + slope * left} L{right} {y + slope * right} L20 31 Q5 37 -17 33 {left < -28 ? 'L-28 -32' : ''}Z" fill={`hsl(${46 - 3 * blended} ${47 + 22 * blended}% ${72 + 3 * cream}%)`} stroke="#bfaa70" stroke-width=".8" />
  <g transform="translate(0 {y}) skewY({Math.atan(slope) * 180 / Math.PI})">
    <ellipse cx={(left + right) / 2} rx={(right - left) / 2} ry="3.5" fill="#f7dda1" stroke="none" />
  </g>
  {#if blended < 1}
    <g opacity={1 - blended}>
      {#each eggs as [x, ey], i (x)}
        <g transform="translate({x * (1 - blended) + 2 * blended * Math.sin(phase + i)} {mix(ey, 18, blended)}) rotate({(i - 1) * 13 + phase * 7}) scale(.48 .62)">{@render eggContents()}</g>
      {/each}
      <path d="M-24 {y} q16 -4 39 0t-19 6q-18 2 -9 7q9 5 17 2" fill="none" stroke="#fff6d8" stroke-width={5 * cream} />
    </g>
  {/if}
  {#if gelatin > 0}
    {#each grains as g (g.i)}
      {@const rawY = y + 1 + 2 * g.y}
      {@const settledY = 29 + 3 * g.y}
      {@const suspendedY = mix(y + slope * g.x * 20 + 4, 29, (g.y + 1) / 2)}
      <ellipse cx={g.x * mix(15, 20, dispersed) + 1.2 * Math.sin(phase + g.angle) * Math.sin(phase)} cy={mix(rawY, mix(settledY, suspendedY, dispersed), blended)} rx={.65 + (g.i % 3) * .17} ry=".67" fill="#a98749" stroke="none" opacity={gelatin * .9} />
    {/each}
  {/if}
  <path d="M-22 -15l4 38m31 -34h7m-8 9h6m-7 9h6" fill="none" stroke="#fbf6db" stroke-width="1.25" opacity=".77" />
{/snippet}

{#snippet gelatinSachet(time: number)}
  {@const tip = ease(time, .06, .30) - ease(time, .71, .90)}
  {@const leave = ease(time, .74, 1)}
  {@const show = ease(time, 0, .13) - leave}
  <g transform="translate({128 - 45 * leave} {43 - 33 * leave}) rotate({34 * tip})" opacity={show}>
    <path d="M-34 -21l25 -3 8 23 -4 2 -3 -1 -3 2 -19 2Z" fill="#e3ae70" stroke="#936b48" stroke-width="1.4" />
    <path d="M-33 -18l24 -3m-21 22l16 -2" fill="none" stroke="#fff1c6" stroke-width="1.2" />
    <path d="M-27 -5q2 -2 2 -6q1 -3 5 -3t5 2l2 5q-5 5 -14 2Z" fill="#c5634d" stroke="#f7dfb3" stroke-width="1" />
  </g>
  {#each grains as g (g.i)}
    {@const f = part(time, .23 + g.i * .012, .40 + g.i * .012)}
    {#if f > 0 && f < 1}<circle cx={128 + f * 15 + g.x * 2.8} cy={43 + f * f * 43} r="1.05" fill="#d5b680" stroke="#a88b5d" stroke-width=".4" />{/if}
  {/each}
{/snippet}

<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@const cream = ease(t, .08, .28)}
    {@const powder = ease(t, .28, .45)}
    {@const close = ease(t, .51, .65)}
    {@const run = ease(t, .65, .71) - ease(t, .89, .97)}
    {@const blend = ease(t, .68, .93)}
    {@const phase = part(t, .65, .94) * Math.PI * 6}
    <g transform="translate(153 102) scale(1.09)">
      <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98" />
      <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none" />
      <circle cx="-2" cy="58" r="9" fill="#e2d9bf" /><path d="M-2 58l{4 * run} -5" stroke="#58655f" stroke-width="2.4" />
      <circle cx="21" cy="59" r="2.5" fill={run > .1 ? '#efc267' : '#5d6e65'} stroke="none" />
      <g transform="translate({1.2 * run * Math.sin(t * 130)} 0)">
        {@render batterJug(.78 + .19 * cream, 0, cream, blend, powder, 1, phase)}
        <path d="M-19 -13q20 10 36 -1m-28 11q12 4 22 -2m-17 10q8 4 12 -1" fill="none" stroke="#fff4bc" stroke-width="2" opacity={run * (.70 + .25 * Math.sin(phase))} />
        {#if close > 0}<g transform="translate({64 * (1 - close)} {-29 * (1 - close)})" opacity={Math.min(1, 3 * close)}>
          <path d="M-39 -46q33 -8 70 0l-2 6q-35 -4 -65 0Z" fill="#505c5b" /><path d="M-12 -49v-7q12 -4 23 0v7Z" fill="#7a8b87" />
        </g>{/if}
      </g>
    </g>
    {#if t < .37}
      <g transform="translate({158 + 47 * (1 - ease(t, 0, .05))} 83) scale(.79)" opacity={1 - ease(t, .29, .37)}>
        {@render cupPour(part(t, .05, .37), 0, 0, '#fff5db', .68, 43)}
      </g>
    {/if}
    {#if t > .19 && t < .49}{@render gelatinSachet(part(t, .19, .49))}{/if}
    {#if t > .38 && t < .59}
      {@const shake = part(t, .38, .59)}
      {@render salt(167, 40, shake)}
      {#each pinch as g (g.i)}
        {@const f = part(shake, .2 + g.i * .042, .43 + g.i * .042)}
        {#if f > 0 && f < 1}<circle cx={164 + g.x * 4 - 7 * f} cy={42 + 32 * f * f} r="1" fill="#fffdf1" stroke="#b4a489" stroke-width=".5" />{/if}
      {/each}
    {/if}
  {:else if step === 4}
    {@const down = ease(t, .02, .22) - ease(t, .78, .97)}
    {@const sweep = part(t, .20, .79) * Math.PI * 6}
    {@const spread = ease(t, .22, .77)}
    {@const x = 14 * Math.sin(sweep) * down + 3}
    {@const y = mix(-49, 26 + 2 * Math.cos(sweep), down)}
    <g transform="translate(150 134) scale(1.27)">
      {@render batterJug(.97, 0, 1, 1, 1, spread, sweep)}
      <defs>
        <linearGradient id={id + '-depth'} gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-24" y2="-15">
          <stop stop-color="white" /><stop offset="1" stop-color="#737373" />
        </linearGradient>
        <mask id={id + '-immersed'} maskUnits="userSpaceOnUse" x="-60" y="-180" width="160" height="225">
          <rect x="-60" y="-180" width="160" height="225" fill={'url(#' + id + '-depth)'} />
        </mask>
      </defs>
      <g opacity={1 - ease(t, .89, 1)} mask={'url(#' + id + '-immersed)'}>
        <g transform="translate({x} {y}) scale(1.3)"><WoodenSpoon x={0} y={0} angle={mix(64, 18 + 5 * Math.sin(sweep), down)} /></g>
      </g>
      {#if down > 0}
        <path d="M{x + 1} -23q7 2 13 -.5" fill="none" stroke="#f8dfa3" stroke-width="1.8" opacity={down} />
        <path d="M-20 -24q10 -4 21 -3m17 3q-7 5 -17 4" fill="none" stroke="#fff1b7" stroke-width="1.6" opacity={down} />
      {/if}
    </g>
  {/if}
</g>
