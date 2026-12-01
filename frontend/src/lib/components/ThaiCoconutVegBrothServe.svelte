<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot } from './LaksaKingPrawnNoodlesFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { broth, sides, liquid, portion, garnish } from './ThaiCoconutVegBrothFood.svelte';

  let { step, progress:p }: {step:number; progress:number} = $props();
  const place = $derived(step===11 ? ease(p,0,.14) : 1);
  const scoops = $derived(step===11 ? 2*part(p,.14,.90) : 2);
  const exit = $derived(step===11 ? ease(p,.90,.995) : 1);
  const scale = $derived(mix(1,.70,place));
  const panY = $derived(mix(110,66,place)-52*exit);
  const bowlY = 128;
  const greens = sites(15);
  const bowlX = (side:number) => 160+76*side;
  const served = (j:number) => ease(scoops-j,.68,.85);
</script>

{#snippet source()}
  {@const first = ease(scoops,.16,.28)}
  {@const last = ease(scoops,1.16,1.28)}
  {@const level = 1-(first+last)/2}
  <g transform="translate(160 {panY}) scale({scale}) translate(-160 -110)" opacity={1-exit}>
    <g opacity={1-place}>{@render burner(160,182,.5*(1-place))}</g>
    {@render pot('#897665')}
    {#if level>0}
      {@render liquid(160+18*(first-last),110+4*(1-level),77*Math.sqrt(level),19.4*Math.sqrt(level),broth,level)}
      <g opacity={.55*level}>{@render steam(123,89,p)}{@render steam(193,85,p+.3)}</g>
    {/if}
  </g>
{/snippet}

{#snippet ladle(side:number,j:number)}
  {@const t = part(scoops-j)}
  {@const dip = ease(t,.015,.16)}
  {@const gather = ease(t,.16,.28)}
  {@const traverse = ease(t,.28,.59)}
  {@const tip = ease(t,.59,.70)-ease(t,.84,.97)}
  {@const falling = part(t,.665,.85)}
  {@const retreat = ease(t,.86,.98)}
  {@const sx = 160+side*33*scale}
  {@const sy = panY+2*j*scale*ease(scoops,.16,.28)}
  {@const bx = bowlX(side)}
  {@const lx = mix(sx,bx-11,traverse)+16*retreat}
  {@const ly = mix(sy,bowlY-43,traverse)-10*Math.sin(Math.PI*traverse)-17*(1-dip)-31*retreat}
  {@const angle = 45*tip-20*(1-dip)}
  {@const rad = angle*Math.PI/180}
  {@const lipX = lx+14*Math.cos(rad)}
  {@const lipY = ly+14*Math.sin(rad)}
  {@const head = part(t,.62,.68)}
  {@const tail = part(t,.79,.85)}
  {#if t>0 && t<1}
    {#if head>tail}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+10} {bx} {bowlY}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={broth} stroke-width="6.4"/>{/if}
    <g transform="translate({lx} {ly}) rotate({angle}) scale(1.05) translate(11 1)" opacity={ease(t,0,.05)-ease(t,.94,1)}>
      <KitchenLadle full={gather-ease(t,.63,.82)} liquid={broth}/>
    </g>
  {/if}
  {@const carriedX = mix(sx,lx+10*tip,gather)}
  {@const carriedY = mix(sy,ly-2+6*tip,gather)}
  <g transform="translate({mix(carriedX,bx,falling)} {mix(carriedY,bowlY,falling*falling)}) rotate({angle*gather*(1-falling)}) scale({mix(mix(scale,.34,gather),1.53,falling)} {mix(mix(scale,.34,gather),1.07,falling)})">
    {@render portion(side)}
  </g>
{/snippet}

{#snippet scatter()}
  {@const cross = ease(p,.425,.56)}
  {@const away = ease(p,.93,1)}
  {@const lx = mix(bowlX(-1)+10,bowlX(1)+10,cross)+42*away}
  {@const ly = 73-16*Math.sin(Math.PI*cross)-48*away}
  {@const tilt = 35*(ease(p,.025,.13)-ease(p,.37,.45)+ease(p,.53,.63)-ease(p,.87,.96))}
  {@const rad = tilt*Math.PI/180}
  {#if away<1}<g transform="translate({lx} {ly}) rotate({tilt}) translate(-34 0) scale(.479)" opacity={1-away}>{@render bowl()}</g>{/if}
  {#each sides as side,j (side)}
    {@const t = part(p,.038+.504*j,.415+.504*j)}
    {#each greens as g (g.i)}
      {@const release = .24+.42*g.i/(greens.length-1)}
      {@const slide = ease(t,release-.17,release)}
      {@const fall = part(t,release,release+.265)}
      {@const dx = (-32+side*6+g.x*16)*(1-slide)}
      {@const dy = (side*1.5+g.y*4)*(1-slide)}
      {@const tx = bowlX(side)+side*48*g.x}
      {@const ty = bowlY-1+10*g.y}
      <g transform="translate({mix(lx+dx*Math.cos(rad)-dy*Math.sin(rad),tx,fall)} {mix(ly+dx*Math.sin(rad)+dy*Math.cos(rad),ty,fall*fall)}) rotate({g.angle*side+tilt*(1-fall)}) scale({mix(.62,1,fall)})">{@render garnish(g.i)}</g>
    {/each}
  {/each}
{/snippet}

{#if step===11 && exit<1}{@render source()}{/if}
{#each sides as side,j (side)}
  {@const fill = served(j)}
  <g transform="translate({bowlX(side)} {bowlY+16*(1-place)}) scale(.98)" opacity={ease(place,.22,.93)}>
    {@render bowl()}
    {#if fill>0}{@render liquid(0,1.4*(1-fill),63*Math.sqrt(fill),13.3*Math.sqrt(fill),broth,fill)}{/if}
  </g>
{/each}
{#each sides as side,j (side)}
  {@render ladle(side,j)}
  {#if served(j)>0}<g opacity={.44*served(j)}>{@render steam(bowlX(side),bowlY-18,p+.4*j)}</g>{/if}
{/each}
{#if step===12}{@render scatter()}{/if}
