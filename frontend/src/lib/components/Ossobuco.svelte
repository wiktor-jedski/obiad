<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { anchovyMash, bay, bubbles, cupPour, lemon, lid, mirepoix, paste, plateSites, platter, pot, potSites, shank, skilletPour, stream } from './OssobucoFood.svelte';
  import Prep from './OssobucoPrep.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const crust = [[80,114],[116,102],[146,127],[182,110],[210,124],[98,138],[161,99],[132,117],[189,134],[128,142],[151,111]];
  const sauce = '#9b5b39';
  const stock = '#c47b4e';
  const wine = '#d7b87a';
</script>

{#snippet peelInPot()}
  <g transform="translate(94 95) rotate(18) scale(.7)">{@render lemon()}</g>
  <g transform="translate(204 95) rotate(-17) scale(.74)">{@render lemon()}</g>
{/snippet}
{#snippet herbLeaves(t: number)}
  <g transform="translate({139-48*t} {45+46*t}) rotate({-46+60*t}) scale(.83)">{@render bay()}</g>
  <g transform="translate({155+61*t} {40+60*t}) rotate({64-97*t}) scale(.85)">{@render bay()}</g>
{/snippet}
{#snippet braiser(level: number, herbs = false, skip = -1, glazed = 0)}
  {@render pot('#856746')}
  {@render mirepoix(1)}
  {#if level > 0}
    <ellipse cx="160" cy="93" rx={85+9*level} ry={19+4*level} fill={level > .25 ? stock : '#b59055'} opacity={.5+.45*level} stroke="none" />
  {/if}
  {@render peelInPot()}
  {#each potSites as xy,i (xy)}
    {#if i !== skip}
      <g transform="translate({xy[0]} {xy[1]}) rotate({i%2 ? 3 : -5}) scale(.69 .53)">{@render shank(1,0,1,level,glazed)}</g>
    {/if}
  {/each}
  {#if herbs}{@render herbLeaves(1)}{/if}
{/snippet}
{#snippet deglazingBits(loosen: number)}
  {#each crust as xy,i (xy)}
    <path d="M-3 -1 l4 -1 3 2 -3 2 -4 -1Z" transform="translate({xy[0]+Math.sin(i)*loosen*7} {xy[1]+Math.cos(i)*loosen*3}) rotate({i*38+14*loosen}) scale({1-.7*loosen})" fill="#694432" stroke="none" />
  {/each}
{/snippet}

{#snippet liftIntoPan()}
  {@const lift = ease(p,.1,.84)}
  <g transform="translate(66 116) scale(.50) translate(-146 -120)">
    <Skillet /><ellipse cx="146" cy="120" rx="84" ry="25" fill="#aa8850" stroke="none" />{@render deglazingBits(0)}
  </g>
  <g transform="translate(220 119) scale(.73) translate(-160 -93)">{@render braiser(0,false,3)}</g>
  {@const x = mix(81,220+.73*28,lift)}
  {@const y = mix(121.5,119+.73*13,lift)-46*Math.sin(lift*Math.PI)}
  <g transform="translate({x} {y}) scale({mix(.38,.5,lift)} {mix(.3,.39,lift)})">{@render shank(1)}</g>
  <g transform="translate({x+8} {y-17*ease(p,.85,1)}) scale(.7)">{@render tongs(.13+.8*ease(p,.82,.96))}</g>
{/snippet}

{#snippet reduceWine()}
  {@const add = part(p,.01,.32)}
  {@const scraped = ease(p,.30,.71)}
  {@const reduced = ease(p,.54,.97)}
  {@const liquid = ease(add,.22,.79)}
  {@const sweep = part(p,.25,.79)}
  {@render burner(146,172,.83)}<Skillet />
  <ellipse cx="146" cy="120" rx={mix(91,65,reduced)*liquid} ry={mix(29,20.5,reduced)*liquid} fill={wine} stroke="none" />
  <ellipse cx="146" cy="120" rx={65*reduced} ry={20.5*reduced} fill="#b79153" stroke="none" opacity={reduced} />
  {@render deglazingBits(scraped)}
  {@render bubbles(p,146,119,63,18,liquid)}
  {#if p < .36}<g opacity={1-ease(p,.29,.36)}>{@render cupPour(add,103,63,106,119,'#d7c892')}</g>{/if}
  {#if p > .23 && p < .87}
    <g opacity={ease(p,.23,.3)-ease(p,.78,.87)}>
      <WoodenSpoon x={144+48*Math.cos(sweep*Math.PI*3)} y={120+9*Math.sin(sweep*Math.PI*3)} angle={35-12*Math.sin(sweep*Math.PI*3)} />
    </g>
  {/if}
  <g transform="translate(143 93)">{@render steam(p,liquid)}</g>
{/snippet}

{#snippet addWine()}
  {@const added = part(p,.28,.8)}
  {@render braiser(.19*added,false,-1,added*.47)}
  <g opacity={added} transform="translate(127 84) scale(.67 .57)">
    <path d="M-33 -5 Q-17 -12 -13 -6 Q-9 -4 -14 -1 Q-19 6 -29 7 Q-36 8 -36 2Z" fill="#b78a52" stroke="none" />
  </g>
  {@render skilletPour(p,132,52,117,84,'#bd965b')}
{/snippet}

{#snippet broth()}
  {@const drop = ease(p,.1,.35)}
  {@const mixed = ease(p,.33,.84)}
  {@const sweep = part(p,.25,.93)*Math.PI*5}
  {@render burner(146,172,.93)}<Skillet />
  <ellipse cx="146" cy="120" rx="92" ry="29" fill="#bb8b51" stroke="none" />
  <ellipse cx="146" cy="120" rx="92" ry="29" fill={stock} opacity={mixed} stroke="none" />
  {@render bubbles(p,146,120,83,24,.43+.57*mixed)}
  {#if p < .4}<g transform="translate(77 53) rotate({16+18*drop}) scale(.67 .51)" opacity={1-ease(p,.28,.4)}>{@render plate()}</g>{/if}
  {#if mixed < 1}
    <g transform="translate({mix(62,125,drop)+11*Math.sin(sweep)*mixed} {mix(48,117,drop)}) scale({.83+.58*mixed} {.83-.59*mixed})" opacity={1-mixed}>{@render anchovyMash()}</g>
    <g transform="translate({mix(91,161,drop)+12*Math.cos(sweep)*mixed} {mix(54,121,drop)}) scale({.9+.68*mixed} {.9-.58*mixed})" opacity={1-mixed}>{@render paste()}</g>
  {/if}
  <g opacity={Math.sin(mixed*Math.PI)} stroke="#b95030" stroke-width="3.4" fill="none"><path d="M97 118 Q125 101 163 112 T203 119 M189 128 q-24 10 -54 0 t-37 -2" /></g>
  <g transform="translate({150+38*Math.sin(sweep)} {119+6*Math.cos(sweep)-27*(1-ease(p,.13,.36))}) rotate({24+11*Math.cos(sweep)})"><BalloonWhisk /></g>
  <g transform="translate(126 89)">{@render steam(p,.45+.55*mixed)}</g>
{/snippet}

{#snippet fillBraiser()}
  {@const pour = part(p,0,.49)}
  {@const season = ease(p,.41,.69)}
  {@const water = part(p,.69,.99)}
  {@const level = .19+.42*part(pour,.28,.8)+.14*part(water,.22,.8)}
  {@render braiser(level,false,-1,.48)}
  {#if p < .52}<g opacity={1-ease(p,.45,.52)}>{@render skilletPour(pour,145,48,154,96,stock)}</g>{/if}
  {#if p > .39}
    {@render herbLeaves(season)}
    {#each [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23] as i (i)}
      {@const fall = ease(p,.43+(i%6)*.019,.57+(i%6)*.022)}
      <path d={i%3===0 ? 'M-2 0 l3 -2' : 'M0 0 l.6 .8'} transform="translate({146+i*7%23+fall*(i*17%102-47)} {37+i%7+fall*(47+i*9%22)})" stroke={['#596647','#44382c','#fff0cd'][i%3]} stroke-width="1.7" />
    {/each}
    {#if p < .72}<g opacity={1-ease(p,.55,.72)} transform="translate(142 37) rotate(24) scale(.42 .29)">{@render plate()}</g>{/if}
  {/if}
  {#if water > 0}<g opacity={ease(water,0,.13)-ease(water,.87,1)}>{@render cupPour(water,195,53,208,92,'#a8c6c1',.5,.65)}</g>{/if}
{/snippet}

{#snippet cover()}
  {@const close = ease(p,.45,.95)}
  {@render burner(160,178,.53)}
  {@render braiser(.75,true,-1,.5)}
  {@render bubbles(p,160,94,83,18,.54*(1-close))}
  <g transform="translate(167 80)">{@render steam(p,.65*(1-close))}</g>
  <g transform="translate({160+77*(1-close)} {91-81*(1-close)}) rotate({-13*(1-close)})">{@render lid()}</g>
{/snippet}

{#snippet intoOven()}
  {@const insert = ease(p,.03,.69)}
  <KitchenOven heat={1} door={1-ease(p,.69,.98)} setting="350°F" timing="~2 h">
    <g transform="translate({mix(149,160,insert)} {mix(139,86.5,insert)}) scale({mix(.79,.48,insert)}) translate(-160 -93)">
      {@render pot()}<g transform="translate(160 91)">{@render lid()}</g>
    </g>
  </KitchenOven>
{/snippet}

{#snippet baste()}
  {@const open = ease(p,.0,.12)-ease(p,.89,.99)}
  {@const flip = ease(p,.16,.35)}
  {@const scoop = ease(p,.38,.48)}
  {@const travel = ease(p,.48,.58)}
  {@const empty = ease(p,.58,.67)}
  {@const water = part(p,.71,.89)}
  {@const depth = .68-.59*ease(p,.63,.77)+.6*part(water,.22,.8)}
  {@render braiser(depth,true,2,.75)}
  {@const rise = Math.sin(flip*Math.PI)}
  <g transform="translate(123 {106-19*rise}) scale({flip < .5 ? .69 : -.69} {.53-.4*rise})">{@render shank(1,0,1,depth*(1-rise),.75)}</g>
  {#if p >= .1 && p < .38}<g opacity={ease(p,.1,.15)-ease(p,.34,.38)} transform="translate(139 {105-19*rise}) scale(.66)">{@render tongs(.15)}</g>{/if}
  {#if p > .35 && p < .71}
    {@const cx = mix(158,116,travel)}
    {@const cy = 95-16*(1-scoop)-34*travel}
    {@const a = 48*ease(p,.55,.61)}
    {@render stream(cx+10*Math.cos(a*Math.PI/180),cy+10*Math.sin(a*Math.PI/180),120,104,sauce,4.7,ease(p,.576,.60)-ease(p,.65,.67))}
    <g opacity={ease(p,.35,.38)-ease(p,.67,.71)} transform="translate({cx} {cy}) rotate({a}) scale(.8) translate(11 1)"><KitchenLadle full={scoop*(1-empty)} liquid={sauce} /></g>
  {/if}
  {#if p > .71 && p < .90}
    <g opacity={ease(water,0,.16)-ease(water,.86,1)}>{@render cupPour(water,198,54,208,96,'#a8c7c1',.5,.76)}<g transform="translate(227 34) scale(.57)">{@render steam(p,.85)}</g></g>
  {/if}
  <g transform="translate(0 0) scale(.8)">{@render timer('30 min',p)}</g>
  <g transform="translate({160+72*open} {91-113*open}) rotate({-13*open})">{@render lid()}</g>
{/snippet}

{#snippet warmPlatter()}
  {@const move = ease(p,.03,.44)}
  {@const center = ease(p,.45,.65)}
  {@const untie = ease(p,.62,.8)}
  {@const cover = ease(p,.81,.97)}
  {@const size = .64+.36*center}
  {@const px = 214-54*center}
  {@const py = 124+4*center}
  <g transform="translate({62-155*center} 111) scale(.57) translate(-160 -93)">{@render pot(sauce)}{@render mirepoix(1)}{@render peelInPot()}</g>
  <g transform="translate({px} {py}) scale({size}) translate(-160 -128)">
    {@render platter()}
    {#each plateSites.slice(0,3) as xy (xy)}<g transform="translate({xy[0]} {xy[1]}) scale(.77 .67)">{@render shank(1,0,0,0,.83)}</g>{/each}
  </g>
  {@const x = mix(73,px+(plateSites[3][0]-160)*size,move)}
  {@const y = mix(109,py+(plateSites[3][1]-128)*size,move)-44*Math.sin(move*Math.PI)}
  <g transform="translate({x} {y}) scale({.77*size} {.67*size})">{@render shank(1,0,1-untie,0,.83)}</g>
  {#if p < .5}<g transform="translate({x+5} {y-20*ease(p,.43,.50)}) scale(.67)" opacity={1-ease(p,.43,.5)}>{@render tongs(.15+.7*ease(p,.43,.49))}</g>{/if}
  {#if untie > 0}
    <g transform="translate({x} {y})" stroke="#bba780" fill="none" stroke-width="2">
      <path d="M{-17+36*untie} {13+19*untie} q{6+8*untie} 7 {16+14*untie} 1 t{12+13*untie} -2 q8 1 11 4" />
    </g>
  {/if}
  {#if cover > 0}
    <g transform="translate(160 {128-122*(1-cover)})" opacity={ease(cover,0,.2)}>
      <path d="M-119 -2 L-92 -28 -52 -41 7 -39 48 -46 96 -29 119 -4 120 11 101 19 67 21 29 28 -12 23 -56 28 -98 17 -120 9Z" fill="#bcc9c7" />
      <path d="M-115 0 l36 -15 25 -21 m-41 48 32 -24 21 4 m30 -24 24 11 30 -19 m-16 60 17 -20 36 7 30 -10 M-46 17 l24 -6 15 7" fill="none" stroke="#edf1e8" stroke-width="2.7" />
    </g>
  {/if}
{/snippet}

{#snippet finishSauce()}
  {@const reduced = ease(p,.10,.82)}
  {@const lifted = ease(p,.68,.94)}
  {@const x = 155+20*Math.sin(part(p,.12,.68)*Math.PI*2)}
  {@const y = 93-34*lifted}
  {@render burner(160,178,.98)}{@render pot('#866a54')}
  <ellipse cx="160" cy={93+3*reduced} rx={93-19*reduced} ry={22-7*reduced} fill={stock} stroke="none" />
  <ellipse cx="160" cy={93+3*reduced} rx={93-19*reduced} ry={22-7*reduced} fill={sauce} opacity={reduced} stroke="none" />
  {@render bubbles(p,160,95,74-11*reduced,17-4*reduced,.9-.4*reduced)}
  <g fill="none" stroke="#d99861" stroke-width="2" opacity={reduced}>
    <path d="M105 94 q17 -10 36 -7 m23 19 q20 2 38 -7" />
  </g>
  <g transform="translate(156 82)">{@render steam(p,.86)}</g>
  <WoodenSpoon {x} {y} angle={24+9*lifted} />
  {#if lifted > 0}
    <g transform="translate({x} {y}) rotate({24+9*lifted})" opacity={lifted}>
      <path d="M-8 -8 Q-1 -13 7 -7 Q9 -2 5 2 Q-2 6 -7 2Z" fill={sauce} stroke="none" /><path d="M-4 -5 l5 -2" stroke="#dcab77" fill="none" stroke-width="1.3" />
    </g>
    <path d="M{x-1} {y+4} q-1 {8*lifted} 1 {12*lifted}" fill="none" stroke={sauce} stroke-width="3" stroke-linecap="round" />
  {/if}
{/snippet}

{#snippet serve()}
  {@const scoop = ease(p,.05,.17)}
  {@const carry = ease(p,.19,.38)}
  {@const sweep = part(p,.4,.85)*3}
  {@const index = Math.min(2,Math.floor(sweep))}
  {@const order = [0,1,3,2]}
  {@const a = plateSites[order[index]]}
  {@const b = plateSites[order[index+1]]}
  {@const tx = mix(a[0],b[0],ease(sweep-index))-11}
  {@const ty = mix(a[1],b[1],ease(sweep-index))-2}
  {@const tilt = 52*(ease(p,.35,.43)-ease(p,.85,.92))}
  {@const cx = mix(71, tx-9,carry)}
  {@const cy = mix(52-13*(1-scoop),ty-37,carry)-24*Math.sin(carry*Math.PI)-20*ease(p,.88,1)}
  <g transform="translate(68 50) scale(.43) translate(-160 -93)">{@render pot(sauce)}</g>
  {@render platter()}
  <clipPath id="{id}-rim"><ellipse cx="160" cy="128" rx="103" ry="28.4" /></clipPath>
  <g clip-path="url(#{id}-rim)">
    {#each order as n, i (n)}
      {@const amount = ease(p,.394+i*.14,.52+i*.14)}
      <ellipse cx={plateSites[n][0]-5} cy={plateSites[n][1]+6} rx={43*amount} ry={13.5*amount} fill={sauce} stroke="none" />
    {/each}
  </g>
  {#each plateSites as xy,i (xy)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.77 .67)">{@render shank(1,0,0,0,ease(p,.394+order.indexOf(i)*.14,.5+order.indexOf(i)*.14))}</g>
  {/each}
  {@render stream(cx+12*Math.cos(tilt*Math.PI/180),cy+12*Math.sin(tilt*Math.PI/180),tx,ty,sauce,5.6,ease(p,.385,.422)-ease(p,.842,.878))}
  <g opacity={1-ease(p,.90,.98)} transform="translate({cx} {cy}) rotate({tilt}) scale(.91) translate(11 1)"><KitchenLadle full={scoop*(1-part(p,.40,.875))} liquid={sauce} /></g>
  <g transform="translate(166 107)">{@render steam(p,.4*ease(p,.83,.97))}</g>
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step >= 1 && step <= 9}<Prep {step} progress={p} />
  {:else if step === 10}{@render liftIntoPan()}
  {:else if step === 11}{@render reduceWine()}
  {:else if step === 12}{@render addWine()}
  {:else if step === 13}{@render broth()}
  {:else if step === 14}{@render fillBraiser()}
  {:else if step === 15}{@render cover()}
  {:else if step === 16}{@render intoOven()}
  {:else if step === 17}{@render baste()}
  {:else if step === 18}{@render warmPlatter()}
  {:else if step === 19}{@render finishSauce()}
  {:else if step === 20}{@render serve()}
  {/if}
</g>
