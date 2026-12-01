<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { spoon } from './StuffedPepperFood.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { boardXs, lid, shell, whole, pulp, juice } from './StuffedLambTomatoesFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id(), sugar=sites(8), k=.73, y=106;
  const clock=$derived(4*part(p,.035,.965));
  const i=$derived(Math.min(3,Math.floor(clock)));
  const f=$derived(clock-i);
  const x=$derived(boardXs[i]);
  const savedX=(j:number)=>boardXs[j]+5;
  const pulpX=(j:number)=>139+14*j;
  const pulpY=(j:number)=>48+(j%2)*3;
  const lift=$derived(ease(f,.50,.84));
  const leg=$derived(ease(f,.36,.78));
  const back=$derived(ease(f,.81,1));
  const into=$derived(ease(f,.06,.25));
</script>

{@render board()}
{#if step===3}
  <g transform="translate(160 51) scale(.63 .56)">{@render bowl()}</g>
  {@const collected=(i+ease(f,.75,.86))/4}
  {#if collected>0}{@render juice(157,50,38*Math.sqrt(collected),5*Math.sqrt(collected))}{/if}
  {#each boardXs as bx,j (bx)}
    {@const deposited=ease(clock-j,.75,.86)}
    {#if deposited>0}
      <g transform="translate({pulpX(j)} {pulpY(j)}) scale({.37*deposited} {.49*deposited})">{@render pulp()}</g>
    {/if}
  {/each}
{/if}
{#each boardXs as bx,j (bx)}
  {@const t=part(clock-j)}
  {#if step===2}
    {@const cut=ease(t,.06,.5)}
    {@const edge=mix(38,-38,cut)}
    {@const move=ease(t,.51,.84)}
    <g transform="translate({bx} {y}) scale({k})">
      {#if cut<1}
        <clipPath id="{id}-whole-{j}"><rect x="-43" y="-35" width={43+edge} height="85"/></clipPath>
        <g clip-path="url(#{id}-whole-{j})">{@render whole()}</g>
      {/if}
      {#if cut>0}
        <clipPath id="{id}-cut-{j}"><rect x={edge} y="-35" width={43-edge} height="85"/></clipPath>
        <g clip-path="url(#{id}-cut-{j})">{@render shell(1)}{#if move===0}{@render lid()}{/if}</g>
      {/if}
    </g>
    {#if move>0}<g transform="translate({mix(bx,savedX(j),move)} {mix(y,158,move)-23*Math.sin(Math.PI*move)}) scale({k})">{@render lid()}</g>{/if}
  {:else}
    {@const hollow=step===3 ? ease(t,.23,.38) : 1}
    <g transform="translate({bx} {y}) scale({k})">{@render shell(1-hollow,0,0,0,step===5?ease(t,.25,.72):0)}</g>
    <g transform="translate({savedX(j)} 158) scale({k})">{@render lid()}</g>
  {/if}
{/each}

{#if step===2}
  {@const edge=mix(38,-38,ease(f,.06,.5))*k}
  {@const advance=ease(f,.84,1)}
  {@const nextX=boardXs[Math.min(3,i+1)]+38*k}
  {@const knifeX=mix(x+edge+5*lift,nextX,advance)}
  {@const knifeY=mix(y+52*lift-23*Math.sin(Math.PI*lift),y-13,advance)-13*(1-ease(f,0,.06))}
  <g opacity={1-ease(p,.94,.985)}><ChefKnife transform="translate({knifeX} {knifeY}) rotate({-16-54*part(knifeX,219,282)}) scale(.55) translate(48 22)"/></g>
{:else if step===3}
  {@const scoop=ease(f,.22,.38)-ease(f,.75,.86)}
  {@const sx=mix(mix(x-4,x+2,into),pulpX(i),leg)}
  {@const sy=mix(y-19+20*into,pulpY(i)-2,leg)-35*Math.sin(leg*Math.PI)}
  <g transform="translate({mix(sx,boardXs[Math.min(3,i+1)]-4,back)} {mix(sy,y-19,back)-14*Math.sin(Math.PI*back)}) rotate({-17+24*into+32*ease(f,.72,.82)-34*back}) scale(.57)" opacity={1-ease(p,.944,.986)}>
    {@render spoon()}
    {#if scoop>0}<g transform="translate(0 -1) scale({.62*scoop} {.77*scoop})">{@render pulp()}</g>{/if}
  </g>
{:else if step===5}
  {@const move=ease(f,.73,1)}
  {@const sx=mix(x,boardXs[Math.min(3,i+1)],move)}
  <g transform="translate({sx} {y-34-4*Math.sin(move*Math.PI)}) rotate({-8+27*(ease(f,.06,.29)-ease(f,.61,.8))}) scale(.46)" opacity={1-ease(p,.944,.986)}>
    {@render spoon()}
    {#if clock<3.7}<ellipse rx={8*Math.sqrt(1-clock/4)} ry="3.4" fill="#fff1dc" stroke="#c9ad8b" stroke-width="1"/>{/if}
  </g>
  {#each sugar as s (s.i)}
    {@const fall=part(f,.10+.035*s.i,.36+.044*s.i)}
    {#if fall>0 && fall<1}<path d="M{x+mix(2*s.x,15*s.x,fall)} {y-34+34*fall*fall+3*s.y*fall} l1 -.4" fill="none" stroke="#fff2cd" stroke-width="1.7"/>{/if}
  {/each}
{/if}
