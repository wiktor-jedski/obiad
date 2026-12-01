<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { crushed, enamelFoil } from './BeefBourguignonFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { scores, shoulder, rubPaste } from './SpanishStyleSlowCookedLambShoulderBeansFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(15);
  const spices=[{x:90,tx:134,color:'#bc4930'},{x:158,tx:158,color:'#77774d'},{x:221,tx:182,color:'#f9edce'}];
</script>

{#snippet rawBoard()}
  <g class="raw-board">{@render board()}</g>
{/snippet}

{#if step===4}
  {@const stir=part(p,.55,.95)}
  {@const spread=ease(stir,.10,.9)}
  {@const orbit=stir*4*Math.PI}
  <g transform="translate(162 128)">{@render bowl()}</g>
  <g transform="translate(162 128)">
    <ellipse rx={51*ease(p,.34,.55)} ry={11.5*ease(p,.34,.55)} fill="#d5b456" stroke="none"/>
    <g opacity={1-spread} transform="translate({9*Math.sin(orbit)} -2) scale(.91 .70)">{@render crushed()}</g>
    {#if spread>0}<g opacity={spread}>{@render rubPaste()}</g>{/if}
  </g>
  {#each spices as s,i (s.x)}
    {@const tip=part(p,.035+.095*i,.24+.095*i)}
    {#if tip<1}<g transform="translate({mix(s.x,s.tx,ease(tip,.04,.45))} {71-5*ease(tip,.04,.45)-28*ease(tip,.76,1)}) rotate({25*ease(tip,.18,.45)}) scale(.76)" opacity={1-ease(tip,.75,1)}>{@render spoon()}</g>{/if}
    {#each grains as g (g.i)}
      {@const fall=part(tip,.28+.012*g.i,.65+.010*g.i)}
      {@const x=mix(mix(s.x,s.tx,ease(tip,.04,.45))+.76*g.x*10,s.tx+g.x*13+11*Math.sin(orbit)*spread,fall)}
      {@const y=mix(68-5*ease(tip,.04,.45)+g.y*3,127+g.y*6+3*Math.sin(orbit),fall*fall)}
      <g transform="translate({x} {y}) rotate({g.angle})" opacity={1-spread}>{#if i===1}<path d="M-2.6 .8l5 -1.6" stroke={s.color} stroke-width="1.7"/>{:else}<ellipse rx={i===0?2.8:1.55} ry={i===0?1.9:1.3} fill={s.color} stroke={i===0?'#ab452a':'#baa892'} stroke-width=".45"/>{/if}</g>
    {/each}
  {/each}
  {#if p>=.27 && p<.58}<g transform="translate(14 8)" opacity={ease(p,.27,.31)}>{@render oilBottle(.31*part(p,.29,.58))}</g>{/if}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.1)-ease(stir,.88,1)}><WoodenSpoon x={162+33*Math.sin(orbit)} y={128+7*Math.cos(orbit)-24*(1-ease(stir,0,.12))-22*ease(stir,.88,1)} angle={22+18*Math.sin(orbit)}/></g>{/if}
{:else if step===5}
  {@const strokes=part(p,.045,.93)*scores.length}
  {@const k=Math.min(scores.length-1,Math.floor(strokes))}
  {@const f=strokes-k}
  {@const l=part(f,.20,.63)}
  {@const hop=ease(f,.69,1)}
  {@const next=scores[Math.min(k+1,scores.length-1)]}
  {@render rawBoard()}
  <g transform="translate(144 122) scale(1.34)">{@render shoulder(id,k+l,0)}
    {#if p<.97}<g opacity={1-ease(p,.91,.97)}><ChefKnife transform="translate({mix(scores[k][0]+13*l,next[0],hop)} {mix(scores[k][1]+10*l,next[1],hop)-13*(1-ease(f,0,.20)+ease(f,.63,.77))}) rotate(-39) scale(.57) translate(48 22)"/></g>{/if}
  </g>
{:else if step===6}
  {@const work=part(p,.19,.91)}
  {@const t=work*3}
  {@const row=Math.min(2,Math.floor(t))}
  {@const f=t-row}
  {@const span=ease(f,0,.87)}
  {@const at=ease(p,.085,.19)}
  {@const off=ease(p,.91,.99)}
  {@render rawBoard()}
  <g transform="translate(67 60) scale(.53 .51)">{@render bowl()}{@render rubPaste()}</g>
  <g transform="translate(144 127) scale(1.29)">{@render shoulder(id,scores.length,work)}</g>
  <g transform="translate({mix(67,144+1.29*(row%2?66-132*span:-66+132*span),at)+18*off} {mix(59-15*(1-ease(p,.015,.075)),127+1.29*(-28+row*25+25*ease(f,.87,1)*Number(row<2)),at)-25*Math.sin(at*Math.PI)-42*off-4}) rotate({15-26*(row%2)})" opacity={1-off}>
    {@render brushHead()}<path d="M-11 0l18 1 -.4 4 -3 1 -3 -1 -4 1 -7 -2Z" fill="#b54b2b" stroke="none" opacity={ease(p,.06,.085)}/>
  </g>
{:else if step===7}
  {@const cover=ease(p,.05,.35)}
  {@const slide=ease(p,.40,.81)}
  {@render fridge()}
  <g transform="translate({mix(83,215,slide)} {mix(135,128,slide)-8*Math.sin(slide*Math.PI)}) scale({mix(.86,.55,slide)})">
    <g transform="scale(.70 .59) translate(-158 -113)">{@render tray()}</g>
    <g transform="translate(-5 -14) scale(.89)">{@render shoulder(id,scores.length,1)}</g>
    {#if cover>0}<g transform="translate({-22*(1-cover)} {-18-56*(1-cover)}) scale(.79 1.18)" opacity={ease(cover,0,.18)}>{@render enamelFoil()}</g>{/if}
  </g>
  {#if slide>.4}<g opacity={ease(slide,.4,1)}>{@render clock(85,62,'≤24 h',ease(p,.64,.98))}</g>{/if}
{/if}

<style>
  .raw-board :global([fill='#dfb889']) { fill: #dfa198 }
  .raw-board :global([fill='#a6774e']) { fill: #a16360 }
  .raw-board :global([stroke='#be946b']) { stroke: #bd827d }
</style>
