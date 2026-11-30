<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupPrep from './SoupPrep.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { fillet } from './BeefWellingtonFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { pickle } from './FalafelPitaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const fat = ['M-53 -11 Q-43 -17 -31 -15 Q-22 -13 -14 -15 Q-4 -16 3 -12 Q13 -10 20 -14 Q31 -17 42 -12 Q31 -12 23 -9 Q13 -7 2 -9 Q-7 -12 -16 -10 Q-34 -8 -40 -11 Q-45 -13 -53 -9Z', 'M-48 5 Q-40 1 -31 2 L-13 5 Q-1 7 11 4 Q22 1 36 4 Q44 6 50 3 Q42 11 31 8 Q22 6 8 10 Q-7 12 -23 7 Q-37 3 -48 8Z'];
  const sheen = [[-41,-6],[-18,4],[-6,-14],[17,-3],[38,-7],[43,6]];
  const beefBounds = Array.from({length:13}, (_,i) => -65+i*11);
  const onionEdges = [[105,116,124,132,140,148],[148,156,164,172,180,189]];
  const pickleBounds = [-17,-5,1.3,7.5,17];
  function meatId(s: string) { return `${id}-${s}`; }
</script>

{#snippet untrimmed(wet: number)}
  {@render fillet(0,0,meatId('tenderloin'))}
  {#each fat as d,i (d)}<path {d} fill={i?'#eed7ba':'#eadbd6'} stroke="#b58d81" stroke-width=".9" />{/each}
  {#if wet>0}<g opacity={wet}>{#each sheen as s (s)}
    <path d="M{s[0]} {s[1]} q-4 4 -1 5 q4 1 3 -2Z" fill="#d5b6b0" stroke="#aa7e77" stroke-width=".7" /><path d="M{s[0]-.7} {s[1]+2.5} v1.2" stroke="#eee0d5" stroke-width="1" />
  {/each}</g>{/if}
{/snippet}
{#snippet fromFridge()}
  {@const out = ease(p,.04,.55)}
  {@render fridge()}
  <path d="M17 143 l97 -1 18 11 -117 1Z" fill="#d3ae85" /><path d="M15 154 h117 v6 H15Z" fill="#93694d" />
  <g transform="translate({mix(218,74,out)} {mix(130,146,out)-Math.sin(out*Math.PI)*10}) scale({mix(.65,.86,out)})">
    {@render plate()}<g transform="translate(0 -8) scale(.8)">{@render untrimmed(1)}</g>
  </g>
  {@render timer('≈30 min',part(p,.55,.98))}
{/snippet}
{#snippet meatBoard()}
  <path d="M56 77 H262 Q270 77 272 85 L293 156 Q298 171 284 173 H36 Q24 172 29 159 L47 85 Q49 77 56 77Z" fill="#995c57" />
  <path d="M56 77 H262 Q270 77 272 85 L293 154 Q296 165 283 166 H37 Q26 165 30 154 L47 85 Q49 77 56 77Z" fill="#dcaea4" />
  <path d="M59 85 H257 Q262 85 263 91 L282 151 Q284 157 275 157 H48 Q39 157 42 150 L55 91 Q56 85 59 85Z" fill="none" stroke="#ba847c" />
{/snippet}
{#snippet dry()}
  {@const pass = Math.min(1,Math.floor(part(p,.04,.89)*2))}
  {@const beat = part(p,.04,.89)*2-pass}
  {@const touch = ease(beat,.12,.43)-ease(beat,.55,.86)}
  {@const slid = ease(p,.39,.57)}
  {@const leave = ease(p,.76,.98)}
  {@render meatBoard()}
  <g transform="translate(151 125) scale(1.13)">{@render untrimmed(1-.48*ease(p,.12,.25)-.52*ease(p,.59,.71))}</g>
  <g transform="translate({117+53*slid+47*leave} {70+43*touch-13*leave}) rotate({-8+6*touch+12*leave}) scale(.87 {1-.23*touch})">
    {@render towel(.43*ease(p,.14,.24)+.57*ease(p,.6,.7))}
    <path d="M-48 -8 l5 12 m6 -19 6 22 m-2 -22 5 20" fill="none" stroke="#d5ccba" stroke-width=".85" stroke-dasharray="1.5 2" />
  </g>
{/snippet}
{#snippet trim()}
  {@const time = part(p,.03,.95)*2}
  {@const n = Math.min(1, Math.floor(time))}
  {@const beat = time-n}
  {@const slice = ease(beat,.12,.71)}
  {@const drop = ease(beat,.02,.12)-ease(beat,.73,.96)}
  {@render meatBoard()}
  <g transform="translate(144 123) scale(1.12)">
    {@render fillet(0,0,meatId('trimming'))}
    {#each fat as d,i (d)}
      {@const t = time-i}
      {@const cut = ease(t,.12,.71)}
      {@const edge = mix(i?-48:-53,i?50:42,cut)}
      {@const away = ease(t,.71,.99)}
      <clipPath id="{id}-attached{i}"><rect x={edge} y="-30" width="130" height="60" /></clipPath>
      <clipPath id="{id}-loose{i}"><rect x="-65" y="-30" width={65+edge} height="60" /></clipPath>
      {#if cut<1}<path {d} clip-path="url(#{id}-attached{i})" fill={i?'#eed7ba':'#eadbd6'} stroke="#b58d81" stroke-width=".9" />{/if}
      {#if cut>0}<g transform="translate({(i?12:-9)*away} {(i?27:-24)*away}) rotate({11*cut*(1-away)} {edge} {i?6:-11})"><path {d} clip-path="url(#{id}-loose{i})" fill={i?'#eed7ba':'#eadbd6'} stroke="#b58d81" stroke-width=".9" /></g>{/if}
    {/each}
    {#if p<.98}<ChefKnife transform={`translate(${mix(n?-48:-53,n?50:42,slice)} ${(n?6:-11)-26*(1-drop)}) rotate(-8) scale(.75) translate(48 22)`} />{/if}
  </g>
{/snippet}
{#snippet strips()}
  {@const cuts = beefBounds.length-2}
  {@const time = part(p,.05,.92)*cuts}
  {@const n = Math.min(cuts-1,Math.floor(time))}
  {@const phase = time-n}
  {@const done = n+Number(phase>=.51)}
  {@const down = ease(phase,.06,.51)-ease(phase,.57,.84)}
  {@const x = mix(beefBounds[n+1],beefBounds[Math.min(n+2,cuts)],ease(phase,.82,1))}
  {@render meatBoard()}
  <g transform="translate(168 122) scale(1.17)">
    <defs><g id="{id}-grain">{@render fillet(0,0,meatId('across'))}</g></defs>
    {#if done<cuts}
      <clipPath id="{id}-remaining"><rect x={beefBounds[done]} y="-30" width="134" height="59" /></clipPath>
      <use href="#{id}-grain" clip-path="url(#{id}-remaining)" />
    {/if}
    {#each beefBounds.slice(1) as right,i (right)}
      {#if i<done || done===cuts}
        {@const released = ease(time-Math.min(i,cuts-1),.51,.91)}
        <clipPath id="{id}-strip{i}"><rect x={beefBounds[i]} y="-30" width={right-beefBounds[i]} height="60" /></clipPath>
        <g transform="translate({(i===cuts?4:-(cuts-i)*3.4)*released} {(4+i%2*4)*released})">
          <use href="#{id}-grain" clip-path="url(#{id}-strip{i})" />
          {#if i<cuts}<path d="M{right-1.6} -25 v50" clip-path="url(#{meatId('across')}-beef)" fill="none" stroke="#df8c7d" stroke-width="1.7" opacity={released} />{/if}
        </g>
      {/if}
    {/each}
    {#if p<.98}<g opacity={1-ease(p,.92,.98)}><ChefKnife transform={`translate(${x} ${22-45*(1-down)}) rotate(-105) scale(.63) translate(48 22)`} /></g>{/if}
  </g>
{/snippet}
{#snippet onionCut()}
  {@const open = ease(p,.15,.29)}
  {@const time = part(p,.31,.94)*8}
  {@const stroke = Math.min(7,Math.floor(time))}
  {@const phase = time-stroke}
  {@const done = stroke+Number(phase>=.53)}
  {@const bladeX = (n: number) => onionEdges[n<4?0:1][n%4+1]+(n<4?-22:30)}
  {@const x = mix(148, mix(bladeX(stroke),bladeX(Math.min(7,stroke+1)),ease(phase,.78,1)),ease(p,.19,.31))}
  {@const down = ease(p,.03,.15)-ease(p,.17,.26)+ease(phase,.04,.53)-ease(phase,.58,.82)}
  {@render board()}
  <defs><g id="{id}-bulb">{@render peeledOnion()}</g></defs>
  {#each onionEdges as edges,h (edges)}
    {@const count = Math.max(0,Math.min(4,done-4*h))}
    <g transform="translate({(h?30:-22)*open} 0)">
      {#if count<4}
        <clipPath id="{id}-half{h}"><rect x={edges[count]} y="72" width={edges[5]-edges[count]} height="80" /></clipPath>
        <use href="#{id}-bulb" clip-path="url(#{id}-half{h})" />
      {/if}
      {#each edges.slice(1) as edge,i (edge)}
        {#if i<count || count===4}
          {@const away = ease(time-4*h-Math.min(i,3),.53,.95)}
          <clipPath id="{id}-slice{h}-{i}"><rect x={edges[i]} y="72" width={edge-edges[i]} height="80" /></clipPath>
          <g transform="translate({(i-3)*6*away} {(i%2?4:1)*away}) rotate({(i-2)*4*away} {edge} 134)">
            <use href="#{id}-bulb" clip-path="url(#{id}-slice{h}-{i})" />
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform={`translate(${x} ${80+70*down}) rotate(-105) scale(.59) translate(48 22)`} /></g>{/if}
{/snippet}
{#snippet pickles()}
  {@const shift = ease(p,.23,.36)}
  {@const tip = ease(p,.14,.23)-ease(p,.4,.46)}
  {@const raise = ease(p,.01,.14)}
  {@const exit = ease(p,.4,.48)}
  {@const sx = 90+73*shift}
  {@const sy = 76-19*raise}
  {@const time = part(p,.45,.97)*6}
  {@const n = Math.min(5,Math.floor(time))}
  {@const phase = time-n}
  {@const down = ease(phase,.05,.51)-ease(phase,.59,.81)}
  {@const done = n+Number(phase>=.51)}
  {@render board()}
  {#if exit<1}
    <g transform="translate({90-167*ease(p,.14,.24)} 106) scale(.82)">{@render bowl()}<ellipse rx={33+21*raise} ry={5+4*raise} fill="#b5bb83" stroke="none" /></g>
    {#if p>.04 && p<.15}{#each [-12,0,13] as dx,i (dx)}
      {@const drop=(p*8+i*.32)%1}
      <path d="M{90+dx} {88+drop*15} v3" stroke="#cfd69b" fill="none" stroke-width="2" />
    {/each}{/if}
    <g transform="translate({sx} {sy-32*exit}) rotate({34*tip}) scale(-.74 .74)" opacity={1-exit}>{@render sieve()}</g>
  {/if}
  {#each [92,211] as x,h (x)}
    {@const count = Math.max(0, Math.min(3,done-h*3))}
    {@const slide = ease(p,h?.29:.14,h?.37:.22)}
    {@const drop = ease(p,h?.365:.215,h?.45:.31)}
    {@const dx = mix(h?-4:4,43,slide)}
    {@const angle = 34*tip*Math.PI/180}
    <g transform="translate({mix(sx+dx*Math.cos(angle),x,drop)} {mix(sy+dx*Math.sin(angle)-5-h*5,124,drop)}) rotate({(34*tip+(h?-7:4))*(1-drop)}) scale({mix(.76,1.13,drop)})">
      <defs><g id="{id}-gherkin{h}">{@render pickle()}</g><mask id="{id}-skin{h}" style="mask-type:alpha"><use href="#{id}-gherkin{h}" /></mask></defs>
      {#if count<3}<clipPath id="{id}-rest{h}"><rect x="-46" y={pickleBounds[count]} width="93" height="43" /></clipPath><use href="#{id}-gherkin{h}" clip-path="url(#{id}-rest{h})" />{/if}
      {#each pickleBounds.slice(1) as b,i (b)}
        {#if i<count || count===3}
          {@const f = ease(time-3*h-Math.min(i,2),.51,.94)}
          <clipPath id="{id}-stick{h}-{i}"><rect x="-45" y={pickleBounds[i]} width="90" height={b-pickleBounds[i]} /></clipPath>
          <g transform="translate({(i%2?4:-3)*f} {(i===3?4:-5*(3-i))*f}) rotate({(i-1.5)*2*f})">
            <use href="#{id}-gherkin{h}" clip-path="url(#{id}-stick{h}-{i})" />
            {#if i<3}<rect x="-45" y={b-2.2} width="90" height="2.2" fill="#d2d497" stroke="none" mask="url(#{id}-skin{h})" opacity={f} />{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p>.425 && p<.998}
    {@const next = Math.min(5,n+1)}
    {@const move = ease(phase,.81,1)}
    {@const x = mix(n<3?92:211,next<3?92:211,move)}
    {@const y = mix(pickleBounds[1+n%3],pickleBounds[1+next%3],move)}
    <ChefKnife transform={`translate(${x-40} ${124+y*1.13-24*(1-down)}) rotate(-13) scale(1.07) translate(48 22)`} />
  {/if}
{/snippet}

{#if step===1}{@render fromFridge()}
{:else if step===2}{@render dry()}
{:else if step===3}{@render trim()}
{:else if step===4}{@render strips()}
{:else if step===5}<g transform="translate(13 7) scale(.92)"><OnionPrep action="peel" progress={p} /></g>
{:else if step===6}<g transform="translate(13 7) scale(.92)">{@render onionCut()}</g>
{:else if step===7}<SoupPrep step={2} progress={p} />
{:else if step===8}{@render pickles()}{/if}
