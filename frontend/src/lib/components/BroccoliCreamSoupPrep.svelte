<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const body = 'M-44 -20 L-35 -19 Q-19 -9 -6 -11 Q15 -14 48 -12 Q53 -4 49 12 Q22 15 -5 11 Q-19 9 -34 21 L-44 19 L-40 12 L-23 2 Q-32 4 -52 5 L-56 -2 L-51 -6 L-31 -5 L-46 -14Z';
  const branches = [
    { x: -40, y: 17, a: -140, scale: .80, endX: -117, endY: 28 },
    { x: -54, y: 0, a: -93, scale: .94, endX: -102, endY: -10 },
    { x: -43, y: -16, a: -47, scale: 1.03, endX: -57, endY: -18 },
  ];
  const lanes = [-15, -5, 5, 15];
  // Crosscut right to left. The final stroke releases both end pieces.
  const edges = [-57,-41,-26,-11,4,19,34,52];
  const slices = edges.slice(0,-1).map((lo,i) => ({ lo, hi: edges[i+1], dx: 2+i*9, dy: i%2 ? -7 : 12, a: (i%3-1)*9 }));
</script>

{#snippet stalk(skin: boolean)}
  <path d={body} fill={skin?'#91b467':'#c6da99'} stroke={skin?'#57794a':'#93ab70'} stroke-width="1.7" />
  {#if skin}
    <path d="M-36 -14 Q-11 0 7 -5 Q27 -8 44 -6 M-47 -1 Q-30 -1 -20 1 M-35 15 Q-16 4 3 6 Q25 9 44 6" fill="none" stroke="#b8cd86" stroke-width="2.3" />
    <path d="M-15 -4 Q13 -1 33 -4 M3 9 L19 10" fill="none" stroke="#789d55" stroke-width="1.3" />
  {:else}
    <path d="M-39 -16 Q-15 -2 6 -6 L44 -8 M-33 13 Q-15 2 6 6 L42 7" fill="none" stroke="#e1e9b9" stroke-width="2.5" />
  {/if}
  <path d="M48 -12 Q42 -11 43 2 Q43 11 49 12 Q54 0 48 -12Z" fill="#d5e0ab" stroke="#8ca96b" stroke-width="1.3" />
{/snippet}

{@render board()}
{#if step===2}
  {@const t = part(p,.03,.91)*branches.length}
  {@const k = Math.min(2,Math.floor(t))}
  {@const f = t-k}
  {@const next = branches[Math.min(k+1,2)]}
  {@const b = branches[k]}
  {@const move = ease(f,.73,1)}
  {@const lift = 1-ease(f,.06,.47)+ease(f,.55,.80)}
  <clipPath id="{id}-neck"><rect x="-24" y="-26" width="48" height="35" /></clipPath>
  <g transform="translate(186 120)">
    {@render stalk(true)}
    {#each branches as branch,i (branch.x+branch.y)}
      {@const release = ease(t,i+.48,i+.95)}
      <g transform="translate({mix(branch.x,branch.endX,release)} {mix(branch.y,branch.endY,release)-6*Math.sin(release*Math.PI)}) rotate({mix(branch.a,-12+i*9,release)}) scale({branch.scale}) translate(0 -9)">
        <g clip-path="url(#{id}-neck)">{@render floret()}</g>
      </g>
    {/each}
    {#if t<3}<g opacity={1-ease(t,2.77,3)} transform="translate({mix(b.x,next.x,move)} {mix(b.y,next.y,move)}) rotate({mix(b.a,next.a,move)})"><ChefKnife transform={`translate(0 ${2-26*lift}) scale(.71)`} /></g>{/if}
  </g>
{:else if step===3}
  {@const t = part(p,.03,.94)*4}
  {@const k = Math.min(3,Math.floor(t))}
  {@const f = t-k}
  {@const sweep = ease(f,.06,.70)}
  {@const reset = ease(f,.74,1)}
  <g transform="translate(153 115) scale(1.33)">
    {@render stalk(false)}
    {#each lanes as y,i (y)}
      {@const u = t-i}
      {@const peel = ease(u,.06,.70)}
      {@const edge = mix(52,-57,peel)}
      {@const fall = ease(u,.70,.97)}
      <clipPath id="{id}-skin-{i}"><rect x="-58" y={i===0?-23:y-5} width={Math.max(0,edge+58)} height={i===0?13:i===3?14:10} /></clipPath>
      {#if peel<1}<g clip-path="url(#{id}-skin-{i})">{@render stalk(true)}</g>{/if}
      {#if peel>0}
        <g transform="translate({edge+fall*(4+i*2)} {mix(y,24+i*4,fall)}) scale({peel} 1)">
          <path d="M0 0 Q15 -7 33 -4 T69 -6 Q80 -12 90 -7 Q97 -3 103 -8 Q99 1 88 -2 Q78 -7 69 -2 Q56 3 37 0 Q18 -4 3 4Z" fill={i%2?'#9ab96d':'#83a960'} stroke="#66874d" stroke-width="1.1" />
        </g>
      {/if}
    {/each}
    {#if t<4}<g transform="translate({mix(mix(52,-57,sweep),52,reset)} {mix(lanes[k],lanes[Math.min(k+1,3)],reset)-2-12*Math.sin(Math.PI*reset)}) rotate(-79) scale(.9)" opacity={1-ease(t,3.72,4)}>{@render peeler()}</g>{/if}
  </g>
{:else if step===4}
  {@const t = part(p,.04,.94)*6}
  {@const k = Math.min(5,Math.floor(t))}
  {@const f = t-k}
  {@const down = ease(f,.03,.48)-ease(f,.58,.82)}
  {@const move = ease(f,.78,1)}
  {@const done = Math.min(6,k+Number(f>=.48))}
  <g transform="translate(134 119) scale(1.19)">
    {#if done<6}
      <clipPath id="{id}-remainder"><rect x="-58" y="-24" width={edges[7-done]+58} height="50" /></clipPath>
      <g clip-path="url(#{id}-remainder)">{@render stalk(false)}</g>
    {/if}
    {#each slices as s,i (s.lo)}
      {@const cut = Math.min(5,6-i)}
      {#if t>=cut+.48}
        {@const split = ease(t,cut+.48,cut+.86)}
        <clipPath id="{id}-piece-{i}"><rect x={s.lo} y="-24" width={s.hi-s.lo} height="50" /></clipPath>
        <g transform="translate({s.dx*split} {s.dy*split}) rotate({s.a*split} {(s.lo+s.hi)/2} 0)">
          <g clip-path="url(#{id}-piece-{i})">
            {@render stalk(false)}
            <clipPath id="{id}-flesh-{i}"><path d={body} /></clipPath>
            <g clip-path="url(#{id}-flesh-{i})"><path d="M{s.lo+1} -23 v48" fill="none" stroke="#e4edbb" stroke-width="4" /></g>
          </g>
        </g>
      {/if}
    {/each}
    {#if t<6}<g opacity={1-ease(t,5.80,6)}><ChefKnife transform={`translate(${mix(edges[6-k],edges[Math.max(1,5-k)],move)+1-14*(1-down)} ${-22*(1-down)}) rotate(-90) scale(.82)`} /></g>{/if}
  </g>
{/if}
