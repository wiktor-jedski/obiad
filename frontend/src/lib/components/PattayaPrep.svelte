<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from "./ChefKnife.svelte";
  import ChickenBreast from "./ChickenBreast.svelte";
  import { board, ease, mix, part } from "./ZucchiniKitchen.svelte";

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cutsByStep = [
    [95, 106, 118, 130, 157, 167, 177, 187, 197, 207, 217],
    [108, 116, 124, 132, 140, 148, 156, 164, 172, 180, 188, 196],
    [97, 113, 129, 145, 161, 177, 193, 209],
    [96, 114, 132, 150, 168, 186, 204, 222],
    [105, 124, 143, 162, 181, 200],
  ];
  const cuts = $derived(cutsByStep[step - 1]);
  const batons = $derived(step === 3 || step === 5);
  const split = $derived(part(progress, 0.02, 0.36) * 2);
  const clock = $derived(part(progress, batons ? 0.4 : 0.03, 0.92) * cuts.length);
  const k = $derived(Math.min(cuts.length - 1, Math.floor(clock)));
  const phase = $derived(clock - k);
  const done = $derived(Math.min(cuts.length, Math.floor(clock + 0.49)));
  const tail = $derived(done ? cuts[done - 1] : 64);
</script>

{#snippet clove()}
  <path d="M-21 1 Q-23 -8 -9 -12 Q2 -13 14 -6 L23 -7 Q21 -1 13 4 Q3 14 -9 12 Q-20 12 -21 1Z" fill="#f0dcad" stroke="#947a57" />
  <path d="M-15 3 Q-12 -6 0 -7 M-9 7 Q0 7 11 0" fill="none" stroke="#d5b987" stroke-width="1.7" />
{/snippet}

{#snippet pepper(green: boolean)}
  <path d="M0 0 Q1 -10 15 -11 C34 -13 62 -2 82 -3 Q90 -4 96 -9 C83 9 63 13 39 11 Q18 10 5 7Z" fill={green ? '#528444' : '#c64938'} stroke={green ? '#335f38' : '#813b31'} />
  <path d="M9 -5 Q23 -9 47 -1" fill="none" stroke={green ? '#a2bf69' : '#f29869'} stroke-width="2.9" />
  <ellipse cx="2" rx="3" ry="6.4" fill={green ? '#a3bf70' : '#f0a273'} stroke-width="1.3" />
{/snippet}

{#snippet longFood()}
  {#if step === 3}
    <path d="M82 116 Q84 109 98 105 Q146 93 208 95 Q219 96 220 107 L217 128 Q214 133 204 132 Q145 129 92 125 Q78 123 82 116Z" fill="#dc792d" stroke="#9c542a" />
    <path d="M92 116 Q134 104 202 103 M151 122 l6 1 M186 120 l7 1" fill="none" stroke="#f2a74e" stroke-width="3" />
    <path d="M205 97 q4 10 -1 33 M180 97 l-2 5 M158 126 l1 -5 M129 103 l-1 5 M111 121 l2 -5" fill="none" stroke="#bb612d" stroke-width="1.8" />
  {:else}
    {#each [97, 127] as y (y)}
      <g transform="translate(81 {y - 14}) scale(1.13 .48) translate(-96 -91)"><ChickenBreast /></g>
    {/each}
  {/if}
{/snippet}

{#snippet uncut()}
  {#if step === 1}
    <g transform="translate(104 108)">{@render clove()}</g>
    <g transform="translate(110 132) rotate(7)">{@render clove()}</g>
    <g transform="translate(147 118) scale(.8 1.04)">{@render pepper(true)}</g>
  {:else if step === 2}
    {#each [106, 133] as y (y)}
      <g transform="translate(101 {y})">
        <path d="M0 0 Q0 -11 16 -14 Q46 -18 68 -8 Q83 -1 101 -3 L104 0 Q90 5 75 7 Q42 20 16 15 Q2 12 0 0Z" fill="#ad6a85" stroke="#754d60" />
        <path d="M4 0 Q8 -9 20 -10 C42 -13 65 -4 81 0 Q55 12 25 12 Q10 12 4 0Z" fill="#f1d8dd" stroke="#b57c96" stroke-width="1.4" />
        <path d="M10 1 Q31 -7 67 0 Q36 9 14 5 M20 -3 Q42 -6 59 -1" fill="none" stroke="#cb9aad" stroke-width="1.5" />
      </g>
    {/each}
  {:else if step === 4}
    {#each [97, 116] as y (y)}<g transform="translate(82 {y}) scale(1.48 .8)">{@render pepper(false)}</g>{/each}
    <path d="M83 135 Q76 136 80 143 Q86 146 105 141 L222 145 L229 140 L143 136 L222 131 L225 127 L114 133Z" fill="#7bab66" stroke="#45764a" />
    <path d="M81 136 Q88 134 107 135 L136 135 L133 140 L104 141 Q86 147 80 142Z" fill="#e4e6bd" stroke="#9bab76" />
  {:else}
    {@const seams = step === 3 ? [108, 120] : [98, 128]}
    <defs><clipPath id="{id}-seams"><path d={step === 3 ? 'M83 117 Q120 98 215 96 L216 131 Q133 128 83 121Z' : 'M88 94 Q130 71 185 92 L210 109 L88 111Z M88 124 Q130 101 185 122 L210 139 L88 141Z'} /></clipPath></defs>
    {#each [0, 1, 2] as row (row)}
      {@const top = seams[row - 1] ?? 76}
      {@const bottom = seams[row] ?? 152}
      {@const shift = row === 0 ? -3 * ease(split, .85, 1) : row === 2 ? 3 * ease(split, 1.85, 2) : 0}
      <clipPath id="{id}-row{row}"><rect x="72" y={top} width="162" height={bottom - top} /></clipPath>
      <g transform="translate(0 {shift})" clip-path="url(#{id}-row{row})">{@render longFood()}</g>
    {/each}
    <g clip-path="url(#{id}-seams)" fill="none" stroke={step === 3 ? '#aa592b' : '#b57671'} stroke-width="1.5">
      {#each seams as y, i (y)}
        {@const incision = ease(split - i, .15, .84)}
        {#if incision > 0}<path d="M218 {y} H{mix(218, 80, incision)}" />{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet diced(root: boolean)}
  <path d="M-7 -4 l6 -4 10 2 0 9 -7 3 -9 -3Z" fill={root ? '#e28736' : '#de9690'} stroke={root ? '#b76529' : '#a66d69'} stroke-width="1.35" />
  <path d="M-7 -4 l6 -4 10 2 -6 5Z" fill={root ? '#f5ad55' : '#f1b6ad'} stroke="none" />
  <path d="M3 0 l0 7" fill="none" stroke={root ? '#c97934' : '#c4837b'} stroke-width="1.1" />
{/snippet}

{#snippet pieces(i: number, x: number, slide: number)}
  {#if step === 1}
    {@const green = i >= 4}
    {#each [0, 1, 2, 3, 4, 5] as j (j)}
      {@const y = (green ? 114 : j < 3 ? 103 : 126) + ((j * 7 + i) % 12)}
      <g transform="translate({x - 3 - 5 * slide + (j % 3 - 1) * 3 * slide} {y + (j % 2 ? 3 : -2) * slide}) rotate({j * 37 + i * 19})">
        <path d="M-2.8 -2.1 l3.6 -1.2 2.3 2 -1.6 3.8 -3.1 -.7Z" fill={green ? (j % 3 ? '#669047' : '#b3c881') : '#f2e3bf'} stroke={green ? '#547744' : '#af986d'} stroke-width=".95" />
      </g>
    {/each}
  {:else if step === 2}
    {#each [106, 133] as y (y)}
      {@const height = 6 + 8 * Math.sin((i + 1) * Math.PI / (cuts.length + 1))}
      <g transform="translate({x - 4 - 15 * slide} {y + 3 * slide}) rotate({(i % 3 - 1) * 9 * slide})">
        <ellipse rx="3.4" ry={height} fill="#f1d6df" stroke="#ac688a" stroke-width="1.6" />
        <ellipse rx="1.2" ry={height * .72} fill="none" stroke="#bf89a3" stroke-width="1.1" />
      </g>
    {/each}
  {:else if step === 4}
    {#each [99, 118, 140] as y, j (y)}
      {@const scallion = j === 2}
      {@const pale = scallion && i < 3}
      <g transform="translate({x - 7 - 10 * slide} {y + (i % 2 + j % 2) * 2 * slide}) rotate({(i % 3 - 1) * 10 * slide}) scale({!scallion && i === cuts.length - 1 ? .7 : 1})">
        <path d="M-6 -4 Q-4 -6 -1 -6 L8 -4 Q11 0 7 5 L-5 5 Q-11 0 -6 -4Z" fill={scallion ? pale ? '#c8d7a2' : '#73a465' : '#d0573e'} stroke={scallion ? '#628557' : '#9d4c37'} stroke-width="1.3" />
        <ellipse cx="-5" rx="3.7" ry="4.6" fill={scallion ? '#a3bc85' : '#e8a069'} stroke={scallion ? '#e3ecc2' : '#f5ca91'} stroke-width="1.5" />
        {#if !scallion}<ellipse cx="-4.9" cy="1" rx="1.3" ry="2" fill="#f6deb0" stroke="none" />{/if}
      </g>
    {/each}
  {:else}
    {@const root = step === 3}
    {#each (root ? [103, 116, 130] : [89, 106, 121, 138]) as y, j (y)}
      {#if !root || i > 0 || j === 1}
        <g transform="translate({x - 6 - 7 * slide + (j % 2 ? -2 : 1)} {y + (i % 2 ? 2 : 0) * slide}) rotate({((i + j) % 3 - 1) * 13 * slide}) scale({root ? .88 : 1.05})">{@render diced(root)}</g>
      {/if}
    {/each}
  {/if}
{/snippet}

{@render board()}
{#if step === 5}<path d="M53 80 H262 L282 155 H39Z" fill="#86aaa6" stroke="#608782" stroke-width="2" />{/if}
<clipPath id="{id}-tail"><rect x={tail} y="64" width="250" height="100" /></clipPath>
{#if done < cuts.length}<g clip-path="url(#{id}-tail)">{@render uncut()}</g>{/if}
{#each cuts as x, i (x)}
  {#if i < done}{@render pieces(i, x, ease(clock, i + .51, i + .89))}{/if}
{/each}
{#if batons && progress < .39}
  {@const pass = Math.min(1, Math.floor(split))}
  {@const t = split - pass}
  {@const y = (step === 3 ? [108, 120] : [98, 128])[pass]}
  {@const contact = ease(t, .01, .15) - ease(t, .84, .99)}
  <ChefKnife transform="translate({mix(218, 80, ease(t, .15, .84)) + 35} {y + 9 - 18 * (1 - contact)}) rotate(-12) scale(.68)" />
{:else if progress < .99}
  {@const x = mix(cuts[k], cuts[Math.min(k + 1, cuts.length - 1)], ease(phase, .81, 1))}
  {@const down = ease(phase, .02, .51) - ease(phase, .55, .81)}
  {@const leave = ease(progress, .92, .99)}
  <ChefKnife transform="translate({x + 7 + 18 * leave} {117 - 37 * (1 - down) - 48 * leave}) rotate(-99) scale(.83)" />
{/if}
