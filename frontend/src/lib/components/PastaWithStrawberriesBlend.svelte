<svelte:options namespace="svg" />

<script lang="ts">
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { flesh, pink, sauceJug } from './PastaWithStrawberriesFood.svelte';
  let { progress:p, id }:{progress:number; id:string}=$props();
  const fruit=[[-9,24,18,.62],[10,23,109,.55],[1,11,166,.62],[-15,5,72,.54],[13,4,106,.55],[-6,-7,154,.61],[10,-12,64,.55]];
  const crystals=sites(18);
  const cream=$derived(ease(p,.054,.174));
  const swirl=$derived(part(p,.625,.919)*6*Math.PI);
  const blended=$derived(ease(p,.63,.914));
  const surface=$derived(33-57*cream-.7*blended);
  const color=$derived(blended===1 ? pink : `hsl(${45-63*blended} ${48+23*blended}% ${92-16*blended}%)`);
  const down=$derived(ease(p,.53,.638)-ease(p,.914,.999));
  const immersed=$derived(ease(p,.622,.657)-ease(p,.914,.95));
</script>

<g transform="translate(150 135) scale(1.23)">
  {@render sauceJug(id,surface,0,color)}
  <g clip-path="url(#{id}-inside)">
    {#each fruit as b,i (b)}
      {@const crush=ease(p,.635+.01*(i%3),.817+.014*(i%4))}
      {#if crush<1}
        <g transform="translate({mix(b[0],3*Math.sin(swirl+i),crush)} {mix(b[1],15+6*Math.cos(swirl+i),crush)}) rotate({b[2]+crush*(i%2?124:-104)}) scale({b[3]*(1-crush)})">{@render flesh(id)}</g>
      {/if}
    {/each}
    <path d="M-24 -20 q12 5 19 1 q13 -5 25 -2 m-43 24 q10 -5 15 .5 t21 1 m-29 12 q14 -5 24 -.5" fill="none" stroke="#fff8e6" stroke-width="3.4" opacity={cream*(1-blended)*.84} />
    {#each crystals as g (g.i)}
      <circle cx={g.x*18} cy={-22+g.y*2} r={.65+(g.i%3)*.14} fill="#fffcf4" stroke="#bfae92" stroke-width=".45" opacity={ease(p,.27+.097*(g.i%3),.30+.097*(g.i%3))*(1-blended)} />
    {/each}
    <g transform="translate({2*Math.sin(swirl)} 0)" opacity={Math.sin(blended*Math.PI)} fill="none">
      <path d="M-29 -19 Q-11 -28 6 -18 T29 -19 M-24 -7 C-5 -16 3 2 24 -7 M-23 13 Q-12 6 -2 12 T22 14" stroke="#ca5369" stroke-width="4.3" />
      <path d="M-27 -16 Q-10 -25 4 -16 T27 -17 M-23 16 Q-12 10 -2 16 T20 17" stroke="#faccc7" stroke-width="2.3" />
    </g>
  </g>
  <defs>
    <linearGradient id="{id}-depth" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-25" y2="-13"><stop stop-color="white"/><stop offset="1" stop-color="#6c6c6c"/></linearGradient>
    <mask id="{id}-immersed" maskUnits="userSpaceOnUse" x="-45" y="-110" width="145" height="155"><rect x="-45" y="-110" width="145" height="155" fill="url(#{id}-depth)" /></mask>
  </defs>
  {#if down>0}
    <g mask="url(#{id}-immersed)" opacity={ease(down,0,.18)}>
      <g transform="translate({4+7*Math.sin(swirl)*immersed} {mix(-53,15+2*Math.cos(swirl),down)}) rotate({mix(66,3+3*Math.sin(swirl),down)}) scale(.89)"><StickBlender /></g>
    </g>
    <path d="M-18 -24 q12 -4 23 -1 t12 -.5 m-24 3 q9 2 17 -.7" stroke="#f9d3dd" fill="none" stroke-width="1.7" opacity={immersed} />
  {/if}
</g>

{#if p<.221}
  {@const t=part(p,0,.221)}
  {@const target=Math.min(109,135+1.23*surface)}
  {@render cupPour(t,148+62*(1-ease(t,0,.17)),target,'#f4ebd6',.89,target-59)}
{/if}
{#each [0,1,2] as i (i)}
  {@const t=part(p,.218+i*.102,.320+i*.102)}
  {#if t>0 && t<1}
    {@const tip=ease(t,.20,.43)-ease(t,.71,.88)}
    {@const out=ease(t,.76,1)}
    {@const come=ease(t,0,.21)}
    {@const x=151+36*(1-come+out)}
    {@const y=69-5*(1-come+out)}
    {@const left=1-ease(t,.35,.64)}
    <g transform="translate({x} {y}) rotate({-43*tip}) scale(.83)" opacity={come-out}>
      {@render spoon()}
      {#if left>0}<path d="M-12 2 Q-13 -2 -6 -6 Q-2 -10 3 -8 Q11 -8 12 -5 Q6 2 -12 2Z" transform="scale({left} {left})" fill="#fffcef" stroke="#c2b9a2" stroke-width="1.1" />{/if}
    </g>
    {#each crystals as g (g.i)}
      {@const f=part(t,.32+.017*g.i,.61+.017*g.i)}
      {#if f>0 && f<1}<circle cx={144+2*g.x+f*g.x*12} cy={76+30*f*f+2*g.y} r="1.15" fill="#fffdf5" stroke="#b7a58b" stroke-width=".65" />{/if}
    {/each}
  {/if}
{/each}
