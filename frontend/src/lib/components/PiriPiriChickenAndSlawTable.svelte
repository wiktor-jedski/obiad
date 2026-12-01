<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fry } from './PoutineFood.svelte';
  import { mayonnaise } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { yogurtBowl } from './ShawarmaFood.svelte';
  import { onionArc } from './FalafelPitaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { pour } from './PiriPiriChickenAndSlawBlend.svelte';
  import { shred } from './PiriPiriChickenAndSlawRoots.svelte';
  import { roastDefs, seasoned } from './PiriPiriChickenAndSlawRoast.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bits=sites(76), seeds=sites(17), crystals=sites(16), fries=sites(13);
  const zones=[-49,-20,20,50];
  const creamy=['#f1deb0','#fbf7eb'];
  const serveX=(batch:number,t:number)=>mix(269,68+batch*16,ease(t,.20,.71));
  const serveY=(t:number)=>mix(132,128,ease(t,.20,.71))-49*Math.sin(Math.PI*ease(t,.20,.71));
</script>

{#snippet vegetable(k:number,i:number,dress:number)}
  {#if k===0}<g transform="rotate(40) scale(.73 .63)">{@render onionArc()}</g>
  {:else if k===1 || k===2}{@render shred(k,i,dress)}
  {:else}<path d="M-15 1 q6 -5 13 -2 t16 -1 l-1 3 q-10 4 -16 0 t-11 3Z" fill={dress>.5?'#b4c490':'#89ac6c'} stroke="#69935b" stroke-width=".8"/>
    <path d="M-11 1 q4 -2 9 -1" stroke="#d5e0b1" stroke-width="1.3"/>{/if}
  {#if dress>0}<path d="M-6 0 q3 -1.7 6 -.6" fill="none" opacity={dress*.88} stroke="#f9d6d3" stroke-width="1.8"/>{/if}
{/snippet}
{#snippet dollop(which:number)}
  <path d="M-12 2 Q-13 -2 -7 -4 Q-4 -5 -1 -9 Q0 -11 1 -7 Q3 -4 7 -4 Q15 -3 13 2 Q11 7 0 7 Q-9 7 -12 2Z" fill={creamy[which]} stroke={which?'#c3baae':'#c3a97b'} stroke-width="1.2"/>
  <path d="M-7 0 q3 -3 6 -4 m2 6 q3 0 6 -2" fill="none" stroke="#fffdf2" stroke-width="1.6"/>
{/snippet}
{#snippet seed(i:number)}
  <g transform="rotate({i*31})"><path d="M-3 .4 Q-1 -2 3 -.9 Q2 1.3 -2 1.2Z" fill="#957444" stroke="#725937" stroke-width=".65"/><path d="m-1 .4 2.4 -.8" stroke="#d1ad75" stroke-width=".6"/></g>
{/snippet}
{#snippet slawMound()}
  <path d="M-27 4 Q-27 -1 -22 -3 Q-19 -9 -12 -7 Q-4 -15 5 -10 Q13 -10 17 -6 Q27 -6 29 1 Q31 7 22 9 Q5 14 -14 11 Q-24 13 -27 4Z" fill="#d3a9aa" stroke="#b69197" stroke-width="1.3"/>
  {#each bits.slice(0,40) as s (s.i)}<g transform="translate({31*s.x*Math.sqrt(76/40)} {11*s.y*Math.sqrt(76/40)-2}) rotate({s.angle}) scale(.57)">{@render vegetable(s.i%4,s.i,1)}</g>{/each}
  {#each seeds.slice(0,7) as s (s.i)}<g transform="translate({39*s.x} {13*s.y}) scale(.69)">{@render seed(s.i)}</g>{/each}
{/snippet}

{#if step===11}
  {@const fold=2*part(p,.49,.83)}
  {@const out=ease(p,.29,.405)}
  {#if out<1}<g transform="translate({41-63*out} 83) scale(.43 .52)">{@render mayonnaise(1-ease(p,.01,.055))}</g>
    <g transform="translate({275+67*out} 83) scale(.43 .52)">{@render yogurtBowl(0)}</g>{/if}
  <g transform="translate(160 128) scale(1.34 .99)">{@render bowl()}</g>
  {#each bits as s (s.i)}
    {@const k=s.i%4}
    {@const t=part(fold-(k<2?0:1))}
    {@const turn=ease(t,.18,.77)}
    {@const lift=Math.sin(turn*Math.PI)}
    <g transform="translate({160+mix(zones[k]+16*s.x,70*s.x,turn)} {mix(124+11*s.y,121+15*s.y,turn)-lift*(31+6*s.y)}) rotate({s.angle+(k<2?21:-21)*lift}) scale(.83)">{@render vegetable(k,s.i,turn)}</g>
  {/each}
  {#each [0,1] as j (j)}
    {@const t=part(p-.135*j,0,.135)}
    {@const move=ease(t,.17,.62)}
    {@const drop=ease(t,.64,.81)}
    {@const leave=ease(t,.81,1)}
    {@const x=mix(j?275:41,j?181:137,move)}
    {@const y=mix(81,112,move)-29*Math.sin(Math.PI*move)}
    {@const stir=ease(fold,j+.18,j+.77)}
    {#if t>0 && t<1}<g transform="translate({x+15*leave} {y-25*leave}) rotate({-27*drop}) scale(.76)" opacity={1-leave}>{@render spoon()}
      {#if drop<1}<g transform="scale({ease(t,.03,.17)*(1-drop)})">{@render dollop(j)}</g>{/if}</g>{/if}
    {#if drop>0 && stir<1}<g transform="translate({mix(x,160,stir)} {mix(y,122,drop)-31*Math.sin(stir*Math.PI)}) scale({drop*(1-stir)})">{@render dollop(j)}</g>{/if}
  {/each}
  {@render pour(part(p,.263,.378),172,60,120,'#a55d62')}
  {@const sprinkle=part(p,.367,.486)}
  {#if sprinkle>0 && sprinkle<1}<g transform="translate({157+30*(1-ease(sprinkle,.02,.22))} {77-23*ease(sprinkle,.75,1)}) rotate({-38*ease(sprinkle,.2,.44)}) scale(.65)" opacity={1-ease(sprinkle,.78,1)}>{@render spoon()}{#each seeds as s (s.i)}{#if sprinkle<.3+.021*s.i}<g transform="translate({8*s.x} {3*s.y-2}) scale(.73)">{@render seed(s.i)}</g>{/if}{/each}</g>{/if}
  {#each seeds as s (s.i)}
    {@const fall=part(sprinkle,.30+.021*s.i,.63+.021*s.i)}
    {@const disperse=ease(fold,.23,1.79)}
    {#if fall>0}<g transform="translate({mix(155,160+(29+36*disperse)*s.x,fall)} {mix(76,120+s.y*14,fall*fall)-15*Math.sin(Math.PI*disperse)}) scale(.79)">{@render seed(s.i)}</g>{/if}
  {/each}
  {#if fold>0 && fold<2}
    {@const j=Math.floor(fold)}
    {@const t=fold-j}
    {@const turn=ease(t,.18,.77)}
    {@const grip=ease(t,.01,.18)-ease(t,.74,.98)}
    <g transform="translate({mix(j?197:123,161,turn)} {121-31*Math.sin(Math.PI*turn)-23*(1-grip)}) scale(.87)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
  {/if}
  {@const salt=part(p,.826,.97)}
  {#if salt>0 && salt<1}<g opacity={ease(salt,0,.12)-ease(salt,.84,1)}>{@render shaker(124+65*salt,false,salt)}</g>{/if}
  {#each crystals as s (s.i)}
    {@const at=.1+.041*s.i}
    {@const fall=part(salt,at,at+.24)}
    {#if fall>0}<path d="m-1 -.8 1.8 -.4 .9 1.1 -1.2 1.4 -1.4 -.2Z" transform="translate({mix(124+65*at+5*Math.sin(at*7*Math.PI),118+4.4*s.i+s.x*12,fall)} {mix(65,121+13*s.y,fall*fall)})" fill="#fff7e2" stroke="#b3a793" stroke-width=".45"/>{/if}
  {/each}
{:else if step===12}
  {@const time=2*part(p,.035,.80)}
  {@const center=ease(p,.81,.97)}
  {@const dx=32*center}
  {@render roastDefs(id)}
  <g transform="translate({119+dx} 132) scale(1.30 1.69)">{@render plate()}</g>
  <g transform="translate({116+dx} 114) rotate(-8) scale(.91 .70)">{@render seasoned(id,1)}</g>
  {#each fries as s (s.i)}<g transform="translate({178+dx+16*s.x} {139+12*s.y}) rotate({-28+1.1*s.angle}) scale(.72)">{@render fry(s.i,1)}</g>{/each}
  {#each ['#ad4b36','#f1dcad'] as sauce,i (sauce)}
    <g transform="translate({164+i*48+dx} {65+i*7}) scale(.31 .39)">{@render bowl()}<ellipse rx="63" ry="13" fill={sauce} stroke="none"/><path d="M-36 0 q11 -7 33 -4 t26 0" stroke={i?'#fff5d5':'#de8764'} stroke-width="4"/></g>
  {/each}
  <g transform="translate({268+105*center} 138) scale(.57 .70)">{@render bowl()}</g>
  {#each [0,1] as j (j)}
    {@const t=part(time-j)}
    {@const load=ease(t,.06,.20)}
    {@const carry=ease(t,.20,.71)}
    {@const put=ease(t,.71,.83)}
    {@const leave=ease(t,.83,1)}
    {@const x=serveX(j,t)}
    {@const y=serveY(t)}
    {#if t>0 && t<1}<g transform="translate({x+17*leave} {y+1-16*(1-load)-22*leave}) rotate({-15-13*put}) scale(1.09)" opacity={ease(t,0,.07)-leave}>{@render spoon()}</g>{/if}
    <g transform="translate({x+dx*put+(j?5:-5)*(1-load)} {y+8*put+(j?1:-1)*3*(1-load)}) scale({mix(.65,.82,carry)} {mix(.70,.89,carry)})">{@render slawMound()}</g>
  {/each}
{/if}
