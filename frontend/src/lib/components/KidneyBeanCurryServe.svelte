<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { curry, leafDefs, leafPiece } from './KidneyBeanCurryFood.svelte';

  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const rice=sites(63), garnish=sites(10), batches=[0,1,2], morsels=sites(5);
  const sauce='#aa5133';
  const clock=$derived(part(p,.02,.67)*3);
  const batch=$derived(Math.min(2,Math.floor(clock)));
  const f=$derived(clock-batch);
  const focus=$derived(ease(p,.668,.77));
  const season=$derived(part(p,.758,.985));
  const tx=[126,150,137],ty=[142,143,134];
  const angle=$derived(41*(ease(f,.58,.72)-ease(f,.79,.91)));
  const load=$derived(ease(f,.16,.25)-ease(f,.624,.76));
  const travel=$derived(ease(f,.25,.58)-ease(f,.82,1));
  const sx=80, sy=72;
  const lx=$derived(mix(sx,tx[batch]-4,travel));
  const ly=$derived(mix(sy-22,112,travel)+21*(ease(f,.02,.16)-ease(f,.24,.43))-16*Math.sin(Math.PI*travel));
  const servings=$derived(batch+ease(f,.635,.805));
</script>

{#snippet basmati()}
  <g transform="translate(208 139)">
    <path d="M-43 2 Q-42 -4 -36 -6 Q-33 -12 -26 -12 Q-20 -19 -12 -18 Q-6 -23 2 -20 Q11 -24 17 -18 Q25 -18 29 -12 Q38 -12 39 -5 Q49 0 42 5 Q35 12 23 10 Q12 16 1 11 Q-10 15 -18 10 Q-34 11 -43 4Z" fill="#f2e7ca" stroke="#b6a387" stroke-width="1.3"/>
    {#each rice as s (s.i)}
      <g transform="translate({38.7*s.x} {13.1*s.y-5.7*(1-s.x*s.x)}) rotate({s.angle+13*Math.sin(s.i)}) scale(.83 .74)">{@render longGrain(s.i,1,0)}</g>
    {/each}
  </g>
{/snippet}

{#snippet serving(n:number)}
  {@const t=part(clock-n)}
  {@const deposit=ease(t,.635,.804)}
  {#if deposit>0}
    <g transform="translate({tx[n]} {ty[n]}) scale({Math.sqrt(deposit)})">
      <path d="M-25 0Q-26 -5 -18 -8Q-12 -12 -4 -10Q4 -14 11 -10Q21 -10 23 -4Q30 1 23 6Q15 11 8 9Q-3 13 -10 9Q-20 10 -24 5Z" fill={sauce} stroke="#96492f" stroke-width="1.1"/>
      <path d="M-19 0q1 -3 7 -4m19 10q5 1 9 -3" fill="none" stroke="#d08a54" stroke-width="1.3" />
    </g>
    {#each morsels as s (s.i)}
      {@const fall=part(t,.63+s.i*.018,.745+s.i*.018)}
      {#if fall>0}<g transform="translate({mix(tx[n]+4,tx[n]+s.x*18,fall)} {mix(118,ty[n]+s.y*6-1,fall*fall)}) rotate({s.angle+35*n+47*(1-fall)}) scale({s.i===3?.67:.88})">
        {#if s.i===3}{@render bite('tomato')}{:else}{@render kidney()}{/if}
      </g>{/if}
    {/each}
  {/if}
{/snippet}

{@render leafDefs(id)}
<g transform="translate({sx-115*focus} {sy-110*focus}) scale(.56) translate(-146 -120)">
  <Skillet/>
  <g transform="translate(146 123) scale({1-.045*servings} {1-.071*servings}) translate(-146 -123)">{@render curry(1,1,1,0,p)}</g>
  <g opacity=".55">{@render steam(141,90,p)}</g>
</g>

<g transform="translate({mix(165,160,focus)} {mix(145,125,focus)}) scale({1+.15*focus}) translate(-165 -145)">
  <g transform="translate(165 145) scale(1.38 1.37)">{@render plate()}</g>
  {@render basmati()}
  {#each batches as n (n)}{@render serving(n)}{/each}
  {#if p>=.727}
    {@const arrival=ease(p,.727,.758)}
    <g transform="translate({-70*(1-arrival)} {-36*(1-arrival)})" opacity={arrival}>
      {#if season<1}<g transform={tipPose(season,135,77,32,71)}>{@render bowl()}</g>{/if}
      {#each garnish as s (s.i)}
        <g transform={feedPose(season,135,77,32,s.x,s.y,s.i/9,141+28*s.x,138+9*s.y)}>
          <g transform="rotate({s.angle*2.7+season*s.i*17}) scale(.88)">{@render leafPiece(id,s.i%2)}</g>
        </g>
      {/each}
    </g>
  {/if}
</g>

{#if p<.694}
  {@const exit=ease(p,.658,.694)}
  {@const a=angle*Math.PI/180}
  {@const flow=ease(f,.613,.66)-ease(f,.748,.78)}
  {@render stream(lx+10.2*Math.cos(a),ly+10.2*Math.sin(a),tx[batch]+4,ty[batch],sauce,5.1,flow)}
  <g transform="translate({lx-18*exit} {ly-48*exit}) rotate({angle}) scale(.89) translate(11 1)" opacity={1-exit}>
    <KitchenLadle full={load} liquid={sauce}/>
    {#if load>0}<g opacity={Math.min(1,load*2)}>
      <g transform="translate(-13 -2) rotate(-17) scale(.64)">{@render kidney()}</g>
      <g transform="translate(-6 -.6) rotate(26) scale(.55)">{@render kidney()}</g>
      <g transform="translate(-18 -1) scale(.42)">{@render bite('tomato')}</g>
    </g>{/if}
  </g>
{/if}
