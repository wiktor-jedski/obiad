<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { dish } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { bread, mixture, meatball, portions, scatter } from './MeatballsInTomatoSauceWithMozzarellaFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id=$props.id();
  const drips=[-11,6,14,-5,9,-14,2,12,-7,4];
</script>

{#if step===1 || step===2}
  {@const lift=step===2?ease(p,.12,.43):0}
  {@const dip=step===1?ease(p,.13,.60):1}
  {@const wet=step===2?1:ease(p,.53,.93)}
  {@const grip=step===2?ease(p,.43,.69):0}
  {@const ry=61+66*dip-57*lift}
  {@const jaw=step===1?1-ease(p,.07,.17)+ease(p,.62,.77):1-ease(p,.02,.15)}
  {@const toolLift=step===1?ease(p,.67,.91):1-ease(p,.01,.14)}
  <g transform="translate(152 129) scale(1.34 1.05)">{@render bowl()}
    <ellipse rx="63" ry="13.6" fill="#a0ccd1" stroke="#75a4ad" />
    <path d="M-53 0 q8 -6 21 -7 m58 0 16 4" fill="none" stroke="#e7f6eb" stroke-width="2" />
  </g>
  <g transform="translate(150 {ry}) rotate({-8+8*dip-6*lift}) scale({.94+.08*wet-.33*grip} {.93-.16*wet-.11*grip})">{@render bread(wet)}</g>
  <clipPath id="{id}-water"><rect x="67" y="129" width="170" height="18" /></clipPath>
  <ellipse cx="152" cy="129" rx="84" ry="14" fill="#9cc9d0" fill-opacity=".87" stroke="none" clip-path="url(#{id}-water)" />
  {#if dip>.7 && lift<.55}<path d="M104 128 q-1 6 16 8 m64 -1 q13 -2 14 -6" fill="none" stroke="#eaf6ed" stroke-width={1.6+Math.sin(dip*3)*.65} />{/if}
  {#if step===2}
    {#each drips as dx,i (`${dx}:${i}`)}
      {@const f=part(p,.28+i*.047,.49+i*.047)}
      {#if f>0 && f<1}<path d="M0 -4 Q4 1 2.4 3 Q0 5 -2 3 Q-4 .8 0 -4Z" transform="translate({150+dx} {mix(ry+12,129,f*f)}) scale({.72-.16*f})" fill="#8bbdc5" stroke="#719fa5" stroke-width="1" />{/if}
    {/each}
  {/if}
  <g transform="translate({151+40*toolLift} {ry-3-60*toolLift}) rotate(32) scale({1.67-.34*grip})" opacity={1-toolLift}>{@render tongs(.6+.4*jaw-.52*grip)}</g>
{:else if step===3}
  {@const rollFall=ease(p,.035,.23)}
  {@const egg=part(p,.15,.43)}
  {@const yolk=ease(egg,.26,.68)}
  {@const blended=ease(p,.61,.94)}
  {@const stirring=part(p,.52,.985)}
  {@const turn=stirring*Math.PI*4.5}
  {@const reach=ease(stirring,0,.14)-ease(stirring,.88,1)}
  <g transform="translate(156 128) scale(1.4 1.07)">{@render bowl()}</g>
  <g transform="translate(156 121) scale(1.25 .99)">{@render mixture(blended,turn)}</g>
  {#if blended<1}
    <g transform="translate({113+25*rollFall+11*blended} {mix(62,117,rollFall)}) scale({.62-.32*blended} {.48-.2*blended})" opacity={1-blended}>{@render bread(1)}</g>
    {#if yolk>0}<g transform="translate({179+3*yolk-10*blended} {mix(58,124,yolk)}) scale({.86-.31*blended} {.82-.37*blended})" opacity={1-blended}>{@render eggContents()}</g>{/if}
    <g opacity={1-blended}>
      {#each [0,1,2] as kind (kind)}
        {@const start=.25+.085*kind}
        {#if p>=start}{@render scatter(part(p,start,start+.18),kind,120+29*kind,121,15)}{/if}
      {/each}
    </g>
  {/if}
  {#if egg<1}{@render shells(egg)}{/if}
  {#if reach>0}<g opacity={Math.min(1,3*reach)}><WoodenSpoon x={155+39*Math.cos(turn)} y={122+9*Math.sin(turn)-44*(1-reach)} angle={28+11*Math.cos(turn)} /></g>{/if}
{:else if step===4}
  {@const clock=portions.length*part(p,.035,.94)}
  {@const index=Math.min(portions.length-1,Math.floor(clock))}
  {@const f=clock-index}
  {@const rounded=ease(f,.16,.47)}
  {@const move=ease(f,.41,.76)}
  {@const retreat=ease(f,.78,1)}
  {@const x=mix(81,portions[index][0],move)}
  {@const y=mix(74,portions[index][1]+20,move)-15*rounded*(1-move)-25*Math.sin(move*Math.PI)}
  <g transform="translate(69 80) scale(.79 .76)">{@render bowl()}
    {#if clock<portions.length-.15}
      <g transform="translate(0 {-2+6*clock/portions.length}) scale({Math.sqrt(Math.max(0,1-(index+ease(f,.12,.42))/portions.length))})">{@render mixture(1)}</g>
    {/if}
  </g>
  <g transform="translate(0 20)">{@render dish()}</g>
  {#each portions as pos,i (pos)}
    {#if i<index}<g transform="translate({pos[0]} {pos[1]+20}) rotate({(i%3-1)*9})">{@render meatball(1)}</g>{/if}
  {/each}
  <!-- Two spoons press a ragged scoop round, carry it, then separate to release it. -->
  {#if p<.975}
    <g transform="translate({mix(x,81,retreat)} {mix(y+4,72,retreat)-33*Math.sin(retreat*Math.PI)}) scale(-.84 .85) rotate({-20+14*rounded})" opacity={1-ease(p,.94,.975)}>{@render spoon()}</g>
  {/if}
  {#if f>.10 || index===portions.length-1 && f===1}
    <g transform="translate({x} {y}) rotate({mix(-18,(index%3-1)*9,move)}) scale({.75+.25*move})">{@render meatball(rounded)}</g>
  {/if}
  {#if p<.975}
    {@const open=1-rounded+retreat}
    <g transform="translate({mix(x+8,87,retreat)+6*open} {mix(y+1,74,retreat)-19*open-30*Math.sin(retreat*Math.PI)}) rotate({-7+22*rounded}) scale(.83)" opacity={1-ease(p,.94,.975)}>{@render spoon()}</g>
  {/if}
{/if}
