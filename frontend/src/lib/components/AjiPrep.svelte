<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { board, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { whole, half } from './PotatoSaladFood.svelte';
  import { meat, bone, chile, cleanedChile, aromatic, pot, eggFace } from './AjiFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const potatoes = [[84, 105], [155, 103], [226, 105], [93, 143], [165, 143], [235, 143]];
  // Rows follow the breast's grain; each fork stroke separates a few short fibres.
  const fibres = Array.from({ length: 18 }, (_, i) => ({
    i, col: i % 3, row: Math.floor(i / 3), x: -45 + (i % 3) * 30, y: -27 + Math.floor(i / 3) * 9,
  }));
  const cutXs = [71, 79, 87, 95, 103, 134, 144, 154, 164, 174, 184, 213, 221, 229, 237, 245];
  const groups = [{ kind: 0, lo: 0, hi: 4 }, { kind: 1, lo: 5, hi: 10 }, { kind: 2, lo: 11, hi: 15 }];
</script>

{#snippet shred()}
  {@const lift = ease(p, .03, .31)}
  {@const deBone = ease(p, .32, .5)}
  {@const pull = part(p, .5, .96) * 3}
  {@const stroke = Math.min(2, Math.floor(pull))}
  {@const beat = pull - stroke}
  {@const tug = ease(beat, .13, .67) - ease(beat, .7, 1)}
  {@const x = mix(75, 186, lift)}
  {@const y = mix(105, 127, lift) - 48 * Math.sin(Math.PI * lift)}
  <g transform="translate(64 113) scale(.71) translate(-160 -116)">{@render pot('#d7ad65', false)}</g>
  <g transform="translate(205 129) scale(.72 .85) translate(-160 -124)">{@render board()}</g>
  <g transform="translate({x} {y})">
    <g transform="translate({22 + 37 * deBone} {2 + 22 * deBone}) rotate({-17 + 34 * deBone}) scale(.78)">{@render bone()}</g>
    {#each fibres as f (f.i)}
      {@const away = ease(pull, (2 - f.col) + .13, (2 - f.col) + .67)}
      {@const dx = (f.col * 9 - 5 + (f.row % 3) * 4) * away}
      {@const dy = (-10 + 3.8 * f.row + (f.col % 2) * 3) * away}
      <clipPath id="{id}-f{f.i}"><path d="M{f.x} {f.y + 3}l15 -2l15 -3v9l-15 3l-15 2Z" /></clipPath>
      <g transform="translate({dx} {dy}) rotate({(f.row % 3 - 1) * 10 * away} {f.x + 15} {f.y + 4})">
        <g clip-path="url(#{id}-f{f.i})">{@render meat(1)}
          {#if away > 0}<path d="M{f.x + 3} {f.y + 4}l16 -3l8 -2" fill="none" stroke="#f7dfb9" stroke-width={1.7 * away} />{/if}
        </g>
      </g>
    {/each}
    <g transform="translate(-18 -4) rotate(-53) scale(.85)">{@render fork()}</g>
    {#if p >= .29 && p < .54}
      <g transform="translate({40 + 36 * deBone} {1 + 20 * deBone}) rotate(13) scale(.8)" opacity={ease(p,.29,.32) - ease(p,.5,.54)}>{@render fork()}</g>
    {:else if p >= .54}
      <g transform="translate({26 - 15 * stroke + 17 * tug} {-4 + 8 * Math.sin(beat * Math.PI)}) rotate({13 + tug * 11}) scale(.86)" opacity={1 - ease(p,.95,1)}>{@render fork()}</g>
    {/if}
  </g>
{/snippet}

{#snippet cleanChiles()}
  {@const cut = ease(p,.1,.38)}
  {@const open = ease(p,.37,.52)}
  {@const scrape = ease(p,.54,.87)}
  {@render board()}
  <g transform="translate(145 120) scale(1.48)">
    {#if open === 0}{@render chile()}{:else}
      <g transform="translate(0 {-11 * open}) scale(1 {1 - .38 * open})">{@render cleanedChile()}</g>
      <g transform="translate(0 {12 * open}) scale(1 {open * .71})">{@render cleanedChile()}</g>
      {#each [-1, 1] as side (side)}
        <g transform="translate({-5 + 63 * scrape} {side * 11 + 12 * scrape}) rotate({11 * scrape})" opacity={open}>
          <path d="M-30 -6q13 -2 29 5l12 2q-10 3 -24 -2l-18 -2Z" fill="#f3d9a1" stroke="#ca9857" stroke-width=".9" />
          {#each [-25, -19, -12, -5, 3] as x, i (x)}<ellipse cx={x + (i % 2) * 5 * scrape} cy={-3 + i * .8 + (i % 2) * (3 + 9 * scrape)} rx="2.2" ry="1.5" fill="#fff0c0" stroke="#b99056" stroke-width=".7" />{/each}
        </g>
      {/each}
    {/if}
    {#if p < .52}<g opacity={1 - open}><ChefKnife transform="translate({-38 + 81 * cut} {-5 - 24 * (1 - ease(p,0,.1)) - 18 * open}) scale(.62) translate(48 22)" /></g>{:else}
      <g transform="translate({-22 + 69 * scrape} {2 + 13 * scrape - 12 * ease(p,.89,1)}) rotate(-28) scale(.7)" opacity={1 - ease(p,.9,1)}>{@render spoon()}</g>
    {/if}
  </g>
{/snippet}

{#snippet minceAromatics()}
  {@const clock = part(p, .025, .96) * cutXs.length}
  {@const n = Math.min(cutXs.length - 1, Math.floor(clock))}
  {@const beat = clock - n}
  {@const done = Math.floor(clock + .5)}
  {@const kx = mix(cutXs[n], cutXs[Math.min(n + 1,cutXs.length - 1)], ease(beat,.78,1))}
  {@render board()}
  {#each groups as group (group.kind)}
    {#if done <= group.hi}
      {@const left = done <= group.lo ? cutXs[group.lo] - 25 : cutXs[done - 1]}
      <clipPath id="{id}-ar{group.kind}"><rect x={left} y="77" width={cutXs[group.hi] + 8 - left} height="76" /></clipPath>
      <g clip-path="url(#{id}-ar{group.kind})">
        {#if group.kind === 0}<g transform="translate(84 122) scale(.55) translate(-148 -118)">{@render peeledOnion()}</g>
        {:else if group.kind === 1}<g transform="translate(155 118) scale(.65)">{@render cleanedChile()}</g><g transform="translate(155 131) scale(.63)">{@render cleanedChile()}</g>
        {:else}<g transform="translate(219 126) rotate(-28) scale(.65)">{@render garlic()}</g><g transform="translate(237 122) rotate(35) scale(.7)">{@render garlic()}</g>{/if}
      </g>
    {/if}
    {#each cutXs as edge, i (edge)}
      {#if i >= group.lo && i <= group.hi && i < done}
        {@const release = ease(clock, i + .5, i + .88)}
        {#each [0,1,2,3,4,5] as j (j)}
          <g transform="translate({edge - 6 - release * (3 + j % 3) + (j % 2) * 4} {112 + Math.floor(j/2) * 7 + release * ((j%2) * 8 + 1)}) rotate({j * 33}) scale({group.kind === 2 ? .72 : .85})">{@render aromatic(group.kind)}</g>
        {/each}
      {/if}
    {/each}
  {/each}
  <ChefKnife transform="translate({kx + 12} {94 + 33 * (ease(beat,0,.5) - ease(beat,.55,.81))}) rotate(-93) scale(.65)" />
{/snippet}

{#snippet halvePotatoes()}
  {@const clock = part(p,.03,.96) * potatoes.length}
  {@const n = Math.min(potatoes.length - 1,Math.floor(clock))}
  {@const beat = clock - n}
  {@const next = potatoes[Math.min(n + 1,potatoes.length - 1)]}
  {@const shift = ease(beat,.8,1)}
  {@render board()}
  {#each potatoes as pt, i (pt)}
    {@const open = ease(clock,i+.5,i+.83)}
    <g transform="translate({pt[0]} {pt[1]}) scale(.91)">
      {#if open === 0}{@render whole()}{:else}
        <g transform="translate({-9 * open} 0) rotate({-10 * open})">{@render half(open,0)}</g>
        <g transform="translate({9 * open} {2 * open}) rotate({12 * open}) scale(-1 1)">{@render half(open,0)}</g>
      {/if}
    </g>
  {/each}
  <ChefKnife transform="translate({mix(potatoes[n][0], next[0], shift) + 10} {mix(potatoes[n][1],next[1],shift) - 30 + 32 * (ease(beat,0,.5)-ease(beat,.57,.84))}) rotate(-93) scale(.69)" />
{/snippet}

{#snippet quarterEgg()}
  {@const clock = part(p,.04,.96)*3}
  {@const n = Math.min(2,Math.floor(clock))}
  {@const beat = clock - n}
  {@const shift = ease(beat,.8,1)}
  {@const first = ease(clock,.5,.83)}
  {@const cuts = [157,110,204]}
  {@render board()}
  <g transform="translate(157 119)">
    {#if !first}{@render eggFace(false)}{:else}
      {#each [-1,1] as side, i (side)}
        {@const second = ease(clock, i + 1.5, i + 1.84)}
        <g transform="translate({side * 47 * first} 0) scale({.5 + .5 * first} 1)">
          {#each [-1,1] as quarter (quarter)}
            <clipPath id="{id}-egg{side}-{quarter}"><rect x={quarter === -1 ? -24 : 0} y="-30" width="24" height="59" /></clipPath>
            <g transform="translate({quarter * 9 * second} {quarter * second * 3}) rotate({quarter * 17 * second})">
              <g clip-path="url(#{id}-egg{side}-{quarter})">{@render eggFace(true)}</g>
              {#if second > 0}<path d="M0 -28Q{-quarter * 11 * second} -9 0 26" fill="#eee5c9" stroke="#b0a387" stroke-width="1" />{/if}
            </g>
          {/each}
        </g>
      {/each}
    {/if}
  </g>
  <ChefKnife transform="translate({mix(cuts[n],cuts[Math.min(n + 1,2)],shift) + 21} {85 + 39 * (ease(beat,.02,.5)-ease(beat,.59,.85))}) rotate(-90) scale(1.05)" />
{/snippet}

{#if step === 3}{@render shred()}
{:else if step === 4}{@render cleanChiles()}
{:else if step === 5}{@render minceAromatics()}
{:else if step === 15}{@render halvePotatoes()}
{:else if step === 16}{@render quarterEgg()}{/if}
