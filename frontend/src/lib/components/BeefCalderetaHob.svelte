<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { soy, water } from './BeefAndBroccoliStirFryFood.svelte';
  import { alliums, aromatic, aromatics, beef, feeder, feed, meats, oilPool, oilDose, stew } from './BeefCalderetaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const load=$derived(part(p,.01,.43));
  const turn=$derived(part(p,.46,.95)*meats.length);
  function browning(i:number){
    const m=meats[i], a=feed(load,i,meats.length,m[0]/59,m[1]/8,160+m[0],96+m[1]);
    const flip=ease(turn,i+.15,i+.74), lift=Math.sin(flip*Math.PI);
    return {x:a.x+3*lift,y:a.y-8*lift,k:m[2],ky:m[2]*.84*(1-.82*lift),angle:mix(i*5-15,i%3*5-5,a.fall)+11*lift,flip};
  }
</script>

{#snippet stirring(t:number,cycles:number, visibility:number)}
  {@const a=t*Math.PI*2*cycles}
  {#if visibility>0}<g opacity={visibility}><WoodenSpoon x={160+43*Math.cos(a)} y={96+9*Math.sin(a)-24*(1-visibility)} angle={32+12*Math.sin(a)}/></g>{/if}
{/snippet}

{#if step===4}
  {@const t=part(p,.035,.87)}
  {@const heat=ease(p,.16,.29)}
  <Cooker display={heat>.3?'SAUTÉ MED':'OFF'}>
    {@render oilPool(ease(t,.435,.69))}
    <g fill="none" stroke="#ffe2a2" stroke-width="1.2" opacity={ease(t,.69,.97)*(.68+.24*Math.cos(p*33))}><path d="M123 96q7 -3 13 -2 m32 9q13 .7 21 -3 M181 90q6 0 11 2"/></g>
  </Cooker>
  {@render oilDose(t,false,150,96)}
{:else if step===5}
  {@const dumped=part(p,.015,.42)}
  {@const saute=part(p,.43,.93)}
  {@const a=saute*4*Math.PI}
  <Cooker display="SAUTÉ MED">{@render oilPool(1)}{#if dumped===1}{@render alliums(ease(saute),a)}{/if}</Cooker>
  {#if dumped<1}
    {@render feeder(dumped)}
    {#each aromatics as s (s.i)}
      {@const pos=feed(dumped,s.i,aromatics.length,s.x,s.y,160+64*s.x,96+12*s.y)}
      <g transform="translate({pos.x} {pos.y}) rotate({s.angle*pos.fall}) scale(.79 .78)">{@render aromatic(s.i)}</g>
    {/each}
  {/if}
  {@render stirring(saute,2,ease(p,.40,.45)-ease(p,.925,.975))}
  <g opacity={.55*saute}>{@render steam(141,86,p)}</g>
{:else if step===6}
  <Cooker display="SAUTÉ MED">{@render oilPool(1)}{@render alliums(1)}</Cooker>
  {@render feeder(load)}
  {#each meats as m,i (m)}
    {@const b=browning(i)}
    <g transform="translate({b.x} {b.y}) rotate({b.angle}) scale({b.k} {b.ky})">{@render cube(b.flip)}</g>
  {/each}
  {#if p>.42 && p<.99}
    {@const i=Math.min(meats.length-1,Math.floor(turn))}
    {@const f=turn-i}
    {@const b=browning(i)}
    {@const next=browning(Math.min(i+1,meats.length-1))}
    {@const hop=ease(f,.80,1)}
    {@const dip=ease(p,.42,.465)-ease(p,.95,.99)}
    <g transform="translate({mix(b.x,next.x,hop)} {mix(b.y,next.y,hop)-17*(1-dip)-6*Math.sin(hop*Math.PI)}) rotate(12) scale(.71)" opacity={dip}>{@render tongs(1-ease(f,.01,.15)+ease(f,.72,.82))}</g>
  {/if}
{:else if step===7}
  {@const s=part(p,.015,.19)}
  {@const tomato=part(p,.19,.41)}
  {@const cups=2*part(p,.41,.83)}
  {@const first=Math.min(1,cups)}
  {@const second=Math.max(0,cups-1)}
  {@const w=cups<1?first:second}
  {@const level=.4*ease(tomato,.34,.82)+.3*(ease(first,.34,.82)+ease(second,.34,.82))}
  {@const boil=ease(p,.83,.97)}
  <Cooker display={boil>.2?'BOIL':'SAUTÉ MED'}>
    {#if level===0}
      {@render oilPool(1)}{@render alliums(1)}
      <ellipse cx="142" cy="96" rx={26*ease(s,.42,.74)} ry={5*ease(s,.42,.74)} fill={soy} stroke="none"/>
      {@render beef(1,0)}
    {:else}{@render stew(level,0,boil,p)}{/if}
  </Cooker>
  {#if p<.19}
    {@const tilt=ease(s,.08,.28)-ease(s,.71,.88)}
    {@const head=part(s,.30,.42)}
    {@const tail=part(s,.66,.76)}
    <g transform="translate(142 48) rotate({10+42*tilt}) scale(.92) translate(-11 0)" opacity={1-ease(s,.80,1)}>
      {@render spoon()}<ellipse rx={10.8*(1-ease(s,.30,.68))} ry={4.5*(1-ease(s,.30,.68))} transform="rotate(-20)" fill={soy} stroke="none"/>
    </g>
    {#if head>tail}<path d="M142 {mix(48,96,tail)}L142 {mix(48,96,head)}" stroke={soy} stroke-width="3"/>{/if}
  {:else if p<.41}<g opacity={ease(tomato,0,.06)}>{@render pourCup(tomato,151,60,144,96,'#b7382a',1,.82)}</g>
  {:else if cups<2}<g opacity={ease(w,0,.06)}>{@render pourCup(w,189,63,183,95,water,1,.9)}</g>{/if}
  <g opacity={boil}>{@render steam(148,85,p)}</g>
{:else if step===8}
  {@const drop=part(p,.16,.32)}
  {@const stir=part(p,.37,.93)}
  {@const melt=ease(stir,.08,.78)}
  {@const angle=4*Math.PI*stir}
  <Cooker display="BOIL">{@render stew(1,.25*melt,1,p,false,angle)}</Cooker>
  {#if p<.37}<g transform="translate({189+44*ease(p,.28,.37)} {44-25*ease(p,.28,.37)}) rotate({10+37*ease(p,.05,.18)}) scale(.83)" opacity={1-ease(p,.28,.37)}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({mix(189,188,drop)+20*(Math.cos(angle)-1)} {mix(39,94,drop*drop)+6*Math.sin(angle)}) rotate({-10+29*drop+15*stir}) scale({1.34*(1-melt)})">{@render stockCube()}</g>{/if}
  {#if melt>0 && melt<1}<g fill="none" stroke="#da9d51" opacity={Math.sin(Math.PI*melt)}><path d="M182 93q-14 -7 -37 -1t24 9q16 -.5 23 -4" stroke-width="2.3"/></g>{/if}
  {@render stirring(stir,2,ease(p,.32,.38)-ease(p,.93,.99))}
  <g opacity=".55">{@render steam(131,85,p)}</g>
{/if}
