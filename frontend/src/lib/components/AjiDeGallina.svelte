<svelte:options namespace="svg" />

<script lang="ts">
  import AjiPrep from './AjiPrep.svelte';
  import AjiBreadSauce from './AjiBreadSauce.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { pot, bubbles, meat, bone, chickenStrip, aromatic, eggQuarter, olive } from './AjiFood.svelte';
  import { steam, cover } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites, rice, pourWater } from './MejadraKitchen.svelte';
  import { grain } from './RisottoPot.svelte';
  import { whole, half, feeder, transfer } from './PotatoSaladFood.svelte';
  import { ease, part, mix, spoon, sieve } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const potatoes = [[-32,-7,-13],[-2,-8,3],[30,-7,15],[-27,3,14],[4,4,-10],[34,4,-8]];
  const minced = sites(18);
  const shreds = sites(14);
  const garnish = [
    { kind: 'potato', sx: 154, sy: 67, x: 83, y: 130 },
    { kind: 'egg', sx: 200, sy: 66, x: 225, y: 135 },
    { kind: 'olive', sx: 244, sy: 67, x: 181, y: 151 },
  ];
</script>

{#snippet chickenStock()}
  {@const drop = ease(p,.08,.28)}
  {@const dissolve = ease(p,.28,.5)}
  {@const cooked = ease(p,.32,.94)}
  {@render pot('#bbcfbb')}
  <ellipse cx="160" cy="116" rx="80" ry="16.3" fill="#d5ad68" opacity={dissolve} stroke="none" />
  <g transform="translate(148 {111 + 1.4 * Math.sin(cooked * 12)}) rotate(-8)">
    <g transform="translate(20 0) rotate(-17) scale(.8)">{@render bone()}</g>{@render meat(cooked)}
  </g>
  <path d="M81 118q7 13 40 14q44 5 78 -1q31 -3 42 -14q-12 8 -34 7q-25 -9 -43 -3q-31 6 -51 -1q-15 -4 -32 -2Z" fill="#d7b87b" fill-opacity=".79" stroke="none" />
  {#if dissolve < 1}
    <g transform="translate({203-3*drop} {mix(64,115,drop)}) rotate({-14+29*drop}) scale({1-dissolve})">
      <path d="M-9 -6l13 -3l7 5l-1 13l-13 3l-6 -5Z" fill="#a07849" stroke="#735234" />
      <path d="M-9 -6l13 -3l7 5l-13 4Z" fill="#c5a06c" /><path d="M-2 0v11" stroke="#785433" stroke-width="1.3" />
    </g>
    <g transform="translate({200+36*drop} {61-33*drop}) rotate(-12)" opacity={1-drop}>
      <path d="M-17 1l4 -13l8 3l8 -6l7 5l9 -3l-4 16l-12 9Z" fill="#d7cc9d" stroke="#897958" stroke-width="1.3" />
    </g>
  {/if}
  {@render bubbles(p,.08 + .9 * cooked)}
  <g opacity={cooked}>{@render steam(141,88,p)}</g>
{/snippet}

{#snippet boilPotatoes()}
  {@const boil = ease(p,0,.4)}
  {@const lift = ease(p,.55,.84)}
  {@const sx = 150 + 12 * lift}
  {@const sy = 122 - 62 * lift}
  <g transform="translate(-10 7)">{@render pot('#a9c5bf')}</g>
  <!-- The submerged basket is occluded by the near wall until it clears the rim. -->
  <clipPath id="{id}-basket"><path d="M0 0H319V113H240Q239 142 150 142Q63 142 61 113H0Z" /></clipPath>
  <g clip-path="url(#{id}-basket)">
    <g transform="translate({sx} {sy}) scale(1.05)">
      {@render sieve()}
      {#each potatoes as pt, i (pt)}<g transform="translate({pt[0]} {pt[1] + boil*(1-lift)*Math.sin(25*p+i)}) rotate({pt[2]}) scale(.75)">{@render whole()}</g>{/each}
    </g>
    <ellipse cx="150" cy="126" rx="76" ry="14" fill="#a4c5c1" fill-opacity={.37 * (1-lift)} stroke="none" />
  </g>
  <g transform="translate(-10 7)">{@render bubbles(p,.9*boil*(1-.83*lift))}</g>
  <g opacity={boil*.8}>{@render steam(123,sy-19,p)}</g>
  {#if lift > .42 && p < .99}
    {#each [-18,-4,9,21] as dx, i (dx)}
      {@const fall = (p*5+i*.24)%1}
      <ellipse cx={sx+dx} cy={mix(sy+36,123,fall)} rx="1.4" ry="2.5" fill="#c3deda" stroke="#7aa6b0" stroke-width=".6" opacity={1-.75*fall} />
    {/each}
  {/if}
{/snippet}

{#snippet ricePot()}
  {@const garlicFry = step === 10 ? part(p,.27,.99) : 1}
  {@const pourRice = step === 10 ? 0 : step === 11 ? part(p,0,.39) : 1}
  {@const waterT = step === 11 ? part(p,.39,.87) : 0}
  {@const waterA = part(waterT,0,.5)}
  {@const waterB = part(waterT,.5,1)}
  {@const cooked = step === 12 ? ease(p,.23,.95) : 0}
  {@const water = step === 12 ? 1-cooked : .5*(ease(waterA,.2,.73)+ease(waterB,.2,.73))}
  {@const rolling = step === 12 ? 1-.93*cooked : step === 11 ? ease(p,.85,1) : 0}
  {@render pot('#837862')}
  <ellipse cx="160" cy="116" rx="73" ry="13.5" fill="#d4b366" stroke="#e8cb85" stroke-width="1.1" />
  {#if step === 10}{@render feeder(part(p,0,.32))}{/if}
  {#each minced as s (s.i)}
    {@const move = step === 10 ? Math.sin(garlicFry * Math.PI * 3) : 0}
    <g transform={transfer(step === 10 ? part(p,0,.32) : 1,s.i,minced.length,160+55*s.x+5*move,116+10*s.y+2*move,s.angle,1.3)}>{@render aromatic(2)}</g>
  {/each}
  {#if step === 10}
    <g opacity={ease(p,.21,.33)}><WoodenSpoon x={160 + 41 * Math.sin(garlicFry * Math.PI * 3)} y={116 - 8 * Math.cos(garlicFry * Math.PI * 3)} angle={24 + 16 * Math.sin(garlicFry * Math.PI * 3)} /></g>
  {:else}
    {#if step === 11}{@render feeder(pourRice)}{/if}
    <ellipse cx="160" cy="116" rx={76 * ease(pourRice,.31,.8)} ry={14 * ease(pourRice,.31,.8)} fill="#e6d3a9" stroke="none" />
    {#each rice as s (s.i)}
      <g transform={transfer(pourRice,s.i,rice.length,160+73*s.x,116+12*s.y,s.angle,1)}>{@render grain(0,cooked)}</g>
    {/each}
    {#if water > 0}<ellipse cx="160" cy="116" rx={81*Math.sqrt(water)} ry={16.4*Math.sqrt(water)} fill="#add0cd" fill-opacity=".75" stroke="#d5e0d0" stroke-width="1.2" />{/if}
    {#if step === 11 && p >= .25 && p <= .49}
      {@const salt = part(p,.25,.49)}
      <g transform="translate(200 {57 - 50*ease(salt,.64,1)}) scale(.63)" opacity={1-ease(salt,.64,1)}>{@render spoon()}</g>
      {#each minced as s (s.i)}
        {@const fall = ease(salt,.04+s.i*.018,.36+s.i*.018)}
        <circle cx={mix(199+s.x*5,180+s.x*15,fall)} cy={mix(57+s.y*2,117+s.y*8,fall*fall)} r="1.3" fill="#fff7de" stroke="#afaa87" stroke-width=".5" />
      {/each}
    {/if}
    {#if step === 11 && p >= .39 && p < .87}
      {@render pourWater(waterA < 1 ? waterA : waterB,175,115)}
    {/if}
    {@render bubbles(p,rolling)}
    {#if step === 12}
      <g transform="translate(160 116) scale(.9 .63) translate(-146 -120)">{@render cover(1-ease(p,.02,.28),.3+.6*cooked)}</g>
      <g opacity={.35 + .45*cooked}>{@render steam(236,103,p)}</g>
    {/if}
  {/if}
{/snippet}

{#snippet creamyPortion()}
  <path d="M-56 4q-5 -7 5 -11q2 -10 17 -8q12 -10 26 -6q13 -6 22 0q13 -2 21 5q16 0 16 8q12 4 9 10q-4 8 -20 9q-13 7 -27 4q-14 3 -23 -1q-13 2 -22 -3q-19 0 -24 -7Z" fill="#e5b34f" stroke="#b38138" stroke-width="1.7" />
  {#each shreds as s (s.i)}<g transform="translate({s.x*46} {s.y*13 - 1}) rotate({s.angle}) scale(.72)">{@render chickenStrip(true)}</g>{/each}
  <path d="M-40 7q5 3 12 3m39 -21q6 -1 11 2m4 10l5 -1" fill="none" stroke="#ffda87" stroke-width="2" />
{/snippet}

{#snippet serve()}
  {@const ladleIn = ease(p,.015,.18)}
  {@const serve = ease(p,.2,.39)}
  {@const away = ease(p,.38,.53)}
  {@const flow = part(p,.18,.23)-part(p,.35,.4)}
  <g transform="translate(200 66) scale(.87 .83)">{@render plate()}</g>
  <g transform="translate(159 134) scale(1.55 1.75)">{@render plate()}</g>
  <g transform="translate(154 131)">
    <path d="M-77 1q-1 -9 14 -14q10 -11 31 -12q14 -6 33 -4q24 -2 40 6q28 4 30 17q11 6 -2 13q-19 12 -51 11q-33 5 -65 -2q-29 -2 -30 -15Z" fill="#f2e5c4" stroke="#c6b595" stroke-width="1.6" />
    {#each rice as s (s.i)}<g transform="translate({70*s.x} {18*s.y-4}) rotate({s.angle})">{@render grain(0,1)}</g>{/each}
  </g>
  {#if serve > 0}<g transform="translate(153 126) scale({.12+.92*serve} {.12+.86*serve})">{@render creamyPortion()}</g>{/if}
  {#if away < 1}
    {#if flow > 0}<path d="M153 99q6 13 0 {27*flow}" fill="none" stroke="#e5b34f" stroke-width={6+3*flow} />{/if}
    <g transform="translate({mix(94,151,ladleIn)-99*away} {mix(72,98,ladleIn)-22*Math.sin(Math.PI*ladleIn)-48*away}) rotate({-16+42*serve}) scale(1.13)">
      <KitchenLadle full={1-serve} liquid="#e5b34f" />
      {#if serve < 1}<g transform="translate(-10 -2) scale({.5*(1-serve)})">{@render chickenStrip(true)}</g>{/if}
    </g>
  {/if}
  {#each garnish as group, i (group.kind)}
    {@const t = part(p,.4+i*.18,.58+i*.18)}
    {@const between = ease(t,.08,.82)}
    {@const x = mix(group.sx,group.x,between)}
    {@const y = mix(group.sy,group.y,between)-23*Math.sin(Math.PI*between)}
    {#if t > 0 && t < 1}<g transform="translate({x+18*ease(t,.84,1)} {y+4-27*ease(t,.84,1)}) rotate(-9) scale(.97)" opacity={ease(t,0,.08)-ease(t,.84,1)}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y})">
      {#if group.kind === 'potato'}<g transform="translate(-4 -6) rotate(-69) scale(.8)">{@render half(1,0)}</g><g transform="translate(4 7) rotate(-92) scale(.8)">{@render half(1,0)}</g>
      {:else if group.kind === 'egg'}<g transform="translate(-6 -5) rotate(52) scale(.66)">{@render eggQuarter()}</g><g transform="translate(5 6) rotate(66) scale(.65)">{@render eggQuarter()}</g>
      {:else}<g transform="translate(-10 -2) rotate(-35) scale(.73)">{@render olive()}</g><g transform="translate(6 -3) rotate(36) scale(.76)">{@render olive()}</g><g transform="translate(-1 4) rotate(63) scale(.72)">{@render olive()}</g>{/if}
    </g>
  {/each}
{/snippet}

<g stroke="#42362c" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}{@render chickenStock()}
  {:else if step === 2}{@render boilPotatoes()}
  {:else if (step >= 3 && step <= 5) || step === 15 || step === 16}<AjiPrep {step} progress={p} />
  {:else if (step >= 6 && step <= 9) || step === 13 || step === 14}<AjiBreadSauce {step} progress={p} />
  {:else if step >= 10 && step <= 12}{@render ricePot()}
  {:else if step === 17}{@render serve()}{/if}
</g>
