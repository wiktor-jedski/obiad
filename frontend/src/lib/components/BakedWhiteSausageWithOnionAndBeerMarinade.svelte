<svelte:options namespace="svg" />

<script lang="ts">
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { oilMeasure, sauceBowl } from './BakedWhiteSausageWithSauerkrautFood.svelte';

  let { progress:p }: {progress:number}=$props();
  const specks=sites(18);
  const additions=[{kind:'mustard',x:-23},{kind:'marjoram',x:6},{kind:'salt',x:-4},{kind:'cayenne',x:26}] as const;
  const measures=$derived(part(p,.012,.31)*3);
  const oil=$derived((ease(measures,.65,.82)+ease(measures,1.65,1.82)+ease(measures,2.65,2.82))/3);
  const add=$derived(part(p,.31,.73)*4);
  const stirred=$derived(ease(p,.75,.955));
  const angle=$derived(5*Math.PI*stirred);
</script>

{#snippet mustard()}
  <path d="M-12 1 Q-14 -3 -8 -5 Q-4 -5 -2 -10 Q0 -7 5 -7 Q11 -7 12 -2 Q14 3 6 5 Q-7 7 -12 1Z" fill="#ceaa42" stroke="#a28a3a" stroke-width="1.3" />
  <path d="M-8 0 q3 -3 8 -3" fill="none" stroke="#f4d576" stroke-width="1.8" />
{/snippet}

{#snippet speck(herb:boolean, i:number)}
  {#if herb}<path d="m-2.5 1 q0 -2.8 4.8 -2.4 q-.9 2.5 -4.8 2.4Z" fill={i%2?'#72804c':'#94a05b'} stroke="#68703e" stroke-width=".45" />
  {:else}<ellipse rx="1.7" ry="1.1" fill={i%2?'#ae4c2b':'#cc6032'} stroke="none" />{/if}
{/snippet}

<g transform="translate(160 120) scale(2.42 2.15)">{@render bowl()}</g>
{#if oil>0}<ellipse cx="160" cy="120" rx={57*Math.sqrt(oil)} ry={9*Math.sqrt(oil)} fill="#ddc16c" stroke="#c2a151" stroke-width="1" />{/if}
{#if measures<3}{@render oilMeasure(measures-Math.floor(measures),160,120)}{/if}

{#each additions as ingredient,i (ingredient.kind)}
  {@const t=part(add-i)}
  {@const tx=160+ingredient.x}
  {@const load=1-ease(t,.28,.59)}
  {@const tip=ease(t,.21,.51)-ease(t,.74,.92)}
  {@const reach=ease(t,0,.2)-ease(t,.75,.99)}
  {@const sy=69-17*(1-reach)}
  {@const fall=part(t,.29,.71)}
  {@const herb=ingredient.kind==='marjoram'}
  {#if t>0 && stirred<1}
    {#if ingredient.kind==='salt'}
      <g opacity={1-stirred}>{@render seasoning(t,'salt',tx,120,20)}</g>
    {:else}
      {#if t<1}
        <g transform="translate({tx} {sy}) rotate({-14+65*tip}) scale(.72)" opacity={reach}>
          {@render spoon()}
          {#if load>0}<g transform="scale({.55+.45*load} {load})">
            {#if ingredient.kind==='mustard'}{@render mustard()}
            {:else}
              {#each specks as s (s.i)}<g transform="translate({10*s.x} {4*s.y-1}) rotate({s.angle})">{@render speck(herb,s.i)}</g>{/each}
            {/if}
          </g>{/if}
        </g>
      {/if}
      {#if fall>0}
        {#if ingredient.kind==='mustard'}
          <g transform="translate({160+ingredient.x*Math.cos(angle)} {mix(69,120,fall*fall)+4*Math.sin(angle)}) scale({.72+.35*stirred} {.72+.13*Math.sin(fall*Math.PI)})" opacity={1-stirred}>{@render mustard()}</g>
        {:else}
          {#each specks as s (s.i)}
            {@const d=part(fall,s.i*.014,.66+s.i*.014)}
            {#if d>0}<g transform="translate({160+(ingredient.x+s.x*(4+9*d))*Math.cos(angle)+5*s.y*Math.sin(angle)} {mix(69,120+3.5*s.y,d*d)+ingredient.x*.16*Math.sin(angle)}) rotate({s.angle+65*d+angle*10})" opacity={1-stirred}>{@render speck(herb,s.i)}</g>{/if}
          {/each}
        {/if}
      {/if}
    {/if}
  {/if}
{/each}
{#if stirred>0}
  <g transform="translate(160 120) scale(2.42 2.15)" opacity={stirred}>{@render sauceBowl(1)}</g>
  <g opacity={stirred} fill="#b3562f" stroke="none">
    {#each specks as s (s.i)}<circle cx={160+48*(s.x*Math.cos(angle)-s.y*Math.sin(angle))} cy={120+7*(s.x*Math.sin(angle)+s.y*Math.cos(angle))} r=".95" />{/each}
  </g>
{/if}
{#if p>.725 && p<1}
  {@const contact=ease(p,.725,.75)-ease(p,.955,1)}
  <g transform="translate({160+40*Math.sin(angle)} {119-6*Math.cos(angle)-28*(1-contact)}) rotate({-9+14*Math.sin(angle)}) scale(.86)" opacity={Math.min(1,contact*4)}>{@render spoon()}</g>
{/if}
