<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { anchovy, anchovyMash, bubbles, lemon, mirepoix, panSites, pot, shank } from './OssobucoFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const herbCuts = [83, 101, 119, 137, 155, 173, 191, 209, 229];
  const cloveCuts = [122, 141, 159, 186, 205, 223];
  const skew = [0, -6, 8, 3];
  const dish = [[124,104],[166,107],[203,110],[120,128],[164,129],[202,132]];
</script>

{#snippet tie()}
  {@const wrap = ease(p, .16, .86)}
  {@render board()}
  {#each [68,113,158] as x, i (x)}
    <g transform="translate({x} 94) rotate({i*4-7}) scale(.5)">{@render shank(0,0,1)}</g>
  {/each}
  <g transform="translate(181 128) scale(1.48)">
    {@render shank(0, 0, wrap)}
    {#if wrap < 1}
      <g fill="none" stroke-linecap="round">
        <path d="M-42 3 Q{-57+14*wrap} {17-10*wrap} {-72+30*wrap} {8-4*wrap} t{-15+14*wrap} -3 M41 5 Q{39+9*(1-wrap)} {19-10*wrap} {65-23*wrap} {17-12*wrap} q{10-9*wrap} -3 {15-14*wrap} 1" stroke="#856e52" stroke-width="3.5" />
        <path d="M-42 3 Q{-57+14*wrap} {17-10*wrap} {-72+30*wrap} {8-4*wrap} t{-15+14*wrap} -3 M41 5 Q{39+9*(1-wrap)} {19-10*wrap} {65-23*wrap} {17-12*wrap} q{10-9*wrap} -3 {15-14*wrap} 1" stroke="#f1dbb0" stroke-width="2" />
      </g>
    {/if}
  </g>
{/snippet}

<!-- Crosscut the celery and carrot together, but keep the finer garlic mince on a separate board. -->
{#snippet cutVeg(t: number, garlic: boolean)}
  {@const sites = garlic ? cloveCuts : herbCuts}
  {@const strokes = part(t,.015,.96) * sites.length}
  {@const k = Math.min(sites.length-1,Math.floor(strokes))}
  {@const f = strokes-k}
  {@const done = k + Number(f >= .5)}
  {@const x = mix(sites[k],sites[Math.min(k+1, sites.length-1)],ease(f,.8,1))}
  {@const down = ease(f,.05,.5)-ease(f,.58,.82)}
  {@const clip = `${id}-${garlic ? 'garlic' : 'mirepoix'}`}
  {@render board()}
  {#if done < sites.length}
    {@const edge = done ? sites[done-1] : 42}
    <clipPath id={clip}><rect x={edge} y="79" width="218" height="84" /></clipPath>
    <g clip-path={`url(#${clip})`}>
      {#if garlic}
        {#each [133,196] as gx (gx)}
          <g transform="translate({gx} 124) rotate(-8)"><path d="M-28 4 Q-33 -11 -17 -14 Q-11 -17 -5 -22 Q-9 -16 -3 -12 Q20 -16 28 1 Q33 14 15 16 Q-13 22 -28 4Z" fill="#e9dcb6" stroke="#aa8c66" /><path d="M-23 0 Q-16 -9 -7 -12 M6 -9 q12 3 16 11" stroke="#fff0c8" fill="none" /></g>
        {/each}
      {:else}
        <path d="M66 144 Q105 131 203 129 Q223 128 228 136 Q228 146 216 149 L89 148Z" fill="#e89448" stroke="#a75930" />
        <path d="M83 144 Q145 138 218 136 M132 137 l3 5 m39 -8 3 6" fill="none" stroke="#ffbb69" stroke-width="2" />
        {#each [100,109,119] as y, i (y)}
          <g transform="translate(0 {y})"><path d="M73 -2 Q116 -2 178 -6 L221 -9 Q230 -9 229 -3 L192 2 Q124 6 76 5Z" fill={i===1 ? '#a9bd72' : '#c1d58a'} stroke="#69814b" stroke-width="1.3" /><path d="M81 1 Q149 1 217 -5" fill="none" stroke="#e1e8a9" stroke-width="1.5" /></g>
        {/each}
        <path d="M92 101 Q78 98 68 90 M82 101 L67 103 M86 101 l-4 -14" fill="none" stroke="#758b49" />
        <path d="M68 92 q-11 -1 -11 -9 q11 -1 13 8 M72 100 q-14 -7 -19 0 q8 6 18 2 M82 93 q-10 -6 -5 -13 q9 5 7 11Z" fill="#789954" stroke="#5d7846" stroke-width="1.3" />
      {/if}
    </g>
  {/if}
  {#each sites as sx, i (sx)}
    {#if done > i}
      {@const fall = ease(strokes-i,.5,.92)}
      {#each (garlic ? [0,1,2,3,4,5,6,7] : [0,1,2,3,4,5,6,7,8,9,10,11]) as j (j)}
        {@const cy = garlic ? 122 + (j*7%22) : (j<6 ? 98+j*4.2 : 133+(j%3)*5)}
        <path d={garlic ? 'M-2 -2 l4 -.5 1 3 -4 1Z' : 'M-3 -2 l5 -1 2 4 -5 1Z'} fill={garlic ? '#f2e4bb' : j>=6 ? '#e9a155' : i===0 ? '#859954' : '#b1c684'} stroke={garlic ? '#c8b488' : '#998353'} stroke-width=".8" transform="translate({sx-9+(j*7%13)-fall*(6+j%4)} {cy + fall*((j*5%9)-3)}) rotate({j*24})" />
      {/each}
    {/if}
  {/each}
  {#if t > 0 && t < 1}
    <ChefKnife transform={`translate(${x} ${(garlic ? 144 : 151)-25*(1-down)}) rotate(-104) scale(${garlic ? .69 : .8}) translate(48 22)`} />
  {/if}
{/snippet}

{#snippet vegetables()}
  <g transform="translate(-12 -17) scale(.57)"><OnionPrep action="dice" progress={part(p,.01,.58)} /></g>
  <g transform="translate(146 -17) scale(.57)">{@render cutVeg(part(p,.49,.98),true)}</g>
  <g transform="translate(0 29) scale(1 .91)">{@render cutVeg(part(p,.09,.82),false)}</g>
{/snippet}

{#snippet mashFish()}
  {@const clock = part(p,.04,.94)*dish.length}
  {@const k = Math.min(dish.length-1, Math.floor(clock))}
  {@const f = clock-k}
  <g transform="translate(158 121) scale(1.46 1.65)">{@render plate()}</g>
  {#each dish as xy, i (xy)}
    {@const crushed = ease(clock-i,.35,.68)}
    <g transform="translate({xy[0]} {xy[1]}) rotate({-10+i%3*5})">
      {#if crushed < 1}<g opacity={1-crushed}>{@render anchovy()}</g>{/if}
      {#if crushed > 0}<g transform="scale({.7+.3*crushed} {.55+.45*crushed})" opacity={crushed}>{@render anchovyMash()}</g>{/if}
    </g>
  {/each}
  {@const next = dish[Math.min(k+1,dish.length-1)]}
  {@const move = ease(f,.72,1)}
  <g transform="translate({mix(dish[k][0]-5,next[0]-5,move)+6*Math.sin(f*Math.PI)} {mix(dish[k][1],next[1],move)-24*(1-ease(f,.11,.38)+ease(f,.61,.8))}) rotate(8) scale(1.1)">{@render fork()}</g>
{/snippet}

{#snippet sweat(aromatics: boolean)}
  {@const off = aromatics ? ease(p,.79,.97) : 0}
  {@const stir = part(p,aromatics ? .32 : .07,aromatics ? .8 : .94)*Math.PI*4}
  {@render burner(151,178, .62*(1-off))}
  <g transform="translate({29*off} {-7*Math.sin(off*Math.PI)})">
    {@render pot('#bc984f')}
    {@render mirepoix(aromatics ? 1 : p,stir)}
    {#if aromatics}
      {@const drop = ease(p,.16,.34)}
      <g transform="translate({61+32*drop} {40+50*drop}) rotate({-21+48*drop})">{@render lemon()}</g>
      <g transform="translate({73+59*drop} {45+37*drop}) rotate({-17+6*drop})">{@render lemon()}</g>
      {#each [0,1,2,3,4,5,6,7,8,9,10,11,12] as i (i)}
        {@const g = ease(p,.06+i*.006,.23+i*.007)}
        <path d="M-2 -2 l4 -1 2 3 -4 2Z" transform="translate({54+(i*7%30)+g*(54+(i*11%48))} {40+i%5+g*(42+i%16)})" fill="#f2dfaf" stroke="#bba06a" stroke-width=".8" />
      {/each}
      <g opacity={1-ease(p,.15,.37)} transform="translate(64 42) rotate(19) scale(.55 .38)">{@render plate()}</g>
    {:else}
      {#each [118,181] as x (x)}
        <g transform="translate({x} 94) scale({1-ease(p,.03,.69)})"><path d="M-11 -7 l16 -3 8 4 -1 9 -17 3 -8 -4Z" fill="#f2cc6a" stroke="#b18c48" /><path d="M-10 -7 l8 4 15 -3" fill="none" stroke="#fff1a7" /></g>
      {/each}
    {/if}
    <g transform="translate(158 76)">{@render steam(p, (aromatics ? .7 : p)*.8)}</g>
    <WoodenSpoon x={158+44*Math.sin(stir)} y={93+8*Math.cos(stir)-19*off} angle={28+12*Math.sin(stir)} />
  </g>
  <g transform="translate(0 1) scale(.79)">{@render timer(aromatics ? '2 min' : '8 min',part(p,.08,.91))}</g>
{/snippet}

{#snippet hotOil()}
  {@const hot = ease(p,.18,.94)}
  {@render burner(146,170,.45+.5*hot)}
  <Skillet />
  <ellipse cx="146" cy="120" rx={43+40*hot} ry={14+12*hot} fill="#bda359" stroke="#cebb77" stroke-width="1.4" />
  {#each [97,128,169] as x, i (x)}
    <path d="M{x} {119+i%2*4} q10 {-2-2*Math.sin(p*15+i)} 22 -1" stroke="#f0da8d" fill="none" stroke-width="1.8" opacity={hot} />
  {/each}
{/snippet}

{#snippet dredge()}
  {@const roll = part(p,.32,.7)}
  {@const press = ease(p,.05,.29)-ease(p,.73,.96)}
  <g transform="translate(159 131) scale(1.65 1.63)">{@render plate()}</g>
  <path d="M67 129 Q79 110 112 112 Q147 100 175 110 Q210 105 244 124 Q254 132 236 140 Q216 150 178 148 Q127 155 94 145 Q68 142 67 129Z" fill="#e9ddc0" stroke="#bdaf92" stroke-width="1.3" />
  <path d="M82 130 q12 -7 25 -6 m71 19 q16 -5 28 -3 m5 -16 q9 -2 15 2" fill="none" stroke="#cfc3a2" />
  <g transform="translate(151 {85+36*press}) rotate({-7+10*Math.sin(roll*Math.PI)}) scale({1.12-.16*Math.sin(roll*Math.PI)} {1.05-.82*Math.sin(roll*Math.PI)})">
    <g transform="scale({roll < .5 ? 1 : -1} 1)">{@render shank(0,ease(roll,.42,.75),1)}</g>
  </g>
  <g transform="translate(174 {85+36*press}) rotate(5)">{@render tongs(.18)}</g>
{/snippet}

{#snippet sear()}
  {@const drop = ease(p,.04,.24)}
  {@const flips = part(p,.3,.85)*4}
  {@render burner(146,172,.92)}
  <Skillet />
  <ellipse cx="146" cy="120" rx="89" ry="28" fill="#aa904d" stroke="#c8ae69" />
  {#each panSites as xy,i (xy)}
    {@const flip = part(flips-i)}
    {@const raise = Math.sin(flip*Math.PI)}
    {@const y = xy[1]-raise*17-(i===3 ? 55*(1-drop) : 0)}
    <g transform="translate({xy[0]} {y}) rotate({skew[i]+8*raise}) scale({flip < .5 ? .68 : -.68} {.56-.42*raise})">
      {@render shank(ease(flip,.23,.62),.8*(1-flip),1)}
    </g>
    {#if (p < .27 && i === 3) || (flips >= i && flips < i+1 && p >= .3)}
      <g transform="translate({xy[0]+15} {y+1}) scale(.74)">{@render tongs(.15)}</g>
    {/if}
  {/each}
  {@render bubbles(p,146,119,85,22,.55*drop)}
  <g transform="translate(148 87)">{@render steam(p,.65*drop)}</g>
{/snippet}

{#if step === 1}<KitchenOven setting="350°F" heat={ease(p,.04,.94)} />
{:else if step === 2}{@render tie()}
{:else if step === 3}{@render vegetables()}
{:else if step === 4}{@render mashFish()}
{:else if step === 5 || step === 6}{@render sweat(step === 6)}
{:else if step === 7}{@render hotOil()}
{:else if step === 8}{@render dredge()}
{:else if step === 9}{@render sear()}
{/if}
