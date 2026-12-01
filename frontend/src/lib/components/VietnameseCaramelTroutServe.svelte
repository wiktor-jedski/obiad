<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { defs, syrup, slice, food, garnish, pieces, toppings, cookedSlices } from './VietnameseCaramelTroutFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const stage=$derived(ease(p,0,.17)),finish=$derived(ease(p,.85,.987));
  const panK=$derived(mix(1,.70,stage));
  const panX=$derived(mix(146,102,stage)-105*finish),panY=$derived(mix(120,67,stage)-48*finish);
  const plateX=$derived(mix(183,160,finish)),plateY=$derived(146+110*(1-stage)-14*finish),plateK=$derived(1+.12*finish);
  const ladle=$derived(part(p,.17,.405)),portion=$derived(part(p,.405,.85)*3);
  const order=[1,4,5],landX=[-24,-53,8],landY=[-2,12,10],angles=[-4,-3,-17];
  const panAtX=(x:number)=>panX+(x-146)*panK;
  const panAtY=(y:number)=>panY+(y-120)*panK;
  const puddle=$derived(ease(ladle,.59,.79));
</script>

{#snippet dressed(i:number)}
  {@render food(id,i,1)}
  {#each toppings.filter(g=>g.on===i) as g (g)}<g transform="translate({g.dx} {g.dy})">{@render garnish(g)}</g>{/each}
{/snippet}

{@render defs(id)}
<g transform="translate({panX} {panY}) scale({panK}) translate(-146 -120)" opacity={1-finish}>
  {@render burner(146,177,0)}<Skillet metalHandle/>{@render syrup(1,0,0,1-.10*ease(ladle,.14,.27))}
  {#each cookedSlices as site,i (site)}<g transform="translate({site[0]} {site[1]}) rotate({(i*37)%85-42}) scale(.7 .61)">{@render slice(i%2===1)}</g>{/each}
  {#each pieces as v,i (v)}
    {#if !order.includes(i)}<g transform="translate({v.x} {v.y}) rotate({v.a})">{@render dressed(i)}</g>{/if}
  {/each}
</g>

<g transform="translate({plateX} {plateY}) scale({plateK})">
  <g transform="scale(1.38 1.53)">{@render plate()}</g>
  {#if puddle>0}<g transform="translate(-21 3) scale({Math.sqrt(puddle)})"><path d="M-48 1Q-47 -8 -19 -12Q4 -16 29 -9Q50 -6 47 2Q47 11 19 13Q-7 17 -32 10Q-45 8 -48 1Z" fill="#9a5327" stroke="#824122" stroke-width="1"/><path d="M-39 3q2 3 10 5m37 3 9 -.9" fill="none" stroke="#deb272" stroke-width="1.3"/></g>{/if}
  <g transform="translate(53 -1)">{@render riceMound(28,12,1)}</g><g transform="translate(52 -7)">{@render riceMound(21,8,1)}</g>
  <g opacity=".55">{@render steam(52,-24,p)}</g>
</g>

{#if ladle>0 && ladle<1}
  {@const dip=ease(ladle,.02,.15)}
  {@const fill=ease(ladle,.15,.25)-ease(ladle,.56,.77)}
  {@const carry=ease(ladle,.25,.52)}
  {@const tilt=ease(ladle,.50,.61)-ease(ladle,.78,.88)}
  {@const leave=ease(ladle,.84,1)}
  {@const x=mix(panAtX(139),plateX-33,carry)+30*leave}
  {@const y=mix(panAtY(120),plateY-32,carry)-16*(1-dip)-22*Math.sin(Math.PI*carry)-47*leave}
  {@const head=ease(ladle,.55,.61)}
  {@const tail=ease(ladle,.72,.78)}
  {#if head>tail}<path d="M{x+9} {y+2} Q{x+11} {y+13} {plateX-21} {plateY+3}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} stroke="#ae682e" stroke-width="3.3" fill="none"/>{/if}
  <g transform="translate({x} {y}) rotate({23*tilt}) scale(.84) translate(11 1)" opacity={1-leave}><KitchenLadle full={fill} liquid="#a9612d"/></g>
{/if}

{#each order as i,j (i)}
  {@const v=pieces[i]}
  {@const t=part(portion-j)}
  {@const move=ease(t,.22,.71)}
  {@const lift=ease(t,.21,.38)-ease(t,.56,.75)}
  {@const reach=ease(t,.02,.21)-ease(t,.77,.97)}
  {@const x=mix(panAtX(v.x),plateX+plateK*landX[j],move)}
  {@const y=mix(panAtY(v.y),plateY+plateK*landY[j],move)-20*lift}
  {@const k=mix(panK,plateK*(j===0?1.13:1),move)}
  {#if t>0 && t<1}<g transform="translate({x+29*(1-reach)} {y+4-15*(1-reach)}) scale(.81 .67)" opacity={ease(t,0,.08)-ease(t,.88,1)}>{@render spatula()}</g>{/if}
  <g transform="translate({x} {y}) rotate({mix(v.a,angles[j],move)-3*lift}) scale({k})">{@render dressed(i)}</g>
{/each}
