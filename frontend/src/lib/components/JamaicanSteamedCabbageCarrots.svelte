<svelte:options namespace="svg" />

<script lang="ts">
  import { carrot, carrotOutline } from "./BeefStewFood.svelte";
  import { peeler } from "./BeefStewTools.svelte";
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";
  let { progress: p }: { progress: number } = $props();
  const id = $props.id();
  const rows = [100, 132];
  const skinTime = $derived(4 * part(p, 0.02, 0.31));
  const fleshTime = $derived(10 * part(p, 0.34, 0.97));
  // Bands follow the carrot's taper; the untouched side never changes shape or scale.
  const band = (n: number, total: number) =>
    `M-2 ${1 + ((2 * n) / total - 1) * 1.8} Q65 ${((2 * n) / total - 1) * 15} 145 ${((2 * n) / total - 1) * 17} V${((2 * (n + 1)) / total - 1) * 17} Q65 ${((2 * (n + 1)) / total - 1) * 15} -2 ${1 + ((2 * (n + 1)) / total - 1) * 1.8}Z`;
</script>

{@render board()}
<defs>
  <g id="{id}-carrot">{@render carrot()}</g>
  <clipPath id="{id}-outline"><path d={carrotOutline} /></clipPath>
  {#each [0, 1, 2, 3, 4] as n (n)}<clipPath id="{id}-f{n}"
      ><path d={band(n, 5)} /></clipPath
    >{/each}
  {#each [0, 1] as n (n)}<clipPath id="{id}-s{n}"
      ><path d={band(n, 2)} /></clipPath
    >{/each}
</defs>
{#each rows as y, h (y)}
  <g transform="translate(43 {y}) scale(.94)">
    {#each [0, 1, 2, 3, 4] as n (n)}
      {@const run = part(fleshTime, h * 5 + n, h * 5 + n + 1)}
      {@const cut = ease(run, 0.08, 0.68)}
      <clipPath id="{id}-front{h}-{n}"
        ><rect x="-2" y="-21" width={146 * (1 - cut)} height="44" /></clipPath
      >
      {#if cut < 1}<g clip-path="url(#{id}-f{n})"
          ><use href="#{id}-carrot" clip-path="url(#{id}-front{h}-{n})" /></g
        >{/if}
    {/each}
    {#each [0, 1] as n (n)}
      {@const run = part(skinTime, 2 * h + n, 2 * h + n + 1)}
      {@const strip = ease(run, 0.08, 0.68)}
      {#if strip < 1}<g clip-path="url(#{id}-outline)"
          ><g clip-path="url(#{id}-s{n})"
            ><rect
              x="-2"
              y="-21"
              width={146 * (1 - strip)}
              height="44"
              fill="#df863d"
              stroke="none"
            /><path
              d="M65 -4 l2 3 m15 5 3 -2 m22 -11 2 4 m15 5 2 -4"
              stroke="#bd7338"
              stroke-width="1.6"
              clip-path="url(#{id}-outline)"
              opacity={1 - strip}
            /></g
          ></g
        >{/if}
    {/each}
  </g>
{/each}
<!-- The parings are narrow and darker than the wide edible strips. Both curl away from the cutter. -->
{#each [0, 1] as mode (mode)}
  {@const passes = mode ? 5 : 2}
  {@const time = mode ? fleshTime : skinTime}
  {#each rows as y, h (y)}
    {#each Array.from({ length: passes }, (_, j) => j) as j (j)}
      {@const index = h * passes + j}
      {@const f = part(time, index, index + 1)}
      {@const shave = ease(f, 0.08, 0.68)}
      {@const settle = ease(f, 0.69, 0.97)}
      {@const pos = 143 - 145 * shave}
      {@const x0 = 43 + 0.94 * pos}
      {@const y0 =
        y +
        0.94 * ((2 * (j + 0.5)) / passes - 1) * mix(1.7, 15, part(pos, 0, 139))}
      {@const x = mix(
        x0,
        mode ? 184 + (index % 2) * 2 : 45 + index * 11,
        settle,
      )}
      {@const yy =
        mix(y0, mode ? 89 + index * 7.4 : 149 + index * 3.1, settle) -
        16 * Math.sin(settle * Math.PI)}
      {@const w = shave * (mode ? 78 : 60)}
      {#if shave > 0}<g
          transform="translate({x} {yy})"
          stroke-width={mode ? 1 : 0.75}
        >
          <path
            d="M0 0 Q{0.14 * w} {-16 * shave + 10 * settle} {0.34 * w} {-11 *
              shave +
              10 * settle} T{0.67 * w} {-12 * shave + 8 * settle} Q{0.84 *
              w} {-19 * shave + 13 * settle} {w} {-11 * shave +
              9 * settle} Q{0.84 * w} {-16 * shave + 13 * settle} {0.69 *
              w} {-8 * shave + 8 * settle} Q{0.5 * w} {-4 * shave +
              8 * settle} {0.32 * w} {-7 * shave + 10 * settle} Q{0.14 *
              w} {-13 * shave + 10 * settle} 0 {mode
              ? 5 * shave
              : 1.6 * shave}Z"
            fill={mode ? (j % 2 ? "#f3a448" : "#ffb85a") : "#c47837"}
            stroke={mode ? "#be7233" : "#a96835"}
          />
        </g>{/if}
    {/each}
  {/each}
  {#if (!mode && p < 0.33) || (mode && p > 0.31 && p < 0.99)}
    {@const i = Math.min(passes * 2 - 1, Math.floor(time))}
    {@const f = time - i}
    {@const next = Math.min(i + 1, passes * 2 - 1)}
    {@const back = ease(f, 0.69, 0.98)}
    {@const at = 143 - 145 * (ease(f, 0.08, 0.68) - back)}
    {@const y =
      mix(rows[Math.floor(i / passes)], rows[Math.floor(next / passes)], back) +
      0.94 *
        ((2 * (mix(i % passes, next % passes, back) + 0.5)) / passes - 1) *
        mix(1.7, 15, part(at, 0, 139))}
    <g
      transform="translate({43 + 0.94 * at} {y -
        16 * Math.sin(back * Math.PI)}) rotate(87) scale(.92) translate(0 -3)"
      opacity={mode
        ? ease(p, 0.31, 0.34) - ease(p, 0.96, 0.99)
        : 1 - ease(p, 0.3, 0.33)}>{@render peeler()}</g
    >
  {/if}
{/each}
