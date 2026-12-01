<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { finished, garnish } from './MeeGorengMamakFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const more=[[83,104],[232,104],[232,158]];
  const dress=$derived(part(p,.008,.38));
  const zoom=$derived(ease(p,.38,.53));
  const repeat=$derived(3*part(p,.50,.985));
  const batch=$derived(Math.min(2,Math.floor(repeat)));
  const f=$derived(repeat-batch);
  const toss=$derived(Math.sin(Math.PI*part(f,.01,.28)));
  const tip=$derived(ease(f,.26,.43)-ease(f,.63,.79));
  const lipX=$derived(146-8*tip);
  const lipY=$derived(63+5*tip-6*toss);
  const tilt=$derived(-20*tip+8*toss);
  const miniScale=.49;
</script>

{#snippet dish()}
  <g transform="scale(1.41 1.24)">{@render plate()}</g>
{/snippet}
<g transform="translate({mix(158,82,zoom)} {mix(124,158,zoom)}) scale({mix(1.43,.74,zoom)})">
  {@render dish()}{@render finished()}
  {#if dress<.56}
    {@const place=ease(dress,.06,.47)}
    {@const release=ease(dress,.46,.54)}
    <g transform="translate({mix(-57,-64,place)+12*release} {mix(-64,5,place*place)-5-34*release}) rotate(40) scale(.63)" opacity={1-release}>{@render tongs(.85+.5*release)}</g>
  {/if}
  {#if dress>.30 && dress<.99}<g transform="translate(32 -68) rotate({-27*ease(dress,.31,.43)}) scale(.58)" opacity={ease(dress,.30,.39)-ease(dress,.88,.99)}>{@render bowl()}</g>{/if}
  {@render garnish(dress)}
</g>
{#if zoom>0}
  <g opacity={zoom*(1-ease(p,.963,.995))}>
    <g transform="translate({146+94*miniScale} 63) scale({miniScale}) translate(-144 -117)">{@render burner(.97)}</g>
    <g transform="translate({lipX} {lipY}) rotate({tilt}) scale({miniScale}) translate(94 0)">{@render wok(.83)}</g>
  </g>
  {#each more as xy,i (xy)}
    {@const time=repeat-i}
    {@const fall=part(time,.45,.65)}
    {@const slide=ease(time,.30,.45)}
    {@const park=ease(time,.67,.95)}
    {@const px=mix(133,xy[0],park)}
    {@const py=mix(105,xy[1],park)}
    {@const enter=ease(time,.16,.37)}
    {#if time>0}
      {#if enter>0}<g transform="translate({px-61*(1-enter)} {py}) scale(.74)" opacity={enter}>{@render dish()}</g>{/if}
      {@const rad=tilt*Math.PI/180}
      {@const dx=94*miniScale*(1-slide)}
      {@const x=mix(lipX+dx*Math.cos(rad),px,fall)}
      {@const y=mix(lipY+dx*Math.sin(rad)-13*toss*(1-slide),py,fall*fall)}
      <g transform="translate({x} {y}) rotate({tilt*(1-fall)}) scale({mix(miniScale,.74,fall)})" opacity={ease(time,0,.07)}>{@render finished()}</g>
      {#if time>.65}<g transform="translate({px} {py}) scale(.74)" opacity={ease(time,.65,.71)}>{@render garnish(part(time,.65,.97))}</g>{/if}
    {/if}
  {/each}
{/if}
