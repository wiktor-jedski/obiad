<svelte:options namespace="svg" />

<script lang="ts">
  import MinceClove from './ChickenParmentierPrep.svelte';
  import ChopCilantro from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { piece } from './ChickenParmentierFood.svelte';
  import { pita } from './ShawarmaFood.svelte';
  import { pitaBack, pitaFront } from './FalafelPitaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const cx = 160, cy = 109;
  const frontRim = $props.id();
  const frozenBowl = { x: 138, y: 68, r: 68, s: .67 };
  const herbPlate = { x: 137, y: 72, r: 84, s: .59 };
  const beans = [
    [-47,-11,-17],[-17,-14,8],[12,-13,-10],[42,-11,19],[-59,-6,9],[-30,-7,-13],
    [1,-7,31],[29,-6,-29],[58,-5,2],[-39,-3,24],[-10,-2,-10],[20,-2,18],
    [-62,2,-14],[-30,3,3],[0,3,-32],[34,2,14],[61,3,-16],[-48,8,-3],
    [-18,9,16],[11,8,-13],[45,9,9],[-26,13,-7],[6,13,16]
  ].map(([x,y,a],i)=>({x,y,a,i,size:.78+(i*7%5)*.064}));
  const aromatics = sites(34);
  const salt = sites(13);
  const sweep = (t:number)=>mix(-64,64,ease(t,.22,.61));
  // Move the vegetables across the oval mouth of the pot without turning the pot itself.
  function pose(b:typeof beans[number], stir:number) {
    const r=stir*(1.12+.09*(b.i%4));
    const c=Math.cos(r), s=Math.sin(r);
    return {x:b.x*c-b.y*4.15*s, y:b.x*s/4.15+b.y*c, a:b.a+29*Math.sin(r+b.i)*Math.sin(r)};
  }
  const plated = beans.map(b=>({...pose(b,2),b}));
  const scoop = [...plated].sort((a,b)=>b.x-a.x).slice(0,3);
  const scoopX = 134+scoop.reduce((n,v)=>n+v.x,0)*1.12/scoop.length;
  const scoopY = 133+scoop.reduce((n,v)=>n+v.y,0)*1.23/scoop.length;
</script>

<!-- Cut cross-section, longitudinal seam, adhered ice and early brown blisters. -->
{#snippet bean(i:number, ice:number, oil:number, cook:number)}
  {@const bend=(i%3-1)*1.5+2.7*cook}
  {@const skin=`hsl(${109-43*cook+i%4*2} ${36+10*cook}% ${44-10*cook+i%3*3}%)`}
  <path d="M-16 -2.8 Q-9 {-5.6+bend} -4 {-4+bend} Q2 {-2.7+bend} 7 -4.4 Q11 -5.8 15 -4 L16 2.4 Q11 1.5 6 3 Q0 {4.7+bend} -5 {3.4+bend} Q-10 {2+bend} -15 4Z" fill={skin} stroke="#415d35" stroke-width="1.15" />
  <path d="M-14 .5 Q-8 {-1.7+bend} -3 {-.7+bend} T9 -.8 l4 -.5" fill="none" stroke={cook>.65?'#a1a562':'#a2c478'} stroke-width="1.2" />
  <ellipse cx="15.4" cy="-.7" rx="2.2" ry="3.45" transform="rotate(-8 15.4 -.7)" fill={cook>.6?'#bcc382':'#c6dd9b'} stroke="#596e3c" stroke-width=".95" />
  <path d="M15.5 -1.9 l.4 2" stroke="#94a76d" stroke-width="1.1" />
  {#if cook>0}<g opacity={cook} stroke="none" fill={i%3?'#8a713c':'#87603a'}>
    <path d="M-13 2 q3 -1.8 5 -.8 l2 .7 q-3 1 -7 1.3Z M3 -.4 q2 -2 5 -1.4 l1 .8 -4 1.3Z" />
    {#if i%3===0}<path d="M-10 -2.9 q3 -1.5 7 -.2 l-2.5 1.3 -5 -.2Z" />{/if}
  </g>{/if}
  {#if oil>0}<path d="M-12 -.8 q3.7 -1.6 7 -.8 m9 .1 4.1 -.9" opacity={oil*.88} fill="none" stroke="#f1d78f" stroke-width="1.5" />{/if}
  {#if ice>0}<g opacity={ice} fill="#deeee4" stroke="#b4d2cb" stroke-width=".65">
    <path d="m-14 -2 2 -2.8 3.2 .2 2.1 2.4 -3.2 .2 -2.5 1.6Z M1 -2.1 l2 -2.7 2.2 1.8 -1.6 2Z" />
    {#if i%4===0}<g transform="translate(-5 -.7) scale(.53)">{@render snowflake()}</g>{/if}
  </g>{/if}
{/snippet}

{#snippet aromatic(i:number,wilt:number)}
  {#if i%4===0}{@render piece('garlic')}
  {:else}
    <g transform="scale({1-.10*wilt} {1-.38*wilt})" stroke-width=".76" stroke="#405c35">
      <path d={i%3?'M-5 2 l1.6 -3.9 1.9 .6 1 -2.8 2 .8 .9 -1.4 2.1 2.5 -2.1 2.7 -3.4 -.3 -2 2.4Z':'M-4 -.6 l2 -2.3 1.9 1.3 2.9 -1.3 1.2 2.4 -3.1 2.8 -2.5 -.6Z'} fill={`hsl(${114-13*wilt} 39% ${42-11*wilt+i%3*2}%)`} />
      <path d="m-2.8 1.2 4.4 -2.6" stroke={wilt>.5?'#91a46b':'#b0c88b'} fill="none" />
    </g>
  {/if}
{/snippet}

{#snippet potBase(heat:number)}
  {@render burner(cx,176,heat)}
  <g transform="translate({cx} {cy}) scale(1.38 1.18) translate(-160 -112)"><SoupVessel fill="#81634a" /></g>
{/snippet}

{#snippet oilPool(amount:number)}
  {#if amount>0}<g transform="translate({cx-64*(1-amount)} {cy}) scale({amount} {Math.sqrt(amount)})">
    <ellipse rx="82" ry="17" fill="#bb9c46" stroke="none" />
    <path d="M-74 5 q11 6 25 6 M52 10 q12 -2 19 -5" fill="none" stroke="#e5c573" stroke-width="1.8" />
  </g>{/if}
{/snippet}

{#snippet potBeans(ice:number,oilTime:number,cook:number,stir:number)}
  <g clip-path="url(#{frontRim})">
    {#each beans as b (b.i)}
      {@const at=pose(b,stir)}
      {@const coat=ease(oilTime,.15,.25)*ease(sweep(oilTime),b.x-14,b.x+4)}
      <g transform="translate({cx+at.x} {cy+at.y}) rotate({at.a}) scale({b.size})">{@render bean(b.i,ice*(1-.37*coat),coat,cook)}</g>
    {/each}
  </g>
{/snippet}

{#snippet settledSalt(t:number,melt:number)}
  {#each salt as grain (grain.i)}
    {@const hit=.38+.038*grain.i}
    {#if t>=hit && melt<1}<path transform="translate({164+27*grain.x} {cy+7*grain.y}) rotate({grain.angle})" opacity={1-melt} d="m-1.3 -.5 1.2 -1.1 1.4 1.1 -.9 1.4 -1.3 -.3Z" fill="#fff7de" stroke="#c2b9a0" stroke-width=".4" />{/if}
  {/each}
{/snippet}

{#snippet spoonPass(t:number)}
  {@const contact=ease(t,0,.14)-ease(t,.83,1)}
  {@const arc=part(t,.13,.84)*2*Math.PI}
  {#if t>0 && t<1}<g opacity={ease(t,0,.08)-ease(t,.9,1)}>
    <WoodenSpoon x={cx+43*Math.cos(arc)+24*(1-contact)} y={cy+9*Math.sin(arc)-30*(1-contact)} angle={33+14*Math.sin(arc)} />
  </g>{/if}
{/snippet}

{#snippet loadFrozen()}
  {@const t=part(p,.035,.94)}
  {@render potBase(0)}
  {#if t<1}<g transform={tipped(t,frozenBowl)} opacity={1-ease(t,.84,1)}>
    {@render bowl()}<g transform="translate(0 31) scale(1.12)">{@render snowflake()}</g>
  </g>{/if}
  <g clip-path="url(#{frontRim})">
    {#each beans as b (b.i)}
      {@const pos=transfer(t,frozenBowl,b.x*.78,b.y*.70,cx+b.x,cy+b.y,b.i)}
      <g transform="translate({pos.x} {pos.y}) rotate({b.a+pos.turn+34*Math.sin(pos.fall*Math.PI)}) scale({b.size*mix(.68,1,pos.fall)})">{@render bean(b.i,1,0,0)}</g>
    {/each}
  </g>
{/snippet}

{#snippet dressFrozen()}
  {@const t=part(p,.035,.57)}
  {@const salting=part(p,.47,.97)}
  {@render potBase(0)}
  {@render oilPool(ease(t,.17,.69))}
  {@render potBeans(1,t,0,0)}
  {#if t<.82}<g transform="translate({sweep(t)} {cy-120})" opacity={1-ease(t,.72,.82)}>{@render oilBottle(t*.30)}</g>{/if}
  {@render season(salting,164,cy)}
  {@render settledSalt(salting,0)}
{/snippet}

{#snippet steamBeans()}
  {@const first=ease(p,.02,.155)-ease(p,.31,.405)}
  {@const second=ease(p,.575,.66)-ease(p,.785,.915)}
  {@const shut=first+second}
  {@const stir=part(p,.395,.586)}
  {@const soften=ease(p,.155,.405)}
  {@const brown=.25*soften+.75*ease(p,.64,.91)}
  {@const away=ease(p,.83,.98)}
  {@const vapour=ease(p,.17,.31)}
  {@render potBase(ease(p,.015,.14)*.92)}
  {@render oilPool(1)}
  {@render potBeans(1-soften,1,brown,ease(stir,.13,.84))}
  {@render settledSalt(1,soften)}
  <g opacity={vapour*(1-.28*shut)}>{@render steam(111-32*shut,cy-8,p)}{@render steam(208+34*shut,cy-9,p+.27)}</g>
  {@render spoonPass(stir)}
  {#if away<1}<g transform="translate({mix(212,cx,shut)+10*away} {mix(59,cy-1,shut)-2*away}) rotate({6*(1-shut)}) scale(.878 1.07)" opacity={1-away}>
    {@render lid()}
  </g>{/if}
{/snippet}

{#snippet stirAromatics()}
  {@const add=part(p,.015,.44)}
  {@const stir=part(p,.42,.90)}
  {@const fold=ease(stir,.13,.84)}
  {@const wilt=ease(p,.65,.95)}
  {@render potBase(.92)}
  {@render oilPool(1)}
  {@render potBeans(0,1,1,1+fold)}
  <g opacity=".55">{@render steam(112,cy-8,p)}{@render steam(213,cy-8,p+.27)}</g>
  {#if add<1}<g transform={tipped(add,herbPlate)} opacity={1-ease(add,.84,1)}>{@render plate()}</g>{/if}
  {#each aromatics as s (s.i)}
    {@const garlic=s.i%4===0}
    {@const pos=transfer(add,herbPlate,(garlic?-36:18)+s.x*(garlic?14:34),s.y*8,cx+22*s.x-9,cy+6*s.y,s.i)}
    <g transform="translate({mix(pos.x,cx+67*s.x,fold)} {mix(pos.y,cy+15*s.y,fold)}) rotate({s.angle+pos.turn+fold*(s.i%2?40:-32)}) scale({.78+.12*pos.fall})">{@render aromatic(s.i,wilt)}</g>
  {/each}
  {@render spoonPass(stir)}
{/snippet}

{#snippet serve()}
  {@const reach=ease(p,.07,.45)}
  {@const gather=ease(p,.45,.61)}
  {@const lift=ease(p,.59,.9)}
  {@const x=mix(261,scoopX,reach)+39*lift}
  {@const y=mix(93,scoopY+4,reach)-59*lift}
  {@const bread=`translate(${x} ${y}) rotate(${-52+19*lift}) scale(.53 .47) translate(0 38)`}
  <g transform="translate(67 77) scale(.81 .7)">
    {@render pita(0)}<g transform="translate(3 -6) rotate(-7)">{@render pita(1)}</g>
  </g>
  <g opacity=".42" transform="translate(67 47) scale(.65)">{@render steam(0,0,p)}</g>
  <g transform="translate(134 134) scale(1.42 1.53)">{@render plate()}</g>
  <ellipse cx="134" cy="134" rx="90" ry="19" fill="#dfc77b" stroke="none" />
  {#each plated as v (v.b.i)}
    {#if !scoop.includes(v)}<g transform="translate({134+v.x*1.12} {133+v.y*1.23}) rotate({v.a}) scale({v.b.size*1.11})">{@render bean(v.b.i,0,1,1)}</g>{/if}
  {/each}
  {#each aromatics as s (s.i)}
    <g transform="translate({134+72*s.x} {132+17*s.y}) rotate({s.angle}) scale(.87)">{@render aromatic(s.i,1)}</g>
  {/each}
  <g transform={bread}>{@render pitaBack(1)}</g>
  {#each scoop as v,i (v.b.i)}
    {@const bx=mix(134+v.x*1.12,scoopX+(i-1)*10,gather)+39*lift}
    {@const by=mix(133+v.y*1.23,scoopY-2+(i-1)*4,gather)-59*lift}
    <g transform="translate({bx} {by}) rotate({v.a+gather*(i%2?14:-12)}) scale({v.b.size*1.11})">
      {@render bean(v.b.i,0,1,1)}
      {#if i!==1}<g transform="translate(-2 -2) scale(.7)">{@render aromatic(i,1)}</g>{/if}
    </g>
  {/each}
  <g transform={bread}>{@render pitaFront(1)}</g>
{/snippet}

<g stroke="#362f29" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
  {#if step>=2 && step<=5}
    <defs><clipPath id={frontRim}><path d="M0 0 H320 V109 H244 A84 18 0 0 1 76 109 H0Z" /></clipPath></defs>
  {/if}
  {#if step===1}
    <g transform="translate(83 130) scale(.575) translate(-160 -125)"><MinceClove step={8} progress={part(p,.015,.52)} /></g>
    <g transform="translate(238 112) scale(.58) translate(-160 -125)"><ChopCilantro step={5} progress={part(p,.44,.985)} /></g>
  {:else if step===2}{@render loadFrozen()}
  {:else if step===3}{@render dressFrozen()}
  {:else if step===4}{@render steamBeans()}
  {:else if step===5}{@render stirAromatics()}
  {:else if step===6}{@render serve()}
  {/if}
</g>
