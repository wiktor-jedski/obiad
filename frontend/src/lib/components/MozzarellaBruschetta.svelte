<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import KitchenOven from "./KitchenOven.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import Slices from "./GratinPitaSlices.svelte";
  import { board, bowl, spoon, part, ease, mix } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { tongs, shaker } from "./KatsuCoating.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const toastXs = [108, 210];
  const topY = 125;
  const loafCuts = [-52, -36, -20, -4, 12, 28, 44, 60];
  const pores = [[-30, 2, 2.8], [-22, -6, 3.2], [-14, 6, 2.2], [-5, -4, 4], [4, 6, 3.1], [16, -5, 2.3], [24, 2, 3.5], [30, -3, 1.7]];
  const scoring = [-46, -15, 16, 45];
  const locules = [-28, 78, 195];
  const basilLeaves = [[0, 3, 8], [-1, 0, -11], [1, -3, 0]];
  const garnish = [
    [-19, -3, -18], [-10, 4, 23], [-3, -6, -29], [8, 1, 33], [17, -3, -8],
    [-14, 2, 40], [-6, -4, 0], [1, 5, 20], [12, -6, 40], [22, 1, -15],
  ];
  const grains = Array.from({ length: 14 }, (_, i) => ({
    x: -24 + 48 * i / 13, y: ((i * 13) % 11) - 5, angle: i * 41,
  }));
  const zigzag = "M-24 0 l8 -5 8 5 8 -5 8 5 8 -5 8 5";

  function trailY(t: number) {
    return -5 * (1 - Math.abs(1 - 2 * ((t * 3) % 1)));
  }
</script>

{#snippet baguetteSlice(toasted: number)}
  <!-- Thick bias-cut crust around an irregular, open crumb. -->
  <path d="M-42 -1 Q-43 -13 -14 -16 Q14 -21 35 -12 Q46 -7 42 3 Q34 15 5 19 Q-32 22 -41 10Z" fill="#ab642e" stroke="#754b31" />
  <path d="M-42 -3 C-42 -12 -23 -18 -5 -18 C18 -21 39 -16 42 -8 C47 1 32 11 14 14 C-10 20 -38 17 -42 8Z" fill="#d69852" stroke="#85522f" />
  <path d="M-36 -2 Q-34 -11 -12 -14 Q11 -18 31 -11 Q42 -7 35 0 Q28 8 10 11 Q-19 17 -32 10 Q-39 6 -36 -2Z" fill="#fff0c8" stroke="#efc17d" stroke-width="1.6" />
  <path d="M-36 -2 Q-34 -11 -12 -14 Q11 -18 31 -11 Q42 -7 35 0 Q28 8 10 11 Q-19 17 -32 10 Q-39 6 -36 -2Z" fill="#e2ac62" stroke="none" opacity={toasted * .82} />
  {#each pores as [x, y, r] (x)}
    <ellipse cx={x} cy={y} rx={r} ry={r * .55} fill="#cd9c62" stroke="none" />
  {/each}
  <path d="M-32 6 q3 -3 8 -2 m7 -13 q5 -2 9 -1 M8 8 q6 -4 10 -3 m5 -12 7 1" fill="none" stroke="#ad703d" stroke-width="2.3" opacity={toasted * .8} />
{/snippet}

{#snippet roma()}
  <path d="M-40 1 C-39 -12 -24 -20 -6 -21 C18 -24 40 -17 40 -2 C43 13 27 22 5 23 C-16 24 -34 17 -39 7Z" fill="#db4931" stroke="#9b362a" />
  <path d="M-30 -6 Q-21 -15 -3 -16" fill="none" stroke="#ff9a72" stroke-width="3.5" />
  <path d="M31 -5 q8 1 4 7 l-2 -3 -4 1 2 -3 -3 -1Z" fill="#999050" stroke="none" />
{/snippet}

{#snippet tomatoSlice()}
  <g transform="scale(1 .57)">
    <ellipse cy="4" rx="33" ry="29" fill="#ad3528" stroke="#8e3529" />
    <ellipse rx="33" ry="29" fill="#f07856" stroke="#bd402e" stroke-width="2.5" />
    {#each locules as a (a)}
      <g transform="rotate({a})">
        <path d="M5 -4 Q13 -16 22 -13 Q29 -4 23 9 Q17 17 10 9 Q6 5 5 -4Z" fill="#c9432d" stroke="#ef6140" />
        <g fill="#f7cb80" stroke="none">
          <ellipse cx="14" cy="-7" rx="3.1" ry="1.7" transform="rotate(-22 14 -7)" />
          <ellipse cx="19" cy="1" rx="2.8" ry="1.6" /><ellipse cx="15" cy="7" rx="2.6" ry="1.5" transform="rotate(24 15 7)" />
        </g>
      </g>
    {/each}
    <path d="M-6 -4 Q-3 -9 2 -5 Q6 -4 5 1 Q2 6 -3 4 Q-7 2 -6 -4Z" fill="#ffc6a0" stroke="none" />
  </g>
{/snippet}

{#snippet tomatoSection(_i: number)}
  <g transform="scale(.54 .97)">{@render tomatoSlice()}</g>
{/snippet}

{#snippet mozzarella()}
  <path d="M-40 5 C-42 -6 -34 -19 -20 -24 Q-10 -28 -4 -28 Q2 -32 8 -27 C25 -28 40 -14 40 4 C42 22 27 29 4 30 C-17 32 -37 25 -40 5Z" fill="#f4f1db" stroke="#929b8f" />
  <path d="M-36 11 Q-23 30 3 26 Q26 27 37 10 Q36 27 11 29 Q-22 34 -36 16Z" fill="#d4d7c6" stroke="none" />
  <path d="M-29 -6 Q-25 -17 -11 -20 M-8 -8 Q-6 -19 -1 -24 M6 -23 q7 3 9 9" fill="none" stroke="#fffdf2" stroke-width="3" />
  <path d="M-7 -26 q7 3 15 -1" fill="none" stroke="#c9cebd" stroke-width="1.4" />
{/snippet}

{#snippet cheeseSlice()}
  <path d="M-30 -2 C-28 -11 -13 -15 5 -15 Q21 -16 29 -6 Q33 -1 28 6 Q17 15 -4 16 C-22 17 -32 11 -30 -2Z" fill="#d7d9c7" stroke="#8f998b" />
  <path d="M-30 -5 C-25 -14 -12 -16 4 -16 C17 -17 30 -12 30 -4 Q32 4 16 10 Q-3 17 -22 11 Q-33 7 -30 -5Z" fill="#fffbea" stroke="#b6bfac" stroke-width="1.4" />
  <path d="M-22 -4 q8 -6 15 -6 M0 6 q10 0 16 -4 M14 -7 l4 1" fill="none" stroke="#dfe2d1" stroke-width="1.9" />
  <path d="M-19 -6 q8 -5 15 -5" fill="none" stroke="white" stroke-width="1.8" />
{/snippet}

{#snippet cheeseSection(_i: number)}
  <g transform="scale(.62 1.18)">{@render cheeseSlice()}</g>
{/snippet}

{#snippet basilStack()}
  {#each basilLeaves as [dx, dy, a], i (dy)}
    <g transform="translate({dx} {dy}) rotate({a})">
      <path d="M-40 1 C-27 -3 -29 -14 -10 -16 C5 -21 24 -16 33 -4 L39 1 Q27 3 22 10 C6 20 -16 17 -27 9 Q-32 4 -40 1Z" fill={i === 2 ? "#5c9542" : "#40743d"} stroke="#375d36" />
      <path d="M-32 1 Q-5 -3 32 0 M-16 -2 q1 -6 8 -10 M-5 -2 q0 6 9 12 M6 -1 q3 -6 11 -9 M18 0 l7 5" fill="none" stroke="#a8c881" stroke-width="1.35" />
    </g>
  {/each}
{/snippet}

{#snippet basilSection(i: number)}
  <g transform="rotate({(i % 3 - 1) * 11})" fill="none" stroke-width="2.8">
    <path d="M-3 -16 Q-9 -10 -4 -3 Q3 3 -4 11 Q-7 15 -5 17" stroke="#447c3d" />
    <path d="M2 -13 Q-3 -8 2 -3 T3 9 L0 14" stroke="#76a74e" />
  </g>
{/snippet}

{#snippet breadCut()}
  {@const t = part(p, .035, .92) * loafCuts.length}
  {@const k = Math.min(loafCuts.length - 1, Math.floor(t))}
  {@const f = t - k}
  {@const done = Math.min(loafCuts.length, Math.floor(t + .5))}
  {@const bladeX = mix(loafCuts[k], loafCuts[Math.min(k + 1, loafCuts.length - 1)], ease(f, .8, 1))}
  {@render board()}
  <g transform="translate(164 119) scale(1.18)">
    <defs><clipPath id="{id}-loaf"><rect x={done ? loafCuts[done - 1] : -92} y="-35" width="194" height="74" transform="skewX(-26)" /></clipPath></defs>
    {#if done < loafCuts.length}
      <g clip-path="url(#{id}-loaf)">
        <path d="M-77 -1 C-75 -14 -49 -20 -18 -21 Q25 -24 54 -17 Q76 -13 79 -1 Q81 11 63 17 Q34 23 -19 20 Q-65 21 -74 11 Q-80 5 -77 -1Z" fill="#cd8c46" stroke="#89562e" />
        <path d="M-75 3 Q-55 16 -18 14 Q40 17 74 5 Q63 19 24 20 Q-43 24 -66 14Z" fill="#b87638" stroke="none" />
        {#each scoring as x (x)}
          <path d="M{x - 8} -12 q11 -8 18 -4 q-4 8 -17 13 q-5 0 -1 -9Z" fill="#efd29d" stroke="#ad743d" stroke-width="1.1" />
        {/each}
      </g>
    {/if}
    {#each loafCuts as x, i (x)}
      {#if i < done}
        {@const release = ease(t, i + .5, i + .92)}
        <g transform="translate({x - 3 - 5 * release - Math.max(0, done - i - 1) * 2.5} {5 * release}) rotate(-64) scale(.5 {.24 + .42 * release})">
          {@render baguetteSlice(0)}
        </g>
      {/if}
    {/each}
    {#if done === loafCuts.length}
      <g transform="translate(68 0) rotate(-64) scale(.41 .51)">{@render baguetteSlice(0)}</g>
    {/if}
    {#if p < 1}
      <g opacity={1 - ease(p, .92, .99)}><ChefKnife transform={`translate(${bladeX + 9} ${-34 + 35 * (ease(f, .03, .5) - ease(f, .56, .8))}) rotate(-79) scale(.83)`} /></g>
    {/if}
  </g>
{/snippet}

{#snippet toastInOven()}
  {@const front = ease(p, .33, .42) - ease(p, .65, .71) + ease(p, .92, .99)}
  {@const closed = ease(p, .005, .07) - ease(p, .26, .33) + ease(p, .71, .76) - ease(p, .85, .92)}
  <KitchenOven heat={1} door={1 - closed} setting="Toast">
    <g transform="translate(160 {116 + front * 25}) scale({.83 + front * .14})">
      <path d="M-87 -9 H87 L100 4 V10 Q97 13 92 13 H-94 Q-100 13 -100 8 V5Z" fill="#83969b" stroke="#455762" />
      <path d="M-86 -10 H86 L98 5 H-98Z" fill="#b9c9c6" stroke="#6e8385" />
      {#each [-45, 44] as x, i (x)}
        {@const local = part(p, .413 + i * .12, .533 + i * .12)}
        {@const flip = ease(local, .17, .78)}
        {@const y = -4 - 20 * Math.sin(Math.PI * flip)}
        <g transform="translate({x} {y}) scale(.89 {Math.max(.09, Math.abs(Math.cos(Math.PI * flip))) * .75})">
          {@render baguetteSlice(flip < .5 ? ease(p, .08, .27) : ease(p, .74, .88))}
        </g>
        {#if local > 0 && local < 1}
          <g transform="translate({x + 21} {y + 3 - 12 * (1 - ease(local, 0, .17) + ease(local, .78, 1))}) scale(.68)" opacity={ease(local, 0, .1) - ease(local, .86, 1)}>
            {@render tongs(1 - ease(local, .02, .17) + ease(local, .78, .92))}
          </g>
        {/if}
      {/each}
    </g>
  </KitchenOven>
{/snippet}

{#snippet platter(tomato: boolean, cheese: boolean)}
  <g transform="translate(159 143) scale(1.48 1.46)">{@render plate()}</g>
  {#each toastXs as x (x)}
    <g transform="translate({x} 137) scale(1.05)">{@render baguetteSlice(1)}</g>
    {#if tomato}<g transform="translate({x} 131)">{@render tomatoSlice()}</g>{/if}
    {#if cheese}<g transform="translate({x} {topY})">{@render cheeseSlice()}</g>{/if}
  {/each}
{/snippet}

{#snippet layer(cheese: boolean)}
  <g transform="translate(196 77) scale(.77 .9)">{@render plate()}</g>
  {@render platter(cheese, false)}
  {#each toastXs as x, i (x)}
    {@const local = part(p, .015 + .46 * i, .475 + .46 * i)}
    {@const move = ease(local, .17, .78)}
    {@const px = mix(172 + 48 * i, x, move)}
    {@const py = mix(71, cheese ? topY : 131, move) - 22 * Math.sin(Math.PI * move)}
    <g transform="translate({px} {py}) scale({mix(.78, 1, move)})">
      {#if cheese}{@render cheeseSlice()}{:else}{@render tomatoSlice()}{/if}
    </g>
    {#if local > 0 && local < 1}
      <g transform="translate({px + 17} {py + 3 - 13 * (1 - ease(local, 0, .17) + ease(local, .78, 1))}) scale(.72)" opacity={ease(local, 0, .07) - ease(local, .91, 1)}>
        {@render tongs(1 - ease(local, .03, .17) + ease(local, .78, .93))}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet herb(i: number)}
  {#if i < 5}
    <path d="M-7 2 Q-4 -5 1 -2 Q5 1 8 -3 Q7 3 2 2 Q-3 0 -5 4Z" fill={i % 2 ? "#74a34f" : "#458044"} stroke="#416b3b" stroke-width=".65" />
  {:else}
    <path d="M-2 0 l1 -2 3 1 -1 2Z M3 2 l2 -1 1 2 -2 1Z" fill="#81804a" stroke="none" />
  {/if}
{/snippet}

{#snippet herbs(scatter: boolean)}
  {#each toastXs as x, j (x)}
    {@const local = scatter ? part(p, .02 + j * .47, .49 + j * .47) : 1}
    {@const sourceX = x + mix(-18, 19, part(local, .13, .72))}
    {#each garnish as [dx, dy, a], i (dx)}
      {@const released = .13 + .59 * i / (garnish.length - 1)}
      {@const drop = part(local, released, released + .21)}
      {#if drop > 0}
        <g transform="translate({x + mix(-18 + 37 * i / (garnish.length - 1), dx, drop)} {mix(76, topY + dy, drop * drop)}) rotate({a + 45 * (1 - drop)})">{@render herb(i)}</g>
      {/if}
    {/each}
    {#if scatter && local > 0 && local < 1}
      <g transform="translate({sourceX + 4} {72 - 8 * (1 - ease(local, 0, .12) + ease(local, .76, .98))}) rotate({-14 - 18 * ease(local, .1, .74)}) scale(.82)" opacity={ease(local, 0, .1) - ease(local, .78, .98)}>
        {@render spoon()}
        {#each garnish as [dx, dy], i (dx)}{#if local < .13 + .59 * i / (garnish.length - 1)}<g transform="translate({dx * .33} {dy * .5}) scale(.62)">{@render herb(i)}</g>{/if}{/each}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet dressing()}
  {@const stir = ease(p, .27, .88)}
  {@const tip = ease(p, .05, .13) - ease(p, .21, .3)}
  {@const pour = ease(p, .105, .13) - ease(p, .205, .23)}
  {@const vinegar = ease(p, .12, .23)}
  {@const pooled = vinegar * (1 - stir)}
  <g transform="translate(155 118)">
    {@render bowl()}
    <ellipse rx="60" ry="12.5" fill="#e9c252" stroke="#c5a048" />
    <ellipse rx="60" ry="12.5" fill="#886039" opacity={stir} stroke="none" />
    {#if pooled > 0}
      <ellipse cx={mix(-15, 1, stir)} cy="0" rx={26 * pooled} ry={8 * pooled} fill="#5b3226" stroke="none" />
    {/if}
    <g fill="none" stroke-linecap="round">
      <path d="M-44 -4 q8 -4 17 -4 M22 6 q9 -1 15 -3" stroke="#f1d777" stroke-width="2.2" />
      {#if stir > 0}<path d="M-35 2 q-4 -6 19 -7 t34 3 q5 4 -9 5" stroke="#68432d" stroke-width="2.8" opacity={.8 * (1 - stir)} />{/if}
    </g>
  </g>
  {#if p < .33}
    <g opacity={1 - ease(p, .23, .33)}>
      <g transform="translate({135 - 40 * ease(p, .24, .33)} {61 - 30 * ease(p, .24, .33)}) rotate({-107 + 67 * tip})">
        <!-- Flask lip at the origin; dark balsamic visible through amber glass. -->
        <path d="M-5 0 v-15 q-13 -6 -13 -16 v-18 q0 -5 5 -5 h26 q5 0 5 5 v18 q0 10 -13 16 V0Z" fill="#b3a68a" stroke="#5d5648" />
        <path d="M-15 -46 h30 v15 q0 6 -7 10 H-8 q-7 -5 -7 -10Z" fill="#583824" stroke="none" />
        <path d="M-6 0 H6 M-11 -41 v9" fill="none" stroke="#e7dbb2" stroke-width="2.5" />
      </g>
      {#if pour > 0}<path d="M135 61 Q140 80 140 {61 + 56 * ease(p, .105, .125)}" stroke="#67412c" fill="none" stroke-width={3.6 * pour} />{/if}
    </g>
  {/if}
  {#if p > .23 && p < .98}
    {@const phase = part(p, .32, .85) * Math.PI * 4}
    {@const lift = 1 - ease(p, .23, .33) + ease(p, .84, .98)}
    <g transform="translate({154 + 24 * Math.sin(phase)} {116 + 4 * Math.cos(phase) - 36 * lift}) rotate({24 + 10 * Math.cos(phase)}) scale(.86)" opacity={ease(p, .23, .31) - ease(p, .89, .98)}><BalloonWhisk /></g>
  {/if}
{/snippet}

{#snippet drizzle(pouring: boolean)}
  {#if pouring}
    <g transform="translate(190 71) scale(.55)">{@render bowl()}<ellipse rx="59" ry="12.5" fill="#886039" stroke="none" /></g>
  {/if}
  {#each toastXs as x, i (x)}
    {@const local = pouring ? part(p, .015 + i * .47, .485 + i * .47) : 1}
    {@const run = part(local, .36, .81)}
    {@const scoop = ease(local, .08, .32)}
    {@const sx = mix(190, x - 24 + 48 * run, scoop)}
    {@const sy = mix(70, 81, scoop) - 24 * Math.sin(Math.PI * scoop)}
    {#if run > 0}
      <path transform="translate({x} {topY + 2})" d={zigzag} pathLength="1" stroke="#745037" stroke-width="2.8" stroke-dasharray="{run} 1" fill="none" />
    {/if}
    {#if pouring && local > 0 && local < 1}
      {@const flow = ease(local, .31, .36) - ease(local, .81, .86)}
      {#if flow > 0}<path d="M{sx} {sy} Q{sx + 1.2} {sy + 14} {sx} {mix(sy, topY + 2 + trailY(run), ease(local, .31, .36))}" fill="none" stroke="#916538" stroke-width={2.6 * flow} />{/if}
      <g transform="translate({sx + 6} {sy - 2 - 20 * ease(local, .86, 1)}) rotate({-16 - 16 * scoop}) scale(.67)" opacity={ease(local, 0, .06) - ease(local, .88, 1)}>
        {@render spoon()}
        <ellipse rx={10 * (1 - run)} ry={4.6 * (1 - run)} fill="#815839" stroke="none" />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet season()}
  {#each [false, true] as pepper, pass (pepper)}
    {#each toastXs as x, j (x)}
      {@const local = part(p, .015 + pass * .48 + j * .235, .25 + pass * .48 + j * .235)}
      {@const sweep = part(local, .1, .72)}
      {#each grains as grain, i (grain)}
        {@const start = .1 + .62 * i / (grains.length - 1)}
        {@const fall = part(local, start, start + .23)}
        {#if fall > 0}
          <g transform="translate({x + grain.x} {mix(65, topY + (pepper ? -grain.y : grain.y), fall * fall)}) rotate({grain.angle})">
            {#if pepper}<path d="M-1.6 -.8 l1.6 -.8 1.7 1.3 -.5 1.2 -1.9 .1Z" fill="#50433a" stroke="none" />
            {:else}<path d="M-1.8 0 l1.5 -1.7 2.1 1.1 -.7 2.4Z" fill="#fffcec" stroke="#afa998" stroke-width=".65" />{/if}
          </g>
        {/if}
      {/each}
      {#if local > 0 && local < 1}
        <g opacity={ease(local, 0, .09) - ease(local, .8, .99)}>{@render shaker(x + mix(-24, 24, sweep), pepper, local)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

<g stroke="#493f34" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    {@render breadCut()}
  {:else if step === 2}
    {@render toastInOven()}
  {:else if step === 3 || step === 5 || step === 7}
    {@render board()}
    <g transform="translate(168 121) scale(1.55)">
      {#if step === 3}<Slices progress={p} whole={roma} section={tomatoSection} count={6} />
      {:else if step === 5}<Slices progress={p} whole={mozzarella} section={cheeseSection} count={6} />
      {:else}<Slices progress={p} whole={basilStack} section={basilSection} count={10} />{/if}
    </g>
  {:else if step === 4 || step === 6}
    {@render layer(step === 6)}
  {:else if step === 9}
    {@render dressing()}
  {:else if step === 8 || step === 10 || step === 11}
    {@render platter(true, true)}
    {@render herbs(step === 8)}
    {#if step >= 10}{@render drizzle(step === 10)}{/if}
    {#if step === 11}{@render season()}{/if}
  {/if}
</g>
