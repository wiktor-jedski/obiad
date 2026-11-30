<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cod, cuts, middles, pieces, portion } from './FishInGreekStyleFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const rows = [95,137];
  const xs = [100,160,220];
  const dust = Array.from({length: 9}, (_,i)=>({x:(i*17%32)-16, y:(i*7%10)-5}));
  const ends = [0,1,2];
</script>

{#snippet drying()}
  {@const t = part(p,.05,.91)*2}
  {@render board()}
  {#each rows as y,k (y)}
    {@const dry = ease(t-k,.26,.56)}
    <g transform="translate(160 {y})">
      {@render cod()}
      <g fill="#a9cdcc" stroke="#7caaaa" stroke-width=".9" opacity={1-dry}>
        {#each [-47,-20,7,30,51] as x,i (x)}<path transform="translate({x} {-4+(i%2)*6})" d="M0 -3 q-5 4 -4 6 q3 3 6 0 q1 -2 -2 -6Z" />{/each}
      </g>
    </g>
  {/each}
  <g transform="translate(57 104) rotate(-8)"><path d="M-10 -31 Q0 -36 11 -31 V14 Q2 21 -10 15Z" fill="#f2ead8" /><ellipse cy="-31" rx="10.6" ry="4.6" fill="#fbf6e8" /><ellipse cy="-31" rx="3.5" ry="1.7" fill="#9f947e" stroke="none" /><path d="M-3 -23 v32" stroke="#d5cbb4" stroke-dasharray="3 3" fill="none" /></g>
  {@const n = Math.min(1,Math.floor(t))}
  {@const f = t-n}
  {@const down = ease(f,.04,.28)-ease(f,.63,.89)}
  {@const y = mix(rows[n],rows[Math.min(1,n+1)],ease(f,.89,1))}
  {@const clear = ease(p,.89,.99)}
  <g transform="translate({160+50*clear} {mix(y-33*(1-down),43,clear)}) scale(1.34 .81)">
    {@render towel(ease(t,.28,.59))}
    <path d="M-38 -8 l4 4 4 -4 m10 2 4 4 4 -4 m8 0 4 4 4 -4 m7 2 4 4 4 -4" stroke="#d7cebb" stroke-width="1" fill="none" />
  </g>
{/snippet}

{#snippet cutting()}
  {@const t = part(p,.035,.94)*4}
  {@const n = Math.min(3,Math.floor(t))}
  {@const f = t-n}
  {@const done = n+Number(f>=.51)}
  {@const down = ease(f,.05,.51)-ease(f,.59,.78)}
  {@const next = Math.min(n+1,3)}
  {@const x = mix(160+cuts[1+n%2],160+cuts[1+next%2],ease(f,.78,1))}
  {@const y = mix(rows[Math.floor(n/2)],rows[Math.floor(next/2)],ease(f,.78,1))}
  {@render board()}
  {#each rows as cy,k (cy)}
    {@const severed = Math.min(2,Math.max(0,done-2*k))}
    <g transform="translate(160 {cy})">
      {#if severed<2}
        <clipPath id="{id}-rest{k}"><rect x={cuts[severed]} y="-29" width="155" height="58" /></clipPath>
        <g clip-path="url(#{id}-rest{k})">{@render cod()}</g>
        {#if severed===1}<path d="M-24 -15 v28" stroke="#b5ad99" stroke-width="1.7" />{/if}
      {/if}
      {#each ends as i (i)}
        {#if severed>i || severed===2}
          {@const sep = ease(t-(2*k+Math.min(i,1)),.51,.91)}
          <g transform="translate({middles[i]+(i===0 ? -10 : i===2 ? 10 : 0)*sep} {i===1 ? 2*sep : 0})">{@render portion(i)}</g>
        {/if}
      {/each}
    </g>
  {/each}
  {@const clear = ease(p,.94,1)}
  <ChefKnife transform="translate({mix(x,192,clear)} {mix(y+17-29*(1-down),55,clear)}) rotate({mix(-90-29*(1-down),-19,clear)}) scale(.62) translate(48 22)" />
{/snippet}

{#snippet seasoning()}
  {@const t = part(p,.03,.95)*2}
  {@render board()}
  {#each pieces as i (i)}
    {@const col = i%3}
    {@const y = rows[Math.floor(i/3)]+Number(col===1)*2}
    {@const cast = i<3 ? i : 8-i}
    <g transform="translate({xs[col]} {y})">{@render portion(col)}</g>
    {#each [0,1] as kind (kind)}
      {#each dust as d,j (d)}
        {@const launch = kind+cast*.135+.012*j}
        {@const f = part(t,launch,launch+.16)}
        {#if f>0}<circle cx={xs[col]+d.x*.8} cy={mix(60,y-2+d.y*.55,f)} r={kind ? 1.24 : 1.65} fill={kind ? '#443d31' : '#fffdef'} stroke={kind ? 'none' : '#cec9b4'} stroke-width=".6" />{/if}
      {/each}
    {/each}
  {/each}
  {@const kind = Math.min(1,Math.floor(t))}
  {@const walk = part(t-kind,0,.81)*5}
  {@const n = Math.min(4,Math.floor(walk))}
  {@const route = [0,1,2,2,1,0]}
  {#if p<.975}<g opacity={1-ease(p,.94,.975)}>{@render shaker(mix(xs[route[n]],xs[route[n+1]],ease(walk-n)),kind===1,t-kind)}</g>{/if}
{/snippet}

{#snippet coating()}
  {@const t = part(p,.025,.97)*6}
  <g transform="translate(54 111) scale(.73 1.40)">{@render plate()}</g>
  <g transform="translate(265 111) scale(.73 1.40)">{@render plate()}</g>
  <g transform="translate(160 141) scale(.88 1.17)">{@render plate()}</g>
  <path d="M112 140 Q118 132 130 131 Q142 122 152 127 Q166 120 179 128 Q199 127 208 140 Q198 151 170 153 Q143 156 122 149Z" fill="#f1e7cd" stroke="#cabb9d" stroke-width="1.5" />
  <path d="M118 140 q9 -4 13 -4 m48 12 q14 -2 17 -6 m-53 6 10 1" stroke="#d3c6a9" fill="none" />
  {#each pieces as i (i)}
    {@const f = part(t-i)}
    {@const enter = ease(f,.05,.33)}
    {@const leave = ease(f,.68,.96)}
    {@const turn = ease(f,.35,.64)}
    {@const row = Math.floor(i/2)}
    {@const rx = (i%2-.5)*34}
    {@const y = 95+15*row}
    {@const px = mix(mix(54+rx,160,enter),265+rx,leave)}
    {@const py = mix(mix(y,138,enter),y,leave)-26*Math.sin(Math.PI*enter)-28*Math.sin(Math.PI*leave)}
    {@const size = .51+.64*(enter-leave)}
    <g transform="translate({px} {py}) scale({size} {size*(.84-.68*Math.sin(Math.PI*turn))})">{@render portion(i%3,ease(f,.44,.69),0,true)}</g>
    {#if f>0 && f<1}<g transform="translate({px+5*size} {py}) scale(.67)">{@render tongs(.06)}</g>{/if}
  {/each}
{/snippet}

{#snippet frying()}
  {@const add = part(p,.025,.33)*6}
  {@const flip = part(p,.39,.73)*6}
  {@const cook = ease(p,.71,.93)}
  {@render burner(146,174,.91)}<Skillet />
  <ellipse cx="146" cy="120" rx="91" ry="28" fill="#b79b59" stroke="#dbc482" stroke-width="1.3" />
  {#if p<.39}<g transform="translate(146 53) scale(.99 .85)" opacity={1-ease(p,.33,.39)}>{@render plate()}</g>{/if}
  {#each pieces as i (i)}
    {@const drop = ease(add-i,.04,.9)}
    {@const roll = part(flip-i,.12,.87)}
    {@const lifted = Math.sin(roll*Math.PI)}
    {@const col = i%3}
    {@const x = mix(146+(col-1)*32,146+(col-1)*50,drop)}
    {@const y = mix(i<3 ? 47 : 60,i<3 ? 109 : 131,drop)-17*Math.sin(drop*Math.PI)-14*lifted}
    {#if roll>0 && roll<1}<g transform="translate({x} {y+3}) rotate({-18*lifted}) scale(.66)">{@render slotted()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(.60,.82,drop)} {mix(.39,.62,drop)*(1-.9*lifted)})">
      {@render portion(col,1,roll>=.5 ? .82+.18*cook : 0)}
    </g>
    {#if drop>0 && drop<1}<g transform="translate({x+7} {y+1}) scale(.65)">{@render tongs(.1)}</g>{/if}
  {/each}
  {@render bubbles(p,146,119,82,22,.55+.25*ease(p,.06,.36))}
  <g transform="translate(145 91)">{@render steam(p,ease(p,.2,.62)*.68)}</g>
{/snippet}

{#if step===14}{@render drying()}
{:else if step===15}{@render cutting()}
{:else if step===16}{@render seasoning()}
{:else if step===17}{@render coating()}
{:else if step===18}{@render frying()}{/if}
