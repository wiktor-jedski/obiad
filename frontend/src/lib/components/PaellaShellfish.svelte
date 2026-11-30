<svelte:options namespace="svg" />

<script lang="ts">
  import PaellaCatch from "./PaellaCatch.svelte";
  import { sites } from "./MejadraKitchen.svelte";
  import { bowl, ease, mix, part, sieve } from "./ZucchiniKitchen.svelte";
  import { plate } from "./BreadOmeletteFood.svelte";
  import { cover } from "./ChickenCouscousTools.svelte";
  import { salt } from "./RatatouilleFood.svelte";
  import { tongs } from "./KatsuCoating.svelte";
  let { step, progress: p }: { step: number; progress: number } = $props();
  const mussels = sites(12),
    lobsters = sites(8);
  // The two clean holding plates remain distinct even when both shellfish come back into the pan.
  const musselPlate = [53, 43],
    lobsterPlate = [263, 43];
  const dome = $derived(ease(p, 0.23, 0.36) - ease(p, 0.53, 0.65));
</script>

{#snippet dish(x: number, y: number, scale: number)}
  <g transform="translate({x} {y}) scale({scale})">{@render plate()}</g>
{/snippet}
{#snippet liftBasket(x: number, y: number, t: number, scale: number)}
  {#if t > 0 && t < 1}<g
      transform="translate({x} {y + 3}) scale({scale})"
      opacity={Math.min(1, t * 14, (1 - t) * 14)}>{@render sieve()}</g
    >{/if}
{/snippet}
{#if step >= 10}
  {@const retain = step < 20 ? 1 : step === 20 ? 1 - ease(p, 0.8, 1) : 0}
  {#if retain > 0}<g opacity={retain}
      >{@render dish(
        musselPlate[0],
        musselPlate[1],
        0.51,
      )}{#if step >= 11}{@render dish(
          lobsterPlate[0],
          lobsterPlate[1],
          0.52,
        )}{/if}</g
    >{/if}
  {#if step === 10 || step === 11}
    {@const leave = ease(p, 0.18, 0.33)}
    {#if leave < 1}<g
        transform="translate({161 - 13 * leave} {59 - 75 * leave}) rotate({18 *
          ease(p, 0, 0.17)}) scale(.59 .49)">{@render bowl()}</g
      >{/if}
  {/if}
  {#if step === 10}
    {@const batch = ease(p, 0.67, 0.91)}
    {@render liftBasket(
      mix(146, musselPlate[0], batch),
      mix(119, musselPlate[1], batch) - 31 * Math.sin(Math.PI * batch),
      batch,
      0.56,
    )}
    {#if p > 0.58}<g
        transform="translate(270 104) scale(.37 .45)"
        opacity={ease(p, 0.59, 0.78)}>{@render bowl()}</g
      >{/if}
  {:else if step === 11}
    {@const batch = ease(p, 0.69, 0.96)}
    {@render liftBasket(
      mix(146, lobsterPlate[0], batch),
      mix(119, lobsterPlate[1], batch) - 27 * Math.sin(Math.PI * batch),
      batch,
      0.75,
    )}
  {/if}
  {#each mussels as m (m.i)}
    {#if m.i < 11 || step === 10}
      {@const toss =
        step === 10 ? ease(p, 0.015 + m.i * 0.006, 0.16 + m.i * 0.006) : 1}
      {@const cooked =
        step === 10 ? ease(p, 0.37 + m.i * 0.006, 0.51 + m.i * 0.006) : 1}
      {@const setAside = step === 10 ? ease(p, 0.67, 0.91) : 1}
      {@const place =
        step < 20
          ? 0
          : step > 20
            ? 1
            : ease(p, 0.04 + m.i * 0.015, 0.3 + m.i * 0.015)}
      {@const a = (m.i * 2 * Math.PI) / 11 + 0.13}
      {@const x0 = mix(160 + m.x * 31, 146 + m.x * 38, toss)}
      {@const y0 =
        mix(57 + m.y * 7, 120 + m.y * 13, toss) - 8 * Math.sin(Math.PI * toss)}
      {@const x = mix(
        mix(x0, m.i === 11 ? 269 : musselPlate[0] + m.x * 32, setAside),
        146 + 93 * Math.cos(a),
        place,
      )}
      {@const y =
        mix(
          mix(y0, m.i === 11 ? 104 : musselPlate[1] + m.y * 7, setAside) -
            29 * Math.sin(Math.PI * setAside),
          120 + 25 * Math.sin(a),
          place,
        ) -
        22 * Math.sin(Math.PI * place)}
      <g
        transform="translate({x} {y}) rotate({mix(
          m.angle,
          22 * Math.sin(a),
          place,
        )}) scale(.52)"
        ><PaellaCatch kind="mussel" open={m.i === 11 ? 0 : cooked} /></g
      >
      {#if step === 20 && m.i === 10 && place > 0 && place < 1}<g
          transform="translate({x} {y}) rotate(-14) scale(.62)"
          >{@render tongs(0.04)}</g
        >{/if}
    {/if}
  {/each}
  {#if step === 10 && dome > 0}
    <g transform="translate(146 120) scale(.56 .76) translate(-146 -120)"
      >{@render cover(1 - dome, ease(p, 0.34, 0.51))}</g
    >
  {/if}
  {#if step >= 11}
    {#each lobsters as l (l.i)}
      {@const toss =
        step === 11 ? ease(p, 0.017 + l.i * 0.009, 0.17 + l.i * 0.009) : 1}
      {@const brown = step === 11 ? ease(p, 0.32, 0.67) : 1}
      {@const flip =
        step === 11 ? ease(p, 0.39 + l.i * 0.013, 0.53 + l.i * 0.013) : 1}
      {@const setAside = step === 11 ? ease(p, 0.69, 0.96) : 1}
      {@const place =
        step < 20
          ? 0
          : step > 20
            ? 1
            : ease(p, 0.41 + l.i * 0.022, 0.73 + l.i * 0.022)}
      {@const a = (l.i * 2 * Math.PI) / 8 + 0.39}
      {@const x0 = mix(161 + l.x * 27, 146 + l.x * 71, toss)}
      {@const y0 =
        mix(57 + l.y * 8, 120 + l.y * 22, toss) - 9 * Math.sin(Math.PI * toss)}
      {@const x = mix(
        mix(x0, lobsterPlate[0] + l.x * 27, setAside),
        146 + 62 * Math.cos(a),
        place,
      )}
      {@const y =
        mix(
          mix(y0, lobsterPlate[1] + l.y * 8, setAside) -
            27 * Math.sin(Math.PI * setAside),
          119 + 19 * Math.sin(a),
          place,
        ) -
        22 * Math.sin(Math.PI * place)}
      <g
        transform="translate({x} {y}) rotate({mix(
          l.angle * 0.65,
          24 * Math.sin(a),
          place,
        )}) scale(.61 {0.61 * Math.cos(Math.PI * flip)})"
        ><PaellaCatch kind="lobster" cooked={brown} /></g
      >
      {#if (step === 20 && l.i === 7 && place > 0 && place < 1) || (step === 11 && l.i === 4 && flip > 0 && flip < 1)}<g
          transform="translate({x} {y}) rotate(19) scale(.66)"
          >{@render tongs(0.07)}</g
        >{/if}
    {/each}
    {#if step === 11}
      {@const s = part(p, 0.19, 0.38)}
      {@render salt(160, 69, s)}
      {#if s > 0 && s < 1}{#each lobsters as l (l.i)}<circle
            cx={155 + l.x * mix(8, 39, s)}
            cy={70 + 47 * ((s * 2 + l.i * 0.07) % 1)}
            r="1.5"
            fill="#fff8df"
            stroke="none"
          />{/each}{/if}
    {/if}
  {/if}
{/if}
