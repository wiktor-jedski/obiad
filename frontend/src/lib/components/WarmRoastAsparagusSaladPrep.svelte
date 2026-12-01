<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { whole } from './PotatoSaladFood.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { woody, spear, tomatoFace, tubers } from './WarmRoastAsparagusSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const axes=[71,130,189,248];
  const strokes=$derived(step===8?2:4);
  const time=$derived(part(p,.07,.91)*strokes);
  const n=$derived(Math.min(strokes-1,Math.floor(time)));
  const f=$derived(time-n);
  const next=$derived(Math.min(strokes-1,n+1));
  const across=$derived(ease(f,.77,1));
  const down=$derived(ease(f,.04,.56)-ease(f,.60,.77));
  const tipFrom=$derived(step===17?77:step===8?-17:-32);
  const tipTo=$derived(step===17?166:step===8?12:29);
  function seam(i:number, contact:number, width:number){
    const tip=mix(tipFrom,tipTo,ease(time-i,.04,.56));
    return ease(tip,contact,contact+width);
  }
</script>

{#snippet sidewaysTomato()}
  <g transform="rotate(-90)">{@render tomato(0)}<path d="M-5 -19 l-5 -3 7 1 4 -5 1 5 7 -1 -5 3 2 3 -6 -2 -5 2Z" fill="#63804c" stroke="#536a41" stroke-width=".9"/></g>
{/snippet}
<defs>
  <clipPath id="{id}-left"><rect x="-60" y="-46" width="60" height="92"/></clipPath>
  <clipPath id="{id}-right"><rect x="0" y="-46" width="60" height="92"/></clipPath>
</defs>
<g style:filter={step===8?'hue-rotate(-38deg) saturate(.72)':undefined}>{@render board()}</g>
{#if step===2}
  <g transform="translate(247 121) scale(.57 .82)">{@render bowl()}</g>
  {#each [0,1,2,3,4,5] as i (i)}
    {@const local=part(p,.035+i*.105,.43+i*.105)}
    {@const brace=ease(local,.03,.45)}
    {@const recoil=ease(local,.46,.66)}
    {@const drop=ease(local,.46,.95)}
    {@const x=165+i%2*4}
    {@const y=89+12.3*i}
    <g transform="translate({x} {y}) rotate({-4*(brace-recoil)})">{@render spear()}</g>
    <g transform="translate({mix(x,235+(i%3)*7,drop)} {mix(y,118+(i%2)*2.8,drop)-34*Math.sin(Math.PI*drop)}) rotate({-21*brace+51*drop}) scale({1-.59*drop})">{@render woody()}</g>
    {#if local>.45 && local<.64}<path d="M{x+4} {y-5} l2 -5 m1 8 4 -1" stroke="#e9d8a5" stroke-width="2" opacity={Math.sin(part(local,.45,.64)*Math.PI)}/>{/if}
  {/each}
{:else if step===4}
  {#each axes as x,i (x)}
    {@const split=seam(i,3,19)}
    <g transform="translate({x} {122+(i%2)*6}) scale(.83)">
      {#if split===0}{@render sidewaysTomato()}{:else}
      {#each [-1,1] as side (side)}
        <g transform="translate({side*10*split} {side*3*split}) rotate({side*12*split})">
          <g clip-path="url(#{id}-{side<0?'left':'right'})">{@render sidewaysTomato()}</g>
          <g transform="scale({.55*split} 1.77)">{@render tomatoFace()}</g>
        </g>
      {/each}
      {/if}
    </g>
  {/each}
{:else if step===8}
  {#each [107,140] as y,i (y)}
    {@const split=seam(i,0,7)}
    {#if split===0}<g transform="translate(95 {y}) scale(1.42 1)">{@render bacon(0)}</g>{:else}
    {#each [-1,1] as side (side)}
      <g transform="translate({95+side*7*split} {y+side*2*split}) rotate({side*3*split}) scale(1.42 1)">
        <g clip-path="url(#{id}-{side<0?'left':'right'})">{@render bacon(0)}</g>
        <path d="M0 -7.3 V2.7" stroke="#c07562" stroke-width="1"/>
      </g>
    {/each}
    {/if}
  {/each}
  {#each [0,1,2,3,4,5,6,7,8,9] as i (i)}<g transform="translate({i%2?240:185} {91+Math.floor(i/2)*15.2}) scale(.68 .90)">{@render bacon(0)}</g>{/each}
{:else if step===17}
  {#each tubers as v (v.i)}
    {@const split=seam(v.col,88+21.4*v.row,9)}
    <g transform="translate({axes[v.col]} {88+21.4*v.row}) scale(.65)">
      {#if split===0}{@render whole()}{:else}
      {#each [-1,1] as side (side)}
        <g transform="translate({side*10*split} 0) rotate({side*8*split})">
          <g clip-path="url(#{id}-{side<0?'left':'right'})">{@render whole()}</g>
          <g transform="scale({split} 1)"><ellipse rx="7.8" ry="13.8" fill="#f7df99" stroke="#935f38" stroke-width="1.55"/><path d="M-4 -5 q-1 -5 3 -6 M2 8 l1 -2" fill="none" stroke="#fff1bf" stroke-width="1.8"/></g>
        </g>
      {/each}
      {/if}
    </g>
  {/each}
{/if}
{#if step!==2 && p<.975}
  {@const x=step===8?95:mix(axes[n],axes[next],across)}
  {@const y=step===8?mix(107+33*n,107+33*next,across):step===17?0:122+6*mix(n%2,next%2,across)}
  {@const scale=step===17?.57:step===8?.62:.72}
  <g opacity={1-ease(p,.91,.975)}>
    <ChefKnife transform="translate({x+3*scale} {y+mix(tipFrom,tipTo,down)-52.7*scale}) rotate(-112) scale({scale})"/>
  </g>
{/if}
