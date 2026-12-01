<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import TomatoDice from './ZucchiniLecsoGridDice.svelte';
  import ChickenBreast from './ChickenBreast.svelte';
  import BreastDice from './ChickenCouscousPrep.svelte';
  import { whole as redPotato } from './PotatoSaladFood.svelte';
  import { potatoBite } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { board, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const sites=[119,132,146,159,173,184];
  const roots=[99,217], xs=[-23,-8,8,23], ys=[-16,0,16];
  const breasts=[[99,88],[213,86],[98,147],[214,146]];
  const beats=[.02,.31,.52,.78,.98];
</script>

{#snippet onion(t:number)}
  {#if t===0}{@render peeledOnion()}
  {:else if t<.81}
    <g class="station"><OnionPrep action="dice" progress={part(t,0,.81)} /></g>
  {:else}
    {@const spread=ease(t,.81,.97)}
    {#each sites as x,col (x)}
      {#each [0,1,2,3,4,5] as bit (bit)}
        {@const row=Math.floor(bit/2)}
        {@const side=bit%2}
        <g transform="translate({mix(x-15+3*side,102+col*16+side*7.5,spread)} {mix(123+row*8+(side?7:-2),107+row*17+side*9,spread)}) rotate({(side?21:-14)*(1-.6*spread)}) scale({1-.18*spread})">{@render onionDie()}</g>
      {/each}
    {/each}
  {/if}
{/snippet}

{#snippet diceProduce()}
  <!-- Two separate work surfaces: neither the waiting tomatoes nor their juice enter the onion pile. -->
  <g transform="translate(-1 -68) scale(.55 1.47)">{@render board()}</g>
  <g transform="translate(153 -68) scale(.55 1.47)">{@render board()}</g>
  {#each [0,1] as h (h)}
    <g transform="translate(84 {h?143:80}) scale(.79) translate(-148 -117)">{@render onion(part(p,beats[h],beats[h+1]))}</g>
  {/each}
  {#each [2,3] as h (h)}
    <g class="tomato-station" transform="translate(232 {h===3?143:83}) scale(.78)"><TomatoDice kind="tomato" knife={p>=beats[h] && p<beats[h+1]} progress={part(p,beats[h],beats[h+1])} /></g>
  {/each}
{/snippet}

{#snippet chopRoot(h:number,t:number)}
  {@const cross=2*part(t,.32,.94)}
  {@const cuts=Math.min(2,Math.floor(cross+.48))}
  {@const k=Math.min(1,Math.floor(cross))}
  {@const f=cross-k}
  {@const slit=ease(t,.23,.30)}
  <g transform="translate({roots[h]} {h?128:116}) scale({h?-1.78:1.78} 1.78)">
    {#each [0,1] as r (r)}
      {#each [0,1,2] as c (c)}
        {#if (r===0 || slit>0) && c<=cuts}
          {@const tumble=ease(cross,Math.min(c,1)+.52,Math.min(c,1)+.81)}
          {@const sign=r?1:-1}
          {@const cx=(xs[c]+xs[c+1])/2}
          <g transform="translate({(c-1)*4.8*tumble} {sign*(1.9*slit+2*tumble)})">
            {#if tumble<1}
              <!-- Keep the untouched remainder continuous until the blade reaches the next cut. -->
              <clipPath id="{id}-tuber-{h}-{r}-{c}"><rect x={xs[c]} y={ys[r]} width={(c===cuts?xs[3]:xs[c+1])-xs[c]} height={(slit===0?ys[2]:ys[r+1])-ys[r]} /></clipPath>
              <g opacity={1-tumble} clip-path="url(#{id}-tuber-{h}-{r}-{c})"><use href="#{id}-red" />
                {#if slit>0}<g clip-path="url(#{id}-silhouette)"><path d="M-23 0 Q-6 {sign*5.7*slit} 6 {sign*4.2*slit} Q18 {sign*2.7*slit} 23 0Z" fill="#f8dfa2" stroke="#b67a50" stroke-width=".45" /></g>{/if}
              </g>
            {/if}
            {#if tumble>0}<g transform="translate({cx} {sign*7.5}) rotate({(r*13-c*6)*tumble}) scale(.78 .67)" opacity={tumble}>{@render potatoBite(0)}</g>{/if}
          </g>
        {/if}
      {/each}
    {/each}
    {#if t>0 && t<.32}
      {@const sweep=ease(t,.05,.23)}
      <g opacity={ease(t,0,.04)-ease(t,.25,.32)}><ChefKnife transform="translate({26-52*sweep} {-9*(1-ease(t,0,.05))-12*ease(t,.25,.32)}) scale(.37) translate(48 22)" /></g>
    {:else if t>=.32 && t<.99}
      {@const down=ease(f,.04,.52)-ease(f,.59,.83)}
      <g opacity={ease(t,.32,.34)-ease(t,.94,.99)}><ChefKnife transform="translate({mix(xs[k+1],xs[Math.min(2,k+2)],ease(f,.83,1))} {-18+32*down}) rotate(-98) scale(.34) translate(48 22)" /></g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render diceProduce()}
{:else if step===2}
  {@render board()}
  <defs>
    <g id="{id}-red">{@render redPotato()}</g>
    <clipPath id="{id}-silhouette"><path d="M0 -14 C-10 -15 -19 -10 -21 -2 C-24 8 -14 14 0 14 C13 14 22 9 22 0 C22 -9 12 -14 0 -14Z" /></clipPath>
  </defs>
  {@render chopRoot(0,part(p,.01,.51))}{@render chopRoot(1,part(p,.51,.99))}
{:else if step===3}
  <g class="poultry-board" transform="translate(-4 -47) scale(1.02 1.32)">{@render board()}</g>
  {#each breasts as b,i (b)}
    {@const t=part(p,beats[i],beats[i+1])}
    <g transform="translate({b[0]} {b[1]}) scale(.72) translate(-151 -121)">
      {#if t===0}<ChickenBreast />{:else}<g class="station"><BreastDice step={3} progress={t} /></g>{/if}
    </g>
  {/each}
{/if}

<style>
  /* The shared cut scenes draw their own board first (direct path/ellipse children).
     Use one continuous board for each station instead of four overlapping mini-boards. */
  .station :global(> path), .station :global(> ellipse) { display:none }
  /* The shared grid cut uses a peeled tomato; these two retain their red skins. */
  .tomato-station :global([fill='#efa385']) { fill:#cb513e }
  .tomato-station :global([stroke='#fac6a1']) { stroke:#ed8e66 }
  .poultry-board :global([fill='#a6774e']) { fill:#4c7884 }
  .poultry-board :global([fill='#dfb889']) { fill:#a8c8c8 }
  .poultry-board :global([stroke='#be946b']) { stroke:#80a8ae }
  .poultry-board :global([fill='#a37c58']) { fill:#5c8791 }
</style>
