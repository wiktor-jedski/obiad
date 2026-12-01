<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { shell, meat } from './PrawnFennelBisqueFood.svelte';
  import { mantle, ring } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const rows = [94, 123, 151];
  const edges = [-53, -33, -13, 7, 27, 44, 60];
  const bands = edges.slice(1);
  const seamX = (t: number) => -24 + 44*t;
  const seamY = (t: number) => -7 - 30*t + 44*t*t;
</script>

{@render board()}
{#if step === 1}
  {@const take = ease(p,.025,.13)}
  {@const peel = ease(p,.13,.36)}
  {@const release = ease(p,.36,.43)}
  {@const shellX = mix(162,83,peel)}
  {@const shellY = mix(132,70,peel)-20*Math.sin(Math.PI*peel)}
  {@const shellSize = mix(1.63,.65,peel)}
  {@const cut = ease(p,.51,.67)}
  {@const back = ease(p,.67,.75)}
  {@const pull = ease(p,.75,.88)}
  {@const drop = ease(p,.88,.965)}
  {@const veinX = -38*drop}
  {@const veinY = -27*drop-8*Math.sin(Math.PI*drop)}
  {@const veinWidth = 1-.50*drop}
  {@const veinHeight = 1-.75*drop}
  {@const vx = mix(seamX(0),-49,pull)}
  {@const vy = mix(seamY(0),-40,pull)}
  {@const fx = seamX(pull)}
  {@const fy = seamY(pull)-20*ease(pull,.73,1)}
  <g transform="translate(77 70) scale(.71 .63)">{@render plate()}</g>
  <g transform="translate(246 68) scale(.66 .86)">{@render plate()}</g>
  {#each [[234,62,7],[262,66,167],[243,75,8]] as s (s)}
    <g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale(.44)">{@render meat()}{@render shell()}</g>
  {/each}
  <g transform="translate(162 132) scale(1.63)">
    {@render meat()}
    {#if peel > 0}
      <g opacity={peel}>
        <path d="M-24 -7 Q-2 -22 20 7" fill="none" stroke="#d5b9ab" stroke-width="3.4" pathLength="1" stroke-dasharray="{cut} 2" />
      </g>
    {/if}
  </g>
  <g transform="translate({shellX} {shellY}) scale({shellSize})">{@render shell()}</g>
  {#if peel > 0}
    <g transform="translate({162+1.63*veinX} {132+1.63*veinY}) scale({1.63*veinWidth} {1.63*veinHeight})" opacity={peel}>
      <path d="M{vx} {vy} Q{mix(vx,fx,.48)} {mix(vy,fy,.5)+13*pull} {fx} {fy} Q{mix(fx,20,.5)} {fy+(-30+88*pull)*(1-pull)/2} 20 {7-20*ease(pull,.73,1)}" fill="none" stroke="#525043" stroke-width="2.3" vector-effect="non-scaling-stroke"/>
    </g>
  {/if}
  {#if p < .43}
    <g transform="translate({shellX-21*shellSize+8*(1-take)} {shellY-8*shellSize-28*(1-take)-25*release}) scale(.85)" opacity={1-release}>{@render tongs(1-take+release)}</g>
  {:else if p < 1}
    {@const reach = ease(p,.43,.51)}
    {@const tipX = veinX+veinWidth*mix(seamX(cut),vx,back)}
    {@const tipY = veinY+veinHeight*mix(seamY(cut),vy,back)}
    {@const leave = ease(p,.965,1)}
    <g opacity={reach-leave}><ChefKnife transform="translate({162+1.63*tipX} {132+1.63*tipY-30*(1-reach)-17*Math.sin(Math.PI*back)-18*leave}) rotate({-14+12*back}) scale(.72) translate(48 22)"/></g>
  {/if}
{:else}
  {@const strokes = 5*part(p,.035,.965)}
  {@const stroke = Math.min(4,Math.floor(strokes))}
  {@const f = strokes-stroke}
  <defs>
    <g id="{id}-mantle">{@render mantle(0)}</g>
    {#each bands as end,k (end)}
      <clipPath id="{id}-band-{k}"><rect x={edges[k]} y="-23" width={end-edges[k]} height="47"/></clipPath>
    {/each}
  </defs>
  {#each rows as y,row (y)}
    <g transform="translate(166 {y}) scale(.94 .72)">
      {#each bands as end,k (end)}
        {@const at = Math.min(4,k)+.12+.55*(y+13-70)/96}
        {@const freed = ease(strokes,at,at+.15)}
        {@const middle = (edges[k]+end)/2}
        {@const dest = -111+36*k}
        <g transform="translate({(dest-middle)*freed} {freed*(row===0?-2:1)})">
          {#if freed < 1 || k === 5}
            <g opacity={k===5?1:1-freed}><use href="#{id}-mantle" clip-path="url(#{id}-band-{k})"/></g>
          {/if}
          {#if freed > 0 && k < 5}
            <g transform="translate({middle} 0) rotate({-8*freed}) scale({(.48+.48*freed)*(k===4?.82:1)} {1.3-.30*freed})" opacity={freed}>{@render ring(0)}</g>
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if p < .993}
    {@const x = mix(edges[stroke+1],edges[Math.min(5,stroke+2)],ease(f,.72,1))}
    {@const depth = part(f,.12,.67)-ease(f,.7,.98)}
    <g opacity={1-ease(p,.965,.993)}><ChefKnife transform="translate({166+.94*x} {70+96*depth}) rotate(-99) scale(.50) translate(48 22)"/></g>
  {/if}
{/if}
