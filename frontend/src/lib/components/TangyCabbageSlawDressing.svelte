<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { citrusBowl, curls } from './SalmonPrawnRisottoLemon.svelte';
  import { zest } from './ChickenQuinoaGreekSaladFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { shaker } from './KatsuCoating.svelte';
  export { dressingSurface };
  const grains = sites(25);
  const seeds = sites(21);
</script>
<script lang="ts">
  let { step, progress: p }: {step:number; progress:number} = $props();
  const mayo = $derived(part(p,.01,.23));
  const vinegar = $derived(part(p,.21,.36));
  const mustard = $derived(part(p,.355,.49));
  const celerySalt = $derived(part(p,.48,.60));
  const whisk = $derived(part(p,.595,.98));
  const blend = $derived(ease(whisk,.12,.87));
</script>

{#snippet dressingSurface(amount:number, seasoned=false)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)})">
      <ellipse rx="63" ry="13.2" fill="#f1e2bb" stroke="#c6b18a" stroke-width="1.2" />
      <path d="M-48 -2q8 -5 22 -5m42 14q15 0 25 -3" fill="none" stroke="#fffae5" stroke-width="2" />
      {#each seeds as s (s.i)}<ellipse cx={56*s.x} cy={s.y*10} rx={s.i%3===0?1.4:1} ry=".82" fill={s.i%3===0?'#946c3e':'#c9994e'} stroke="none" />{/each}
      {#if seasoned}{#each grains as s (s.i)}<circle cx={-50*s.x} cy={s.y*10} r={s.i%2?.85:1} fill={s.i%2?'#635444':'#fff9e4'} stroke="none" />{/each}{/if}
    </g>
  {/if}
{/snippet}
{#snippet dollop(mustardy:boolean)}
  <path d="M-17 1q-2 -4 5 -6q9 -1 12 -9q1 -2 2 3q1 4 9 5q8 2 6 7q-2 5 -13 6q-18 2 -21 -6Z" fill={mustardy?'#bd914b':'#fff2cd'} stroke={mustardy?'#94733e':'#cbbb92'} stroke-width="1.3" />
  <path d="M-12 -.4q3 -3 8 -3q4 0 6 -4m2 9 5 -1" stroke={mustardy?'#e1ba70':'#fffdf1'} stroke-width="1.45" />
  {#if mustardy}{#each seeds as s (s.i)}<circle cx={s.x*13} cy={s.y*4-1} r={s.i%4===0?1.4:1} fill={s.i%2?'#755637':'#e0ad58'} stroke="none" />{/each}{/if}
{/snippet}
{#snippet tablespoons(t:number, mustardy:boolean)}
  {#each [0,1] as i (i)}
    {@const f=part(t,.09*i,.91+.09*i)}
    {@const x=(mustardy?151:139)+36*i}
    {@const y=82-5*i}
    {@const tip=ease(f,.07,.29)}
    {@const empty=ease(f,.29,.64)}
    {@const away=ease(f,.72,1)}
    {#if !mustardy && f>0}
      {@const landed=ease(f,.43,.76)}
      {@const head=part(f,.29,.44)}
      {@const tail=part(f,.63,.77)}
      {#if landed>0}<ellipse cx={x-4} cy="148" rx={14*landed} ry={3.5*landed} fill="#d4a24e" stroke="none"/>{/if}
      {#if head>tail}<path d="M{x} {y} q-5 17 -4 {148-y}" fill="none" stroke="#ce9e50" stroke-width="3.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    {/if}
    {#if f>0 && f<1}
      <g transform="translate({x+19*(1-tip)+30*away} {y-17*(1-tip)-5*away}) rotate({-32*tip}) scale(.83) translate(12 0)" opacity={ease(f,0,.08)*(1-away)}>
        {@render spoon()}
        {#if mustardy ? f<.29 : empty<1}
          <g transform="translate({-8*empty} 0) scale({1-empty})">
            {#if mustardy}<g transform="scale(.67 .61)">{@render dollop(true)}</g>
            {:else}<ellipse rx="12.3" ry="5.6" transform="rotate(-21)" fill="#ce9e50" stroke="none"/>{/if}
          </g>
        {/if}
      </g>
    {/if}
    {#if mustardy && f>=.29}
      <g transform="translate({mix(x+8.45,x-4,empty)} {mix(y-5.28,146+i*3,empty*empty)}) rotate({-32*(1-empty)}) scale({mix(.56,.67,empty)} {mix(.51,.61,empty)})">{@render dollop(true)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet season(t:number, pepper:boolean)}
  {@const x=pepper?181:138}
  {#if t>0 && t<1}<g opacity={ease(t,0,.1)-ease(t,.85,1)}>{@render shaker(x,pepper,t)}</g>{/if}
  {#each grains as s (s.i)}
    {@const at=.11+.57*s.i/(grains.length-1)}
    {@const fall=part(t,at,at+.24)}
    {#if fall>0}<path d={pepper?'m-1.1 .1 .4 -1.1 1.4 -.15 .6 1.3 -.8 .85Z':'m-1.25 .1 .8 -1.1 1.45 .1 .4 1.3 -1.3 .8Z'} transform="translate({mix(x+5*Math.sin(at*7*Math.PI),x+27*s.x,fall)} {mix(64,148+8*s.y,fall*fall)})" fill={pepper?'#554437':'#fffbea'} stroke={pepper?'#594638':'#bcb195'} stroke-width=".45" />{/if}
  {/each}
{/snippet}

{#if step===3}
  {@const mayoLanded=ease(mayo,.35,.74)}
  {@const saltTip=ease(celerySalt,.10,.35)}
  <g transform="translate(160 149) scale(1.04 .84)">{@render citrusBowl(1)}</g>
  <g opacity={1-blend}>
    {#each curls as c (c.i)}<g transform="translate({160+50*c.x} {149+9*c.y}) rotate({c.angle})">{@render zest(c.i)}</g>{/each}
    {#if mayoLanded>0}<g transform="translate(143 146) scale({2*mayoLanded} {1.38*mayoLanded})">{@render dollop(false)}</g>{/if}
    {@render tablespoons(vinegar,false)}
    {@render tablespoons(mustard,true)}
    {#each grains as s (s.i)}
      {@const fall=part(celerySalt,.27+.012*s.i,.58+.012*s.i)}
      {#if fall>0}<circle cx={mix(158+4*s.x,166+14*s.x,fall)} cy={mix(77+s.y,147+3*s.y,fall*fall)} r="1.1" fill={s.i%3?'#ac9b70':'#7b7856'} stroke="none"/>{/if}
    {/each}
  </g>
  {#if blend>0}<g transform="translate(160 149) scale(1.04 .84)" opacity={blend}>{@render dressingSurface(1)}</g>{/if}
  {#if mayo<1}
    {@const tip=ease(mayo,.02,.22)-ease(mayo,.75,.93)}
    {@const away=ease(mayo,.78,1)}
    {@const head=part(mayo,.19,.36)}
    {@const tail=part(mayo,.63,.77)}
    <g transform="translate({142+30*away} {74-59*away}) rotate({-73*tip}) scale(.97) translate(27 25)" opacity={1-away}>{@render measuringCup(1-ease(mayo,.19,.72),'#fff0ca')}</g>
    {#if head>tail}<path d="M142 75q-6 14 0 67" fill="none" stroke="#cdbb95" stroke-width="9.8" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/><path d="M142 75q-6 14 0 67" fill="none" stroke="#fff0ca" stroke-width="7.8" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/if}
  {#if celerySalt>0 && celerySalt<1}
    {@const away=ease(celerySalt,.7,1)}
    <g transform="translate({158+20*(1-saltTip+away)} {77-22*(1-saltTip)-28*away}) rotate({-35*saltTip}) scale(.68)" opacity={ease(celerySalt,0,.1)-away}>{@render spoon()}
      {#each grains as g (g.i)}{#if celerySalt<.27+.012*g.i}<circle cx={g.x*10} cy={g.y*3.6-1} r="1.8" fill={g.i%3?'#b9aa81':'#898568'} stroke="none"/>{/if}{/each}
    </g>
  {/if}
  {#if whisk>0 && whisk<1}<path d="M119 148q15 -7 33 -4t35 -1m-28 11q15 2 29 -2" fill="none" stroke="#ccad77" stroke-width="2" opacity={Math.sin(whisk*Math.PI)}/>{/if}
  {@render beat(160,146,whisk)}
{:else if step===4}
  <g transform="translate(160 149) scale(1.04 .84)">{@render bowl()}{@render dressingSurface(1)}</g>
  {@render season(part(p,.025,.52),false)}{@render season(part(p,.49,.97),true)}
{/if}
