<svelte:options namespace="svg" />
<script module lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { zest, lemonRind } from './ChickenQuinoaGreekSaladFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';

  export { citrusBowl, curls };
  const curls = sites(28);
  const peel = 'M-32 -2 Q-32 -5 -28 -6 Q-21 -19 -4 -20 Q15 -22 25 -11 Q28 -7 32 -6 Q38 -2 32 2 L27 4 Q17 17 1 18 Q-16 20 -25 9 Q-27 5 -31 5 Q-36 3 -32 -2Z';
</script>
<script lang="ts">
  let { step, progress: p }: {step:number; progress:number} = $props();
  const id = $props.id();
</script>

{#snippet citrusBowl(juice: number)}
  {@render bowl()}
  {#if juice > 0}
    <ellipse cy={5-5*juice} rx={61*Math.sqrt(juice)} ry={13*Math.sqrt(juice)} fill="#efdf95" stroke="#c6b56f" stroke-width="1" />
    <path d="M-48 -2q8 -3 15 -3 m44 12q11 0 17 -2" fill="none" opacity={juice} stroke="#fff0bb" stroke-width="1.7" />
  {/if}
{/snippet}

{#snippet grate()}
  {@const clock = 4*part(p,.12,.80)}
  {@const lap = Math.min(3,Math.floor(clock))}
  {@const f = clock-lap}
  {@const down = ease(f,.02,.57)}
  {@const travel = down-ease(f,.63,.95)}
  {@const approach = ease(p,.015,.12)}
  {@const exit = ease(p,.83,.97)}
  {@const rubbed = (lap+down)/4}
  <g transform="translate(160 149) scale(1.04 .84)">{@render citrusBowl(0)}</g>
  <g transform="translate({5+100*exit} {6-110*exit}) scale(.89)" opacity={1-exit}>
    <BoxGrater />
    <defs><pattern id="{id}-rasp" width="6.1" height="5.7" patternUnits="userSpaceOnUse" patternTransform="rotate(12)"><path d="M1 3q1 -3 3 -.8l.6 1.1" fill="#667a7c" stroke="none"/><path d="M.9 3.6q2 1.1 3.4 -.8" stroke="#eff2dd" fill="none" stroke-width=".9"/></pattern></defs>
    <path d="M155 47l51 4 -14 95 -62 -7Z" fill="#bac9c8" stroke="none"/><path d="M155 47l51 4 -14 95 -62 -7Z" fill="url(#{id}-rasp)" stroke="none"/>
  </g>
  {#each curls as c (c.i)}
    {@const at=Math.floor(c.i/7)+.13+.42*(c.i%7)/7}
    {@const drop=part((p-.12)*4/.68,at,at+.41)}
    {#if drop>0}<g transform="translate({mix(149-6*(c.i%3),160+28*c.x,drop)} {mix(132,149+5*c.y,drop*drop)}) rotate({c.angle+35*(1-drop)})">{@render zest(c.i)}</g>{/if}
  {/each}
  <g transform="translate({mix(mix(85,148,approach)-15*travel,70,exit)} {mix(mix(67,66,approach)+44*travel,126,exit)}) rotate({-17+13*travel+3*lap})">
    <path d={peel} fill="#f1c440" stroke="#ab8c39"/><path d={peel} fill="#f1e4ae" stroke="none" opacity={.88*rubbed}/>
    <path d="M-22 -8q6 -7 15 -8 m22 19 1 .3 m3 -4 1 -.3" fill="none" stroke="#fff0a5" stroke-width="2.3"/>
    <path d="M-19 -5q13 -9 30 -8 M-20 1q14 -9 33 -7 M-14 8q18 -10 30 -9" fill="none" stroke="#fff1c8" stroke-width="3.5" opacity={rubbed}/>
  </g>
{/snippet}

{#snippet squeeze()}
  {@const first=part(p,.02,.48)}
  {@const second=part(p,.48,.96)}
  {@const juice=.5*(ease(first,.48,.74)+ease(second,.48,.74))}
  <g transform="translate(160 149) scale(1.04 .84)">{@render citrusBowl(juice)}</g>
  {#each curls as c (c.i)}<g transform="translate({160+(28+22*juice)*c.x} {149+(5+4*juice)*c.y}) rotate({c.angle})">{@render zest(c.i)}</g>{/each}
  {#each [0,1] as i (i)}
    {@const f=i?second:first}
    {@const reach=ease(f,0,.2)}
    {@const x=mix(i?249:70,158,reach)}
    {@const y=mix(125,77,reach)-19*Math.sin(Math.PI*reach)}
    {@const leave=ease(f,.79,1)}
    {@const close=ease(f,.12,.43)-.85*ease(f,.57,.79)}
    {@render lemonSqueeze(f,x,y,149,1.08)}
    {#if f<1}<g transform="translate({x+64*leave} {y-62*leave}) rotate(14) scale({1.08*(1-.27*close)} {1.08*(1+.07*close)})">{@render lemonRind(1)}</g>{/if}
  {/each}
{/snippet}

{#if step===7}{@render grate()}{:else if step===8}{@render squeeze()}{/if}
