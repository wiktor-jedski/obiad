<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChickenCouscousPrep from './ChickenCouscousPrep.svelte';
  import Flammkuchen from './Flammkuchen.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import PierogiFilling from './PierogiFilling.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { potato } from './PierogiFood.svelte';
  import { board, part, mix, ease, bowl } from './ZucchiniKitchen.svelte';
  import { garlicMash, butter, softButter, butterBowl, potatoCube, porkCube } from './PaprikaCreamPorkStewFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const edges = [75,103,129,155,181,207,238];
  const onionEdges = [0,12,25,38,51,64,76];
  const flecks = [[-9,1],[-5,-2],[0,2],[4,-1],[9,-4],[7,2],[-2,-5]];
</script>

{#snippet herbs()}
  {#each flecks as f,i (f)}<g transform="translate({f[0]} {f[1]}) rotate({37*i}) scale(.78)">{@render chopped()}</g>{/each}
{/snippet}
{#snippet loin()}
  <path d="M77 122 Q86 113 99 108 Q114 100 139 96 Q165 93 183 94 Q209 89 226 97 Q244 106 233 123 Q224 138 204 138 L173 135 Q144 143 122 138 Q104 133 89 132 Q75 133 77 122Z" fill="#d99489" stroke="#965e56" />
  <path d="M82 124 Q106 117 126 109 Q148 102 161 104 M109 127 Q136 132 159 122 M181 111 Q195 106 212 107 M173 128 q18 -2 31 -2" fill="none" stroke="#efb6a8" stroke-width="2.3" />
  <path d="M91 126 q12 -1 19 -6 m21 -5 q8 -4 17 -4 m56 8 15 -3" fill="none" stroke="#b47671" stroke-width="1.3" />
{/snippet}
{#snippet silver()}
  <path d="M100 109 Q117 98 142 96 L181 93 Q207 87 221 95 L214 99 Q197 96 183 101 L142 103 Q117 105 100 112Z" fill="#e9d8c8" stroke="#ad9388" stroke-width="1.2" />
  <path d="M122 102 Q156 96 177 97" fill="none" stroke="#fff0db" stroke-width="1.7" />
{/snippet}
{#snippet workBoard(rawPork: boolean)}
  {#if rawPork}
    <path d="M47 80 Q49 76 56 76 H265 Q271 76 273 84 L294 155 Q298 167 285 171 H39 Q26 171 30 157Z" fill="#c47b76" stroke="#7d4b4a" />
    <path d="M47 80 Q49 76 56 76 H265 Q271 76 273 84 L293 151 Q297 162 284 165 H40 Q28 165 31 154Z" fill="#e1a49b" stroke="#995c55" />
    <path d="M249 88 h13" fill="none" stroke="#995c55" stroke-width="4" />
  {:else}{@render board()}{/if}
{/snippet}
{#snippet body(meat: boolean)}
  {#if meat}{@render loin()}{:else}<g transform="translate(157 117) scale(2.06 1.08)">{@render potato()}</g>{/if}
{/snippet}
{#snippet dice(t: number, meat: boolean)}
  {@const lengthCut = ease(t,.035,.23)}
  {@const split = ease(t,.23,.3)}
  {@const time = part(t,.31,.93)*5}
  {@const n = Math.min(4,Math.floor(time))}
  {@const stroke = time-n}
  {@const count = Math.min(5,Math.floor(time+.33))}
  {@render workBoard(meat)}
  {#each [0,1] as r (r)}
    {@const dy = (r?3:-3)*split}
    <g transform="translate(0 {dy})">
      {#if count<5}
        <clipPath id="{id}-dice{r}"><rect x={edges[count]} y={r?117:85} width={242-edges[count]} height={r?32:32} /></clipPath>
        <g clip-path="url(#{id}-dice{r})">{@render body(meat)}</g>
      {/if}
      {#each edges.slice(1) as right,c (right)}
        {#if c<count || count===5}
          {@const contact = Math.min(c,4)+.67}
          {@const free = ease(time,contact,contact+.29)}
          {@const shift = c===5 ? 7*free : -3.1*Math.min(5-c,Math.max(0,time-contact)*2.5)}
          {@const cx = (right+edges[c])/2}
          <g transform="translate({cx+shift} {r ? 127+2*free : 104-free}) rotate({(c%2 ? 3 : -5)*free}) scale({c===0 ? .8 : .99} {c===0 && meat ? .72 : .99})">
            {#if meat}{@render porkCube()}{:else}{@render potatoCube()}{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t<.3}
    <ChefKnife transform={`translate(${74+164*lengthCut} ${117-32*(1-ease(t,0,.035))-38*split}) scale(-.49 .49) translate(48 22)`} />
  {:else if t<.985}
    {@const next = edges[Math.min(n+2,5)]}
    {@const x = mix(edges[n+1],next,ease(stroke,.81,1))}
    <g opacity={1-ease(t,.93,.985)}><ChefKnife transform={`translate(${x} ${95+49*(ease(stroke,.1,.67)-ease(stroke,.7,.9))-5*ease(t,.93,.985)}) rotate(-89) scale(.64) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet halfMoons(t: number)}
  {@const time = part(t,.015,.94)*10}
  {@const cut = Math.min(9,Math.floor(time))}
  {@const phase = time-cut}
  {@const finished = Math.min(10,Math.floor(time+.36))}
  {@render board()}
  {#each [76,182] as x,h (x)}
    {@const count = Math.max(0,Math.min(5,finished-h*5))}
    <g transform="translate({x} 137)">
      {#if count<5}
        <clipPath id="{id}-onion{h}"><rect x={onionEdges[count]-1} y="-53" width="82" height="65" /></clipPath>
        <g clip-path="url(#{id}-onion{h})">{@render onionHalf()}</g>
      {/if}
      {#each onionEdges.slice(1) as right,c (right)}
        {#if c<count || count===5}
          {@const contact = h*5+Math.min(c,4)+.64}
          {@const free = ease(time,contact,contact+.34)}
          {@const middle = (right+onionEdges[c])/2}
          {@const size = .62+.38*Math.sin(middle/76*Math.PI)}
          <g transform="translate({mix(middle,-21+18*c,free)} {(c%2 ? 11 : -2)*free}) rotate({(-9+c%3*8)*free}) scale({size*(.35+.65*free)} {size})">
            <path d="M-14 3 Q-14 -11 -4 -19 Q1 -23 5 -19 Q15 -12 15 3 Q3 7 -14 3Z" fill="#fff0d0" stroke="#ad8e61" stroke-width="1.5" />
            <path d="M-10 2 Q-9 -10 1 -16 Q11 -8 11 2 M-6 2 Q-6 -4 1 -11 Q7 -4 7 2" fill="none" stroke="#d7bd93" stroke-width="1.4" />
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t<.985}
    {@const next = Math.min(9,cut+1)}
    {@const x = 76+Math.floor(cut/5)*106+onionEdges[cut%5+1]}
    {@const nextX = 76+Math.floor(next/5)*106+onionEdges[next%5+1]}
    <g opacity={1-ease(t,.94,.985)}><ChefKnife transform={`translate(${mix(x,nextX,ease(phase,.8,1))} ${86+54*(ease(phase,.06,.64)-ease(phase,.68,.88))}) rotate(-89) scale(.64) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#if step===7}
  <g transform="translate(9 15) scale(.91)">
  <ChickenCouscousPrep step={2} progress={part(p,0,.76)} />
  {#if p>.74}
    {@const dip = ease(p,.75,.86)}
    {@const lift = ease(p,.86,.98)}
    <g transform="translate({258-9*dip-38*lift} {73+42*dip-37*lift}) rotate(-8) scale(.76)" opacity={ease(p,.74,.8)}>
      {@render spoon()}{#if lift>0}<g opacity={Math.min(1,lift*10)}>{@render herbs()}</g>{/if}
    </g>
  {/if}
  </g>
{:else if step===8}
  {@const time = p*2}
  {@const n = Math.min(1,Math.floor(time))}
  {@const phase = time-n}
  {@const clamp = ease(phase,.28,.59)-ease(phase,.76,.98)}
  <g transform="translate(145 140) scale(.97 .88)">{@render bowl()}</g>
  {#each [0,1] as i (i)}
    {@const age = time-i}
    {@const amount = ease(age,.48,.72)}
    {#if amount>0}<g transform="translate({137+15*i} 138) scale({.88*amount})">{@render garlicMash()}</g>{/if}
  {/each}
  <g transform="translate(145 {80-3*ease(p,.94,1)})" opacity={1-ease(p,.94,1)}>
    <path d="M13 -7 L94 5 Q103 6 101 12 Q100 16 93 14 L11 4Z" fill="#879d9c" stroke="#465d5f" />
    <path d="M29 -1 l62 10" fill="none" stroke="#c5d3c9" stroke-width="2.6" />
    <path d="M-24 -11 L19 -11 L15 8 Q-1 14 -19 8Z" fill="#a8b7b2" stroke="#45585c" />
    <ellipse cx="-2" cy="-10" rx="21" ry="6" fill="#586868" />
    {#each [0,1] as i (i)}
      {@const age = time-i}
      {@const enter = ease(age,.02,.28)}
      {#if age<.47}<g transform="translate({mix(-54-i*28,-2,enter)} {mix(-25,-9,enter)-16*Math.sin(enter*Math.PI)}) rotate({i*28-14}) scale(.52 {(.52-.45*ease(age,.29,.47))})" opacity={1-ease(age,.35,.47)}>{@render garlic()}</g>{/if}
    {/each}
    <g transform="rotate({-16+32*clamp} -23 -9)">
      <path d="M-25 -14 Q-20 -20 -10 -16 L98 -35 Q104 -36 105 -30 Q107 -25 101 -24 L16 -7 L-10 -6Z" fill="#b7c8c4" stroke="#45585c" />
      <path d="M-17 -12 L13 -14 L13 -6 Q-2 -2 -17 -6Z" fill="#7f9290" stroke="#516462" />
      <path d="M32 -20 l61 -10" stroke="#e1e9de" fill="none" />
    </g>
    <circle cx="-23" cy="-10" r="3.8" fill="#d9dbcc" />
    <path d="M-12 8 l1 1 m6 0 1 1 m6 -1 1 0 m5 -2 1 0" stroke="#445454" stroke-width="2" />
    {#if phase>.42 && phase<.77}
      {#each [-11,-5,2,8] as dx,i (dx)}
        {@const drop = part(phase,.43+i*.012,.7+i*.012)}
        <path d="M{dx} {9+37*ease(drop,.55,1)} q-2 2 0 {4+12*Math.sin(drop*Math.PI)}" fill="none" stroke="#f3dfad" stroke-width="3.3" />
      {/each}
    {/if}
  </g>
{:else if step===9}
  {@const add = ease(p,.06,.24)}
  {@const spill = ease(p,.21,.38)}
  {@const mash = ease(p,.38,.9)}
  <g transform="translate(146 136)">{@render bowl()}</g>
  <g transform="translate({133+9*mash} 132) scale({1-mash})">{@render garlicMash()}</g>
  {#if add<1}<g transform="translate({93+55*add} {83+52*add-17*Math.sin(add*Math.PI)}) rotate({20*add}) scale(.8)">{@render spoon()}</g>{/if}
  <g transform="translate({92+56*add} {78+51*add-17*Math.sin(add*Math.PI)}) scale({1-mash})">{@render butter()}</g>
  {#if mash>0}<g transform="translate(148 132) scale({1.6*mash} {1.12*mash})">{@render softButter()}</g>{/if}
  {#if spill<1}<g transform="translate(195 91) rotate({35*spill}) scale(.77)" opacity={1-ease(spill,.65,1)}>{@render spoon()}</g>{/if}
  <g transform="translate({195-39*spill} {88+42*spill}) scale({1-mash})">{@render herbs()}</g>
  {#if p>.36 && p<.97}
    {@const beat = (part(p,.39,.9)*3)%1}
    <g transform="translate({136+26*mash} {98+34*(ease(beat,0,.37)-ease(beat,.64,1))+8*ease(p,.37,.45)-37*ease(p,.89,.97)}) scale(1.02)">{@render fork()}</g>
  {/if}
{:else if step===10}
  {@const store = ease(p,.13,.8)}
  {@render fridge()}
  <g transform="translate({mix(86,218,store)} {mix(132,117,store)-16*Math.sin(store*Math.PI)}) scale({.94-.53*store})">{@render butterBowl()}</g>
{:else if step===11}
  {#if p<.28}
    {@const trim = ease(p,.025,.19)}
    {@const toss = ease(p,.19,.27)}
    {@render workBoard(true)}{@render loin()}
    <clipPath id="{id}-membrane"><rect x={98+126*trim} y="82" width="132" height="34" /></clipPath>
    {#if trim<1}<g clip-path="url(#{id}-membrane)">{@render silver()}</g>{/if}
    <clipPath id="{id}-loose"><rect x="98" y="82" width={126*trim} height="38" /></clipPath>
    <g transform="translate({18*toss} {-8*trim-11*toss}) rotate({-5*trim} {98+126*trim} 100)" clip-path="url(#{id}-loose)">{@render silver()}</g>
    <ChefKnife transform={`translate(${98+126*trim} ${110-14*trim-24*(1-ease(p,0,.025))-34*toss}) scale(-.7 .7) translate(48 22)`} />
  {:else}{@render dice(part(p,.28,1),true)}{/if}
{:else if step===12}
  <g transform="translate(13 23) scale(.92)">
    {#if p<.34}<Flammkuchen step={3} progress={part(p,0,.34)*.385} />
    {:else}{@render halfMoons(part(p,.34,1))}{/if}
  </g>
{:else if step===16}
  <!-- Keep the peeling scene mounted so its skin mask keeps the same ID on rewind. -->
  <g display={p < .31 ? undefined : 'none'}>
    <PierogiFilling step={1} progress={part(p,0,.31)} />
  </g>
  {#if p>=.31 && p<.5}
    {@const rinse = part(p,.31,.5)}
    {@render board()}
    <g transform="translate({144+13*rinse} {115+2*rinse}) scale({1.55+.51*rinse} {1.55-.47*rinse})">{@render potato()}
      <path d="M-18 -9 q-4 6 0 7 q4 -1 0 -7Z M9 -2 q-3 5 0 6 q4 -1 0 -6Z" opacity={Math.sin(Math.PI*rinse)} fill="#a8d7db" stroke="#77a7ae" stroke-width="1" />
    </g>
    {@render shower(128+44*rinse,36,55,ease(rinse,0,.16)-ease(rinse,.78,.96))}
  {:else if p>=.5}{@render dice(part(p,.5,1),false)}{/if}
{/if}
