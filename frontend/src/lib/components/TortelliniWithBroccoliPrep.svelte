<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  // The branch junctions and the stalk are in the same pose as the floret-separation scene.
  const stalk = 'M-44 -20 L-35 -19 Q-19 -9 -6 -11 Q15 -14 48 -12 Q53 -4 49 12 Q22 15 -5 11 Q-19 9 -34 21 L-44 19 L-40 12 L-23 2 Q-32 4 -52 5 L-56 -2 L-51 -6 L-31 -5 L-46 -14Z';
  const branches = [[-40,17,-140,.80],[-54,0,-93,.94],[-43,-16,-47,1.03]];
  const edges = [-57,-35,-20,-6,8,22,36,53];
  const cuts = edges.slice(0,-1).map((lo,i) => ({lo, hi:edges[i+1], cut:Math.min(5,6-i)}));
  const sides = [-1,1];
</script>

{#snippet stem(long = false)}
  <path d={stalk} fill="#91b467" stroke="#57794a" stroke-width="1.7" />
  {#if long}<path d="M39 -12 Q53 -13 63 -11 Q68 -1 63 13 L38 13" stroke="#627d48" fill="#94af6e" />{/if}
  <path d="M-36 -14 Q-11 0 7 -5 Q27 -8 44 -6 M-47 -1 Q-30 -1 -20 1 M-35 15 Q-16 4 3 6 Q25 9 44 6" fill="none" stroke="#c2d495" stroke-width="2.3" />
  {#if long}<path d="M63 -11 Q57 -9 58 2 Q58 12 63 13 Q69 2 63 -11Z" fill="#bbad79" stroke="#838459" />
  {:else}<path d="M48 -12 Q42 -11 43 2 Q43 11 49 12 Q54 0 48 -12Z" fill="#d5e0ab" stroke="#8ca96b" stroke-width="1.3" />{/if}
{/snippet}

{#snippet head()}
  {#each branches as b (b[0]+b[1])}<g transform="translate({b[0]} {b[1]}) rotate({b[2]}) scale({b[3]}) translate(0 -9)"><g clip-path="url(#{id}-neck)">{@render floret()}</g></g>{/each}
{/snippet}

{#if step === 1}
  {@const chop = ease(p,.045,.20)}
  {@const split = ease(p,.20,.32)}
  {@const sink = ease(p,.33,.53)}
  {@const sweep = ease(p,.53,.88)}
  {@const settle = ease(p,.89,.98)}
  {@const stemX = 186 + 44*sink - 120*sweep + 67*settle}
  <defs>
    <clipPath id="{id}-neck"><rect x="-24" y="-26" width="48" height="35" /></clipPath>
    <clipPath id="{id}-trim"><rect x="48" y="-23" width="24" height="50" /></clipPath>
  </defs>
  {#if sink < 1}<g transform="translate({-340*sink} 0)">{@render board()}</g>{/if}
  <g transform="translate({340*(1-sink)} 0)">
    <g transform="translate(-25 -109) scale(1.16 1.53)">{@render basin()}</g>
    <path d="M47 98 V58 Q47 14 82 20 L121 22 V30 L81 28 Q56 24 56 60 V97Z" fill="#9aafb0" stroke="#697f80" />
  </g>
  {#if chop === 1 && sink < 1}<g transform="translate({186+18*split-340*sink} {120+9*split}) rotate({8*split} 48 0)"><g clip-path="url(#{id}-trim)">{@render stem(true)}</g></g>{/if}
  <g transform="translate({stemX} {120-7*sink}) rotate({13*Math.sin(2*Math.PI*sweep)})">
    {#if chop < 1}{@render stem(true)}{:else}{@render stem()}{/if}
    {@render head()}
    <g fill="#bcdee0" stroke="#75a8ad" stroke-width=".9">
      <path d="M-51 -28q-6 7 -2 8q5 0 2 -8Z M-72 0q-4 5 -1 6q4 -1 1 -6Z M-36 25q-4 7 0 6q3 0 0 -6Z" opacity={ease(sweep,.05,.31)} />
      <path d="M19 -6q-3 5 -1 6q4 -1 1 -6Z" opacity={ease(sweep,.68,.85)} />
    </g>
  </g>
  {#if p < .33}<g opacity={1-ease(p,.255,.33)}><ChefKnife transform={`translate(${234+18*(1-chop)} ${117-32*(1-chop)-24*split}) rotate(-90) scale(.80)`} /></g>{/if}
  {#if sink > 0}<g transform="translate({340*(1-sink)} 0)">{@render shower(160,33,67,ease(p,.50,.57)-ease(p,.87,.93))}</g>{/if}
{:else}
  {@const slit = ease(p,.04,.28)}
  {@const apart = ease(p,.28,.36)}
  {@const t = part(p,.38,.95)*6}
  {@const k = Math.min(5,Math.floor(t))}
  {@const f = t-k}
  {@const down = ease(f,.02,.46)-ease(f,.55,.80)}
  {@const done = k+Number(f>=.46)}
  {@const bladeX = mix(edges[6-k],edges[Math.max(1,5-k)],ease(f,.79,1))}
  {@render board()}
  <g transform="translate(141 120) scale(1.13)">
    <defs><clipPath id="{id}-outline"><path d={stalk} /></clipPath></defs>
    {#each sides as side (side)}
      {@const top = side<0?-24:0}
      {#if done<6}
        <clipPath id="{id}-uncut-{side}"><rect x="-58" y={top} width={edges[7-done]+58} height="24" /></clipPath>
        <g transform="translate(0 {side*5*apart})" clip-path="url(#{id}-uncut-{side})">
          {@render stem()}
          {#if slit>0}<g clip-path="url(#{id}-outline)"><path d="M-58 {side*.8} H{mix(-58,53,slit)}" fill="none" stroke="#d8e6ab" stroke-width="2.1" /></g>{/if}
        </g>
      {/if}
      {#each cuts as c,i (c.lo)}
        {#if t>=c.cut+.46}
          {@const push = ease(t,c.cut+.46,c.cut+.91)}
          <clipPath id="{id}-cube-{side}-{i}"><rect x={c.lo} y={top} width={c.hi-c.lo} height="24" /></clipPath>
          <g transform="translate({(-10+i*8)*push} {side*(5+(6+2*(i%2))*push)})">
            <g clip-path="url(#{id}-cube-{side}-{i})">
              {@render stem()}
              <g clip-path="url(#{id}-outline)"><path d="M{c.lo+1.5} -24 V24 M{c.lo} {side*1.1} H{c.hi}" stroke="#dce7b0" stroke-width="3.4" fill="none" /></g>
            </g>
          </g>
        {/if}
      {/each}
    {/each}
    {#if p<.37}<g opacity={1-ease(p,.30,.37)}><ChefKnife transform={`translate(${mix(-45,64,slit)} ${-20*(1-ease(p,.012,.05))-22*apart}) scale(.69)`} /></g>
    {:else if t<6}<g opacity={ease(p,.37,.40)*(1-ease(t,5.79,6))}><ChefKnife transform={`translate(${bladeX+1+13*(1-down)} ${-24*(1-down)}) rotate(-90) scale(.91)`} /></g>{/if}
  </g>
{/if}
