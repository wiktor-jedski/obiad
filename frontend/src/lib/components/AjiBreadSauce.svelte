<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bread, plate } from './BreadOmeletteFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { aromatic, bubbles, chickenStrip, jug, pecan, pot } from './AjiFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const dice = sites(44);
  const additions = sites(38);
  const little = sites(13);
  const slices = [[-31,-4,-17],[29,-3,13],[-4,3,7]];

  // A solid rests on the raised dish, slides to its lip, then drops to its own spot in the sauce.
  function fromDish(t: number, i: number, count: number, x: number, y: number, angle: number, endScale: number) {
    const release = .24 + .38 * i / (count - 1);
    const slide = 1 - ease(t, release - .15, release);
    const fall = part(t,release,release + .17);
    const degrees = 34 * ease(t,0,.2);
    const a = degrees * Math.PI / 180;
    const lx = (-55 + 30 * Math.cos(i * 2.4) * Math.sqrt((i+.5)/count)) * slide;
    const ly = (-3 + 9 * Math.sin(i * 2.4) * Math.sqrt((i+.5)/count)) * slide;
    return `translate(${mix(129 + lx*Math.cos(a) - ly*Math.sin(a), x, fall)} ${mix(63 + lx*Math.sin(a) + ly*Math.cos(a), y, fall*fall)}) rotate(${mix(angle + degrees, angle, fall)}) scale(${mix(.7, endScale, fall)})`;
  }
</script>

{#snippet dish(t: number)}
  {@const leave = ease(t,.82,1)}
  {#if leave < 1}<g transform="translate({129 - 148 * leave} {63 - 15 * leave}) rotate({34 * ease(t,0,.2)}) scale(.67 .76) translate(-85 0)">{@render plate()}</g>{/if}
{/snippet}

{#snippet stir(t: number)}
  {@const enter = ease(t,0,.13)}
  {@const a = part(t,.09,1) * Math.PI * 3.5}
  {#if t > 0}<g opacity={enter}><WoodenSpoon x={160 + 46 * Math.sin(a) + 32 * (1 - enter)} y={117 - 8 * Math.cos(a) - 48 * (1 - enter)} angle={22 + 15 * Math.sin(a)} /></g>{/if}
{/snippet}

{#snippet aromatics(t: number, brown: number, motion: number)}
  {#each dice as s (s.i)}
    {@const theta = .43 * Math.sin(motion * Math.PI * 3.5)}
    {@const x = 160 + 69 * (s.x * Math.cos(theta) - s.y * Math.sin(theta))}
    {@const y = 116 + 13 * (s.y * Math.cos(theta) + s.x * Math.sin(theta))}
    <g transform={fromDish(t,s.i,dice.length,x,y,s.angle,1)}>{@render aromatic(s.i % 3, brown)}</g>
  {/each}
{/snippet}

{#snippet saute()}
  {@const pour = part(p,.19,.63)}
  {@const cook = part(p,.62,.97)}
  {@render pot('#776d5d')}
  <ellipse cx="160" cy="117" rx={72 * ease(p,.04,.2)} ry={13.6 * ease(p,.04,.2)} fill="#d5b456" stroke="#e9cf79" stroke-width="1" />
  {@render oilBottle(p)}
  {@render dish(pour)}{@render aromatics(pour,ease(p,.69,.97),cook)}
  {#if p >= .42}
    {@const season = part(p,.42,.71)}
    <g opacity={1 - ease(season,.73,1)} transform="translate(211 62) rotate({-10 + 22 * ease(season,0,.2)}) scale(.62)">{@render spoon()}</g>
    {#each little as s (s.i)}
      {@const fall = ease(season,.12+s.i*.024,.42+s.i*.024)}
      <circle cx={mix(212+5*s.x,185+25*s.x,fall)} cy={mix(61+s.y*2,117+s.y*10,fall*fall)} r="1.3" fill={s.i % 2 ? '#f6efdb' : '#504239'} stroke="#76674d" stroke-width=".45" />
    {/each}
  {/if}
  {@render stir(cook)}
{/snippet}

{#snippet pourStock(t: number)}
  {@const arrive = ease(t,0,.15)}
  {@const leave = ease(t,.78,1)}
  {@const flow = part(t,.27,.34)-part(t,.66,.74)}
  {@const tilt = ease(t,.14,.29) - ease(t,.73,.85)}
  {#if flow > 0}<path d="M169 68q-7 12 -8 {50 * flow}" fill="none" stroke="#cf9e4f" stroke-width="5.6" /><path d="M168 68q-6 12 -7 {49 * flow}" fill="none" stroke="#f6d590" stroke-width="2" />{/if}
  <g transform="translate({169 + 27 * (1-arrive+leave)} {68 - 82*(1-arrive+leave)}) rotate({-63*tilt}) scale(.88) translate(27 25)">{@render measuringCup(1-ease(t,.28,.7),'#d7ad65')}</g>
{/snippet}

{#snippet soak()}
  {@const first = part(p,0,.44)}
  {@const second = part(p,.44,.88)}
  {@const wet = .5 * (ease(first,.28,.72) + ease(second,.28,.72))}
  <g transform="translate(155 119) scale(1.28 1.15)">{@render bowl()}
    {#if wet > 0}<ellipse rx={63 * Math.sqrt(wet)} ry={13 * Math.sqrt(wet)} fill="#d7ad65" stroke="#ba8c4c" stroke-width="1" />{/if}
    {#each slices as s (s)}
      <g transform="translate({s[0]} {s[1] - 4 + wet * 5}) rotate({s[2]}) scale(.8 {.85 - .3*wet})">{@render bread()}
        <path d="M-25 9l-2 -15q-6 -4 -1 -7q9 -5 18 -2q9 -3 19 0q16 -2 20 4q2 2 -3 5l3 13q-19 6 -54 2Z" fill="#d6b57a" opacity={.78 * wet} stroke="none" />
      </g>
    {/each}
    {#if wet > 0}<path d="M-52 3q6 4 12 4m28 3q14 2 23 -1m31 -2q5 -1 9 -3" fill="none" stroke="#f1d29a" stroke-width={1+wet} />{/if}
  </g>
  {#if first < 1}{@render pourStock(first)}{:else if second < 1}{@render pourStock(second)}{/if}
{/snippet}

{#snippet blend()}
  {@const closed = ease(p,0,.19)}
  {@const run = ease(p,.19,.3)-ease(p,.86,.95)}
  {@const pureed = ease(p,.26,.88)}
  <g transform="translate(158 99)">
    <path d="M-27 37h55l13 35q2 9 -7 10h-70q-9 -1 -7 -10Z" fill="#7e9c98" />
    <path d="M-38 70h75l-2 7h-72Z" fill="#556e6a" stroke="none" />
    <circle cx="-2" cy="58" r="9" fill="#e2d9bf" /><path d="M-2 57l{run*4} -5" stroke="#58655f" stroke-width="2.4" />
    <circle cx="21" cy="59" r="2.5" fill={run > .1 ? '#efc267' : '#5d6e65'} stroke="none" />
    <g transform="translate({run * Math.sin(p*103)*1.3} 0)">{@render jug(1,pureed,part(p,.19,.92) * 21)}
      <g transform="translate(0 {-37 * (1-closed)})"><path d="M-39 -46q33 -8 70 0l-2 6q-35 -4 -65 0Z" fill="#505c5b" /><path d="M-12 -49v-7q12 -4 23 0v7Z" fill="#7a8b87" /></g>
    </g>
  </g>
{/snippet}

{#snippet addPuree()}
  {@const tilt = ease(p,.035,.23)-ease(p,.53,.7)}
  {@const pour = ease(p,.23,.54)}
  {@const stream = part(p,.21,.25)-part(p,.5,.56)}
  {@const retreat = ease(p,.54,.73)}
  {@const stirring = part(p,.53,1)}
  {@render pot('#ceaa54')}{@render aromatics(1,1,stirring)}
  {#if pour > 0}<g transform="translate({mix(145,160,pour)} 116) scale({.04+.96*pour})">
    <ellipse rx="81" ry="16.4" fill="#e7c894" stroke="none" />
    <ellipse rx="81" ry="16.4" fill="#dcad54" opacity={ease(stirring,0,.87)} stroke="none" />
    {#each little as s (s.i)}<g transform="translate({64*s.x} {11*s.y}) scale(.58)">{@render aromatic(1,1)}</g>{/each}
    <path d="M-48 1q14 -10 42 -5m-6 9q20 2 39 -5" fill="none" stroke="#f5daa0" stroke-width="2.4" transform="translate({8 * Math.sin(stirring*10)} 0)" />
  </g>{/if}
  {#if stream > 0}<path d="M144 66q-5 17 1 {50*stream}" fill="none" stroke="#e2c495" stroke-width={7 + 4*stream} />{/if}
  {#if retreat < 1}<g transform="translate({144 + 65 * retreat} {66 - 68 * retreat}) rotate({-71 * tilt}) scale(.72) translate(40 45)">{@render jug(1-pour,1,0)}</g>{/if}
  {@render stir(stirring)}
  <g opacity={ease(p,.66,1)}>{@render steam(111,97,p)}</g>
{/snippet}

{#snippet foldAndFinish(milk: boolean)}
  {@const drop = milk ? 1 : part(p,0,.61)}
  {@const stirred = milk ? part(p,.38,.99) : part(p,.56,.99)}
  {@const milkFlow = milk ? ease(p,.2,.52) : 0}
  {@const sauceColor = milk ? '#dcad54' : '#dbae54'}
  {@render pot(sauceColor)}
  {#if milkFlow > 0}<ellipse cx="160" cy="116" rx="80" ry="16.1" fill="#edc774" stroke="none" opacity={milkFlow} />{/if}
  {#if !milk}{@render dish(drop)}{/if}
  {#each additions as s (s.i)}
    {@const angle = .33 * Math.sin(stirred * Math.PI * 3.5)}
    {@const x = 160+65*(s.x*Math.cos(angle) - s.y*Math.sin(angle))}
    {@const y = 116+11.5*(s.x*Math.sin(angle) + s.y*Math.cos(angle))}
    <g transform={fromDish(drop,s.i,additions.length,x,y,s.angle, s.i%3 === 0 ? .8 : .9)}>
      {#if s.i % 3 === 0}{@render chickenStrip(milk || stirred > .55)}
      {:else if s.i % 3 === 1}<g opacity={1-.58*(milk ? 1 : stirred)}>{@render pecan()}</g>
      {:else}<path d="M-5 -2l5 4l5 -2m-5 -3l6 3" fill="none" stroke="#fff0c1" stroke-width="2.2" opacity={1 - .82 * (milk ? 1 : stirred)} />{/if}
    </g>
  {/each}
  {#if milk}
    {@const tilt = ease(p,.03,.19)-ease(p,.52,.65)}
    {@const leave = ease(p,.54,.73)}
    {@const flow = part(p,.185,.23)-part(p,.47,.54)}
    {#if milkFlow > 0}<path d="M171 116q-11 -7 -28 -3t-24 6q21 -4 47 2t39 -6q-19 7 -35 2Z" fill="#f8e9c4" stroke="none" opacity={milkFlow * (1-stirred)} />{/if}
    {#if flow > 0}<path d="M171 67q-5 17 0 {49 * flow}" fill="none" stroke="#fcf0d7" stroke-width="6.4" />{/if}
    {#if leave < 1}<g transform="translate({171 + 68*leave} {67 - 65*leave}) rotate({-70*tilt}) scale(.92) translate(19 19)">
      <path d="M-19 -19q17 -6 38 0v37q-18 7 -38 0Z" fill="#c6cdc3" />
      <path d="M-18 -9q18 5 36 0v19q-17 6 -36 0Z" fill="#7d9ba4" stroke="none" />
      <ellipse cy="-19" rx="19" ry="4.7" fill="#b2bbb7" /><ellipse cy="-19" rx="16" ry="3" fill={milkFlow > .85 ? '#77827f' : '#f5e9d0'} stroke="none" />
      <path d="M-15 14q16 4 30 0" fill="none" stroke="#909a92" stroke-width="1.2" />
    </g>{/if}
  {/if}
  <g opacity={stirred * .8}>
    <path d="M113 118q14 -8 34 -5m24 10q20 0 32 -6" stroke="#f4d18c" stroke-width="2.7" fill="none" transform="translate({Math.sin(stirred*10)*6} 0)" />
    {@render bubbles(p,.52)}
  </g>
  {@render stir(stirred)}
{/snippet}

{#if step === 6}{@render saute()}
{:else if step === 7}{@render soak()}
{:else if step === 8}{@render blend()}
{:else if step === 9}{@render addPuree()}
{:else if step === 13 || step === 14}{@render foldAndFinish(step === 14)}{/if}
