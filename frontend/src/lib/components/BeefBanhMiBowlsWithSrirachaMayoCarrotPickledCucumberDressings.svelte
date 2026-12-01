<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl,spoon,part,mix,ease } from './ZucchiniKitchen.svelte';
  import { moon,squeeze,flecks } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  import { mayonnaise } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const slices=sites(18);
</script>
{#if step===13}
  {@const toss=2*part(p,.61,.90)}
  {@const loft=Math.sin(Math.PI*(toss%1))**2}
  {@const rock=Math.sin(toss*2*Math.PI)}
  {@const rest=ease(p,.895,.98)}
  {@const juice=.5*ease(p,.07,.155)+.5*ease(p,.23,.315)}
  <g transform="translate({155+7*rock+28*rest} {122-5*loft}) rotate({-6*rock})">
    <g transform="scale(1.13 1.07)">{@render bowl()}</g>
    {#if juice>0}<ellipse rx={63*Math.sqrt(juice)} ry={11.8*juice} fill="#c4d6a0" stroke="#a8bb85" stroke-width="1.1"/>{/if}
    {#each slices as s (s.i)}
      {@const turn=toss*Math.PI*(s.i%2?1:-1)}
      {@const x=53*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
      {@const y=9*(s.x*Math.sin(turn)+s.y*Math.cos(turn))-3-4*(1-Math.abs(s.x))}
      <g transform="translate({x+3*rock} {y-loft*(16+3*(s.i%4))}) rotate({s.angle*.67+rock*(s.i%2?26:-31)}) scale(.93 .84)">{@render moon(rest)}</g>
    {/each}
  </g>
  {#if p<.186}{@render squeeze(part(p,0,.186),145,65,122,1.08)}{:else if p<.36}{@render squeeze(part(p,.186,.36),168,65,121,1.08)}{/if}
  {@render season('sugar',part(p,.35,.486),141,119)}{@render season('salt',part(p,.476,.61),173,122)}
{:else if step===14}
  {@const garlic=part(p,0,.19)}
  {@const hot=part(p,.32,.50)}
  {@const disp=ease(hot,.25,.78)}
  {@const stir=part(p,.49,.79)}
  {@const a=stir*4*Math.PI}
  {@const blend=ease(stir,.05,.91)}
  <g transform="translate(158 128) scale(1.02 .95)">{@render mayonnaise(1)}
    {#if blend>0}<ellipse rx="62" ry="13.3" fill="#edaa84" opacity={blend} stroke="#d49b7e" stroke-width="1.2"/>{/if}
    {#if disp>0}<path d="M-19 -5Q-11 -9 -6 -5T10 -3Q23 -1 22 3Q19 7 11 5" fill="none" stroke="#c84833" stroke-width={5.8-2.8*blend} opacity={1-blend} pathLength="1" stroke-dasharray="{disp} 2" transform="translate({8*Math.sin(a)} 0) scale({1+.82*blend} 1)"/>{/if}
    {#if blend>0}<path d="M-45 0q13 -6 33 -4t35 -1m-47 10q19 1 36 -3t26 -.7" stroke="#f9c8a9" fill="none" opacity={blend} stroke-width="2.3"/>{/if}
  </g>
  {#if garlic<1}{@render feeder(garlic)}{/if}
  {#each flecks as s (s.i)}<g transform={transfer(garlic,s.i,flecks.length,146+s.x*(6+42*blend)+17*blend*Math.sin(a),127+s.y*(2.5+7*blend),s.angle+13*a,.82)} opacity={1-.58*blend}><path d="m-2 -1.5 2.8 -.8 1.7 2.6 -2.1 1.7 -2.9 -.8Z" fill="#e6d3a5" stroke="#b69b76" stroke-width=".8"/></g>{/each}
  {#if p>=.18 && p<.335}{@render squeeze(part(p,.18,.335),150,73,125,.96)}{/if}
  {#if p>=.32 && hot<1}
    {@const tip=ease(hot,0,.24)-ease(hot,.78,1)}
    {@const sx=mix(139,179,disp)}
    <g transform="translate({sx} {80-16*(1-tip)}) rotate({38+9*(1-tip)}) scale(.86)" opacity={ease(hot,0,.12)-ease(hot,.85,1)}>
      <path d="M-5 -14Q-14 -19 -15 -25L-14 -52Q-14 -57 -10 -57H11Q15 -56 15 -52V-26Q15 -21 6 -14Z" fill="#d6513b" stroke="#914734" stroke-width="1.7"/>
      <path d="M-8 -47q4 -3 13 -2l.6 12q-5 4 -14 1Z" fill="#f5e7cc" stroke="none"/><path d="M-5 -39q7 -2 7 -8q4 9 -5 10Z" fill="#bf4732" stroke="none"/>
      <path d="M-7 -16H7V-11L2 -2H-1L-6 -11Z" fill="#6b9b59" stroke="#4e7448" stroke-width="1.3"/>
    </g>
    {#if disp>0 && disp<1}<path d="M{sx} 79Q{sx-2} 94 {sx} 124" fill="none" stroke="#ca4934" stroke-width="2.8"/>{/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const enter=ease(stir,0,.13)-ease(stir,.85,1)}
    <g transform="translate({158+38*Math.cos(a)+18*(1-enter)} {126+7*Math.sin(a)-31*(1-enter)}) rotate({9*Math.cos(a)}) scale(.88)" opacity={enter}>{@render spoon()}</g>
  {/if}
  {@render season('salt',part(p,.78,.88),140,125)}{@render season('pepper',part(p,.875,.98),170,127)}
  {#each flecks as s (s.i)}{@const landed=ease(p,.915+s.i*.002,.930+s.i*.002)}<circle cx={167+s.x*18} cy={126+s.y*3} r={.95*landed} fill="#66503e" stroke="none"/>{/each}
{/if}
