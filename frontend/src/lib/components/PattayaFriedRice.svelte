<svelte:options namespace="svg" />

<script lang="ts">
  import PattayaPrep from "./PattayaPrep.svelte";
  import PattayaWok, { friedMound } from "./PattayaWok.svelte";
  import Skillet from "./Skillet.svelte";
  import BalloonWhisk from "./BalloonWhisk.svelte";
  import { burner } from "./KitchenWok.svelte";
  import { ease, part, mix, bowl, spoon } from "./ZucchiniKitchen.svelte";
  import { spatula } from "./ZucchiniFrying.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { oilBottle, steam } from "./ChickenCouscousTools.svelte";
  import { yolk } from "./CarbonaraEggs.svelte";

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [0, -1, 1];
  const rim = 'M-85 0 Q-89 -6 -76 -11 C-67 -20 -45 -23 -29 -25 Q-16 -28 -3 -26 Q18 -29 34 -24 C52 -23 69 -17 78 -11 Q90 -5 85 3 Q81 11 67 15 C54 22 32 23 19 25 Q2 28 -12 25 Q-33 27 -52 20 Q-78 16 -85 5Z';

  function panel(t: number, col: number, row: number) {
    const side = col === -1 ? ease(t, .025, .24) : col === 1 ? ease(t, .26, .48) : 0;
    const end = row === -1 ? ease(t, .50, .72) : row === 1 ? ease(t, .74, .96) : 0;
    // Reflect each flap through its hinge. The outside edge rises over the ball of rice;
    // the corners follow both hinges when the last two flaps are turned in.
    const cx = col * 32, cy = row * 9;
    const a = Math.cos(Math.PI * side), d = Math.cos(Math.PI * end);
    const liftX = -col * (.36 * Math.sin(Math.PI * side) + .27 * side);
    const liftY = -row * (.80 * Math.sin(Math.PI * end) + .91 * end);
    return { moved: side > 0 || end > 0,
      matrix: `matrix(${a} ${liftX} 0 ${d + liftY} ${cx * (1 - a)} ${-cx * liftX + cy * (1 - d - liftY)})` };
  }
</script>

{#snippet oil(amount: number)}
  {#if amount > 0}<g transform="translate(146 120) scale({amount})">
    <path d="M-61 1 C-56 -8 -33 -7 -23 -10 Q-6 -15 10 -9 C28 -10 49 -6 57 -1 Q61 4 48 7 Q35 10 21 9 Q3 16 -15 10 Q-39 11 -53 8 Q-63 7 -61 1Z" fill="#b9954d" stroke="#90783e" stroke-width="1.3" />
    <path d="M-50 1 q9 -4 23 -4 M23 6 q12 0 19 -3" fill="none" stroke="#efda83" stroke-width="1.9" />
  </g>{/if}
{/snippet}

{#snippet eggBowl(amount: number, beaten: number, t: number)}
  {@render bowl()}
  {#if amount > 0}
    <g transform="scale({.55 + .45 * amount} {amount})">
      <ellipse rx="63" ry="13" fill="hsl({49 - 7 * beaten} {43 + 34 * beaten}% {80 - 20 * beaten}%)" stroke="#c2ab6a" stroke-width="1.3" />
      {@render yolk(-20 + 13 * beaten, -2, 1.28 * (1 - beaten))}
      {@render yolk(21 - 11 * beaten, .7, 1.28 * (1 - beaten))}
      <g fill="none" stroke="#fff0b0" stroke-width="2.3" opacity={.5 + .35 * Math.sin(t * Math.PI)}>
        <path d="M-46 2 Q-38 7 -20 7 M23 -6 q12 -.3 18 2" />
        {#if beaten > 0 && beaten < 1}<path d="M-30 -3 Q-7 -10 18 -4 Q35 2 14 5 Q-2 7 -10 4" opacity={Math.sin(Math.PI * beaten)} transform="translate({4 * Math.sin(t * Math.PI * 8)} 0)" />{/if}
      </g>
    </g>
  {/if}
{/snippet}

{#snippet omelette(brown: number, set: number)}
  <path d={rim} transform="translate(0 1.8)" fill="hsl({42 - 12 * set} 65% {59 - 17 * set}%)" stroke="#a47836" stroke-width="1.5" />
  <path d={rim} fill="hsl({44 - 3 * brown} 87% {mix(58, 72, set) - 6 * brown}%)" stroke="hsl({42 - 8 * set} 59% {57 - set * 7}%)" stroke-width="1.5" />
  <g fill="#fbe3a2" stroke="none" opacity={set}>
    <path d="M-65 -3 q4 -4 13 -4 q6 1 4 3 q-10 4 -17 1Z M17 11 q8 -4 15 -2 q2 3 -8 5 q-6 1 -7 -3Z M-26 -17 q7 -3 13 -2 l-4 3Z M47 0 q8 -5 13 -2 q-3 4 -13 2Z" />
  </g>
  <g fill="#c78238" stroke="none" opacity={brown * .85}>
    <path d="M-71 2 q4 -6 11 -5 q4 2 1 4 q-4 -.5 -7 2Z M-51 -12 q7 -6 15 -4 q2 2 -4 4 q-5 3 -11 0Z M-56 12 q6 -5 15 -2 l-2 3 q-8 3 -13 -1Z M-21 -10 q4 -6 14 -6 l4 2 q-1 3 -9 3 l-5 3Z M3 9 q3 -4 9 -3 q4 2 -2 5 l-7 0Z M20 -19 q7 -4 14 0 l-4 2Z M32 -4 q2 -5 9 -5 q5 1 1 4 q-7 4 -10 1Z M47 12 q3 -5 10 -5 q5 1 1 4 q-7 4 -11 1Z M59 -9 q4 -4 10 -1 l-4 3Z" />
  </g>
  <path d="M-72 7 q8 4 17 6 M33 -19 q13 1 20 5 M-12 21 q8 1 15 -1" fill="none" stroke={brown ? '#d29845' : '#f7d789'} stroke-width="1.6" opacity={set} />
{/snippet}

{#snippet sheetPanel(x: number, y: number, matrix: string)}
  <g transform={matrix}><g clip-path="url(#{id}-flap{x + 1}{y + 1})"><use href="#{id}-omelette" /></g></g>
{/snippet}

{#snippet folding(t: number)}
  <defs>
    <g id="{id}-omelette">{@render omelette(1, 1)}</g>
    {#each rows as row (row)}
      {#each rows as col (col)}
        <clipPath id="{id}-flap{col + 1}{row + 1}"><rect x={col === -1 ? -91 : col === 1 ? 32 : -32} y={row === -1 ? -35 : row === 1 ? 9 : -9} width={col === 0 ? 64 : 59} height={row === 0 ? 18 : 26} /></clipPath>
      {/each}
    {/each}
  </defs>
  {#each rows as row (row)}{#each rows as col (col)}
    {@const cell = panel(t, col, row)}
    {#if !cell.moved}{@render sheetPanel(col, row, cell.matrix)}{/if}
  {/each}{/each}
  <g transform="translate(0 -2) scale(.75)">{@render friedMound()}</g>
  {#each rows as row (row)}{#each rows as col (col)}
    {@const cell = panel(t, col, row)}
    {#if cell.moved}{@render sheetPanel(col, row, cell.matrix)}{/if}
  {/each}{/each}
{/snippet}

{#snippet foldTurner(t: number)}
  {@const quarter = Math.min(3, Math.floor(t * 4))}
  {@const pos = [[-79, 0, -13, -16, -1], [79, 0, 13, -16, 1], [0, -25, 0, -7, -1], [0, 25, 0, -17, 1]][quarter]}
  {@const f = part(t * 4 - quarter)}
  {@const enter = ease(f, 0, .13)}
  {@const pull = ease(f, .16, .79)}
  {@const exit = ease(f, .77, 1)}
  {#if f > 0 && f < 1}<g opacity={Math.min(enter, 1 - exit)} transform="translate({mix(pos[0], pos[2], pull) + 10 * pos[4] * (1 - enter + exit)} {mix(pos[1], pos[3], pull) - 11 * Math.sin(Math.PI * pull) - 8 * exit}) scale({pos[4] * .61} .61)">{@render spatula()}</g>{/if}
{/snippet}

{#snippet parcel()}
  <path d="M-33 1 Q-33 -6 -28 -10 Q-25 -18 -14 -22 Q0 -27 13 -23 Q26 -21 29 -15 Q34 -11 35 -3 L34 4 Q27 10 13 10 Q-4 14 -22 9 Q-32 8 -33 1Z" fill="#e8b254" stroke="#a17134" stroke-width="1.8" />
  <path d="M-30 -2 Q-27 -12 -15 -19 Q-4 -24 7 -22 Q17 -20 19 -17 Q19 -14 12 -14 Q-12 -20 -26 -2Z" fill="#f7d57a" stroke="none" />
  <g fill="#c2883f" stroke="none"><path d="M-22 -8 q2 -6 9 -5 l1 2 -5 3Z M5 -17 q4 -3 8 0 l-3 2Z M-8 1 q4 -5 10 -4 l1 2 -6 3Z M16 -2 q3 -4 7 -2 l-2 3Z" /></g>
  <path d="M-29 1 q3 3 8 3 M16 6 q8 -1 12 -4" fill="none" stroke="#c68c40" stroke-width="1.45" />
{/snippet}

{#snippet upsideDownPlate()}
  <path d="M-92 0 Q-90 -17 -45 -23 Q1 -29 48 -22 Q91 -15 92 -1 Q86 18 22 21 Q-53 24 -85 8Z" fill="#c4d2c8" stroke="#748f8e" />
  <ellipse cy="-3" rx="41" ry="11" fill="#a2b9b1" stroke="#7c9992" stroke-width="1.8" />
  <ellipse cy="-5.5" rx="39" ry="10" fill="#d5ded2" stroke="#a7b9ae" stroke-width="1.5" />
{/snippet}

<g stroke="#41382d" stroke-width="2.15" stroke-linecap="round" stroke-linejoin="round">
  {#if step <= 5}
    <PattayaPrep {step} progress={p} />
  {:else if step <= 9}
    <PattayaWok {step} progress={p} />
  {:else if step === 10}
    <g transform="translate(0 -10)">{@render burner(.35 + .29 * ease(p, .16, .82))}</g>
    <Skillet />
    {@render oil(ease(p, .16, .63))}
    {@render oilBottle(p * .31)}
  {:else if step === 11}
    {@const blend = ease(p, .19, .86)}
    {@const contact = ease(p, .02, .15) - ease(p, .86, .98)}
    {@const stroke = Math.sin(8 * Math.PI * part(p, .16, .86))}
    <g transform="translate(149 116) scale(1.13)">{@render eggBowl(1, blend, p)}</g>
    <g transform="translate({149 + 31 * stroke + 21 * (1 - contact)} {117 - 34 * (1 - contact) + 3 * Math.cos(p * 18) * contact}) rotate({27 + 14 * stroke})"><BalloonWhisk /></g>
  {:else if step === 12}
    {@const tip = ease(p, .015, .18) - ease(p, .48, .64)}
    {@const pool = ease(p, .20, .58)}
    {@const spread = ease(p, .36, .74)}
    {@const set = ease(p, .57, .96)}
    {@const tilt = (ease(p, .36, .5) - ease(p, .50, .72)) * 5 - (ease(p, .50, .63) - ease(p, .63, .78)) * 4}
    <g transform="translate(0 -10)">{@render burner(.64)}</g>
    <g transform="rotate({tilt} 146 120)">
      <Skillet />{@render oil(1)}
      {#if pool > 0}<g transform="translate({mix(112, 146, spread)} 120) scale({pool * mix(.35, 1, spread)} {pool * mix(.55, 1, spread)})">{@render omelette(0, set)}</g>{/if}
    </g>
    {@const away = ease(p, .54, .71)}
    {@const angle = 45 * tip * Math.PI / 180}
    {@const lipX = 85 + 37 * Math.cos(angle)}
    {@const lipY = 47 + 37 * Math.sin(angle)}
    {@const head = part(p, .16, .215)}
    {@const tail = part(p, .45, .505)}
    {#if head > tail}<path d="M{mix(lipX, 112, tail)} {mix(lipY, 121, tail)} Q{lipX + 1} {mix(lipY, 121, (head + tail) / 2)} {mix(lipX, 112, head)} {mix(lipY, 121, head)}" fill="none" stroke="#e9b33f" stroke-width="6" />{/if}
    {#if away < 1}<g transform="translate({85 - 52 * away} {47 - 30 * away}) rotate({45 * tip}) scale(.54)" opacity={1 - away}>{@render eggBowl(1 - ease(p, .16, .46), 1, 1)}</g>{/if}
  {:else if step === 13}
    {@const slide = ease(p, .02, .24) - ease(p, .72, .9)}
    {@const lift = ease(p, .23, .42) - ease(p, .59, .77)}
    {@const flip = ease(p, .34, .68)}
    <g transform="translate(0 -10)">{@render burner(.64)}</g><Skillet />
    {@render oil(1)}
    {#if slide > 0}<g transform="translate({230 - 62 * slide} {117 - 47 * lift}) rotate({-14 * lift}) scale(.91)" opacity={Math.min(1, slide * 4)}>{@render spatula()}</g>{/if}
    <g transform="translate(146 {120 - 46 * lift}) rotate({-7 * Math.sin(Math.PI * flip)}) scale(1 {Math.max(.055, Math.abs(Math.cos(Math.PI * flip)))})">{@render omelette(Number(flip >= .5), 1)}</g>
  {:else if step === 14}
    {@const carry = ease(p, .04, .52)}
    {@const settle = ease(p, .52, .69)}
    {@const leave = ease(p, .63, .92)}
    {@const x = mix(210, 146, carry)}
    {@const y = mix(61, 110, carry) + 8 * settle}
    <Skillet />
    <g transform="translate(146 120)">{@render omelette(1, 1)}</g>
    {#if leave < 1}<g opacity={1 - leave} transform="translate({x + 63 * leave} {y + 7 - 20 * leave}) rotate({6 + 13 * settle}) scale(1.83 1.15)">{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) scale(.75)">{@render friedMound()}</g>
  {:else if step === 15}
    <Skillet /><g transform="translate(146 120)">{@render folding(p)}{@render foldTurner(p)}</g>
  {:else if step === 16}
    {@const cover = ease(p, .025, .28)}
    {@const turn = ease(p, .31, .62)}
    {@const release = ease(p, .64, .93)}
    {@const lift = Math.sin(Math.PI * turn) * 28}
    <g transform="translate(146 {120 - lift}) scale(1 {Math.max(.045, Math.abs(Math.cos(Math.PI * turn)))})">
      {#if turn < .5}
        <g transform="translate(-146 -120)"><Skillet /></g>
        {@render folding(1)}
        <g transform="translate({mix(-39, 0, cover)} {mix(-77, -10, cover)}) scale(1.12)">{@render upsideDownPlate()}</g>
      {:else}
        <g transform="translate(0 6) scale(1.15)">{@render plate()}</g>
        {@render parcel()}
        {#if release < 1}
          <g transform="translate({52 * release} {-116 * release})" opacity={1 - ease(release, .78, 1)}>
            <g transform="scale(1 -1) translate(-146 -120)"><Skillet /></g>
            <path d="M-102 0 Q-102 -21 -74 -33 Q-55 -49 -13 -50 Q51 -55 78 -32 Q105 -18 102 0 Q89 23 35 31 Q-37 40 -83 18 Q-99 10 -102 0Z" fill="#68777a" stroke="#474f51" />
            <ellipse cy="-23" rx="65" ry="21" fill="#899694" stroke="#a6b0a7" stroke-width="2.5" />
            <ellipse cy="-23" rx="48" ry="14" fill="none" stroke="#738484" stroke-width="2" />
          </g>
        {/if}
        {#if release > .55}<g opacity={ease(release, .55, 1)}>{@render steam(1, -28, p)}</g>{/if}
      {/if}
    </g>
  {/if}
</g>
