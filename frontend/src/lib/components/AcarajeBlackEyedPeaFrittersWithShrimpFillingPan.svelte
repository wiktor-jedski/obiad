<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './RisottoPot.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { herbs, tomatoes, shrimpSites, puree, shrimpBite, filling, tomatoDie } from './AcarajeBlackEyedPeaFrittersWithShrimpFillingFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const heatTime=$derived(step===6?ease(p,.58,.91):1);
  const oil=$derived(step===6?ease(p,.045,.18):1);
  const amount=$derived(step===6?ease(p,.337,.533):1);
  const away=$derived(step===9?ease(p,.812,.973):0);
  const zoom=$derived(step===9?ease(p,.715,.846):0);
</script>

{#snippet base()}
  {#if oil>0}<ellipse cx="147" cy="120" rx={(70+15*heatTime)*Math.sqrt(oil)} ry={23*Math.sqrt(oil)} fill="#c5ac5c" stroke="#af9450" stroke-width="1"/>{/if}
  {#if amount>0}<g transform="translate(146 120) scale({(1.02+.56*heatTime)*Math.sqrt(amount)} {(1.05+.73*heatTime)*Math.sqrt(amount)})">
    {@render puree(false)}
    <path d="M-50 2Q-50 -3 -42 -4Q-35 -11 -26 -9Q-14 -14 -6 -12Q6 -16 18 -10Q30 -11 37 -6Q48 -6 51 1Q55 8 35 10Q4 16 -30 11Q-51 9 -50 2Z" fill="#b76239" fill-opacity={.62*heatTime} stroke="none"/>
  </g>{/if}
{/snippet}
{#snippet firstFry()}
  {@const t=part(p,.235,.59)}
  {@const tip=ease(t,.06,.33)}
  {@const out=ease(t,.78,1)}
  {@const stir=ease(p,.53,.90)}
  {@render oilBottle(p)}
  {#if p>=.226 && t<1}<g transform="translate({143-112*out} {63-49*out}) rotate({18+52*tip}) scale(.61) translate(-70 0)" opacity={ease(p,.226,.255)*(1-out)}>
    {@render bowl()}{#if amount<1}<g transform="translate({42*amount} 0) scale({1-amount})">{@render puree(false)}</g>{/if}
  </g>{/if}
  {#each [0,1,2,3,4,5] as i (i)}
    {@const f=part(p,.299+.026*i,.386+.026*i)}
    {#if f>0 && f<1}<g transform="translate({143+7*f} {63+56*f*f}) scale(.20 .38)">{@render puree(false)}</g>{/if}
  {/each}
  {#if p>.52 && p<.952}{@const reach=ease(p,.52,.56)-ease(p,.90,.952)}<g opacity={Math.min(1,3*reach)}><WoodenSpoon x={146+47*Math.sin(stir*12.566)} y={118+6*Math.cos(stir*12.566)-40*(1-reach)} angle={22+11*Math.sin(stir*12.566)}/></g>{/if}
  {#if heatTime>0}<g opacity={heatTime}>{@render steam(141,88,p)}{@render clock(63,47,'5 min',heatTime)}</g>{/if}
{/snippet}
{#snippet addToPan()}
  {@const t=part(p,.01,.95)}
  {#if t<1}<g transform={tipPose(t,149,67,64,67)}>{@render plate()}</g>{/if}
  {#each tomatoes as b (b.i)}<g transform="{feedPose(t,149,67,64,.55+.26*b.x,.1+.8*b.y,.20+.67*b.i/16,146+69*b.x,120+18*b.y)} rotate({b.angle*(1-ease(t,.52,.78))}) scale(.88)">{@render tomatoDie(b.i)}</g>{/each}
  {#each shrimpSites as s,i (s)}<g transform="{feedPose(t,149,67,64,-.25+s[0]/107,-.27+s[1]/29,i/9,146+s[0],120+s[1])} rotate({s[2]}) scale(.48)">{@render shrimpBite(0)}</g>{/each}
  {#each herbs as b (b.i)}<g transform="{feedPose(t,149,67,64,.13+.25*b.x,.64+.30*b.y,.63+.35*b.i/23,146+68*b.x,120+18*b.y)} rotate({b.angle}) scale(.61)">{@render chopped()}</g>{/each}
{/snippet}
{#snippet season()}
  {@const tip=ease(p,.025,.17)}
  {@const juice=ease(p,.14,.35)}
  {@const flow=ease(p,.12,.17)-ease(p,.33,.365)}
  {@const exit=ease(p,.35,.47)}
  {@const stir=ease(p,.50,.96)}
  {#if juice>0 && stir<1}<ellipse cx="146" cy="120" rx={28*juice} ry={5*juice} fill="#ecdd9d" opacity={.55*(1-stir)} stroke="none"/>{/if}
  <g transform="translate(146 120)">{@render filling(0,stir*Math.PI*4)}</g>
  {#if exit<1}
    <g transform="translate({67-130*exit} 55) scale(.63 .56)">{@render plate()}<g transform="translate(-21 -8) rotate(-17) scale(.83)">{@render limeHalf()}</g><g transform="translate(15 -3) rotate(13) scale(.82)">{@render limeHalf()}</g></g>
    <g transform="translate({144-99*exit} {58-20*exit}) rotate({-61*tip}) scale(.72) translate(27 25)">{@render measuringCup(.38*(1-juice),'#e1dd92')}</g>
  {/if}
  {#if flow>0}<path d="M144 58Q148 75 146 120" fill="none" stroke="#dfda96" stroke-width={3.1*flow}/>{/if}
  {#if p>.35 && p<.565}{@render powderSpoon(part(p,.35,.565),165,120,'#fff9e6')}{/if}
  {#if p>.48 && p<.999}{@const reach=ease(p,.48,.54)-ease(p,.957,.999)}<g opacity={Math.min(1,3*reach)}><WoodenSpoon x={146+44*Math.sin(stir*Math.PI*4)} y={119+7*Math.cos(stir*Math.PI*4)-40*(1-reach)} angle={24+14*Math.sin(stir*Math.PI*4)}/></g>{/if}
{/snippet}
<g transform="translate({146-62*zoom} {170-4*zoom}) scale({1-.34*zoom}) translate(-146 -170)">
  <g transform="translate(146 171) scale(1.11 .86)">{@render burner(step!==9 || p<.82)}</g>
  <g transform="translate({192*away} {-16*Math.sin(Math.PI*away)})">
    <Skillet/>{@render base()}
    {#if step===6}{@render firstFry()}
    {:else if step===7}{@render addToPan()}
    {:else if step===8}{@render season()}
    {:else if step===9}
      {@const cook=ease(p,.04,.62)}
      <g transform="translate(146 120)">{@render filling(cook)}</g>
      {@render steam(136,85,p)}
      {#if p>.55 && p<.799}<g transform="translate(-2 -26)" opacity={1-ease(p,.72,.799)}>{@render thermometer(.68+.28*ease(p,.55,.69),'63°C')}</g>{/if}
    {/if}
  </g>
</g>
{#if step===9}{@render clock(60,47,'3 min',ease(p,.03,.62))}{/if}
