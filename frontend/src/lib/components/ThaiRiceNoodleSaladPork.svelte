<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { oil, meat, crumbs, pouringBowl, stir } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const ginger=sites(19), pepper=sites(18);
  const target=crumbs.find(c=>c.x>.15 && c.y>.4)!;
  const load=$derived(part(p,.01,.23));
  const aromatics=$derived(part(p,.19,.38));
  const spice=$derived(part(p,.33,.46));
  const work=$derived(part(p,.42,.83));
  const brown=$derived(ease(p,.50,.84));
  const agitation=$derived(Math.sin(work*4*Math.PI));
</script>

{@render burner(146,169,.8)}<Skillet/>{@render oil(.57,1,p)}
{@render pouringBowl(load,true)}{@render meat(load,ease(work),brown,0,agitation)}
{#if aromatics>0}
  {#if aromatics<1}<g transform={tipPose(aromatics,144,61,31,86)}>{@render plate()}</g>{/if}
  {#each ginger as s (s.i)}
    <g transform="{feedPose(aromatics,144,61,31,s.x,s.y,s.i/18,144+s.x*(16+55*work),117+s.y*(3+15*work))} rotate({s.angle+agitation*15})">
      <path d="M-3.5 .5q2.4 -3 4 -.6t3.7 -1.7" fill="none" stroke="#cda361" stroke-width="2.3"/><path d="M-3.5 -.2q2.4 -3 4 -.6t3.7 -1.7" fill="none" stroke="#f1d295" stroke-width="1.25"/>
    </g>
  {/each}
{/if}
{#if spice>0}
  {#if spice<1}<g transform="translate({181+28*ease(spice,.78,1)} {67-19*ease(spice,.78,1)}) rotate({-43*ease(spice,.08,.28)}) scale(.59)" opacity={1-ease(spice,.78,1)}>{@render spoon()}</g>{/if}
  {#each pepper as s (s.i)}
    {@const f=part(spice,.22+s.i*.018,.50+s.i*.018)}
    <ellipse cx={mix(179+4*s.x,159+s.x*(19+41*work),f)} cy={mix(65+2*s.y,119+s.y*(6+11*work),f*f)} rx="1.8" ry="1.2" fill="#b94a2e" stroke="none"/>
  {/each}
{/if}
{@render stir(work,true)}
{#if work>0}<g opacity={ease(work,0,.2)}>{@render timer('≈10 min',work)}</g><g opacity={.75*brown}>{@render steam(141,90,p)}</g>{/if}
<g transform="translate({146+81*target.x-171} {119+23*target.y-134})">{@render thermometer(part(p,.51,.967),'71°C')}</g>
