<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { noodles } from './LazankiWithSauerkrautAndSausageFood.svelte';

  const plates = [{ x: 84, y: 139 }, { x: 235, y: 148 }];
  const portions = plates.map((dish, side) => {
    const pieces = noodles.filter(s => s.i % 2 === side);
    // The noodle stays identifiable as it travels from the pot to its serving.
    return sites(pieces.length).map((spot, j) => ({
      ...pieces[j], side, orderOnPlate: j / (pieces.length - 1),
      px: dish.x + 42 * spot.x, py: dish.y - 5 + 9 * spot.y - 4 * (1 - spot.x * spot.x),
    })).sort((a, b) => a.py - b.py);
  });
  const crumbs = sites(24);
  const crystals = sites(40);
  const cinnamon = sites(18);
</script>

<script lang="ts">
  import PastaWater from './LazankiWithSauerkrautAndSausageWater.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { colander, bite } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { curd, plate, steam } from './PierogiFood.svelte';
  import { mix, part, ease, spoon } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();

  function potY(x: number, y: number) { return 9 * y - 4 * (1 - x * x); }
  function scrapeTime(side: number) { return part(p, .035 + .49 * side, .438 + .49 * side); }
  function sprinkleTime(spice: boolean, side: number) {
    return part(p, (spice ? .51 : .015) + .238 * side, (spice ? .72 : .232) + .238 * side);
  }
</script>

{#snippet noodle(shine: number)}
  {@render bite('pasta', 0, 1)}
  {#if shine > 0}
    <g opacity={shine}>
      <path d="M-9 -3.6 Q-5 -6 2.8 -7.5 L9.5 .2 Q4 .8 -2.8 4.2Z" fill="#edb748" fill-opacity=".48" stroke="none" />
      <path d="M-7 -3 Q-4 -5 1 -5.3 M1 2.8 L5 .8" stroke="#fff4b1" stroke-width="1.7" fill="none" />
    </g>
  {/if}
{/snippet}

{#snippet butterPool(left: number, right: number, remaining = 1)}
  {#each [left, right] as melt, i (i)}
    {#if melt * remaining > 0}
      <g transform="translate({i ? 175 : 145} {i ? 113 : 111}) scale({Math.sqrt(melt * remaining)})">
        <path d="M-31 0 Q-30 -6 -16 -7 Q-5 -10 8 -8 Q20 -7 28 -4 Q35 .5 25 4 Q10 9 -3 8 Q-22 8 -30 4Z" fill="#edb93f" stroke="#c69636" stroke-width="1" />
        <path d="M-23 -2 q8 -4 17 -4 m13 11 q9 -1 13 -3" fill="none" stroke="#ffe89a" stroke-width="1.8" />
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet meltButter()}
  {@const add = part(p, .02, .59)}
  {@const left = ease(p, .275, .71)}
  {@const right = ease(p, .485, .94)}
  {@render burner(160, 168, .54)}<SoupVessel />
  {@render butterPool(left, right)}
  {#if add < 1}<g transform={tipPose(add, 138, 64, 36, 67)}>{@render plate()}</g>{/if}
  {#each [0, 1] as i (i)}
    {@const melt = i ? right : left}
    {#if melt < 1}
      <g transform="{feedPose(add, 138, 64, 36, i ? -.43 : .42, i ? -.24 : .22, i, i ? 175 : 145, i ? 113 : 111)} scale({.78 * (1 - melt)} {.81 * (1 - melt)})">{@render butter()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet tossPasta()}
  {@const add = part(p, .015, .475)}
  {@const toss = part(p, .475, .94)}
  {@const beat = (2 * toss) % 1}
  {@const flick = Math.sin(Math.PI * part(beat, 0, .38)) ** 2}
  {@const settle = Math.sin(Math.PI * part(beat, .38, 1)) ** 2}
  {@const coat = .55 * ease(toss, .32, .48) + .45 * ease(toss, .81, .97)}
  {@render burner(160, 168, 0)}
  <g transform="translate({160 + 5 * flick - 2 * settle} {112 - 7 * flick}) rotate({-7 * flick + 3 * settle}) translate(-160 -112)">
    <SoupVessel />{@render butterPool(1, 1, 1 - .98 * coat)}
    {#if add < 1}<g transform={tipPose(add, 139, 66, 47, 60)}>{@render colander()}</g>{/if}
    {#each noodles as s (s.key)}
      {@const flight = part(beat, .09 + .04 * (s.i % 4), .7 + .05 * (s.i % 5))}
      {@const arc = 4 * flight * (1 - flight)}
      <g transform="{feedPose(add, 139, 66, 47, s.x, s.y, s.order, 160 + 48 * s.x, 112 + potY(s.x, s.y))} translate({arc * (5 + 6 * s.x)} {-arc * (16 + 5 * (s.i % 7))}) rotate({s.angle + arc * (16 + .8 * s.angle)}) scale(.89)">
        {@render noodle(coat)}
      </g>
    {/each}
  </g>
  <g transform="translate(179 90)">{@render steam(p, .34 * (1 - flick))}</g>
{/snippet}

{#snippet dishes()}
  {#each plates as d (d.x)}<g transform="translate({d.x} {d.y})">{@render plate()}</g>{/each}
{/snippet}

{#snippet stillPasta()}
  {#each portions as portion, side (side)}
    {#each portion as s (s.key)}
      <g transform="translate({s.px} {s.py}) rotate({s.angle}) scale(1.05)">{@render noodle(1)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet divide()}
  {@const left = part(p, .02, .475)}
  {@const right = part(p, .475, .93)}
  {@const lean = (ease(right, .04, .24) - ease(right, .81, 1)) - (ease(left, .04, .24) - ease(left, .81, 1))}
  {@const leave = ease(p, .925, 1)}
  {@const angle = lean * 32}
  {@const a = angle * Math.PI / 180}
  {@const cx = 160 + 27 * lean}
  {@const cy = 67 - 65 * leave}
  {@render dishes()}
  {#if leave < 1}
    <g transform="translate({cx} {cy}) rotate({angle}) scale(.82) translate(-160 -112)" opacity={1 - leave}><SoupVessel /></g>
  {/if}
  {#each portions as portion, side (side)}
    {@const t = side ? right : left}
    {#each portion as s (s.key)}
      {@const release = .24 + .34 * s.orderOnPlate}
      {@const slip = ease(t, release - .15, release)}
      {@const fall = part(t, release, release + .22)}
      {@const dx = .82 * mix(48 * s.x, side ? 60 : -60, slip)}
      {@const dy = .82 * mix(potY(s.x, s.y), 0, slip)}
      {@const x = cx + dx * Math.cos(a) - dy * Math.sin(a)}
      {@const y = cy + dy * Math.cos(a) + dx * Math.sin(a)}
      <g transform="translate({mix(x, s.px, fall)} {mix(y, s.py, fall * fall)}) rotate({s.angle + angle * (1 - fall)}) scale({mix(.73, 1.05, fall)})">{@render noodle(1)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet twarog()}
  <path d="M-50 -2 l2 -12 7 -4 6 1 5 -4 8 2 6 -1 7 3 6 -.5 3 4 -.6 5 1.6 3.5 -4 3 -9 .5 -7 2 -9 -1 -6 1.5 -9 -1Z" fill="#fff7e2" stroke="#ad9b7c" stroke-width="1.4" />
  <path d="m-49 -7 9 2 9 -1.5 9 1 7 -2 6 .5 6 -3 -1.5 7 -8 2 -9 1.7 -10 -1 -8 1.5 -9 -1Z" fill="#e6d9ba" stroke="none" />
  <path d="m-43 -11 2 -2 3 .6 m7 -2 3 1 -1 2 m8 -5 2 -.6 2 1.3 m5 4 2 -1.3 2 1.5 m-26 7 2 -1 m15 -2 2 1" stroke="#c5b799" stroke-width="1.2" fill="none" />
{/snippet}

{#snippet crumble()}
  {@const across = ease(p, .444, .518)}
  {@const lip = mix(plates[0].x + 2, plates[1].x + 2, across)}
  {@const active = across < .5 ? 0 : 1}
  {@const cycles = 3 * scrapeTime(active)}
  {@const n = Math.min(2, Math.floor(cycles))}
  {@const f = cycles - n}
  {@const down = ease(f, .025, .24) - ease(f, .51, .79)}
  {@const used = (active * 3 + n + ease(f, .24, .54)) / 6}
  {@const leave = ease(p, .935, 1)}
  <g transform="translate({lip} {80 - 6 * Math.sin(Math.PI * across) - 25 * leave})" opacity={1 - leave}>
    <g transform="rotate(12) translate(-34 0) scale(.51 .36)">{@render plate()}</g>
    <clipPath id="{id}-fracture"><path d="M-59 -34 H.5 l-.6 10 1.4 4 -2.6 4.4 2.2 4.6 -2 3.8 2.3 4.3 -2 3.2 1 7 H-59Z" /></clipPath>
    {#if used < 1}<g clip-path="url(#{id}-fracture)"><g transform="translate({51.5 * used} -4) rotate(7)">{@render twarog()}</g></g>{/if}
    <g transform="translate({-5 + 6 * ease(f, .24, .53)} {-25 + 15 * down}) rotate(6) scale(.77)">{@render fork()}</g>
  </g>
{/snippet}

{#snippet cheeseOnPlates(still: boolean)}
  {#each plates as d, side (d.x)}
    {#each crumbs as s (s.i)}
      {@const stroke = Math.floor(s.i / 8)}
      {@const release = stroke + .24 + .032 * (s.i % 8)}
      {@const fall = still ? 1 : part(3 * scrapeTime(side), release, release + .51)}
      {#if fall > 0}
        <g transform="translate({mix(d.x + 2, d.x + 43 * s.x, fall)} {mix(70, d.y - 11 + 9 * s.y, fall * fall)}) rotate({s.angle * fall}) scale({.61 + .105 * (s.i % 4)})">{@render curd()}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet seasoning(spice: boolean, side: number)}
  {@const d = plates[side]}
  {@const t = sprinkleTime(spice, side)}
  {@const add = ease(t, .14, .70)}
  {@const exit = ease(t, .76, .99)}
  {@const y = d.y - 62}
  {#if t > 0 && t < 1}
    <g opacity={ease(t, 0, .09) - exit} transform="translate({d.x - 26 + 51 * add + exit * 12} {y - 12 * (1 - ease(t, 0, .13)) - 17 * exit}) rotate({-24 * ease(t, .08, .27) + 6 * Math.sin(t * 7 * Math.PI)}) scale({spice ? .65 : .92})">
      {@render spoon()}
      {#if add < 1}
        <g transform="scale({Math.sqrt(1 - add) * (spice ? .62 : 1)} {(1 - add) * (spice ? .4 : 1)})">
          <path d="M-12 1 q0 -3 4 -5 q4 -4 8 -4 q6 -.5 10 4 q1.5 2 -2 3.4 q-10 5.2 -20 1.6Z" fill={spice ? '#ab6337' : '#fffaf0'} stroke={spice ? '#8a4c30' : '#cbbda3'} stroke-width="1" />
          <path d="m-7 -2 1 -.6 m4 -2 1 -.6 m4 .2 .8 -.6" stroke={spice ? '#d59459' : '#d6cbb6'} fill="none" stroke-width="1" />
        </g>
      {/if}
    </g>
  {/if}
  {#each spice ? cinnamon : crystals as s (s.i)}
    {@const release = .15 + (s.x + 1) * .266}
    {@const fall = part(t, release, release + .222)}
    {#if fall > 0}
      <g transform="translate({mix(d.x - 26 + 51 * ease(release, .14, .7) - 4, d.x + 42 * s.x, fall)} {mix(y + 1, d.y - 10 + 9 * s.y, fall * fall)}) rotate({s.angle})">
        {#if spice}<path d="M-1.6 0 l1.1 -1.1 2 .3 -.4 1.1 -1 .4Z m2.8 1 1 -.2 -.5 .7Z" fill="#a3623a" stroke="none" />
        {:else}<rect x="-1.15" y="-1.05" width="2.3" height="2.1" rx=".4" fill="#fffdf3" stroke="#c4b397" stroke-width=".45" />{/if}
      </g>
    {/if}
  {/each}
{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 2}
    <PastaWater step={step === 1 ? 13 : 14} progress={p} />
  {:else if step === 3}{@render meltButter()}
  {:else if step === 4}{@render tossPasta()}
  {:else if step === 5}{@render divide()}
  {:else if step === 6 || step === 7}
    {@render dishes()}{@render stillPasta()}
    {#if step === 6}{@render crumble()}{/if}
    {@render cheeseOnPlates(step === 7)}
    {#if step === 7}
      {#each plates as d, side (d.x)}
        {@render seasoning(false, side)}{@render seasoning(true, side)}
        <g transform="translate({d.x} {d.y - 17}) scale(.77)">{@render steam(p, .52 * ease(p, .76, .96))}</g>
      {/each}
    {/if}
  {/if}
</g>
