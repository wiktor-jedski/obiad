<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import GridDice from './ZucchiniLecsoGridDice.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { tomato, whole, shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ripples, stream } from './CarbonaraFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { ribbon } from './PastaWithFavaBeansPasta.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [-31,-9,4,18];
  const cols = [-24,-13,-4,5,14,24];
  const onionEdges = [124,136,148,160,172,184,196,208,220,232,244,258];
</script>

{#snippet garlic()}
  {@const peel = part(p,.015,.19)}
  {@const h = 2*part(p,.19,.32)}
  {@const v = 4*part(p,.32,.55)}
  {@const strips = Math.min(2,Math.floor(h+.46))}
  {@const freed = Math.min(4,Math.floor(v+.46))}
  <g transform="translate(81 125)">
    <defs><g id="{id}-clove">{@render whole('garlic')}</g></defs>
    {#each [0,1,2] as r (r)}
      {#if r<=strips}
        {@const loose = ease(h,Math.min(1,r)+.54,Math.min(1,r)+.95)}
        <g transform="translate(0 {(r-1)*3*loose})">
          {#if freed<4}
            <clipPath id="{id}-garlic-{r}"><rect x={cols[freed]} y={rows[r]} width={24-cols[freed]} height={(r===strips?18:rows[r+1])-rows[r]} /></clipPath>
            <use href="#{id}-clove" clip-path="url(#{id}-garlic-{r})" />
          {/if}
          {#each [0,1,2,3,4] as c (c)}
            {#if (c<freed || freed===4) && !(r===0 && (c===0 || c===4))}
              {@const apart = ease(v,Math.min(c,3)+.54,Math.min(c,3)+.95)}
              <g transform="translate({(cols[c]+cols[c+1])/2+(c-2)*2.1*apart} {(rows[r]+rows[r+1])/2+(r-1)*2*apart})" fill="#faedc8" stroke="#b79b74" stroke-width="1">
                <path d="m-3 -3 3.6 -1.6 2.8 2.6 -1.4 2.3 -4 .4Z" /><path d="m-.6 3.4 3.5 -1.5 2.5 2.7 -3.2 2.3 -2.7 -.9Z" />
              </g>
            {/if}
          {/each}
        </g>
      {/if}
    {/each}
    {#each [0,1] as side (side)}
      {@const pull = ease(peel,.34*side,.61+.39*side)}
      <g transform="translate({(side?16:-19)*pull} {-34*pull-9*Math.sin(pull*Math.PI)}) rotate({(side?62:-53)*pull}) scale(1 {1-.53*pull})" fill={side?'#d4ad93':'#c49883'} stroke="#a77f68" stroke-width="1.3">
        <path d={side?'M-5 -29 Q12 -24 19 -11 Q27 5 13 13 Q3 19 -7 15 Q-16 5 -10 -8Z':'M-5 -29 Q-4 -21 -16 -13 Q-27 -2 -20 10 Q-14 19 -6 15 Q-17 1 -8 -12Z'} />
        <path d={side?'M-1 -21 Q14 -10 12 4':'M-10 -13 Q-22 -1 -14 10'} fill="none" stroke="#f1d8bc" />
      </g>
    {/each}
    {#if p<.19}
      <ChefKnife transform={`translate(${-8+20*peel} ${-21+19*Math.sin(Math.PI*peel)}) rotate(-28) scale(.52) translate(48 22)`} />
    {:else if p<.56}
      {@const cross = p>=.32}
      {@const t = cross?v:h}
      {@const k = Math.min(cross?3:1,Math.floor(t))}
      {@const phase = t-k}
      {@const down = ease(phase,.07,.54)-ease(phase,.6,.84)}
      {@const edges = cross?cols:rows}
      {@const edge = mix(edges[k+1],edges[Math.min(cross?3:1,k+1)+1],ease(phase,.82,1))}
      <ChefKnife transform={cross?`translate(${edge} ${-55+28*down}) rotate(-105) scale(.61) translate(-28 1)`:`translate(25 ${edge-22+22*down}) rotate(-15) scale(.70) translate(-28 1)`} />
    {/if}
  </g>
{/snippet}

{#snippet greenOnion()}
  {@const t = 10*part(p,.57,.97)}
  {@const cut = Math.min(9,Math.floor(t))}
  {@const phase = t-cut}
  {@const finished = cut+Number(phase>=.54)}
  {#if finished<10}
    <clipPath id="{id}-onion"><rect x={onionEdges[finished]} y="94" width={258-onionEdges[finished]} height="63" /></clipPath>
    <g clip-path="url(#{id}-onion)" stroke="#64834c" stroke-width="1.5">
      <path d="M125 131 q1 -10 12 -9 q12 1 24 3 q26 1 48 -5 l43 -14 q-8 9 -34 17 l-35 10 -30 1 q-15 7 -23 5 q-5 -1 -5 -8Z" fill="#91b969" />
      <path d="M124 131 q1 -10 13 -9 l24 4 17 1 -3 6 -21 1 q-16 8 -25 4Z" fill="#e2e4bb" stroke="#a2b385" />
      <path d="M169 128 q18 0 42 -2 l46 -6 q-10 6 -37 11 l-41 4 -11 -1Z" fill="#669856" />
      <path d="M128 130 q4 -4 13 -4" stroke="#faf2d5" fill="none" />
    </g>
  {/if}
  {#each onionEdges.slice(1) as right,i (right)}
    {#if i<finished || finished===10}
      {@const apart = ease(t,Math.min(9,i)+.54,Math.min(9,i)+.96)}
      {@const x = (onionEdges[i]+right)/2-4*apart}
      <g transform="translate({x} {133-i*.39+(i%2?3:-2)*apart}) rotate({(i%3-1)*27*apart}) scale({i<3?1.05:.89})">{@render ring(i<3?0:1)}</g>
      {#if i>=4}<g transform="translate({x+2} {123-(i-4)*1.9-2*apart}) rotate({-17*i}) scale(.81)">{@render ring(2)}</g>{/if}
    {/if}
  {/each}
  {#if p>=.55 && p<.99}
    {@const edge = mix(onionEdges[cut+1],onionEdges[Math.min(9,cut+1)+1],ease(phase,.83,1))}
    {@const down = ease(phase,.04,.54)-ease(phase,.59,.84)}
    <g opacity={ease(p,.55,.57)-ease(p,.97,.99)}><ChefKnife transform={`translate(${edge} ${82+24*down}) rotate(-105) scale(.48) translate(-28 1)`} /></g>
  {/if}
{/snippet}

{#snippet blanch()}
  {@const hot = ease(p,.11,.32)}
  {@const tip = ease(p,.025,.11)-ease(p,.30,.39)}
  {@const away = ease(p,.35,.47)}
  {@const scoop = ease(p,.37,.45)}
  {@const carry = ease(p,.46,.66)}
  {@const x = mix(96,221,carry)}
  {@const y = mix(121,123,carry)-42*Math.sin(Math.PI*carry)}
  {@const cold = ease(p,.67,.75)-ease(p,.90,.98)}
  {@render basin()}
  <g transform="translate(96 129) scale(.69)">{@render bowl()}
    <ellipse rx={63*hot} ry={13*hot} fill="#adced0" stroke="none" />
  </g>
  <g transform="translate(221 127) scale(.80)">{@render colander()}</g>
  {#if p>.35 && p<.74}
    <g transform="translate({x+19*(1-scoop)} {y+7-30*(1-scoop)-24*ease(p,.66,.74)}) scale(.82)" opacity={scoop-ease(p,.66,.74)}>{@render spoon()}</g>
  {/if}
  <g transform="translate({x} {y}) scale(.84)">{@render tomato(0)}
    <path d="M-24 8 Q0 18 24 8 Q18 23 0 21 Q-16 23 -24 8Z" fill="#a2c6c8" opacity={.60*hot*(1-carry)} stroke="none" />
  </g>
  {#if away<1}
    {@render stream('M101 61 Q98 78 96 103',.09,.34,p,'#9cc9ce',4.4)}
    <g transform="translate({101+75*away} {61-49*away}) rotate({-42*tip}) scale(.62) translate(66 42)" opacity={1-away}>
      {@render kettle(.78*(1-.79*hot),1,p,`${id}-kettle`,tip)}
    </g>
  {/if}
  <g opacity={.78*hot}>{@render steam(84,101,p)}</g>
  {@render shower(223,40,58,cold)}
  {#each [-23,-8,8,24] as dx (dx)}<path d="M{221+dx} {163-Math.abs(dx)*.16} v10" fill="none" stroke="#93c3cd" opacity={cold} />{/each}
{/snippet}

{#snippet peeling()}
  {@const pull = ease(p,.13,.86)}
  {@const enter = ease(p,.02,.13)}
  {@const setDown = ease(p,.78,.96)}
  <g transform="translate(154 120) scale(1.38 1.16)">
    {@render tomato(1)}
    {#if pull<1}
      <clipPath id="{id}-red"><rect x={-31+64*pull} y="-29" width="65" height="58" /></clipPath>
      <g clip-path="url(#{id}-red)">{@render tomato(0)}</g>
    {/if}
    {#if pull>0}
      <g transform="translate({-28+61*pull+20*setDown} {-4+11*setDown-16*Math.sin(pull*Math.PI)}) rotate({16-28*setDown}) scale({.18+.82*pull})">
        <path d="M0 0 q-11 -7 -12 -13 q-5 -11 4 -16 q9 -4 14 2 q-8 -4 -11 2 q-3 6 6 12 q14 11 8 20 q-8 11 -22 5 q13 2 14 -5 q2 -4 -1 -7Z" fill="#c94f3e" stroke="#964638" stroke-width="1.4" />
        <path d="M-8 -23 q-7 9 6 19 q10 7 6 13" fill="none" stroke="#f1a08a" stroke-width="1.7" />
      </g>
    {/if}
  </g>
  {#if p<.94}
    <g opacity={1-ease(p,.83,.94)}><ChefKnife transform={`translate(${154+1.38*(-28+61*pull)} ${108-25*(1-enter)-17*Math.sin(pull*Math.PI)}) rotate(-24) scale(.61) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#if step===7}
  <g transform="translate(218 51) scale(.49) translate(-160 -112)"><SoupVessel fill="#9ac2c5" />
    <g transform="translate(160 111)">{#each [-1,0,1] as n (n)}<g transform="translate({24*n} {2*n})">{@render ribbon(n+1)}</g>{/each}{@render ripples(p,.7)}</g>
  </g>
  <g transform="translate(218 38) scale(.66)">{@render steam(0,0,p)}</g>
  {@render board()}{@render garlic()}{@render greenOnion()}
{:else if step===8}{@render blanch()}
{:else if step===9}{@render board()}{@render peeling()}
{:else if step===10}{@render board()}<g transform="translate(154 120)"><GridDice kind="tomato" progress={p} knife /></g>{/if}
