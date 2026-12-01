<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { burner, fat, measuringCup } from './CarbonaraFood.svelte';
  import { openedCan, bubbles, stirring } from './ChiliConCarneFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sauceColor, scatter } from './MeatballsInTomatoSauceWithMozzarellaFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const alliums=sites(44), tomatoes=sites(17);
  const fry=$derived(step===8?ease(p,.46,.91):1);
  const panStir=$derived(step===8?part(p,.44,.96):step===10?part(p,.36,.95):step===12?part(p,.64,.985):0);
  const level=$derived(step===8?0:step===9?ease(p,.20,.63):1);
  const creamed=$derived(step===10?ease(p,.44,.91):Number(step>10));
  const puree=$derived(step===11?part(p,.22,.85):Number(step>11));
  const theta=$derived(.62*Math.sin(panStir*Math.PI*4)*Math.sin(Math.PI*panStir));
  const oil=$derived(step===8?ease(p,.054,.21):1);
  const lipX=116, lipY=64;
</script>

{@render burner(146,175,step===8?.77:step===9?.3:step===10?.23:0)}
<Skillet />
{#if step<=9 && oil>0 && level<1}
  <g transform="translate({mix(159,146,oil)} 120) scale({1.35*Math.sqrt(oil)} {1.8*Math.sqrt(oil)}) translate(-146 -120)" opacity=".57">{@render fat(1)}</g>
{/if}
{#if step===8}
  {@const tilt=ease(p,.19,.32)}
  {@const away=ease(p,.55,.69)}
  {#if away<1}<g transform="translate({lipX-140*away} {lipY-25*away}) rotate({25*tilt}) scale(.61) translate(-84 0)">{@render plate()}</g>{/if}
  {@render oilBottle(p)}
{/if}
{#each alliums as s (s.i)}
  {@const release=.25+.23*s.i/(alliums.length-1)}
  {@const slide=step===8?ease(p,release-.10,release):1}
  {@const fall=step===8?part(p,release,release+.09):1}
  {@const a=.436*(step===8?ease(p,.19,.32):1)}
  {@const sx=(-51+32*s.x)*(1-slide)}
  {@const sy=6*s.y*(1-slide)}
  {@const tx=146+78*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
  {@const ty=120+23*(s.x*Math.sin(theta)+s.y*Math.cos(theta))}
  {#if level<1}
    <g transform="translate({mix(lipX+sx*Math.cos(a)-sy*Math.sin(a),tx,fall)} {mix(lipY+sx*Math.sin(a)+sy*Math.cos(a),ty,fall*fall)}) rotate({s.angle+theta*38}) scale({.82-.04*fry})" opacity={1-.15*fry}>
      {#if s.i%3===0}{@render bite('garlic')}{:else}{@render onionDie()}{/if}
    </g>
  {/if}
{/each}
{#if level>0}
  <g transform="translate({mix(126,146,level)} 120) scale({Math.sqrt(level)})">
    <ellipse rx="94" ry="30.5" fill={creamed===1?sauceColor:`rgb(${181+26*creamed} ${63+36*creamed} ${44+27*creamed})`} stroke="#a24635" stroke-width="1.3" />
    <path d="M-85 1 q6 -8 19 -11 M-48 18 q12 5 26 5 M47 17 q17 -3 27 -9" fill="none" stroke="#ed9670" stroke-width="1.8" />
  </g>
{/if}
{#if step>=9 && step<=11}
  {#each tomatoes as s (s.i)}
    {@const at=.18+s.i*.0185}
    {@const fall=step===9?part(p,at,at+.16):1}
    {@const tx=146+80*(s.x*Math.cos(theta)-s.y*Math.sin(theta))}
    {@const ty=120+23*(s.y*Math.cos(theta)+s.x*Math.sin(theta))}
    {@const atBlade=part(tx,78,214)}
    {@const vanishing=ease(puree,Math.max(0,atBlade-.08),Math.min(1,atBlade+.09))}
    {#if fall>0 && vanishing<1}
      <g transform="translate({mix(125,tx,fall)} {mix(62,ty,fall*fall)}) rotate({s.angle+theta*31}) scale({(1-.15*creamed)*(1-vanishing)})">{@render bite('tomato')}</g>
    {/if}
  {/each}
{/if}
{#if step===8}
  {@render stirring(panStir)}
  {#if fry>.45}<g opacity={Math.min(1,(fry-.45)*2)}>{@render steam(141,93,p)}</g>{/if}
{:else if step===9}
  {@const tilt=ease(p,.025,.18)-ease(p,.59,.79)}
  {@const flow=part(p,.165,.20)-part(p,.56,.63)}
  {@const away=ease(p,.66,.82)}
  {#if flow>0}<path d="M125 62 Q119 88 126 {62+58*flow}" fill="none" stroke="#bc4b32" stroke-width={5+5*flow} /><path d="M124 62 Q121 89 125 {62+57*flow}" fill="none" stroke="#ed8359" stroke-width="2.2" />{/if}
  {#if away<1}<g transform="translate({125-61*away} {62-76*away}) rotate({107*tilt}) scale(1.05) translate(-19 0)">{@render openedCan('tomato',1-level)}</g>{/if}
  {#if level>.82}{@render bubbles(p,.75*ease(level,.82,1))}<g opacity={ease(level,.82,1)}>{@render steam(151,94,p)}</g>{/if}
{:else if step===10}
  {@const tilt=ease(p,.035,.18)-ease(p,.42,.55)}
  {@const flow=ease(p,.15,.19)-ease(p,.38,.43)}
  {@const poured=ease(p,.18,.43)}
  {@const away=ease(p,.49,.63)}
  {#if poured>0 && creamed<1}
    <g transform="translate(148 119) scale({Math.sqrt(poured)})" opacity={1-creamed}>
      <path d="M-32 -2 Q-15 -12 12 -5 Q43 2 14 7 Q-3 10 -15 5 Q-23 0 2 0 Q13 1 11 4" fill="none" stroke="#fff0cf" stroke-width={4.5-2*creamed} />
    </g>
  {/if}
  {#if flow>0}<path d="M115 63 Q114 88 116 {63+56*flow}" fill="none" stroke="#fff2d6" stroke-width="4.2" />{/if}
  {#if away<1}<g transform="translate({115+38*away} {63-81*away}) rotate({-68*tilt}) scale(.84) translate(27 25)">{@render measuringCup(.6*(1-poured),'#fff2d9')}</g>{/if}
  {@render stirring(panStir)}
{:else if step===11}
  {@const dip=ease(p,.05,.22)-ease(p,.86,.98)}
  {@const bx=78+136*puree}
  {@const by=119+9*Math.sin(puree*12)}
  <g transform="translate({bx} {by-31*(1-dip)}) rotate({11+4*Math.sin(puree*16)}) scale(.82)" opacity={1-ease(p,.91,1)}><Blender /></g>
  {#if dip>.88 && puree<1}<g transform="translate({bx} {by+2})" opacity={ease(dip,.88,1)}><ellipse rx="11" ry="3.6" fill={sauceColor} stroke="none" /><path d="M-19 2 q13 7 28 3 m-13 4 q14 1 21 -4" stroke="#f2a079" stroke-width="1.6" fill="none" /></g>{/if}
{:else if step===12}
  {#each [0,1,2] as kind (kind)}
    {@const start=.01+.20*kind}
    {#if p>=start}{@render scatter(part(p,start,start+.27),kind,108+35*kind,121,33,true,panStir)}{/if}
  {/each}
  {@render stirring(panStir)}
{/if}
