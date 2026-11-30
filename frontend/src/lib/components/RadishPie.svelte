<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './RadishPiePrep.svelte';
  import Pan from './RadishPiePan.svelte';
  import Bake from './RadishPieBake.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { butter, filling, pastry, pie, roastDish, tin } from './RadishPieFood.svelte';
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { beat, cupPour } from './PancakeBatter.svelte';
  import { spatula } from './ZucchiniFrying.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id = $props.id();
  const greasePath = [[-46,-22],[46,-22],[81,-10],[-81,-10],[-88,2],[88,2],[73,14],[-73,14],[-43,24],[43,24]];
  const greaseEnds = greasePath.slice(1);
  const eggColor = '#f0d998';
</script>

{#snippet greased(u: number)}
  <clipPath id="{id}-well"><ellipse rx="93" ry="31.5" /></clipPath>
  <g clip-path="url(#{id}-well)" opacity=".48">
    <g stroke="#f8e4ae" stroke-width="24" fill="none">
      {#each greaseEnds as pt,i (pt)}
        {@const f = part(u*(greasePath.length-1)-i)}
        {#if f>0}<path d="M{greasePath[i][0]} {greasePath[i][1]} L{mix(greasePath[i][0],pt[0],f)} {mix(greasePath[i][1],pt[1],f)}" />{/if}
      {/each}
    </g>
    <path d="M-67 -12 Q-42 -19 -15 -19 M21 12 Q50 12 69 5" fill="none" stroke="#fff4cc" stroke-width="1.8" opacity={ease(u,.83,.98)} />
  </g>
{/snippet}
{#snippet yolk()}
  <ellipse rx="11.5" ry="6.8" fill="#edac3d" stroke="#c9882f" stroke-width="1.3" />
  <path d="M-7 -2 q2 -3 5 -2" fill="none" stroke="#ffe49a" stroke-width="1.8" />
{/snippet}
{#snippet eggSurface(level: number)}
  {#if level>0}
    <g transform="scale({Math.sqrt(level)})"><ellipse rx="62.5" ry="12.4" fill={eggColor} stroke="#baa266" stroke-width="1.4" />
      <path d="M-51 -1 q9 -4 19 -4 M27 6 q12 0 18 -3" fill="none" stroke="#fff0c1" stroke-width="1.6" /></g>
  {/if}
{/snippet}

<g stroke="#463b31" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    <KitchenOven setting="175°C / 350°F" heat={ease(t,.04,.94)} />
  {:else if step===2 || step===3 || step===7 || step===10}
    <Prep {step} progress={t} />
  {:else if step===4}
    {@const sweep = ease(t,.15,.61)}
    <g transform="translate(160 126)">{@render roastDish(0,sweep)}</g>
    <g transform="translate({-55+110*sweep} 1)">{@render oilBottle(.31*t)}</g>
  {:else if step===5 || step===6 || step>=18 && step<=22}
    <Bake {step} progress={t} />
  {:else if step===8 || step===9}
    {@const rub = step===9?1:ease(t,.13,.86)}
    <g transform="translate(160 120)">
      {@render tin()}{@render greased(rub)}
      {#if step===8}
        {@const at = rub*(greasePath.length-1)}
        {@const i = Math.min(greasePath.length-2,Math.floor(at))}
        {@const x = mix(greasePath[i][0],greasePath[i+1][0],at-i)}
        {@const y = mix(greasePath[i][1],greasePath[i+1][1],at-i)-38*(1-ease(t,0,.13))}
        {@const leave = ease(t,.86,.98)}
        {#if rub<1}<g transform="translate({x} {y}) scale({.77*(1-rub)})">{@render butter()}</g>{/if}
        <g transform="translate({x+29*leave} {y-4*(1-rub)-49*leave})" opacity={1-leave}>{@render fork()}</g>
      {:else}
        {@render pastry(t)}
        {#if t>.63 && t<.99}
          {@const theta = (-91+288*part(t,.66,.92))*Math.PI/180}
          {@const retract = 1-ease(t,.63,.66)+ease(t,.92,.99)}
          <g transform="translate({(101+13*retract)*Math.cos(theta)+5} {36*Math.sin(theta)-24*retract}) scale(.46)" opacity={1-retract}>{@render spatula()}</g>
        {/if}
      {/if}
    </g>
  {:else if step>=11 && step<=14}
    <Pan {step} progress={t} />
  {:else if step===15}
    {@const third = ease(t,.075,.22)}
    {@const creamTime = part(t,.19,.53)}
    {@const cream = ease(creamTime,.25,.72)}
    {@const whisk = part(t,.46,.99)}
    {@const beaten = ease(whisk,.12,.87)}
    <g transform="translate(154 123) scale(1.19 1.07)">
      {@render bowl()}
      <ellipse rx={51+11*cream} ry={10+2.4*cream} fill="#f2e7cb" stroke="#c9ba99" stroke-width="1.4" />
      {#if cream>0}<path d="M-43 0 Q-49 -7 -28 -9 Q-13 -13 3 -8 Q18 -8 19 -2 Q27 4 15 7 Q-4 14 -14 9 Q-32 10 -43 4Z" fill="#fff9e6" stroke="none" opacity={cream*(1-beaten)} />{/if}
      <g opacity={1-beaten}>
        {#each [-27,5] as dx,i (dx)}<g transform="translate({dx+6*Math.sin(whisk*24)*beaten} {i===0?2:-4}) scale({1+.6*beaten} {1-.5*beaten})">{@render yolk()}</g>{/each}
      </g>
      <g opacity={beaten}>{@render eggSurface(1)}</g>
    </g>
    {#if third>0 && beaten<1}<g transform="translate({mix(212,188,third)} {mix(74,126,third*third)}) scale(1.08)" opacity={1-beaten}>{@render yolk()}</g>{/if}
    {#if t<.25}
      {@const tilt = ease(t,.025,.10)}
      {@const out = ease(t,.15,.25)}
      <g transform="translate({212+53*out} {76-46*out}) rotate({-27*tilt})" opacity={1-out}>
        {@render spoon()}{#if third===0}<g transform="translate(0 -3)">{@render yolk()}</g>{/if}
      </g>
    {/if}
    {#if t>=.19 && t<.53}{@render cupPour(creamTime,135,122,'#fff7e2',.76,59)}{/if}
    {@render beat(154,123,whisk)}
  {:else if step===16}
    {@const tilt = ease(t,.02,.22)-ease(t,.73,.88)}
    {@const head = part(t,.18,.27)}
    {@const tail = part(t,.69,.79)}
    {@const pour = ease(t,.265,.785)}
    {@const leave = ease(t,.81,.98)}
    <g transform="translate(160 119)">{@render tin()}{@render pastry(1)}{@render filling(pour,0,0,0,0)}</g>
    {#if head>tail}
      <path d="M161 67 Q166 86 160 119" stroke={eggColor} stroke-width="7" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />
    {/if}
    {#if leave<1}<g transform="translate({161-62*leave} {67-60*leave}) rotate({36*tilt}) scale(.65 .57) translate(-71 0)">
      {@render bowl()}{@render eggSurface(1-ease(t,.18,.71))}
    </g>{/if}
  {:else if step===17}
    <g transform="translate(160 119)">{@render pie(1,t,0,0,0)}</g>
  {/if}
</g>
