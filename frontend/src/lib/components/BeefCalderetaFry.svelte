<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { oilDose, feed, feeder, slice, type Veg } from './BeefCalderetaFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const roots:{k:Veg;x:number;y:number}[]=[{k:'potato',x:-39,y:-13},{k:'carrot',x:-7,y:-16},{k:'potato',x:29,y:-13},{k:'carrot',x:59,y:-4},{k:'carrot',x:-61,y:2},{k:'potato',x:-29,y:10},{k:'carrot',x:8,y:12},{k:'potato',x:43,y:10}];
  const fill=$derived(part(p,.19,.40));
  const flip=$derived(roots.length*part(p,.40,.73));
  const serve=$derived(part(p,.74,.98));
  const lift=$derived(ease(serve,0,.26));
  const away=$derived(ease(serve,.81,1));
  const deg=$derived(26*(lift-away));
  const rad=$derived(deg*Math.PI/180);
  const cx=$derived(113+59*lift-64*away);
  const cy=$derived(120-26*lift+26*away);
  function pose(i:number){
    const v=roots[i],base=feed(fill,i,roots.length,v.x/70,v.y/18,113+.73*v.x,120+.73*v.y,129,51);
    const gold=ease(flip,i+.11,i+.72), hop=Math.sin(Math.PI*gold),at=.22+.14*(1-v.x/70)/2;
    const slide=ease(serve,at,at+.18),drop=part(serve,at+.18,at+.43);
    const dx=.73*mix(v.x,94,slide),dy=.73*mix(v.y,5,slide);
    return {x:fill<1?base.x:mix(cx+dx*Math.cos(rad)-dy*Math.sin(rad),250+v.x*.54,drop),y:fill<1?base.y:mix(cy+dx*Math.sin(rad)+dy*Math.cos(rad)-8*hop,153+v.y*.61,drop*drop),gold,hop,angle:(i*17%37-18)+deg*(1-drop)+11*hop};
  }
</script>

<!-- The sealed cooker stays untouched while the roots brown in a separate skillet. -->
<g transform="translate(184 -17) scale(.43)"><Cooker lid={1} lock={1} pin={1} display="HI"/></g>
<g transform="translate(113 120) scale(.73) translate(-146 -120)">{@render burner(1-ease(serve,.05,.22))}</g>
<g transform="translate(250 154) scale(.72 .95)">{@render plate()}</g>
<g transform="translate({cx} {cy}) rotate({deg}) scale(.73) translate(-146 -120)">
  <Skillet/>
  <g transform="translate(146 120) scale(.96 1.34)">{@render oil(ease(part(p,0,.19),.435,.69))}</g>
</g>
{@render feeder(fill,129,51)}
{#each roots as v,i (v)}
  {@const s=pose(i)}
  <g transform="translate({s.x} {s.y}) rotate({s.angle}) scale({.73*(v.k==='carrot'?1.06:1.26)} {.87*(1-.83*s.hop)})">{@render slice(v.k,s.gold,i)}</g>
{/each}
{#if p<.235}<g opacity={1-ease(p,.19,.235)}>{@render oilDose(part(p,0,.19),true,110,120)}</g>{/if}
{#if p>.38 && p<.75}
  {@const i=Math.min(roots.length-1,Math.floor(flip))}
  {@const f=flip-i}
  {@const s=pose(i)}
  {@const n=pose(Math.min(i+1,roots.length-1))}
  {@const travel=ease(f,.77,1)}
  {@const dip=ease(p,.38,.4)-ease(p,.73,.75)}
  <g transform="translate({mix(s.x,n.x,travel)} {mix(s.y,n.y,travel)-12*(1-dip)-5*Math.sin(Math.PI*travel)}) rotate(19) scale(.67)" opacity={dip}>{@render tongs(1-ease(f,.005,.12)+ease(f,.72,.84))}</g>
{/if}
