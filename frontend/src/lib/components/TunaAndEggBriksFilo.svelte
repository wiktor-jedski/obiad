<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { filmSheet } from './BeefWellingtonFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { disc, filling, layers, packs, sheets, packX, packY, stack, parcel } from './TunaAndEggBriksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=(i:number)=>64+48*(i%3), cy=(i:number)=>98+36*Math.floor(i/3);
</script>

{#snippet cuttingBoard()}
  <g transform="translate(160 122) scale(1.12) translate(-160 -122)">{@render board()}</g>
{/snippet}

{#snippet cut()}
  {@const clock=6*part(p,.035,.92)}
  {@const k=Math.min(5,Math.floor(clock))}
  {@const f=clock-k}
  {@const next=Math.min(5,k+1)}
  {@const along=ease(f,.16,.66)}
  {@const change=ease(f,.77,1)}
  {@const tx=mix(cx(k),cx(next),change)}
  {@const ty=mix(cy(k),cy(next),change)}
  {@const lift=1-ease(f,.005,.14)+ease(f,.67,.78)}
  {@const peel=ease(p,.92,.995)}
  {@render cuttingBoard()}
  <defs>
    <mask id="{id}-lattice" maskUnits="userSpaceOnUse" x="30" y="70" width="166" height="96">
      <rect x="30" y="70" width="166" height="96" fill="white" stroke="none"/>
      {#each packs as i (i)}{#if clock>=i+.66}<ellipse cx={cx(i)} cy={cy(i)} rx="21.4" ry="14.1" fill="black" stroke="none"/>{/if}{/each}
    </mask>
  </defs>
  {#each sheets as layer (layer)}
    <g transform="translate({-200*peel} {(3-layer)*1.5-25*peel})" opacity={1-peel}>
      <g mask="url(#{id}-lattice)"><path d="M40 79 Q67 77 95 79 L185 78 L190 155 Q144 157 97 155 L35 156Z" fill="#f6e8c2" stroke="#bca777" stroke-width="1.15"/><path d="M43 83 Q60 85 76 82 M152 151 l30 1" fill="none" stroke="#dfcda5" stroke-width="1"/></g>
    </g>
  {/each}
  {#each packs as i (i)}
    {@const move=ease(clock-i,.67,.99)}
    {#if clock>=i+.66}<g transform="translate({mix(cx(i),packX(i),move)} {mix(cy(i),packY(i),move)-15*Math.sin(Math.PI*move)})">
      {#each sheets as layer (layer)}<g transform="translate(0 {(3-layer)*1.5}) scale(.395 .4)">{@render disc()}</g>{/each}
    </g>{/if}
  {/each}
  {#if p<.95}
    {@const a=-Math.PI*.5+Math.PI*2*along}
    {@const leave=ease(p,.909,.95)}
    <g opacity={1-leave}>
      <g transform="translate({tx} {ty-19*lift-40*leave}) scale(.244 .56)">{@render plate()}</g>
      {#if along>0 && along<1}<path d="M{tx} {ty-14.1} A21.4 14.1 0 1 1 {tx} {ty+14.1} A21.4 14.1 0 1 1 {tx} {ty-14.1}" pathLength="1" stroke-dasharray="{along} 1" fill="none" stroke="#97815d" stroke-width="1"/>{/if}
      <ChefKnife transform="translate({tx+21.4*Math.cos(a)} {ty+14.1*Math.sin(a)-15*lift-38*leave}) rotate({-64+12*Math.cos(a)}) scale(.48) translate(48 22)"/>
    </g>
  {/if}
{/snippet}

{#snippet coverPile()}
  {@const zoom=ease(p,.50,.75)}
  {@const wrap=ease(p,.64,.98)}
  {@render cuttingBoard()}
  <g transform="translate(147 121) scale({1+.82*zoom}) translate(-147 -121)">
    {#each packs as i (i)}
      {@const carry=ease(p,.015+i*.085,.17+i*.085)}
      <g transform="translate({mix(packX(i),147,carry)} {mix(packY(i),130-i*4,carry)-17*Math.sin(Math.PI*carry)})">
        {#each sheets as layer (layer)}<g transform="translate(0 {(3-layer)*mix(1.5,1.08,carry)}) scale(.395 .4)">{@render disc()}</g>{/each}
      </g>
    {/each}
    {#if wrap>0}<g transform="translate({147+28*(1-wrap)} {122-65*(1-wrap)}) scale(.30 .72) skewX({10*(1-wrap)})" opacity={ease(wrap,0,.24)}>{@render filmSheet()}</g>{/if}
  </g>
{/snippet}

{#snippet oilLayers()}
  {@const clock=part(p,.025,.97)*3}
  {@const k=Math.min(2,Math.floor(clock))}
  {@const f=clock-k}
  {@const dip=ease(f,.31,.40)}
  {@const cross=ease(f,.40,.55)}
  {@const stroke=ease(f,.55,.80)}
  {@const stop=ease(f,.82,.98)}
  {@const bx=mix(76,150,cross)+52*stroke}
  {@const by=mix(78,122-k*1.7,cross)+21*dip*(1-cross)-19*Math.sin(Math.PI*cross)-20*stop}
  {@render board()}
  <g transform="translate(71 99) scale(.43)">{@render bowl()}<ellipse rx="56" ry="11" fill="#d5b052" stroke="#a88b3b"/></g>
  {#each layers as i (i)}
    {@const carry=ease(clock-i,0,.31)}
    {@const wet=ease(clock-i,.55,.8)}
    <g transform="translate({mix(91,179,carry)} {mix(150-i*1.5,124-i*1.7,carry)-40*Math.sin(Math.PI*carry)}) scale({mix(.65,1,carry)})">{@render disc(wet)}</g>
  {/each}
  {#if f>.31 && stop<1}<g transform="translate({bx} {by-4}) rotate({16+7*stroke}) scale(.78)" opacity={ease(f,.31,.40)-ease(f,.84,.98)}>{@render brushHead()}</g>{/if}
{/snippet}

{#snippet portion()}
  {@const scoop=ease(p,.09,.26)}
  {@const carry=ease(p,.28,.59)}
  {@const tip=ease(p,.60,.72)}
  {@const deposit=ease(p,.64,.79)}
  {@const away=ease(p,.79,.96)}
  {@const x=mix(68,179,carry)+52*away}
  {@const y=mix(98,116,carry)-31*(1-scoop)-42*Math.sin(Math.PI*carry)-51*away}
  {@render board()}
  <g transform="translate(64 99) scale(.64)">{@render bowl()}<g transform="scale({1.91-.28*scoop} .91)">{@render filling()}</g></g>
  <g transform="translate(179 124)">{@render stack(3,1)}</g>
  {#if deposit>0}<g transform="translate(179 {mix(114,120,deposit)}) scale({.78*deposit})">{@render filling()}</g>{/if}
  {#if away<1}<g transform="translate({x} {y}) rotate({-29*tip}) scale(.94)" opacity={1-away}>
    {@render spoon()}
    {#if scoop>0 && deposit<1}<g transform="translate(0 -3) scale({.76*scoop*(1-deposit)})">{@render filling()}</g>{/if}
  </g>{/if}
{/snippet}

{#snippet fold()}
  {@const close=ease(p,.08,.59)}
  {@const c=Math.cos(Math.PI*close)}
  {@const edge=34*c-13*Math.sin(Math.PI*close)}
  {@const seal=ease(p,.62,.97)}
  {@render board()}
  <g transform="translate(179 124)">
    {#if close<1}
      <!-- The near edge swings up over the filling about the straight diameter. -->
      {#each layers as layer (layer)}<path transform="translate(0 {-1.7*layer})" d="M-53 0 A53 34.5 0 0 1 53 0Z" fill="#f5e1ad" stroke="#baa577" stroke-width="1.4"/>{/each}
      <g transform="translate(0 -4) scale(.78)">{@render filling()}</g>
      {#each layers as layer (layer)}
        <g transform="translate(0 {-1.7*layer})">
          <path d="M-53 0 C-53 {edge*.56} -30 {edge} 0 {edge} C30 {edge} 53 {edge*.56} 53 0 Q13 {4*close} -18 {3*close}Z" fill={c>0?'#f7e5b3':'#f6dfad'} stroke="#bca374" stroke-width="1.4"/>
          {#if layer===2}<path d="M-33 {edge*.5} Q-10 {edge*.85} 17 {edge*.7} M-20 {edge*.22} Q1 {edge*.48} 25 {edge*.34}" fill="none" stroke="#fff0c8" stroke-width="1.8"/>{/if}
        </g>
      {/each}
    {:else}<g transform="translate(0 -2)">{@render parcel(seal,0)}</g>{/if}
  </g>
{/snippet}

{#if step===5}{@render cut()}{:else if step===6}{@render coverPile()}{:else if step===10}{@render oilLayers()}{:else if step===11}{@render portion()}{:else if step===12}{@render fold()}{/if}
