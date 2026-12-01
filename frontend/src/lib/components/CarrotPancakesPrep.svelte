<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { lime } from './ThaiSteamedFishFood.svelte';
  import { bowl, board, mix, part, ease } from './ZucchiniKitchen.svelte';
  import { shreds, shred } from './CarrotPancakesFood.svelte';

  let { step, progress: t }: {step: number; progress: number} = $props();
  const id = $props.id();
  const ends = [125,16];
</script>

{#snippet skin()}
  <path d={carrotShape} fill="#d78640" stroke="#a26135" stroke-width="1.7" />
  <path d="M22 0 l3 2 m21 -7 4 3 m14 4 3 2 m13 -11 2 4 m15 4 3 3 m11 -11 3 4 M128 -9 q4 10 0 18" fill="none" stroke="#ac6735" stroke-width="1.7" />
  <path d="M134 -5 q4 -4 5 -11 l3 1 -2 9 6 -4 1 3 -8 6 -5 1Z" fill="#809251" stroke="#6d7541" stroke-width="1.3" />
{/snippet}

{#snippet trimPeel()}
  {@const cut = 2*part(t,.015,.315)}
  {@const k = Math.min(1,Math.floor(cut))}
  {@const f = cut-k}
  {@const crown = ease(cut,.56,.82)}
  {@const tip = ease(cut,1.56,1.82)}
  {@const passes = 2*part(t,.34,.77)}
  {@const lane = Math.min(1,Math.floor(passes))}
  {@const beat = passes-lane}
  {@const weigh = ease(t,.79,.96)}
  {@const rootX = mix(81,89,weigh)}
  {@const rootY = mix(115,112,weigh)-21*Math.sin(Math.PI*weigh)}
  <defs>
    <clipPath id="{id}-top"><rect x="125" y="-24" width="28" height="46" /></clipPath>
    <clipPath id="{id}-tail"><rect x="-2" y="-18" width="18" height="36" /></clipPath>
    <clipPath id="{id}-root"><rect x={cut>=1.56 ? 16 : -2} y="-24" width={(cut>=.56 ? 125 : 150)-(cut>=1.56 ? 16 : -2)} height="46" /></clipPath>
  </defs>
  <g opacity={1-ease(weigh,0,.4)}>
    {@render board()}
    <g transform="translate(81 115)">
      {#each [crown,tip] as off,i (i)}
        {#if cut>=i+.56}<g transform="translate({(i ? -12 : 13)*off} {6*off}) rotate({(i ? -19 : 21)*off} {ends[i]} 0)"><g clip-path="url(#{id}-{i ? 'tail' : 'top'})">{@render skin()}</g></g>{/if}
      {/each}
      {#each [0,1] as strip (strip)}
        {@const sweep = ease(passes-strip,.07,.68)}
        {@const drop = ease(passes-strip,.67,.95)}
        {#if sweep>0}
          <g transform="translate({125-109*sweep + (strip ? 7 : -1)*drop} {(strip ? 3 : -4)+(strip ? 33 : 25)*drop}) scale({sweep} {Math.sqrt(sweep)})">
            <path d="M0 0 q10 -1 18 -9 q8 -8 16 -1 t18 3 q9 -6 15 -2" fill="none" stroke="#ba7238" stroke-width="4.3" />
            <path d="M1 -.6 q9 -.8 17 -8 q8 -8 16 -1" fill="none" stroke="#e9a365" stroke-width="1.5" />
          </g>
        {/if}
      {/each}
    </g>
  </g>
  {#if weigh>0}
    <g transform="translate(160 138) scale(1.19 1.05)" opacity={ease(weigh,.35,.72)}>
      <path d="M-59 -14 H50 Q56 -14 59 -8 L68 27 Q70 34 61 34 H-61 Q-69 34 -67 26Z" fill="#a8bdb8" />
      <path d="M-54 -57 H51 L61 6 Q62 11 56 12 H-56 Q-62 12 -61 6Z" fill="#d5ded8" />
      <rect x="-26" y="15" width="52" height="15" rx="2" fill="#43524c" />
      <text y="27" text-anchor="middle" stroke="none" fill="#f1f6da" font-family="monospace" font-size="13">{weigh>.98 ? '100 g' : '0 g'}</text>
      <circle cx="45" cy="23" r="3" fill="#87988e" stroke-width="1" />
    </g>
  {/if}
  <g transform="translate({rootX} {rootY})">
    <g clip-path="url(#{id}-root)">
      {@render carrot()}
      {#each [0,1] as strip (strip)}
        {@const sweep = ease(passes-strip,.07,.68)}
        {#if sweep<1}
          <clipPath id="{id}-peel{strip}"><rect x="-2" y={strip ? 0 : -23} width={passes===0 ? 153 : 127-109*sweep} height="23" /></clipPath>
          <g clip-path="url(#{id}-peel{strip})">{@render skin()}</g>
        {/if}
      {/each}
    </g>
    {#if crown>0}<path d="M124.4 -13.1 v26.5" fill="none" stroke="#b6783a" stroke-width="1.4" />{/if}
    {#if t>=.32 && t<.79}
      {@const sweep = ease(beat,.07,.68)}
      {@const reset = ease(beat,.71,.99)}
      <g transform="translate({125-109*sweep+(lane ? 0 : 109)*reset} {(lane ? 4 : -5)-15*Math.sin(Math.PI*reset)}) rotate(76) scale(1.4)" opacity={ease(t,.32,.34)-ease(t,.75,.79)}>{@render peeler()}</g>
    {/if}
  </g>
  {#if t<.336}
    {@const down = ease(f,.08,.56)-ease(f,.63,.85)}
    <g opacity={1-ease(t,.312,.336)}><ChefKnife transform={`translate(${81+mix(ends[k],ends[1],ease(f,.84,1))} ${88+42*down}) rotate(-104) scale(.60) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet fineGrate()}
  {@const rub = 3*part(t,.09,.55)}
  {@const stroke = Math.min(2,Math.floor(rub))}
  {@const phase = rub-stroke}
  {@const down = ease(phase,.035,.67)}
  {@const slide = down-ease(phase,.7,1)}
  {@const length = 109*(1-(stroke+down)/3)}
  {@const approach = ease(t,.008,.09)}
  {@const citrus = 2*part(t,.65,.90)}
  {@const pass = Math.min(1,Math.floor(citrus))}
  {@const d = ease(citrus-pass,.04,.68)}
  {@const travel = d-ease(citrus-pass,.7,1)}
  {@const inLime = ease(t,.55,.65)}
  {@const outLime = ease(t,.90,.98)}
  <defs>
    <pattern id="{id}-fine" width="6.4" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(7)">
      <path d="M1 3 q.2 -2.3 2 -2.1 q1.5 .2 1.4 2.2Z" fill="#687b7e" stroke="none" />
      <path d="M1 3.4 q1.4 1.1 3.4 -.1" stroke="#f2f1e7" fill="none" stroke-width=".9" />
    </pattern>
    <clipPath id="{id}-against"><rect x="16" y="-17" width={length} height="34" /></clipPath>
  </defs>
  <BoxGrater />
  <path d="M154 45 L209 49 L194 150 L127 141Z" fill="#b9c9ca" stroke="none" />
  <path d="M155.5 48 L206 52 L192 147 L130 139Z" fill="url(#{id}-fine)" stroke="none" />
  {#if length>.01}
    <g transform="translate({mix(41,174-14*slide-.86*(16+length),approach)} {mix(84,62+55*slide,approach)}) scale(.86)" ><g clip-path="url(#{id}-against)">{@render carrot()}</g></g>
  {/if}
  <g transform="translate({mix(mix(252,180,inLime)-15*travel,251,outLime)} {mix(mix(133,63,inLime)+53*travel,138,outLime)}) rotate({-24+15*travel}) scale(.76)">{@render lime((pass+d)/2)}</g>
  <g transform="translate(162 154) scale(.86 .72)">{@render bowl()}</g>
  {#each shreds as s (s.i)}
    {@const within = s.zest ? (s.i-44)/11*2 : s.i/44*3}
    {@const release = Math.floor(within)+.11+.53*(within%1)}
    {@const fall = part(s.zest ? (t-.65)*2/.25 : (t-.09)*3/.46,release,release+(s.zest ? .53 : .49))}
    {#if fall>0}
      <g transform="translate({mix(170-13*(within%1),162+45*s.x,fall)} {mix(66+50*(within%1),154+7*s.y-6*(1-Math.abs(s.x)),fall*fall)}) rotate({mix(63,s.angle,fall)})">{@render shred(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===3}{@render trimPeel()}{:else if step===4}{@render fineGrate()}{/if}
