<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { cap, chop } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { mallet } from './PorkChopsInMustardCreamSauceTools.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const portions = [[102,102],[212,102],[101,147],[214,147]];
  const scraps = [[120,53],[184,52],[139,61],[200,60]];
  const profile = [-2,-13.7,-18.5,-17,-15.8,-7];
  function seam(c: number) {
    const k = Math.min(4,Math.floor(c*5));
    return mix(profile[k],profile[k+1],5*c-k);
  }
</script>

{#snippet parchment(front: boolean)}
  <path d="M-49 -20 L41 -24 51 18 40 22 -52 20Z" fill={front?'#fff9e9':'#f3edda'} fill-opacity={front?.31:1} stroke="#bcb39e" stroke-width="1.15" />
  <path d="M37 -22 l-4 5 m-82 32 6 -7 m85 10 5 -4" stroke="#fffdef" stroke-width="1.5" fill="none" />
{/snippet}

{@render board()}
{#if step === 1}
  {@const time = part(p,.03,.95)*4}
  {@const n = Math.min(3,Math.floor(time))}
  {@const f = time-n}
  {@const peel = ease(f,.15,.65)}
  {@const lift = ease(f,.66,.83)}
  {@const back = ease(f,.83,1)}
  {@const next = portions[Math.min(3,n+1)]}
  <g transform="translate(159 51) scale(1.05 .72)">{@render plate()}</g>
  <defs><g id="{id}-fat">{@render cap()}</g></defs>
  {#each portions as [x,y],i (x)}
    {@const cut = ease(time-i,.15,.65)}
    {@const edge = mix(-40,40,cut)}
    {@const move = ease(time-i,.66,.83)}
    <g transform="translate({x} {y}) scale(1.06 .98)">{@render chop()}
      <g transform="scale(.82 .9)">
        {#if cut<1}<clipPath id="{id}-attached{i}"><rect x={edge} y="-32" width={44-edge} height="40" /></clipPath>
          <use href="#{id}-fat" clip-path="url(#{id}-attached{i})" />{/if}
        {#if cut>0}<clipPath id="{id}-cut{i}"><rect x="-44" y="-32" width={44+edge} height="40" /></clipPath>
          <g transform="translate({(scraps[i][0]-x)*move/.8692} {((scraps[i][1]-y)*move-11*Math.sin(Math.PI*move))/.882}) scale({1-.23*move} {1-.59*move}) rotate({5*cut*(1-move)} {edge} {seam(cut)})">
            <use href="#{id}-fat" clip-path="url(#{id}-cut{i})" />
          </g>{/if}
      </g>
    </g>
  {/each}
  {@const bladeX = mix(mix(portions[n][0]+.8692*mix(-40,40,peel),scraps[n][0]+26,lift),next[0]-34,back)}
  {@const bladeY = mix(mix(portions[n][1]+.882*seam(peel)-19*(1-ease(f,0,.15)),scraps[n][1]-5,lift)-11*Math.sin(Math.PI*lift),next[1]-21,back)-17*Math.sin(Math.PI*back)}
  <g opacity={1-ease(p,.94,.995)}><ChefKnife transform="translate({bladeX} {bladeY}) rotate(-39) scale(.5) translate(48 22)" /></g>
{:else if step === 2 || step === 3}
  {@const pound = step===2}
  {@const time = part(p,.18,.93)*4}
  {@const n = Math.min(3,Math.floor(time))}
  {@const f = time-n}
  {@const swing = ease(f,.03,.30)-ease(f,.34,.51)+ease(f,.54,.73)-ease(f,.78,.97)}
  {@const travel = ease(f,.79,1)}
  {@const next = portions[Math.min(3,n+1)]}
  {@const sheet = pound?ease(p,.015,.15):1-ease(p,.025,.165)}
  {#each portions as [x,y],i (x)}
    {@const s = time-i}
    {@const compressed = .52*ease(s,.285,.34)+.48*ease(s,.715,.775)}
    {@const restore = .58*ease(s,.14,.44)+.42*ease(s,.55,.84)}
    <g transform="translate({x} {y})">
      {@render parchment(false)}
      <g transform="scale(1.06 .98)">{@render chop(pound?compressed:1-restore)}</g>
      {#if !pound && s>0 && s<1}
        {@const squeeze = ease(s,.02,.28)-ease(s,.40,.52)+ease(s,.54,.74)-ease(s,.81,.97)}
        {#each [-1,1] as side (side)}<g opacity={squeeze} transform="scale({side} 1) translate({49-10*squeeze} 0)" stroke="#7c7460" stroke-width="2.3" fill="none"><path d="M7 0 H0 l4 -3.2 M0 0 l4 3.2" /></g>{/each}
      {/if}
      {#if sheet>0}<g transform="translate({3+(1-sheet)*17} {-2-29*(1-sheet)}) rotate(-2)" opacity={sheet}>{@render parchment(true)}</g>{/if}
    </g>
  {/each}
  {#if pound}
    <g transform="translate({mix(portions[n][0]-10+18*ease(f,.34,.51),next[0]-10,travel)} {mix(portions[n][1],next[1],travel)-6-39*(1-swing)-22*ease(p,.92,.99)}) rotate({-10+8*swing}) scale(.85)" opacity={ease(p,.09,.18)*(1-ease(p,.92,.99))}>{@render mallet()}</g>
    <g opacity={ease(p,.87,.96)} transform="translate(255 147)">
      <path d="M-5 -2 h5 m-2.5 0 v6 m-2.5 0 h5" fill="none" stroke="#675040" stroke-width="1.5" />
      <rect x="3" y="-9" width="36" height="19" rx="4" fill="#fff3db" stroke="#927856" stroke-width="1.2" />
      <text x="21" y="5" text-anchor="middle" fill="#493c33" stroke="none" font-size="12" font-weight="bold">1 cm</text>
    </g>
  {/if}
{/if}
