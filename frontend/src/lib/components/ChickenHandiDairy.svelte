<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { yogurt } from './ShawarmaFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const lumps=sites(10);
  const creamy=$derived(step===15);
  const t=$derived(creamy?part(p,.035,.56):part(p,.29,.69));
  const fold=$derived(creamy?ease(p,.50,.92):ease(p,.63,.94));
</script>

{#if step===12}
  {@const beat=part(p,.14,.83)}
  {@const smooth=ease(p,.15,.82)}
  {@const lift=1-ease(p,.025,.14)+ease(p,.84,.97)}
  <g transform="translate(153 115) scale(1.38)">
    {@render bowl()}{@render yogurt(0)}
    {#each lumps as s (s.i)}
      {@const turn=.8*Math.sin(beat*Math.PI*8)}
      <g transform="translate({49*(s.x*Math.cos(turn)-s.y*Math.sin(turn))} {10*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}) scale({1-.6*smooth} {1-.86*smooth})" opacity={1-smooth}>
        <path d="M-7 1q-2 -3 2 -4q1 -3 4 -3q5 -1 6 3q5 1 4 3q-4 4 -11 1Z" fill="#fff8e4" stroke="#d5c7aa" stroke-width="1.15"/>
      </g>
    {/each}
    {#if beat>0}<g opacity={Math.sin(beat*Math.PI)} transform="translate({11*Math.sin(beat*8*Math.PI)} 0)" fill="none" stroke="#d9cfb8" stroke-width="1.55"><path d="M-29 -2q9 -7 33 -5q24 1 19 6q-5 5 -33 5q-17 -.5 -11 -4q8 -3 19 -1"/></g>{/if}
  </g>
  {#if p<.975}<g class="whisk" transform="translate({153+39*Math.sin(beat*8*Math.PI)+26*lift} {114+5*Math.sin(beat*16*Math.PI)-30*lift}) rotate({27+17*Math.sin(beat*8*Math.PI)}) scale(.98)" opacity={1-ease(p,.90,.975)}><BalloonWhisk/></g>{/if}
{:else if step===13 || step===15}
  {@const arrive=creamy?1:ease(p,.255,.305)}
  {@const leave=ease(t,.83,1)}
  {@const entered=ease(t,.26,.79)}
  {@const at=creamy?124:160}
  {#if arrive>0 && leave<1}
    <g transform="translate({(creamy?1:-1)*60*(1-arrive)+35*leave} {-42*(1-arrive)-36*leave})" opacity={arrive*(1-leave)}>
      {#if creamy}{@render cupPour(t,143,61,at,119,'#fff0c8',.79,.88)}
      {:else}
        {@const tip=-60*(ease(t,.045,.24)-ease(t,.79,.92))}
        <g transform="translate(174 65) rotate({tip}) scale(.57) translate(70 0)">{@render bowl()}
          {#if entered<1}<g transform="translate({-58*entered} 0) scale({1-entered})">{@render yogurt(0)}</g>{/if}
        </g>
        {@const head=ease(t,.21,.27)}
        {@const tail=ease(t,.72,.81)}
        {#if head>tail}<path d="M174 65Q175 77 165 94Q159 104 160 119" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#fff8e4" stroke-width={7.8*(1-.40*tail)}/>{/if}
      {/if}
    </g>
  {/if}
  {#if entered>0 && fold<1}
    <g transform="translate({mix(at,146,fold)} 119) scale({Math.sqrt(entered)})" opacity={1-fold}>
      <path d="M-18 1q-6 -4 3 -6q9 -3 19 -.5q14 -.5 15 3q4 4 -10 6q-15 2 -27 -2Z" fill={creamy?'#fff0c8':'#fff8e4'} stroke="none" transform="scale({1+1.3*fold} {1-.6*fold})"/>
      <g opacity={ease(fold,0,.22)} fill="none" stroke={creamy?'#ffebc1':'#fff7e2'} stroke-width={3.5-2*fold}><path d="M-46 6Q-63 -1 -26 -7Q9 -12 35 -6Q59 -.5 36 4Q13 10 -11 5Q-22 2 -8 0" transform="scale({.55+fold} 1)"/></g>
    </g>
  {/if}
{/if}

<style>
  .whisk :global(path[fill='none']) { stroke:#899c9e }
</style>
