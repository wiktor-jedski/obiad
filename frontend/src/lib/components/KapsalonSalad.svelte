<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites, saladBit, kind } from './KapsalonFood.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  export const mixedX = (s:ReturnType<typeof sites>[number])=>(s.g-1)*34+s.dx*.65;
  export const mixedY = (s:ReturnType<typeof sites>[number])=>s.dy*.39-4.1*(1-(mixedX(s)/60)**2)-2;
  const salad=sites('salad');
  const olives=salad.filter(s=>kind(s.i)===3);
  const green=salad.filter(s=>kind(s.i)!==3);
</script>

<script lang="ts">
  let {progress:p}:{progress:number}=$props();
  const bx=157,by=116,sz=1.38;
  const fold=$derived(2*part(p,.035,.68));
  const pass=$derived(Math.min(1,Math.floor(fold)));
  const f=$derived(fold-pass);
  const swing=$derived(ease(f,.16,.79));
  const garnish=$derived(part(p,.625,.97));
  const leave=$derived(ease(garnish,.77,1));
  const arrive=$derived(ease(garnish,0,.24));
  const dishX=$derived(232+132*(1-arrive)+116*leave);
  const dishY=$derived(64-18*leave);
  const tilt=$derived(-.49*(ease(garnish,.16,.32)-ease(garnish,.7,.84)));
</script>

<g transform="translate({bx} {by}) scale({sz} 1.22)">{@render bowl()}</g>
{#each green as s (s.i)}
  {@const k=kind(s.i)}
  {@const x0=(k-1)*34+((s.i*13)%24)-11}
  {@const y0=((s.i*23)%15)-11}
  {@const local=ease(fold-(k===0?0:1),.16,.79)}
  {@const lift=Math.sin(Math.PI*local)}
  <g transform="translate({bx+sz*mix(x0,mixedX(s),local)} {by+sz*mix(y0,mixedY(s),local)-(19+(s.i*3)%23)*lift}) rotate({s.a+38*lift*(k===0?1:-1)}) scale(1.13)">{@render saladBit(s.i)}</g>
{/each}
{#if fold<2}
  {@const reach=ease(f,.015,.17)-ease(f,.81,1)}
  {@const from=pass?31:-37}
  <g transform="translate({bx+sz*mix(from,-from*.63,swing)} {by-4-31*Math.sin(Math.PI*swing)-35*(1-reach)}) scale(.98)" opacity={1-ease(fold,1.8,2)}>{@render tongs(1-ease(f,.07,.19)+ease(f,.65,.82))}</g>
{/if}
{#if garnish>0 && leave<1}<g transform="translate({dishX} {dishY}) rotate({tilt*180/Math.PI}) scale(.42 .58)">{@render plate()}</g>{/if}
{#each olives as s,j (s.i)}
  {@const release=.295+j*.055}
  {@const slide=ease(garnish,release-.09,release)}
  {@const fall=part(garnish,release,release+.19)}
  {@const u=mix((j%3-1)*12,-29,slide)}
  {@const v=mix(Math.floor(j/3)*4-4,0,slide)}
  <g transform="translate({mix(dishX+u*Math.cos(tilt)-v*Math.sin(tilt),bx+sz*mixedX(s),fall)} {mix(dishY+u*Math.sin(tilt)+v*Math.cos(tilt),by+sz*mixedY(s),fall*fall)}) rotate({mix(-17+j*11,s.a,fall)}) scale({mix(.86,1.13,fall)})">{@render saladBit(s.i)}</g>
{/each}
