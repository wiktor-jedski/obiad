<svelte:options namespace="svg" />

<script lang="ts">
  import Batter, { batterJug } from './KetoPancakesWithoutFlourBatter.svelte';
  import FrenchToast from './FrenchToast.svelte';
  import ThinPancake from './ThinPancake.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const pi = Math.PI;
  const bubbles = sites(19);
  const strokes = [[146,120],[89,104],[206,104],[228,118],[63,119],[84,135],[207,135],[170,141],[116,140]];
  const destinations = strokes.slice(1);
  const berries = [[-13,1], [6,-4], [19,3], [-2,7], [-22,-5]];
</script>

{#snippet coat(puddle: number, swept: number)}
  {@const at = swept * (strokes.length - 1)}
  <g clip-path={'url(#' + id + '-base)'}>
    {#if puddle > 0 && swept < 1}
      <g transform="translate(146 120) scale({puddle * (1 - swept)})">
        <path d="M-23 0q1 -6 15 -7q7 -3 16 -1q18 1 17 6q0 6 -14 7q-17 3 -32 -1Z" fill="#d5b862" stroke="#b1974d" stroke-width="1" />
        <path d="M-17 0q7 -5 16 -5" fill="none" stroke="#ffe0a2" stroke-width="1.6" />
      </g>
    {/if}
    <g fill="none" stroke="#cdb66a" stroke-width="15" opacity={.46 * (1 - ease(swept, .82, 1))}>
      {#each destinations as dest, i (dest)}
        {@const dist = part(at - i)}
        {#if dist > 0}<path d="M{strokes[i][0]} {strokes[i][1]} L{mix(strokes[i][0], dest[0], dist)} {mix(strokes[i][1], dest[1], dist)}" />{/if}
      {/each}
    </g>
    <g opacity={ease(swept, .7, 1)}>
      <ellipse cx="146" cy="120" rx="92" ry="29.5" fill="#af995d" opacity=".55" stroke="none" />
      <path d="M73 124q8 6 21 8m114 -23q10 3 12 7m-107 -18q11 -2 23 -2" fill="none" stroke="#dac68a" stroke-width="1.5" />
    </g>
  </g>
{/snippet}

{#snippet flatCake(brown: number, wet = 0)}
  <ThinPancake {brown} />
  {#if brown > .3}
    <path d="M-59 -8q7 -5 15 -2l-5 3l-7 1Zm24 20q4 -3 10 -2l5 3l-8 1Zm45 -28q5 -4 13 -2l-5 3Zm16 23q8 -5 16 -2l-3 3l-8 1Zm30 -12q3 -3 8 -2l-2 2Z" fill="#a96330" opacity={(brown - .3) / .7} stroke="none" />
  {/if}
  {#if wet > 0}
    <g opacity={wet}>
      <path d="M-86 1q-2 -9 14 -14q29 -15 66 -13q43 -3 75 13q18 5 18 13q0 10 -24 18q-28 11 -63 8q-42 2 -71 -12q-12 -6 -15 -13Z" fill="#f2d594" stroke="#cfaa67" stroke-width="1.2" />
      <path d="M-70 -5q13 -9 35 -12m50 35q25 -1 39 -8m-60 -14q13 -2 20 1" fill="none" stroke="#fff0c1" stroke-width="2.3" />
    </g>
  {/if}
{/snippet}

{#snippet face(brown: number, flipped: boolean)}
  <g transform={flipped ? 'scale(1 -1)' : undefined}>{@render flatCake(brown)}</g>
{/snippet}

<!-- Only the front lip bends when the cook lifts it to see the browned underside. -->
{#snippet checkedCake(top: number, underside: number, peek: number, flipped = false)}
  {@const crease = `M-61 19.5 Q9 ${40 - 14 * peek} 73 14.5`}
  {@const lip = `${crease} Q9 ${40 - 56 * peek} -61 19.5Z`}
  {#if peek === 0}
    {@render face(top, flipped)}
  {:else}
    <defs>
      <clipPath id={id + '-cake'}><path d="{crease} V39 H94 V-36 H-94 V39 H-61Z" /></clipPath>
      <clipPath id={id + '-lip'}><path d={lip} /></clipPath>
    </defs>
    <g clip-path={'url(#' + id + '-cake)'}>{@render face(top, flipped)}</g>
    <g clip-path={'url(#' + id + '-lip)'}>{@render face(underside, !flipped)}</g>
    <path d={lip} fill="#b57533" fill-opacity={.31 * peek} stroke="#a2713f" stroke-width={1.3 * peek} />
  {/if}
{/snippet}

{#snippet turner(x: number, y: number, angle = 0, scale = .87)}
  <g transform="translate({x} {y}) rotate({angle}) scale({scale})">{@render spatula()}</g>
{/snippet}

{#snippet sizzle(time: number, strength: number)}
  {#each bubbles as b (b.i)}
    {@const f = (time * 3 + b.i * .29) % 1}
    <ellipse cx={146 + 78 * b.x} cy={120 + 22 * b.y} rx={1 + 2.6 * f} ry={.8 + 1.65 * f} fill="#ffecb5" stroke="#c49d61" stroke-width="1" opacity={strength * (1 - f)} />
  {/each}
{/snippet}

{#snippet blueberry(i: number)}
  <g transform="rotate({i * 34 - 29}) scale({.90 + (i % 3) * .085})">
    <path d="M-7 0q-1 -6 5 -8q6 -2 9 4q4 6 -2 10q-8 5 -12 -3Z" fill={i % 2 ? '#565785' : '#505b8a'} stroke="#343754" stroke-width="1.2" />
    <path d="M-1 -4l1.5 -2l.8 1.9l2.2 .4l-1.6 1.5L3 -1l-2.2 -.9l-1.8 1l.2 -1.9l-1.8 -1.2Z" fill="#343553" stroke="none" />
    <path d="M-4 -1q-1.1 2 .3 3.8" fill="none" stroke="#a1a1bd" stroke-width="1.4" />
  </g>
{/snippet}

<defs>
  <clipPath id={id + '-base'}><ellipse cx="146" cy="120" rx="93" ry="29.8" /></clipPath>
</defs>
<g stroke="#41382d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 4}
    <Batter {step} progress={t} />
  {:else if step === 2}
    <FrenchToast step={2} progress={t} />
    <g opacity={ease(t, .7, .93)}>
      <path d="M59 120h174m-170 -2.7l-4 2.7l4 2.7m166 -5.4l4 2.7l-4 2.7" fill="none" stroke="#e1e2cf" stroke-width="1.2" />
      <text x="146" y="115.5" text-anchor="middle" font-size="11" fill="#f1f0df" stroke="none">≈ 23 cm</text>
    </g>
  {:else if step === 3}
    {@const drop = ease(t, .11, .26)}
    {@const melt = ease(t, .26, .46)}
    {@const swept = part(t, .46, .92)}
    {@const at = swept * (strokes.length - 1)}
    {@const i = Math.min(strokes.length - 2, Math.floor(at))}
    {@const lift = 1 - ease(t, .34, .46) + ease(t, .92, 1)}
    {@render burner(146, 177, .57)}<Skillet />
    {@render coat(melt, swept)}
    {#if t < .32}
      {@const leave = ease(t, .17, .32)}
      <g transform="translate({151 + 64 * leave} {67 - 31 * leave}) rotate({-42 * ease(t, .04, .18)}) scale(.83)" opacity={1 - leave}>{@render spoon()}</g>
    {/if}
    {#if melt < 1}
      <g transform="translate(146 {mix(62, 117, drop)}) scale({.74 * (1 - melt)} {.81 * (1 - melt)})">{@render butter()}</g>
    {/if}
    {#if t > .33 && t < 1}
      <g transform="translate({mix(strokes[i][0], strokes[i + 1][0], at - i) + 35 * lift} {mix(strokes[i][1], strokes[i + 1][1], at - i) - 4.5 - lift * 37}) rotate({8 * Math.cos(at * pi)}) scale(.83)" opacity={1 - lift}>{@render brushHead()}</g>
    {/if}
  {:else if step === 5}
    {@const approach = ease(t, .01, .20)}
    {@const tip = ease(t, .10, .24) - ease(t, .49, .65)}
    {@const level = .97 - .23 * ease(t, .24, .49)}
    {@const angle = tip * Math.atan((76 - 57 * level) / 40)}
    {@const out = ease(t, .57, .76)}
    {@const poured = ease(t, .29, .57)}
    {@const tipPan = part(t, .49, .96)}
    {@const roll = Math.sin(tipPan * 2 * pi) * Math.sin(pi * tipPan)}
    {@const spread = ease(tipPan, 0, .87)}
    {@const head = part(t, .24, .30)}
    {@const tail = part(t, .49, .58)}
    {@render burner(146, 177, .6)}
    <g transform="translate(0 {-4 * Math.sin(pi * tipPan)}) rotate({-11 * roll} 146 120)">
      <Skillet />{@render coat(0, 1)}
      {#if poured > 0}
        <g transform="translate({146 + 24 * roll * (1 - spread)} 120) scale({Math.sqrt(poured) * mix(.40, 1, spread)} {Math.sqrt(poured) * mix(.44, 1, spread)})">{@render flatCake(0, 1)}</g>
      {/if}
    </g>
    {#if head > tail}
      <path d="M149 52q-4 10 -3 67" fill="none" stroke="#eacb89" stroke-width="5.6" pathLength="1" stroke-dasharray="{head - tail} 2" stroke-dashoffset={-tail} />
    {/if}
    {#if out < 1}
      <g transform="translate({149 + 54 * (1 - approach) + 71 * out} {52 - 27 * (1 - approach) - 25 * out}) rotate({-angle * 180 / pi}) scale(.74) translate(40 45)" opacity={1 - out}>
        {@render batterJug(level, Math.tan(angle))}
      </g>
    {/if}
  {:else if step === 6}
    {@const set = ease(t, .10, .70)}
    {@const approach = ease(t, .62, .83)}
    {@const peek = ease(t, .81, .98)}
    {@render burner(146, 177, .62)}<Skillet />{@render coat(0, 1)}
    {#if approach > 0}<g opacity={Math.min(1, approach * 3)}>{@render turner(252 - 80 * approach, 136 - 6 * peek - 23 * (1 - approach), -9 + 7 * peek)}</g>{/if}
    <g transform="translate(146 120)">
      {#if set < 1}{@render flatCake(.23 * set, 1 - set)}{:else}{@render checkedCake(.23, .95, peek)}{/if}
    </g>
    {#if set > 0 && peek === 0}{@render sizzle(t, ease(t, .05, .28) - ease(t, .52, .78))}{/if}
  {:else if step === 7}
    {@const peek = 1 - ease(t, .04, .18)}
    {@const lift = ease(t, .14, .35) - ease(t, .45, .60)}
    {@const flip = ease(t, .30, .56)}
    {@const away = ease(t, .57, .73) - ease(t, .81, .93)}
    {@const second = ease(t, .91, 1)}
    {@const angle = Math.cos(pi * flip)}
    {@render burner(146, 177, .62)}<Skillet />{@render coat(0, 1)}
    {@render turner(172 + 85 * away, 136 - 6 * (peek + second) - 22 * away - 48 * lift, -9 + 7 * (peek + second) - 8 * lift)}
    <g transform="translate(146 {120 - 48 * lift}) rotate({-7 * Math.sin(flip * pi)}) scale(1 {flip === 1 ? 1 : angle})">
      {#if flip === 1}
        {@render checkedCake(.95, .75, second, true)}
      {:else}
        {@render checkedCake(angle < 0 ? .95 : .23, .95, peek)}
      {/if}
    </g>
    {#if flip === 1 && second === 0}
      <g opacity={(ease(t, .56, .64) - ease(t, .80, .91)) * .7} fill="none" stroke="#f7d795" stroke-width="1.4">
        {#each [-47, -24, 21, 48] as dx (dx)}
          {@const wave = (6 * t + dx * .5 + 25) % 1}
          <ellipse cx={146 + dx} cy={143 + 2 * Math.cos(dx)} rx={1 + 2 * wave} ry={.8 + wave} opacity={1 - wave} />
        {/each}
      </g>
    {/if}
  {:else if step === 8}
    {@const frame = ease(t, .05, .30)}
    {@const travel = ease(t, .29, .62)}
    {@const leave = ease(t, .62, .73)}
    {@const zoom = ease(t, .63, .82)}
    {@const plateX = mix(mix(435, 235, frame), 172, zoom)}
    {@const plateScale = .73 + .33 * zoom}
    {@const px = mix(146, 79, frame) - 198 * zoom}
    {@const py = mix(120, 110, frame)}
    {@const scale = mix(1, .68, frame)}
    {@const x = mix(px, plateX, travel)}
    {@const y = mix(py, 136 - 10 * plateScale, travel) - 29 * Math.sin(pi * travel)}
    {@const size = mix(scale, plateScale, travel)}
    <g transform="translate({px} {py}) scale({scale}) translate(-146 -120)">
      {@render burner(146, 177, .62 * (1 - travel))}<Skillet />{@render coat(0, 1)}
    </g>
    <g transform="translate({plateX} 136) scale({plateScale})">
      <g transform="scale(1.63 1.76)">{@render plate()}</g>
      {#each [0, 1, 2] as i (i)}
        <g transform="translate({i % 2 ? 1.5 : -1.5} {-2 - 2.7 * i}) scale({i % 2 ? 1 : -1} 1)">{@render flatCake(.8 + .08 * i)}</g>
      {/each}
    </g>
    {#if leave < 1}<g transform="translate({x} {y}) scale({size})" opacity={1 - leave}>{@render turner(26 + 74 * leave, 10 + 7 * ease(t, 0, .11) - 18 * leave, -3)}</g>{/if}
    <g transform="translate({x} {y}) scale({size})">{@render checkedCake(.95, .75, 1 - ease(t, 0, .13), true)}</g>
    {#if t > .70}
      {@const enter = ease(t, .70, .83)}
      {@const tip = ease(t, .80, .91)}
      {@const retreat = ease(t, .91, 1)}
      {@const bx = plateX + 5 + 63 * (1 - enter)}
      {@const by = 72 - 40 * (1 - enter)}
      {#if retreat < 1}
        <g transform="translate({bx + 66 * retreat} {by - 33 * retreat}) rotate({-42 * tip}) scale(1.18)" opacity={enter * (1 - retreat)}>{@render spoon()}</g>
      {/if}
      {#each berries as b, i (b)}
        {@const fall = part(t, .817 + i * .018, .887 + i * .018)}
        <g transform="translate({mix(bx + b[0] * .38, plateX + b[0], fall)} {mix(by - 5 + (i % 2) * 2, y + b[1] - 3, fall * fall)}) scale({.71 + .21 * fall})" opacity={enter}>{@render blueberry(i)}</g>
      {/each}
    {/if}
  {/if}
</g>
