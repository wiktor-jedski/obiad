<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { bread } from './FainaBread.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const sides = [-1,1];
  const layers = ['crumb','top'];
  const pepper = Array.from({length: 17},(_,i)=>({i,dx: (i*23%42)-21, dy:(i*17%19)-9}));
  const url = (key: string) => `url(#${id}-${key})`;
  const second = $derived(p >= .58);
  const stroke = $derived(second ? part(p,.58,.97) : part(p,.025,.435));
  const advance = $derived(ease(stroke,.16,.68));
  const front = $derived(90-180*advance);
  const spread = $derived(4.5*ease(stroke,.68,.94));
  const turn = $derived(second ? 0 : 90*ease(p,.44,.569));
</script>

<defs>
  <g id="{id}-top">{@render bread(1)}</g>
  <circle id="{id}-crumb" r="82" fill="#d5a257" stroke="#9b6236" stroke-width="1.7" />
  <clipPath id="{id}-before"><rect x="-102" y="-105" width={102+front} height="210" /></clipPath>
  <clipPath id="{id}-after"><rect x={front} y="-105" width={102-front} height="210" /></clipPath>
  {#each sides as s (s)}
    <clipPath id="{id}-y{s}"><rect x="-105" y={s<0 ? -104.8 : .8} width="210" height="104" /></clipPath>
    <clipPath id="{id}-x{s}"><rect x={s<0 ? -105 : 0} y="-105" width="105" height="210" /></clipPath>
  {/each}
</defs>

{#snippet stock(layer: string, halves: boolean)}
  {#if halves}
    <g transform="rotate(90)">
      {#each sides as s (s)}
        <g transform="translate(0 {s*4.5})"><use clip-path={url(`y${s}`)} href="#{id}-{layer}" /></g>
      {/each}
    </g>
  {:else}
    <use href="#{id}-{layer}" />
  {/if}
{/snippet}

{#snippet cutting(layer: string)}
  <g transform="rotate({turn})">
    {#if advance < 1}<g clip-path={url('before')}>{@render stock(layer,second)}</g>{/if}
    {#if advance > 0}
      {#each sides as s (s)}
        <g transform="translate(0 {s*spread})"><g clip-path={url('after')}><g clip-path={url(`y${s}`)}>{@render stock(layer,second)}</g></g></g>
      {/each}
    {/if}
  </g>
{/snippet}

{#snippet quarter(xSide: number, ySide: number)}
  {#each layers as layer (layer)}
    <g transform="translate(0 {ySide*4.5+(layer==='crumb'?4:0)})" clip-path={url(`x${xSide}`)}>
      <g clip-path={url(`y${ySide}`)}>{@render stock(layer,true)}</g>
    </g>
  {/each}
{/snippet}

{#snippet cuttingBoard()}
  <g transform="translate(0 -36) scale(1 1.3)">{@render board()}</g>
{/snippet}

{#if step === 7}
  {@const down = ease(stroke,.025,.16)-ease(stroke,.695,.9)}
  {@render cuttingBoard()}
  <g transform="translate(152 118) scale(1.08 .57)">
    <g transform="translate(0 4)">{@render cutting('crumb')}</g>
    {@render cutting('top')}
  </g>
  {#if p < .435 || (p > .58 && p < .97)}
    <g opacity={ease(stroke,0,.09)-ease(stroke,.83,1)}>
      <ChefKnife transform="translate({152+front*1.08} {118-42*(1-down)}) rotate(-26) scale(.58) translate(48 22)" />
    </g>
  {/if}
{:else if step === 8}
  {@const reframe = ease(p,0,.23)}
  {@const scale = mix(1,.57,reframe)}
  {@const bx = mix(152,74,reframe)}
  {@const by = mix(118,101,reframe)}
  {@const dishX = mix(440,221,reframe)}
  {@const trip = ease(p,.34,.62)}
  {@const cx = mix(bx,175,trip)}
  {@const cy = mix(by,122,trip)-36*Math.sin(Math.PI*trip)}
  {@const sx = mix(1.08*scale,1.04,trip)}
  {@const sy = mix(.57*scale,.52,trip)}
  {@const under = ease(p,.19,.34)-ease(p,.62,.71)}
  {@const season = part(p,.675,.996)}
  <g transform="translate({bx} {by}) scale({scale}) translate(-152 -118)">{@render cuttingBoard()}</g>
  <g transform="translate({bx} {by}) scale({1.08*scale} {.57*scale})">
    {#each sides as xs (xs)}{#each sides as ys (ys)}
      {#if xs !== 1 || ys !== 1}{@render quarter(xs,ys)}{/if}
    {/each}{/each}
  </g>
  <g transform="translate({dishX} 145) scale(1.27 1.48)">{@render plate()}</g>
  {#if under > 0}<g opacity={Math.min(1,under*3)} transform="translate({cx+sx*43+58*(1-under)} {cy+sy*46-9*(1-under)}) rotate(19) scale(.69)">{@render spatula()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({sx} {sy})">{@render quarter(1,1)}</g>
  <g opacity={.74*ease(p,.14,.42)}>{@render steam(cx+sx*39,cy+sy*27,p)}</g>
  {#if season > 0 && season < 1}
    {@const show = ease(season,0,.13)-ease(season,.77,1)}
    <g opacity={show} transform="translate({30*(1-show)} {7-28*(1-show)})">{@render shaker(216,true,season)}</g>
  {/if}
  {#each pepper as g (g.i)}
    {@const start = .12+.033*g.i}
    {@const fall = part(season,start,start+.22)}
    {#if fall > 0}
      <ellipse cx={mix(216+5*Math.sin(start*7*Math.PI),216+g.dx,fall)} cy={mix(70,143+g.dy,fall*fall)} rx="1.25" ry=".89" fill="#483729" stroke="none" />
    {/if}
  {/each}
{/if}
