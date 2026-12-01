<svelte:options namespace="svg" />

<script module lang="ts">
  import { drumstick, defs } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { morsel } from './CurryRiceWithChickenFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  export { defs, pan, quarter, vegetables, ricePlatter, simmer };
  export const legs = [
    { x: 113, y: 89, a: -8, px: 161, py: 131, pa: -12 },
    { x: 179, y: 89, a: 10, px: 227, py: 129, pa: 8 },
    { x: 110, y: 107, a: 8, px: 148, py: 151, pa: 7 },
    { x: 180, y: 110, a: -9, px: 222, py: 153, pa: -10 },
  ];
  export const gravy = '#ca843b';
  const veg = sites(43);
  const saltMarks = [[-46,-5],[-31,-11],[-20,4],[-8,-5],[6,-8]];
  const pepperMarks = [[-40,-8],[-29,3],[-15,-4],[-4,3],[10,-5]];
  const grains = sites(112);
  const bubbles = [[-64,-5],[-32,-17],[0,-4],[38,-14],[76,4],[-47,15],[15,17],[50,12]];
</script>

{#snippet pan(id: string, fat: number, stock = 0, juice = 0, sugar = 0)}
  <g transform="translate(145 99) scale(1.46 1.56)">
    {@render saucepan(id, 0, '')}
    {#if fat > 0}
      <g transform="translate({14 * (1-fat)} 0) scale({Math.sqrt(fat)})">
        <path d="M-48 1 Q-48 -6 -37 -6 Q-25 -14 -12 -10 Q2 -14 15 -7 Q35 -7 42 0 Q49 5 38 8 Q27 11 15 9 Q0 14 -14 9 Q-32 11 -43 7 Q-52 5 -48 1Z" fill="#d5b558" stroke="#a28441" stroke-width=".65" />
        <path d="M-39 1 q6 -5 16 -5 M8 8 q13 2 24 -2" fill="none" stroke="#f3d982" stroke-width="1.3" />
      </g>
    {/if}
    {#if stock > 0}
      {@const r = Math.sqrt(stock)}
      <g transform="translate({-21*(1-r)} 0) scale({r})">
        <ellipse rx="60" ry="14.8" fill={`rgb(${mix(211,228,juice)-26*sugar} ${mix(178,157,juice)-25*sugar} ${mix(104,62,juice)-3*sugar})`} stroke="#ab843f" stroke-width=".75"/>
        <path d="M-51 -2 q9 -6 22 -6 M26 9 q15 -1 24 -5" stroke={juice>.55?'#f1bc64':'#f0d293'} fill="none" stroke-width="1.25" />
      </g>
    {/if}
  </g>
{/snippet}

<!-- Keep the thigh attached to the drumstick: these are whole skin-on legs, not boneless fillets. -->
{#snippet quarter(id: string, brown: number, turn = 0, salt = 0, pepper = 0, glaze = 0)}
  <g transform="scale(.64 {.53 * Math.cos(Math.PI*turn)})">
    <path d="M-14 -14 Q-29 -34 -44 -26 Q-59 -23 -59 -8 Q-61 8 -45 15 Q-33 20 -22 14 L-9 5Z" fill="url(#{id}-raw)" stroke="#a87861" stroke-width="1.8" />
    {#if brown > 0}<path d="M-14 -14 Q-29 -34 -44 -26 Q-59 -23 -59 -8 Q-61 8 -45 15 Q-33 20 -22 14 L-9 5Z" fill="url(#{id}-brown)" stroke="#9f704d" stroke-width="1.8" opacity={brown} />{/if}
    <path d="M-52 -7 Q-51 -19 -42 -20 M-47 8 q4 4 11 3" fill="none" stroke={brown>.5?'#e7bf86':'#f6d8bc'} stroke-width="2.6" />
    {@render drumstick(id, 0, brown, turn>.5)}
    {#each saltMarks as m,i (m)}<path d="m{m[0]} {m[1]} 1.7 -1.2 1.3 1.7 -2 1.1Z" fill="#fff7de" stroke="#cebca3" stroke-width=".55" opacity={part(salt*5-i)} />{/each}
    {#each pepperMarks as m,i (m)}<circle cx={m[0]} cy={m[1]} r={1.3+.2*(i%2)} fill="#534133" stroke="none" opacity={part(pepper*5-i)} />{/each}
    {#if glaze > 0}
      <g transform="translate(-21 3) scale({Math.sqrt(glaze)})">
        <path d="M-33 -5 Q-32 -11 -21 -12 Q-8 -15 4 -11 Q13 -16 22 -12 Q31 -9 40 -10 L45 -7 Q36 -3 28 -3 Q22 -4 17 2 Q12 6 11 2 L10 -1 Q4 0 0 7 Q-3 15 -7 9 L-7 5 Q-14 3 -18 6 Q-24 13 -25 6 L-24 2 Q-34 2 -33 -5Z" fill={gravy} stroke="#ad682d" stroke-width="1.1"/>
        <path d="M-26 -6 q8 -4 16 -3 M3 -7 q8 -3 13 -2 M26 -6 l5 -1" stroke="#ffcc7b" fill="none" stroke-width="2.1" />
      </g>
    {/if}
  </g>
{/snippet}

{#snippet vegetables(soft: number, orbit: number, load = 1)}
  {@const tilt = ease(load,.02,.22)*1.02}
  {#each veg as v (v.i)}
    {@const slide = ease(load, .075 + .003*v.i, .22 + .003*v.i)}
    {@const drop = ease(load, .22 + .003*v.i, .35 + .003*v.i)}
    {@const bx = mix(v.x*25,28,slide)}
    {@const by = mix(v.y*5,0,slide)}
    {@const a = orbit + .17*Math.sin(orbit)*v.y}
    {@const vx = 145 + 81 * (v.x*Math.cos(a)-v.y*Math.sin(a))}
    {@const vy = 99 + 20 * (v.x*Math.sin(a)+v.y*Math.cos(a))}
    <g transform="translate({mix(57+bx*Math.cos(tilt)-by*Math.sin(tilt),vx,drop)} {mix(40+bx*Math.sin(tilt)+by*Math.cos(tilt),vy,drop*drop)}) rotate({v.angle+tilt*26*(1-drop)+23*Math.sin(a)}) scale({mix(.49,.67,drop)} {mix(.45,.66-.11*soft,drop)})">
      {#if v.i%6===0}
        <path d="m-3 -2 4 -2 3 2 -1 3 -4 1 -3 -1Z" fill={soft>.5?'#e5c28c':'#f2e7c9'} stroke="#b7996f" stroke-width="1.1"/>
      {:else}{@render morsel(v.i%2?'pepper':'onion',v.i,soft,0)}{/if}
    </g>
  {/each}
{/snippet}

{#snippet simmer(t: number, amount: number)}
  {#each bubbles as b,i (b)}
    {@const f = (t + .193*i)%1}
    <ellipse cx={145+b[0]} cy={99+b[1]-1.4*f} rx={1+3.1*f} ry={.65+1.4*f} fill="none" stroke="#fff0bf" stroke-width="1.15" opacity={amount*Math.sin(Math.PI*f)} />
  {/each}
{/snippet}

{#snippet ricePlatter()}
  <g transform="translate(191 143) scale(1.27 1.57)">{@render plate()}</g>
  <g transform="translate(191 142)">
    <path d="M-87 5 Q-92 -2 -82 -9 Q-79 -17 -65 -19 Q-58 -27 -45 -25 Q-32 -34 -18 -29 Q-6 -36 7 -31 Q28 -36 40 -26 Q61 -28 67 -19 Q80 -18 84 -9 Q93 -7 90 2 Q92 12 77 17 Q68 26 52 24 Q36 32 19 29 Q0 35 -18 29 Q-41 32 -51 24 Q-71 26 -76 16 Q-89 16 -87 5Z" fill="#f5ebcf" stroke="#cabb9d" stroke-width="1.3" />
    {#each grains as g (g.i)}
      <g transform="translate({g.x*86} {g.y*29}) rotate({g.angle}) scale(.83)">{@render longGrain(g.i,1,0)}</g>
    {/each}
  </g>
{/snippet}
