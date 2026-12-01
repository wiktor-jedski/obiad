<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { mushroom } from './CoqAuVinFood.svelte';
  import { leg } from './MeatCroquettesFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const caps=[[104,108],[212,108],[101,147],[211,147]];
  const legs=[[126,102],[242,102],[126,147],[242,147]];
  const time=$derived(4*part(p,.035,.94));
</script>

{#if step===1}
  {@render board()}
  <defs>
    <g id="{id}-button">{@render mushroom(false,0)}</g>
    <clipPath id="{id}-left"><rect x="-16" y="-17" width="16" height="30"/></clipPath>
    <clipPath id="{id}-right"><rect x="0" y="-17" width="16" height="30"/></clipPath>
  </defs>
  {#each caps as c,i (c)}
    {@const open=ease(time-i,.55,.88)}
    <g transform="translate({c[0]} {c[1]}) scale(1.75)">
      {#if time-i<.55}<use href="#{id}-button"/>
      {:else}
        {#each [-1,1] as side (side)}
          <g transform="translate({side*10*open} {side*1.1*open}) rotate({side*8*open})">
            <use href="#{id}-button" clip-path="url(#{id}-{side<0?'left':'right'})"/>
            <g transform="scale({side*.64*open} .91)">{@render mushroom(true,0)}</g>
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.99}
    {@const i=Math.min(3,Math.floor(time))}
    {@const f=time-i}
    {@const next=caps[Math.min(3,i+1)]}
    {@const across=ease(f,.79,1)}
    {@const down=ease(f,.07,.55)-ease(f,.59,.79)}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({mix(caps[i][0],next[0],across)} {mix(caps[i][1],next[1],across)-35+49*down}) rotate({-46-59*down}) scale(.67) translate(48 22)"/></g>
  {/if}
{:else if step===2}
  <g style="filter: hue-rotate(-45deg)">{@render board()}</g>
  {#each legs as s,i (s)}
    {@const f=time-i}
    {@const pull=ease(f,.23,.79)}
    {@const clamp=ease(f,.06,.22)-ease(f,.80,.98)}
    <g transform="translate({s[0]} {s[1]}) scale(.80)">
      {@render leg(0,0,pull)}
      {#if f>0 && f<1}<g transform="translate({-22-62*pull} {-12-5*pull-24*(1-clamp)}) rotate(-14) scale(.91)" opacity={ease(f,0,.08)-ease(f,.90,1)}>{@render tongs(1-clamp)}</g>{/if}
    </g>
  {/each}
{/if}
