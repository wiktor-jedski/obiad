<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { batterBowl, cupPour, beat } from './PancakeBatter.svelte';
  import { eggContents } from './CrackedEgg.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { breadCube, dough, cubes, breadY, filling, fillingBit } from './TiroleanDumplingsFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const eggs=[[-32,-1],[0,-4],[31,2]];
  const spices=['salt','pepper','nutmeg'] as const;
  const custard='#f2cf7d';
  const flourScoops=[{a:.02,b:.28,x:139,n:1},{a:.23,b:.49,x:169,n:1},{a:.63,b:.75,x:172,n:.35}];
</script>

{#snippet eggsAndMilk()}
  {@const milk=part(p,.015,.32)}
  {@const whisk=part(p,.57,.99)}
  {@const blend=ease(whisk,.12,.87)}
  <g transform="translate(160 132)">
    {@render batterBowl(`rgb(${255-13*blend} ${246-39*blend} ${221-96*blend})`,ease(milk,.22,.71))}
    {#each eggs as q,i (q)}
      <g transform="translate({q[0]+4*blend*Math.sin(whisk*24+i)} {q[1]}) rotate({-5+i*10+32*blend}) scale({.78+.48*blend} {.84-.48*blend})" opacity={1-blend}>{@render eggContents()}</g>
    {/each}
    {#if whisk>0 && whisk<1}<path d="M-48 -2 q17 -8 34 -5 M12 7 q21 1 36 -4" stroke="#d7ac52" fill="none" opacity={Math.sin(whisk*Math.PI)} stroke-width="2"/>{/if}
  </g>
  {#if milk<1}{@render cupPour(milk,157,129,'#fff6df',.83,71)}{/if}
  {#each spices as spice,k (spice)}
    {@const at=.26+.11*k}
    {@const t=part(p,at,at+.18)}
    {#if t>0}<g opacity={ease(t,0,.10)*(1-.89*blend)}>{@render seasoning(t,spice,136+25*k,131,11)}</g>{/if}
  {/each}
  {@render beat(160,131,whisk)}
{/snippet}

{#snippet breadInBowl(swirl:number, moist:number, combine:number, poured=false)}
  {#each cubes as b (b.i)}
    {@const x=54*(b.x*Math.cos(swirl)-b.y*Math.sin(swirl))}
    {@const y=11*(b.x*Math.sin(swirl)+b.y*Math.cos(swirl))-8*(1-b.x*b.x-b.y*b.y)-2}
    {@const wet=poured?ease(moist,.03+.36*Math.abs(b.x+.25),.42+.45*Math.abs(b.x+.25)):moist}
    <g transform="translate({x*(1-.12*combine)} {y+1.5*wet-3*combine}) rotate({b.angle*.68+swirl*13}) scale({1-.26*combine})" opacity={1-combine}>{@render breadCube(b.i,wet)}</g>
  {/each}
{/snippet}

{#snippet moisten()}
  {@const t=part(p,.02,.95)}
  {@const tip=ease(t,.05,.22)-ease(t,.76,.88)}
  {@const empty=ease(t,.22,.73)}
  {@const leave=ease(t,.80,1)}
  {@const lipX=mix(133,177,ease(t,.29,.70))}
  <g transform="translate(160 132)">
    {@render bowl()}
    <ellipse cx={-19*(1-empty)} rx={58*empty} ry={12*empty} fill={custard} stroke="none" opacity={1-.80*ease(p,.74,.98)}/>
    {@render breadInBowl(0,ease(t,.25,.82),0,true)}
  </g>
  {@render stream(`M${lipX} 77 Q${lipX+4} 87 ${lipX+3} 129`,.20,.80,t,custard,5.6)}
  {#if leave<1}<g transform="translate({lipX-51*leave} {77-43*leave}) rotate({42*tip}) scale(.69) translate(-70 0)" opacity={1-leave}>
    {@render bowl()}
    {#if empty<1}<g transform="translate({59*empty} 0) scale({1-empty} {1-empty})"><ellipse rx="63" ry="13" fill={custard} stroke="none"/><path d="M-39 -4 q8 -3 16 -3" fill="none" stroke="#fff0b8" stroke-width="1.7"/></g>{/if}
  </g>{/if}
{/snippet}

{#snippet fillingInBowl(t:number, swirl:number, combine:number)}
  {#each filling as b (b.i)}
    {@const x=160+(1-.12*combine)*51*(b.x*Math.cos(swirl)-b.y*Math.sin(swirl))}
    {@const y=132+9*(b.x*Math.sin(swirl)+b.y*Math.cos(swirl))-9*(1-b.x*b.x-b.y*b.y)-2}
    <g transform="{feedPose(t,149,100,47,b.x,b.y,b.i/51,x,y)} rotate({b.angle+swirl*18}) scale({.72-.26*combine})" opacity={1-combine}>{@render fillingBit(b.kind,b.i,1)}</g>
  {/each}
{/snippet}

{#snippet foldHam()}
  {@const add=part(p,.017,.57)}
  {@const stir=part(p,.48,.965)}
  {@const swirl=2*Math.PI*ease(stir,.10,.9)}
  {@const down=ease(stir,0,.15)-ease(stir,.89,1)}
  <g transform="translate(160 132)">{@render bowl()}{@render breadInBowl(swirl,1,0)}</g>
  {#if add<1}<g opacity={1-ease(add,.81,1)} transform="{tipPose(Math.min(.81,add),149,100,47,97)} translate(-146 -120)"><g transform="translate(292 0) scale(-1 1)"><Skillet/></g></g>{/if}
  {@render fillingInBowl(add,swirl,0)}
  {#if down>0}<g opacity={Math.min(1,4*down)}><WoodenSpoon x={160+39*Math.cos(swirl)+14*(1-down)} y={132+9*Math.sin(swirl)-42*(1-down)} angle={27+17*Math.sin(swirl)}/></g>{/if}
{/snippet}

{#snippet flour(t:number,x:number,n:number,worked:number)}
  {@const dump=ease(t,.24,.68)}
  {@const out=ease(t,.75,1)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.11)-out} transform="translate({x+32*out} {78-22*out}) rotate({-39*(ease(t,.1,.38)-ease(t,.73,.92))}) translate(12 -3)">
    {@render spoon()}
    <g transform="scale({n*(1-dump)})"><path d="M-12 1 q0 -5 5 -7 q8 -6 15 -2 q9 5 1 9 q-10 4 -21 0Z" fill="#f7edda" stroke="#beae89" stroke-width="1.1"/></g>
  </g>{/if}
  {#each cubes as q (q.i)}
    {@const f=part(t,.22+.013*q.i,.43+.013*q.i)}
    {#if f>0 && f<1}<circle cx={x+q.x*(3+7*f)} cy={mix(78,123+3*q.y,f*f)} r={(1.1+q.i%3*.55)*Math.sqrt(n)} fill="#faf1dd" stroke="#cfbea0" stroke-width=".45"/>{/if}
  {/each}
  {#if dump>0 && worked<1}<g transform="translate({x} 125) scale({Math.sqrt(n)*dump*(1-worked)})"><path d="M-19 2 Q-19 -.5 -11 -3 Q-6 -8 -2 -7 Q3 -11 8 -6 Q14 -6 16 -2 Q25 2 15 4 Q-4 8 -19 2Z" fill="#f9efdd" stroke="#cabb9c" stroke-width="1"/></g>{/if}
{/snippet}

{#snippet makeDough()}
  {@const mix1=ease(p,.405,.62)}
  {@const mix2=ease(p,.73,.91)}
  {@const firm=.64*mix1+.36*mix2}
  {@const swirl=2*Math.PI*firm}
  {@const down=ease(p,.37,.45)-ease(p,.59,.65)+ease(p,.709,.755)-ease(p,.90,.96)}
  <g transform="translate(160 132)">{@render bowl()}{@render breadInBowl(swirl,1,firm)}</g>
  {@render fillingInBowl(1,swirl,firm)}
  {#if firm>0}<g transform="translate(160 132) scale({.82+.18*firm} {.77+.23*firm})" opacity={firm}>{@render dough(0)}</g>{/if}
  {#each flourScoops as s,i (s)}{@render flour(part(p,s.a,s.b),s.x,s.n,i===2?mix2:mix1)}{/each}
  {#if down>0}<g opacity={Math.min(1,4*down)}><WoodenSpoon x={160+41*Math.cos(swirl)} y={128+8*Math.sin(swirl)-41*(1-down)} angle={27+17*Math.sin(swirl)}/></g>{/if}
  {#if p>.84}<g opacity={ease(p,.84,.86)}>{@render seasoning(part(p,.845,.99),'pepper',177,125,18)}</g>{/if}
{/snippet}

{#snippet smoothRest()}
  {@const pass=ease(p,.10,.42)}
  {@const down=ease(p,.018,.095)-ease(p,.42,.52)}
  <g transform="translate(160 132)">{@render bowl()}{@render dough(pass)}</g>
  {#if down>0}<g opacity={Math.min(1,4*down)}><WoodenSpoon x={116+87*pass} y={127-12*Math.sin(pass*Math.PI)-36*(1-down)} angle={47-15*pass}/></g>{/if}
  {#if p>.48}<g opacity={ease(p,.48,.58)}>{@render clock(234,71,'≈30′',part(p,.54,.97))}</g>{/if}
{/snippet}

{#if step===6}{@render eggsAndMilk()}{:else if step===7}{@render moisten()}{:else if step===8}{@render foldHam()}{:else if step===9}{@render makeDough()}{:else if step===10}{@render smoothRest()}{/if}
