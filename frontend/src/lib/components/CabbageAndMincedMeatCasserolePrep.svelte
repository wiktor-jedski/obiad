<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { leaf } from './CabbageRollFood.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { cabbage, ribbon } from './CabbageAndMincedMeatCasseroleFood.svelte';
  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const bands = Array.from({length: 11}, (_, i) => i);
  const edge = (i: number) => 48 + i * 9.5;
  const stock = '#d1ac69';
</script>

{#snippet leaves()}
  {#each [0,1,2] as i (i)}
    <g transform="translate({99 + i * 1.5} {87 - i * 2.2}) rotate({-4 + i * 4}) scale(.585 .40)">{@render leaf(0)}</g>
  {/each}
{/snippet}

{#snippet shredded(sunk: number)}
  {#each cabbage as s (s.i)}
    <g transform="translate({s.x * 54} {s.y * 10 - (1 - sunk) * 3}) rotate({s.angle * .65})">
      {@render ribbon(s.i, sunk)}
    </g>
  {/each}
{/snippet}

{#if step === 1}
  {@const time = part(t, .01, .57) * 10}
  {@const cut = Math.min(9, Math.floor(time))}
  {@const f = time - cut}
  {@const separated = Math.min(10, Math.floor(time + .5))}
  {@const down = ease(f, .04, .5) - ease(f, .56, .82)}
  {@const tilt = 27 * ease(t, .58, .70)}
  {@const radians = tilt * Math.PI / 180}
  {@const exit = ease(t, .91, .99)}
  {@const bx = mix(234, 160, exit)}
  {@const by = mix(135, 125, exit)}
  <defs>
    <g id="{id}-leaves">{@render leaves()}</g>
    <clipPath id="{id}-uncut"><rect x={edge(separated)} y="47" width="107" height="78" /></clipPath>
    {#each bands as i (i)}<clipPath id="{id}-slice{i}"><rect x={edge(i)} y="47" width="9.5" height="78" /></clipPath>{/each}
  </defs>
  <g transform="translate({bx} {by})">{@render bowl()}</g>
  <g transform="translate({181 - 225 * exit} {105 - 38 * exit}) rotate({tilt}) translate(-181 -105)">
    <g transform="translate(-5 -3) scale(.645 .705)">{@render board()}</g>
    {#if separated < 10}<g clip-path="url(#{id}-uncut)"><use href="#{id}-leaves" /></g>{/if}
  </g>
  {#each bands as i (i)}
    {#if i < separated || separated === 10}
      {@const station = Math.min(i, 9)}
      {@const opened = ease(time, station + .5, station + .9)}
      {@const gap = i === 10 ? 2 * opened : -2.85 * Math.max(0, Math.min(time - station - .5, 10 - station)) * opened}
      {@const release = .71 + (10 - i) * .012}
      {@const slide = ease(t, release - .065, release)}
      {@const fall = part(t, release, release + .092)}
      {@const x0 = (edge(i) + 4.75 + gap - 181) * (1 - slide)}
      {@const y0 = (84 - 105) * (1 - slide)}
      {@const x = 181 + x0 * Math.cos(radians) - y0 * Math.sin(radians)}
      {@const y = 105 + x0 * Math.sin(radians) + y0 * Math.cos(radians)}
      {@const unfurl = ease(fall, .16, .64)}
      {#if unfurl < 1}
        <g transform="translate({mix(x, bx + cabbage[3*i].x * 54, fall)} {mix(y, by, fall*fall)}) rotate({tilt + 66 * fall}) translate({-edge(i) - 4.75} -84)" opacity={1-unfurl}>
          <g clip-path="url(#{id}-slice{i})"><use href="#{id}-leaves" /></g>
        </g>
      {/if}
      {#if unfurl > 0}
        {#each [0,1,2] as j (j)}
          {@const s = cabbage[3*i+j]}
          <g transform="translate({mix(x, bx + s.x * 54, fall)} {mix(y, by + s.y * 10 - 3, fall * fall)}) rotate({mix(77, s.angle * .65, fall)})" opacity={unfurl}>
            {@render ribbon(s.i)}
          </g>
        {/each}
      {/if}
    {/if}
  {/each}
  {#if t < .63}
    {@const next = mix(edge(cut + 1), edge(Math.min(10, cut + 2)), ease(f,.82,1))}
    <ChefKnife transform="translate({next} {106 - 37 * (1 - down) - 108 * ease(t,.57,.63)}) rotate({-130 + 25 * down}) scale(.6) translate(48 22)" />
  {/if}
{:else if step === 2}
  {@const pouring = part(t, 0, .56)}
  {@const broth = ease(pouring, .26, .72)}
  {@const cover = ease(t, .57, .73)}
  <g transform="translate(160 125)">
    {@render bowl()}
    <ellipse rx={63 * Math.sqrt(broth)} ry={13 * Math.sqrt(broth)} fill={stock} stroke="none" />
    {@render shredded(broth)}
    {#if broth > 0}<path d="M-48 2 q13 4 22 3 M12 -4 q8 1 17 -2" fill="none" stroke="#efd397" stroke-width="2" opacity={broth} />{/if}
  </g>
  {#if pouring < 1}
    {@render cupPour(pouring, 166, 124, stock, 1, 62)}
    <g opacity={1-ease(pouring,.48,.75)}>{@render steam(194,46,t)}</g>
  {/if}
  <g opacity={broth*(1-cover)}>{@render steam(143,111,t)}</g>
  {#if cover > 0}<g transform="translate({160-43*(1-cover)} {124-176*(1-cover)}) scale(.71 .84)">{@render lid()}</g>{/if}
  {#if cover === 1}{@render timer('15 min', ease(t,.74,.98))}{/if}
{:else if step === 3}
  {@const move = ease(t,.11,.31)}
  {@const scale = 1 - .30 * move}
  {@const tilt = 32 * move}
  {@const angle = tilt * Math.PI / 180}
  {@const lipX = mix(231, 153, move)}
  {@const lipY = mix(125, 76, move)}
  {@const clear = ease(t,.67,.83)}
  {@const level = 1-ease(t,.32,.65)}
  {@const inlet = ease(t,.30,.36) - ease(t,.60,.69)}
  {@const enter = 195 * (1 - move)}
  <g transform="translate({202 + enter} 153) scale(.78)">
    {@render bowl()}
    <ellipse rx={60 * Math.sqrt(1-level)} ry={12 * Math.sqrt(1-level)} fill={stock} stroke="none" />
  </g>
  <g transform="translate({202 + enter} 102) scale(.95)">{@render sieve()}</g>
  {#each [0,1,2] as i (i)}
    {@const drop = (t*6.8 + .32*i)%1}
    {@const flow = ease(t,.33,.41) - ease(t,.70+i*.045,.77+i*.055)}
    {#if flow > 0}<path d="M0 -3 q-4 5 0 6 q4 -1 0 -6Z" transform="translate({191 + 10*i} {138 + 15*drop*drop}) scale({Math.min(1,2*flow)})" fill={stock} stroke="none" opacity={flow} />{/if}
  {/each}
  {#if inlet > 0}<path d="M153 75 Q162 79 175 103" fill="none" stroke={stock} stroke-width={5.5*inlet} />{/if}
  <g transform="translate({lipX-201*clear} {lipY-62*clear}) rotate({tilt}) scale({scale}) translate(-71 0)">
    {@render bowl()}
    {#if level > 0}<ellipse cx={55*(1-level)} rx={63*level} ry={13*level} fill={stock} stroke="none" />{/if}
  </g>
  {#each cabbage as s (s.i)}
    {@const at = .33 + .23*(1-s.x)/2}
    {@const slide = ease(t,at-.075,at)}
    {@const fall = part(t,at,at+.115)}
    {@const dx = (54*s.x-71)*(1-slide)*scale}
    {@const dy = 10*s.y*(1-slide)*scale}
    <g transform="translate({mix(lipX+dx*Math.cos(angle)-dy*Math.sin(angle), 202+45*s.x, fall)} {mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle), 100+7*s.y, fall*fall)}) rotate({s.angle*.65+tilt*(1-fall)}) scale({mix(scale,.9,fall)})">
      {@render ribbon(s.i,1)}
    </g>
  {/each}
  {#if t < .17}{@const off = ease(t,0,.17)}<g transform="translate({160-70*off} {124-183*off}) scale(.71 .84)">{@render lid()}</g>{/if}
{/if}
