<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { measure, beef as strip } from './SzechuanBeefFood.svelte';
  import { beef, oyster } from './BeefAndBroccoliStirFryFood.svelte';
  import { bite as crescent } from './MassamanBeefCurryFood.svelte';
  import { leaf } from './MediterraneanPastaSaladFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  type Kind = 'beef' | 'chilli' | 'basil';
  function batch(kind: Kind, positions: number[][], size: number) {
    return positions.map(([x, y, angle], i) => ({ kind, x, y, angle, i, size: size * (1 - (i % 3) * .045), order: i / (positions.length - 1) }));
  }
  const food = [
    ...batch('beef', beef, .99),
    ...batch('chilli', [[-62,-5,-25],[-34,-10,21],[-2,-13,9],[39,-9,-18],[-57,6,36],[-36,3,-12],[-14,-3,25],[20,-3,-33],[63,-2,18],[-34,13,-15],[0,10,26],[28,10,-16],[54,8,22],[7,2,12]], 1.05),
    ...batch('basil', [[-38,-5,-16],[-6,-9,24],[38,-5,-12],[-57,2,22],[-19,7,-24],[10,3,-26],[58,1,16],[36,9,16]], .64)
  ];
  type Piece = (typeof food)[number];
  const spoons = [{ start: .015, end: .253, lip: 114, target: -25 }, { start: .258, end: .492, lip: 168, target: 22 }];
  const plateLipY = 76;
  const load = $derived(part(p, .018, .38));
  const stir = $derived(part(p, step === 6 ? .475 : .16, .95));
  const turn = $derived(4 * Math.PI * ease(stir, .078, .91));
  const contact = $derived(ease(stir, 0, .078) - ease(stir, .91, 1));
  const brown = $derived(step === 5 ? .84 * ease(p, .31, .88) : step === 6 ? .84 + .16 * ease(stir, .12, .87) : 1);
  const mixed = $derived(step === 6 ? ease(stir, .08, .83) : step > 6 ? 1 : 0);
  const wilt = $derived(step === 7 ? ease(stir, .24, .93) : step > 7 ? 1 : 0);
  const oil = $derived(step === 5 ? 1 - .50 * brown / .84 : .50 - .27 * mixed);
  function dose(i: number) { return ease(part(p, spoons[i].start, spoons[i].end), .25, .71); }
  function coat(x: number) {
    if (step !== 6) return step > 6 ? 1 : 0;
    const local = Math.max(...spoons.map((s, i) => dose(i) * Math.max(0, 1 - Math.abs(s.target - x) / 31)));
    return mix(local, 1, mixed);
  }
  function fryingPose(s: Piece) {
    const incoming = step === 5 || (step === 7 && s.kind === 'basil');
    const t = incoming ? load : 1;
    const landed = ease(t, .24 + .36 * s.order, .43 + .36 * s.order);
    const a = turn + .30 * Math.sin(turn + s.i) * Math.sin(turn / 2) ** 2;
    const x = 144 + s.x * Math.cos(a) - 4.1 * s.y * Math.sin(a);
    const y = 121 + s.y * Math.cos(a) + s.x * Math.sin(a) / 4.1;
    return `${feedPose(t, 125, plateLipY, 51, s.x / 76, s.y / 17, s.order, x, y)} rotate(${s.angle + 17 * Math.sin(a) * landed}) scale(${s.size * mix(.65, 1, landed)})`;
  }

  // Serving pivots about the left lip. Each piece slides to that same lip
  // before falling onto the open half of the rice plate.
  const reframe = $derived(ease(p, .025, .32));
  const depart = $derived(ease(p, .735, .91));
  const scale = $derived(mix(1, .54, reframe));
  const tip = $derived(-26 * ease(p, .27, .43));
  const lipX = $derived(mix(50, 172, reframe) + 12 * depart);
  const lipY = $derived(mix(121, 92, reframe) - 4 * depart);
  const plateY = $derived(mix(244, 139, reframe));
  function servingPose(s: Piece) {
    const edge = .446 + .165 * ((s.x + 70) / 140);
    const slide = ease(p, edge - .137, edge);
    const fall = part(p, edge, edge + .117);
    const a = tip * Math.PI / 180;
    const u = (94 + s.x) * (1 - slide) * scale, v = s.y * (1 - slide) * scale;
    const x = lipX + u * Math.cos(a) - v * Math.sin(a), y = lipY + u * Math.sin(a) + v * Math.cos(a);
    return `translate(${mix(x, 186 + s.x * .71, fall)} ${mix(y, plateY + s.y * 1.02, fall * fall)}) rotate(${s.angle + tip * (1 - fall)}) scale(${s.size * mix(scale, 1.04, fall)})`;
  }
</script>

{#snippet morsel(s: Piece)}
  {#if s.kind === 'beef'}
    {@render strip(brown, 0, coat(s.x))}
  {:else if s.kind === 'chilli'}
    {@render crescent('chilli', 0, s.i)}
  {:else}
    <g transform="rotate({9 * wilt}) scale(1 {1 - .35 * wilt})">{@render leaf()}</g>
  {/if}
{/snippet}

{#if step === 8}
  {#if reframe < 1}<g opacity={1 - reframe}>{@render burner(1 - reframe)}</g>{/if}
  <g transform="translate(160 {plateY})">
    <g transform="scale(1.75 1.8)">{@render plate()}</g>
    <g transform="translate(-49 -4)">{@render riceMound(36, 16, 1)}</g>
  </g>
  {#if depart < 1}
    <g opacity={1 - depart} transform="translate({lipX} {lipY}) rotate({tip}) scale({scale}) translate(94 0)">{@render wok(.23)}</g>
  {/if}
  {#each food as s (s)}
    <g transform={servingPose(s)}>{@render morsel(s)}</g>
  {/each}
  <g opacity={.55 * ease(p, .59, .77)}>{@render steam(187, 124, p)}</g>
{:else}
  {@render burner(1)}
  <g transform="translate(144 121)">
    {@render wok(oil)}
    {#if step === 6}
      {#each spoons as s, i (s)}
        {@const pool = Math.sqrt(dose(i)) * (1 - mixed)}
        {#if pool > 0}<g transform="translate({s.target} 0) scale({pool})">
          <path d="M-23 0 Q-19 -5 -8 -4 Q3 -8 16 -4 Q25 -4 23 0 Q19 5 5 4 Q-10 8 -22 3Z" fill={oyster} stroke="#704526" stroke-width="1"/>
        </g>{/if}
      {/each}
    {/if}
  </g>
  {#if step !== 6 && load < 1}
    <g opacity={1 - ease(load, .81, 1)} transform={tipPose(Math.min(load, .81), 125, plateLipY, 51, 67)}>{@render plate()}</g>
  {/if}
  {#each food as s (s)}
    {#if s.kind !== 'basil' || step === 7}
      <g transform={fryingPose(s)}>{@render morsel(s)}</g>
    {/if}
  {/each}
  {@render bubbles(p, 144, 122, 64, 13, step === 5 ? .72 * ease(load, .42, .68) : .52)}
  <g opacity={step === 5 ? .50 * ease(stir, .13, .62) : .50}>{@render steam(146, 104, p)}</g>
  {#if step === 6}
    {#each spoons as s (s)}
      {#if p >= s.start && p < s.end}
        {@render measure(part(p, s.start, s.end), s.lip, 86, 144 + s.target, 120, oyster, .85)}
      {/if}
    {/each}
  {/if}
  {#if contact > 0}
    <g transform="translate({144 + 45 * Math.cos(turn)} {121 + 10 * Math.sin(turn) - 32 * (1 - contact)}) rotate({17 * Math.sin(turn)}) scale(.75)" opacity={contact}>
      {@render spatula()}
    </g>
  {/if}
  {#if step === 5 && load === 1}<g opacity={ease(p, .38, .44)}>{@render timer('≈3 min', stir)}</g>{/if}
{/if}
