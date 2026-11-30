<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Skillet from "./Skillet.svelte";
  import { burner, fork } from "./CarbonaraFood.svelte";
  import { cupPour } from "./PancakeBatter.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { plate, steam } from "./BreadOmeletteFood.svelte";
  import { bowl, ease, mix, part } from "./ZucchiniKitchen.svelte";

  let { step, progress: t }: { step: number; progress: number } = $props();
  const pi = Math.PI;
  const crust = "M-26 10 L-28 -3 C-38 -6 -35 -14 -24 -16 Q-17 -20 -6 -17 Q4 -21 14 -17 Q25 -18 31 -12 Q36 -6 28 -3 L27 11 Q27 15 21 15 L-20 15 Q-26 15 -26 10Z";
  const crumb = "M-23 10 L-25 -5 Q-34 -8 -28 -12 Q-20 -17 -12 -15 Q-7 -16 -4 -14 Q5 -18 13 -14 Q21 -16 28 -11 Q31 -8 25 -5 L24 10 Q24 12 20 12 H-20 Q-23 12 -23 10Z";
  const slices = [
    { x: 110, y: 111, a: -6, size: .82 },
    { x: 181, y: 111, a: 6, size: .82 },
    { x: 146, y: 136, a: -3, size: .84 },
  ];
  const streak = [[88, 111], [198, 108], [206, 120], [78, 123], [94, 135], [187, 132]];
</script>

{#snippet slice(wet: number, brown: number, edge: number, variation = 0, peek = 0)}
  <!-- The crumb stays pale on the first side; only the underside in contact with the pan colours. -->
  <path d={crust} transform="translate(0 {4 + 8 * peek})" fill="#bb7841" stroke="#805032" stroke-width="1.5" />
  <path d={crust} transform="translate(0 {4 + 8 * peek})" fill="#a15a2c" stroke="#784323" opacity={edge} stroke-width="1.6" />
  {#if peek > 0}
    <path d="M-20 16 q4 2 9 .5 m4 2 5 -.8 m7 .3 6 -1 m5 0 4 -1" fill="none" stroke="#6f3a22" opacity={peek} />
  {/if}
  <g transform="scale(1 {1 - .26 * peek})">
    <path d={crust} fill="#d99c57" stroke="#92582e" stroke-width="1.4" />
    <path d={crumb} fill="#fbebcc" stroke="none" />
    <path d={crumb} fill="#f2c469" opacity={wet} stroke="none" />
    <path d={crumb} fill="#d9964d" opacity={brown} stroke="none" />
    <g transform="scale({variation === 1 ? -1 : 1} 1)" stroke="none">
      <path d="M-20 -7 q2 -3 4 -.6 t3 2.3 q-2 2 -4 1Z M11 -10 q3 -1 4 1 l-3 1Z M-17 6 q2 -3 5 -1 l-.5 2Z M3 6 q2 -2 5 0 l-3 1.8Z M16 -1 q2 -2 4 0 l-3 1.5Z M-3 -4 l2 -1.5 2 2 -2.5 .6Z" fill="#c49360" />
      <path d="M-21 -10 q6 -5 14 -3 M-19 9 q3 1 7 0 M9 -6 l7 -3" fill="none" stroke="#fff0ad" stroke-width="1.8" opacity={wet * (1 - brown)} />
      <g opacity={brown}>
        <path d="M-22 -8 q0 -4 7 -5 l5 1 4 -2 4 2 q-1 4 -6 3.5 l-2 3 -6 -.5 -2 2 -4 -1.5Z M5 -9 l5 -2 6 1 4 -1 4 3 -2 3 -6 .3 -2 2 -6 -1 -4 -1Z M-21 5 q4 -4 9 -3 l3 2 5 -2 3 2 -2 3 -4 1.6 -3 -1 -5 2 -5 -.4Z M8 5 l5 -3 3 1 4 -2 2 2 -2 4 -5 .5 -3 2 -5 -1Z" fill="#ad632d" />
        <path d="M-19 -9 q4 -3 8 -2 M11 -7 l5 -1 M-17 6 l5 -1 M12 6 l4 -2" fill="none" stroke="#884a28" stroke-width="1.8" />
      </g>
    </g>
  </g>
{/snippet}

{#snippet dish(x: number, y: number, size: number, level: number, color: string)}
  <g transform="translate({x} {y}) scale({size} {size * .9})">
    {@render bowl()}
    <ellipse cy={5 - 4 * level} rx={54 + 10 * level} ry={10 + 3.4 * level} fill={color} stroke="#aa8c59" stroke-width="1" />
  </g>
{/snippet}

{#snippet coating(amount: number)}
  {#each streak.slice(1) as end, i (end)}
    {@const start = streak[i]}
    {@const u = part(amount * (streak.length - 1) - i)}
    {#if u > 0}
      <path d="M{start[0]} {start[1]} L{mix(start[0], end[0], u)} {mix(start[1], end[1], u)}" fill="none" stroke="#dac87c" stroke-width="9" stroke-opacity=".57" />
    {/if}
  {/each}
{/snippet}

{#snippet pan(heat: number, greased = 0)}
  {@render burner(146, 177, heat)}
  <Skillet />
  {@render coating(greased)}
{/snippet}

{#snippet sizzle(x: number, y: number, amount: number)}
  <g transform="translate({x} {y})" fill="none" stroke="#f3d994" stroke-width="1.4" opacity={amount}>
    {#each [-20, -8, 14, 23] as dx, i (dx)}
      {@const bubble = (t * 5 + i * .29) % 1}
      <ellipse cx={dx} cy={i % 2 ? 10 : -10} rx={1 + 2.2 * bubble} ry={.8 + bubble} opacity={1 - bubble} />
    {/each}
  </g>
{/snippet}

<g stroke="#493c31" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step === 1}
    {@const pour = part(t, .01, .38)}
    {@const milk = ease(pour, .25, .71)}
    {@const beaten = ease(t, .43, .83)}
    {@const whisk = ease(t, .34, .43) - ease(t, .84, .97)}
    {@const sweep = 10 * pi * part(t, .42, .88)}
    {@render dish(151, 118, 1.25, .4 + .6 * milk, "#e2d3ac")}
    <ellipse cx="151" cy="119" rx={67 + 11 * milk} ry={11 + 3 * milk} fill="#faf1d9" opacity={milk} stroke="none" />
    <ellipse cx="151" cy="119" rx="78" ry="14" fill="#ebc672" opacity={beaten} stroke="none" />
    <g transform="translate({144 + 10 * Math.sin(sweep) * beaten} 118)" opacity={1 - beaten}>
      <path d="M-45 0 Q-38 -9 -19 -7 Q-5 -14 11 -7 Q28 -9 36 -2 Q43 6 18 7 Q0 12 -12 7 Q-37 10 -45 0Z" fill="#fdf8e3" stroke="#d7ceab" stroke-width="1.4" />
      <ellipse cy="-2" rx={16 + 7 * beaten} ry={8 - 3 * beaten} fill="#e9aa31" stroke="#cc8823" stroke-width="1.4" />
      <path d="M-9 -5 q4 -3 9 -2" fill="none" stroke="#ffe49b" />
    </g>
    {#if whisk > 0}
      <path d="M103 118 q10 -8 28 -7 m36 16 q19 1 29 -6" stroke="#fff0c1" fill="none" opacity={whisk * (.4 + .5 * Math.abs(Math.sin(sweep)))} />
      <g transform="translate({155 + 38 * Math.sin(sweep) * whisk + 36 * (1 - whisk)} {118 + 4 * Math.cos(sweep) * whisk - 38 * (1 - whisk)}) rotate({22 + 15 * Math.sin(sweep)})" opacity={whisk}>
        <BalloonWhisk />
      </g>
    {/if}
    {@render cupPour(pour, 125, 118, "#faf4e1", .58, 61)}
  {:else if step === 2}
    {@const place = ease(t, .03, .47)}
    {@const heat = ease(t, .4, .67)}
    {@render burner(146, 177, .57 * heat)}
    <g transform="translate({-27 * (1 - place)} {-37 * (1 - place)}) rotate({-4 * (1 - place)} 146 120)"><Skillet /></g>
    <g fill="none" stroke="#baac92" stroke-width="2" opacity={.63 * ease(t, .67, .93)}>
      {#each [106, 145, 183] as x (x)}
        {@const bend = 5 * Math.sin(t * pi * 4 + x)}
        <path d="M{x} 96 q{-7 + bend} -9 0 -18 t{bend} -16" />
      {/each}
    </g>
  {:else if step === 3}
    {@const rub = ease(t, .17, .85)}
    {@const at = rub * (streak.length - 1)}
    {@const i = Math.min(streak.length - 2, Math.floor(at))}
    {@const x = mix(streak[i][0], streak[i + 1][0], at - i)}
    {@const y = mix(streak[i][1], streak[i + 1][1], at - i) - 36 * (1 - ease(t, .01, .17))}
    {@const leave = ease(t, .85, .98)}
    {@render pan(.57, rub)}
    {#if rub < 1}
      <g transform="translate({x} {y}) scale({1 - rub})" stroke="#a88b4a" stroke-width="1.3">
        <path d="M-12 -3 L4 -7 L14 -3 L13 3 L-3 7 L-12 3Z" fill="#ebc766" />
        <path d="M-12 -3 L4 -7 L14 -3 L-3 1Z" fill="#ffecaa" />
      </g>
    {/if}
    <g transform="translate({x + 22 * leave} {y - 3 * (1 - rub) - 45 * leave})" opacity={1 - leave}>{@render fork()}</g>
  {:else if step === 4}
    <!-- Two dipped slices wait on the platter. Follow the last, dry slice through both dips. -->
    {@const turn = ease(t, .35, .57)}
    {@const down = ease(t, .02, .21) - ease(t, .32, .43) + ease(t, .51, .65) - ease(t, .73, .84)}
    {@const travel = ease(t, .78, .96)}
    {@const release = ease(t, .95, 1)}
    {@const x = mix(99, 254, travel)}
    {@const y = 86 + 42 * down + 54 * travel - 20 * Math.sin(pi * travel)}
    {@const wet = turn < .5 ? 0 : 1}
    {@render dish(99, 126, 1.08, .83 - .42 * ease(t, .63, .85), "#ebc672")}
    <g transform="translate(245 143) scale(.8)">{@render plate()}</g>
    <g transform="translate(227 129) rotate(-13) scale(.88)">{@render slice(1, 0, 0)}</g>
    <g transform="translate(247 133) rotate(-4) scale(.88)">{@render slice(1, 0, 0, 1)}</g>
    <g transform="translate({x} {y}) rotate({-5 + 15 * travel}) scale({1.02 - .14 * travel})">
      <g transform="scale(1 {Math.cos(pi * turn)})">{@render slice(wet, 0, 0)}</g>
      <path d="M-27 0 Q-3 3 27 0" fill="none" stroke="#b67a43" stroke-width="3.8" opacity={Math.sin(pi * turn)} />
    </g>
    <g fill="none" stroke="#fff0af" opacity={ease(down, .82, 1)}>
      <path d="M64 132 q-10 -4 -4 -7 M73 136 q23 6 45 0 M131 125 q7 2 4 5" />
    </g>
    <g transform="translate({x + 25 + 13 * release} {y - 37 * release}) scale(.83)" opacity={1 - release}>{@render tongs(.85 * release)}</g>
  {:else if step === 5}
    {@const land = ease(t, .02, .34)}
    {@const peek = ease(t, .73, .83) - ease(t, .89, .98)}
    {@const under = ease(t, .61, .73) - ease(t, .95, 1)}
    {@render pan(.57, 1)}
    {#each slices as s, i (s.x)}
      {@const last = i === 2}
      {@const x = s.x - (last ? 47 * (1 - land) : 0)}
      {@const y = s.y - (last ? 72 * (1 - land) + 10 * peek : 0)}
      {@const edge = ease(t, last ? .4 : .18, .8)}
      {@render sizzle(s.x, s.y, edge)}
      {#if last && under > 0}
        <g transform="translate({x + 20 + 40 * (1 - under)} {y - 12 * (1 - under)}) scale(.78)" opacity={under}>{@render spatula()}</g>
      {/if}
      <g transform="translate({x} {y}) rotate({s.a}) scale({s.size})">{@render slice(1, 0, edge, i, last ? peek : 0)}</g>
      {#if last && t < .49}
        {@const back = ease(t, .34, .49)}
        <g transform="translate({x + 21 + 20 * back} {y - 30 * back}) scale(.76)" opacity={1 - back}>{@render tongs(back)}</g>
      {/if}
    {/each}
  {:else if step === 6}
    {@render pan(.57, 1)}
    {#each slices as s, i (s.x)}
      {@const u = part(part(t, .01, .84) * 3 - i)}
      {@const under = ease(u, 0, .23) - ease(u, .76, 1)}
      {@const turn = ease(u, .32, .74)}
      {@const lift = ease(u, .22, .47) - ease(u, .58, .77)}
      {@const y = s.y - 36 * lift}
      {@const secondSide = ease((t - .01) * 3 / .83 - i, .76, 1.4)}
      {@render sizzle(s.x, s.y, 1 - lift)}
      {#if under > 0}
        <g transform="translate({s.x + 17 + 27 * (1 - under)} {y - 13 * (1 - under)}) rotate({-9 * lift}) scale(.7)" opacity={under}>{@render spatula()}</g>
      {/if}
      <g transform="translate({s.x} {y}) rotate({s.a + 6 * lift}) scale({s.size})">
        <g transform="scale({Math.cos(pi * turn)} 1)">{@render slice(1, turn < .5 ? 0 : 1, turn < .5 ? 1 : secondSide, i)}</g>
        <path d="M0 -16 Q2 0 0 16" stroke="#9b5b2e" stroke-width="4" fill="none" opacity={Math.sin(pi * turn)} />
      </g>
    {/each}
  {:else if step === 7}
    {@const frame = ease(t, 0, .18)}
    {@const finish = ease(t, .83, 1)}
    {@const panX = 146 - 76 * frame - 159 * finish}
    {@const panScale = 1 - .35 * frame}
    {@const plateX = 430 - 200 * frame - 70 * finish}
    {@const plateSize = .91 + .42 * finish}
    <g transform="translate({panX} 120) scale({panScale}) translate(-146 -120)">{@render pan(0, 1)}</g>
    <g transform="translate({plateX} 137) scale({plateSize})">{@render plate()}</g>
    {#each slices as s, i (s.x)}
      {@const u = part(part(t, .18, .83) * 3 - i)}
      {@const move = ease(u, .16, .78)}
      {@const under = ease(u, 0, .16) - ease(u, .8, 1)}
      {@const x = mix(panX + (s.x - 146) * panScale, plateX + (i - 1) * 27 * plateSize, move)}
      {@const y = mix(120 + (s.y - 120) * panScale, 130 + (i - 1) * 3 * plateSize, move) - 30 * Math.sin(pi * move)}
      {@const size = mix(s.size * panScale, .98 * plateSize, move)}
      {#if under > 0}
        <g transform="translate({x + 12 + 25 * (1 - under)} {y - 8 * (1 - under)}) scale(.66)" opacity={under}>{@render spatula()}</g>
      {/if}
      <g transform="translate({x} {y}) rotate({mix(s.a, (i - 1) * 12, move)}) scale({-size} {size})">{@render slice(1, 1, 1, i)}</g>
    {/each}
    {#if finish > 0}<g transform="translate({plateX} 109) scale(1.12)" opacity={finish}>{@render steam(t)}</g>{/if}
  {/if}
</g>
