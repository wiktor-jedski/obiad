<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, pepperInterior, towel, shower } from './RatatouilleFood.svelte';
  import { core, pepperDefs, spoon } from './StuffedPepperFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pepperBack, pepperFlesh, pepperRibbon } from './PaprikaCreamPorkStewFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const halves = [[99,99],[159,99],[219,99],[99,125],[159,125],[219,125]];
  const pepperXs = [76,157,238];
  const bounds = [25,12,2,-9,-18,-32];
</script>

{#snippet linedTray()}
  {@render tray()}
  <path d="M60 86 l20 1 36 -4 57 3 39 -2 31 -4 4 11 5 -1 13 44 -26 -1 -43 4 -78 -3 -46 4 -23 -3 8 -40Z" fill="#eadfc4" stroke="#b5a789" stroke-width="1.5" />
  <path d="M60 86 l9 8 -11 36 m156 -44 21 3 8 -9 m9 47 10 5" fill="none" stroke="#ccc0a4" stroke-width="1.4" />
{/snippet}

{#if step === 1}
  <path d="M34 84 Q36 77 48 77 H262 Q272 77 275 87 L290 151 Q293 165 279 167 H35 Q23 164 25 154Z" fill="#8fa6a9" />
  <path d="M43 87 H260 L277 153 H37Z" fill="#c0d0ce" stroke="#7b9496" />
  <ellipse cx="156" cy="141" rx="16" ry="6" fill="#8a9e9d" stroke="#617779" />
  <path d="m146 139 20 2 m-18 2 13 1" stroke="#546b6e" />
  {#each pepperXs as x,i (x)}
    {@const wet = ease(p,.03+i*.135,.1+i*.135)-ease(p,.54+i*.12,.67+i*.13)}
    <g transform="translate({x} 117) rotate({i%2 ? -7 : 6}) scale(.83)">{@render whole('pepper',1)}
      <path d="M-17 -12 q-7 9 -2 11 q8 -1 2 -11Z M7 -2 q-5 8 -1 9 q6 0 1 -9Z M32 -12 q-4 5 0 7 q4 -1 0 -7Z" fill="#a4dbe1" stroke="#6e9aab" stroke-width="1.2" opacity={wet} />
    </g>
  {/each}
  {#if p<.55}{@render shower(76+162*ease(p,.08,.42),43,58,ease(p,.01,.065)-ease(p,.43,.53))}{/if}
  {#if p>.45}
    {@const wipe = ease(p,.53,.85)}
    <g transform="translate({mix(75,239,wipe)} {mix(53,106,ease(p,.46,.56))-53*ease(p,.86,.98)}) rotate({-10+15*Math.sin(wipe*Math.PI)}) scale(.83)" opacity={ease(p,.45,.53)-ease(p,.88,1)}>{@render towel(wipe)}</g>
  {/if}
{:else if step === 2}
  {@render board()}{@render pepperDefs(id)}
  <g transform="translate(255 60) scale(.5 .55)">{@render plate()}</g>
  {#each pepperXs as x,i (x)}
    {@const t = part(p,i/3,(i+1)/3)}
    {@const score = ease(t,.08,.37)}
    {@const fromRight = i < 2}
    {@const blade = fromRight ? 53-103*score : -50+103*score}
    {@const open = ease(t,.37,.53)}
    <g transform="translate({x} 123) scale(.72)">
      <clipPath id="{id}-rest{i}"><rect x={fromRight ? -50 : blade} y="-35" width={103*(1-score)} height="74" /></clipPath>
      {#if score<1}<g clip-path="url(#{id}-rest{i})">{@render whole('pepper',1)}</g>{/if}
      {#each [-1,1] as side,h (side)}
        <clipPath id="{id}-slit{i}-{h}"><rect x={fromRight ? blade : -50} y={h?0:-35} width={103*score} height="35" /></clipPath>
        <g transform="translate(0 {side*(.8*score+30*open)})">
          {#if open<1}<g transform="scale(1 {1-open})" clip-path="url(#{id}-slit{i}-{h})">{@render whole('pepper',1)}</g>{/if}
          {#if open>0}
            {@const lift = ease(t,.53+h*.19,.73+h*.19)}
            {@const dx = (252-x)/.72 + i*4+h*7}
            {@const dy = (60-123)/.72 - side*30 + i*2+h*3}
            <g transform="scale(.86 {.86*open})">{@render pepperInterior(id,1,1)}</g>
            <clipPath id="{id}-pith{i}-{h}"><rect x={h ? -35 : -61} y="-17" width="79" height="36" /></clipPath>
            <g transform="translate({dx*lift} {dy*lift-22*Math.sin(lift*Math.PI)}) scale({.85-.4*lift} {open*(.85-.4*lift)}) rotate({lift*(i*19-10)})"><g clip-path="url(#{id}-pith{i}-{h})">{@render core()}</g></g>
            {#if lift>0 && lift<1}<g transform="translate({dx*lift-18} {dy*lift-22*Math.sin(lift*Math.PI)+4}) scale(.6)">{@render spoon()}</g>{/if}
          {/if}
        </g>
      {/each}
      {#if t>0 && t<.49}<ChefKnife transform={`translate(${blade} ${-31*(1-ease(t,0,.08))-46*open}) scale(${fromRight ? .71 : -.71} .71) translate(48 22)`} />{/if}
    </g>
  {/each}
{:else if step === 3}
  {@const load = ease(p,.03,.24)}
  {@const door = 1-ease(p,.23,.36)+ease(p,.77,.9)}
  {@const out = ease(p,.89,1)}
  <g transform="translate(16 0)">
  <KitchenOven heat={1} setting="220 °C" {door}>
    <g transform="translate(160 {mix(158,112,load)+39*out}) scale({.9-.28*load+.28*out} {.72-.26*load+.26*out}) translate(-160 -112)">
      {@render linedTray()}
      {#each halves as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) rotate({i%2 ? -7 : 4}) scale(.56 .49)">{@render pepperBack(ease(p,.37,.75))}</g>{/each}
    </g>
  </KitchenOven>
  </g>
  {#if p>.28}<g transform="translate(-13 0)" opacity={ease(p,.28,.36)}>{@render timer('20–30 min',part(p,.36,.78))}</g>{/if}
{:else if step === 4}
  {@const close = ease(p,.62,.79)}
  <g transform="translate(77 118) scale(.59 .82) translate(-160 -112)">{@render linedTray()}</g>
  <g transform="translate(223 115) scale(.96 1.03) translate(-160 -112)"><SoupVessel fill="#74665a" /></g>
  {#each halves as xy,i (xy)}
    {@const fly = ease(p,.003+i*.102,.104+i*.102)}
    {@const x = mix(77+(xy[0]-160)*.59,192+i%3*29,fly)}
    {@const y = mix(118+(xy[1]-112)*.82,109+Math.floor(i/3)*10,fly)-42*Math.sin(fly*Math.PI)}
    <g transform="translate({x} {y}) rotate({i%2 ? 5 : -8}) scale(.34 .34)">{@render pepperBack(1)}</g>
    {#if fly>0 && fly<1}<g transform="translate({x} {y-2}) scale(.72)">{@render tongs(.04)}</g>{/if}
  {/each}
  <g transform="translate(223 115) scale(.655 .62) translate(-146 -120)">{@render cover(1-close,ease(p,.8,.98))}</g>
  {#if close>.7}<g opacity={ease(p,.75,.83)}>{@render timer('15 min',part(p,.78,.99))}</g>{/if}
{:else if step === 5}
  {@render board()}
  {#each halves as xy,i (xy)}
    {@const t = part(p,i/halves.length,(i+1)/halves.length)}
    {@const peel = ease(t,.13,.8)}
    {@const edge = -49+99*peel}
    {@const release = ease(t,.8,.97)}
    <g transform="translate({pepperXs[i%3]} {i<3 ? 99 : 143}) scale(.69)">
      {@render pepperFlesh()}
      <clipPath id="{id}-blister{i}"><rect x={edge} y="-34" width={Math.max(0,51-edge)} height="64" /></clipPath>
      {#if peel<1}<g clip-path="url(#{id}-blister{i})">{@render pepperBack(1)}</g>{/if}
      {#if peel>0}<g transform="translate({edge} {-5-38*peel+63*release}) rotate({-26*peel+52*release}) scale({peel} {peel})">
        <path d="M0 0 q-5 7 -4 14 q-6 7 -11 5 q-9 -4 -13 3 q5 -11 11 -10 q7 1 5 -7 l3 -7Z" fill="#994833" stroke="#713c31" />
        <path d="M-8 3 q6 12 -9 14" fill="none" stroke="#cf8963" />
      </g>{/if}
      {#if t>0 && t<.94}<g transform="translate({edge} {-5-38*peel-21*(1-ease(t,0,.13))-24*release}) scale(.66)">{@render tongs(1-ease(t,.06,.14)+release)}</g>{/if}
    </g>
  {/each}
{:else if step === 6}
  {@render board()}
  <g transform="translate(247 125) scale(.77 .85)">{@render plate()}</g>
  {#each [-1,0,1] as row (row)}
    {#each [-1,0,1] as col (col)}
      <g transform="translate({247+col*20} {124+row*6}) rotate({8*col-9*row}) scale(.84 .72)">{@render pepperRibbon(col+1)}</g>
    {/each}
  {/each}
  {@const time = part(p,.03,.73)*4}
  {@const idx = Math.min(3,Math.floor(time))}
  {@const phase = time-idx}
  {@const cut = Math.min(4,Math.floor(time+.32))}
  {@const collect = ease(p,.76,.96)}
  <g transform="translate(121 121) scale(1.25 .99)">
    {#if cut<4}
      <clipPath id="{id}-wall"><rect x="-51" y="-32" width="104" height={bounds[cut]+32} /></clipPath>
      <g clip-path="url(#{id}-wall)">{@render pepperFlesh()}</g>
    {/if}
    {#each bounds.slice(1) as top,j (top)}
      {#if j<cut || cut===4}
        {@const free = ease(time,Math.min(j,3)+.68,Math.min(j,3)+.98)}
        {@const gap = 4*Math.max(0,Math.min(4-j,time-j-.68))}
        <clipPath id="{id}-strip{j}"><rect x="-52" y={top} width="104" height={bounds[j]-top} /></clipPath>
        <g transform="translate({mix(-2*free,98+(j%3-1)*7,collect)} {mix(gap + (j===4 ? -4*free : 2*free),4-(bounds[j]+top)*.24+(j%2 ? 4 : -3),collect)-29*Math.sin(Math.PI*collect)}) rotate({(j%2 ? -9 : 12)*collect}) scale({1-.4*collect} {1-.51*collect})">
          <g clip-path="url(#{id}-strip{j})">{@render pepperFlesh()}</g>
        </g>
      {/if}
    {/each}
    {#if p<.76}<ChefKnife transform={`translate(${50-98*(ease(phase,.12,.68)-ease(phase,.8,1))} ${bounds[idx+1]-23*(1-ease(phase,.01,.13)+ease(phase,.69,.83))-42*ease(p,.7,.76)}) scale(.66) translate(48 22)`} />{/if}
    {#if collect>0 && collect<1}<ChefKnife transform={`translate(${101*collect} ${21-29*Math.sin(Math.PI*collect)}) rotate(-6) scale(-.64 .64)`} />{/if}
  </g>
{/if}
