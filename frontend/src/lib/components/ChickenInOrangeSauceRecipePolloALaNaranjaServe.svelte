<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { defs, gravy, legs, pan, quarter, ricePlatter, vegetables } from './ChickenInOrangeSauceRecipePolloALaNaranjaFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const wide = $derived(step===11?ease(p,.005,.18):1);
  const potX = $derived(mix(145,59,wide));
  const potY = $derived(mix(99,73,wide));
  const potSize = $derived(mix(1,.59,wide));
  const carry = $derived(4*part(p,.18,.98));
  const spoons = $derived(4*part(p,.015,.98));
  const herbs = $derived(4*part(p,.055,.82));
  const beauty = $derived(step===13?ease(p,.83,.99):0);
  const serving = legs.map(l => {
    const a = l.pa*Math.PI/180;
    return { x: l.px - 13.44*Math.cos(a) + 1.59*Math.sin(a), y: l.py - 13.44*Math.sin(a) - 1.59*Math.cos(a) };
  });
  const garnish = Array.from({length:28},(_,i)=>({i,leg:Math.floor(i/7),
    x:[-14,-9,0,9,16,-7,4][i%7], y:[-2,4,-5,2,-3,-7,6][i%7],
    bx:19*Math.cos(i*2.4)*Math.sqrt((i+.4)/28), by:4.7*Math.sin(i*2.4)*Math.sqrt((i+.4)/28)}));
</script>

{#snippet moveLeg(i: number)}
  {@const l = legs[i]}
  {@const f = carry-i}
  {@const lift = ease(f,.21,.76)}
  {@const grip = ease(f,.02,.22)-ease(f,.80,.99)}
  {@const x = mix(potX+potSize*(l.x-145),l.px,lift)}
  {@const y = mix(potY+potSize*(l.y-99),l.py,lift)-29*Math.sin(Math.PI*lift)}
  <g transform="translate({x} {y}) rotate({mix(l.a,l.pa,lift)-7*Math.sin(Math.PI*lift)}) scale({mix(potSize,1,lift)})">
    {#if f>0 && f<1}
      <g transform="translate({5+27*(1-grip)} {2-3*(1-grip)}) scale(.8)" opacity={ease(f,0,.09)-ease(f,.92,1)}>{@render spatula()}</g>
    {/if}
    {@render quarter(id,.93,1,1,1)}
  </g>
{/snippet}

{#snippet ladle()}
  {@const i = Math.min(3,Math.floor(spoons))}
  {@const f = spoons-i}
  {@const to = serving[i]}
  {@const dip = ease(f,.04,.16)}
  {@const arc = ease(f,.20,.53)}
  {@const back = ease(f,.82,1)}
  {@const travel = arc-back}
  {@const angle = 33*(ease(f,.53,.62)-ease(f,.72,.81))}
  {@const x = mix(62,to.x-8,travel)}
  {@const y = mix(mix(46,73,dip),to.y-32,arc)-24*Math.sin(Math.PI*arc)-((to.y-32)-46)*back-18*Math.sin(Math.PI*back)}
  {@const full = ease(f,.11,.21)-ease(f,.59,.74)}
  {@const head = part(f,.59,.64)}
  {@const tail = part(f,.71,.76)}
  {@const sx = x+10.1*Math.cos(angle*Math.PI/180)}
  {@const sy = y+10.1*Math.sin(angle*Math.PI/180)}
  {#if spoons<4}
    <g transform="translate({x} {y}) rotate({angle}) scale(.81) translate(11 1)" opacity={i===3?1-ease(f,.92,1):1}><KitchenLadle {full} liquid={gravy} /></g>
    {#if head>tail}<path d="M{sx} {sy} Q{to.x+2} {to.y-16} {to.x} {to.y}" fill="none" stroke={gravy} stroke-width="4.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/if}
{/snippet}

{#snippet garnishChicken()}
  {@const k = Math.min(3,Math.floor(herbs))}
  {@const f = herbs-k}
  {@const next = serving[Math.min(k+1,3)]}
  {@const travel = ease(f,.76,1)}
  {@const exit = ease(p,.79,.87)}
  {@const x = mix(serving[k].x,next.x,travel)-17+33*exit}
  {@const y = mix(serving[k].y,next.y,travel)-65-56*exit}
  {@const tilt = .91*ease(herbs,.02,.25)*(1-exit)}
  {#if exit<1}<g transform="translate({x} {y}) rotate({tilt*180/Math.PI}) scale(.4)" opacity={1-exit}>{@render bowl()}</g>{/if}
  {#each garnish as h (h.i)}
    {@const delay = .045*(h.i%7)}
    {@const slip = ease(herbs-h.leg,.04+delay,.21+delay)}
    {@const fall = part(herbs-h.leg,.21+delay,.46+delay)}
    {@const bx = mix(h.bx,27,slip)}
    {@const by = mix(h.by,0,slip)}
    {@const sx = x+bx*Math.cos(tilt)-by*Math.sin(tilt)}
    {@const sy = y+bx*Math.sin(tilt)+by*Math.cos(tilt)}
    <g transform="translate({mix(sx,serving[h.leg].x+h.x,fall)} {mix(sy,serving[h.leg].y+h.y,fall*fall)}) rotate({h.i*37+71*fall}) scale({mix(.49,.65,fall)})">{@render chopped()}</g>
  {/each}
{/snippet}

{@render defs(id)}
<g transform="translate({potX-180*beauty} {potY}) scale({potSize}) translate(-145 -99)">
  {@render pan(id,1,step===11?1:step===12?1-.075*spoons:.70,1,1)}
  {@render vegetables(1,0)}
  {#if step===11}
    {#each legs as l,i (l)}
      {#if carry<=i}<g transform="translate({l.x} {l.y}) rotate({l.a})">{@render quarter(id,.93,1,1,1)}</g>{/if}
    {/each}
  {/if}
</g>
<g transform="translate({mix(191,160,beauty)+245*(1-wide)} {mix(143,118,beauty)}) scale({1+.28*beauty}) translate(-191 -143)">
  {@render ricePlatter()}
  {#if step>=12}
    {#each legs as l,i (l)}
      {@const run = step===12?ease(spoons-i,.67,.91):1}
      {#if run>0}
        <g transform="translate({l.px-12} {l.py+1}) rotate({l.pa}) scale({Math.sqrt(run)})">
          <path d="M-34 2 Q-32 -6 -20 -6 Q-9 -12 7 -8 Q22 -9 29 -3 Q39 -3 40 4 Q37 11 22 9 Q14 14 0 11 Q-12 16 -24 10 Q-36 11 -34 2Z" fill="#d79a4d" stroke="#c18743" stroke-width="1" />
          <path d="M-24 8 q6 2 12 1 M11 9 q7 1 11 -1" stroke="#f1c57b" fill="none" stroke-width="1.3" />
        </g>
      {/if}
    {/each}
    {#each legs as l,i (l)}
      {@const glaze = step===12?ease(spoons-i,.638,.81):1}
      <g transform="translate({l.px} {l.py}) rotate({l.pa})">{@render quarter(id,.93,1,1,1,glaze)}</g>
    {/each}
    {#if step===12}{@render ladle()}{:else}{@render garnishChicken()}{/if}
  {/if}
</g>
{#if step===11}
  {#each legs as l,i (l)}{#if carry>i}{@render moveLeg(i)}{/if}{/each}
{/if}
