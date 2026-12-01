<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { broccoli } from './BeefAndBroccoliStirFryFood.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { crumb } from './BakedChickenBreastsWithCrackersFood.svelte';
  import { part, mix, ease } from './ZucchiniKitchen.svelte';
  import { vessel, coveredDish, braise, shoulder, pulses, scattering, sheen, juice, oilX, oilY, rotateX, rotateY } from './PorkCassouletFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const florets=[[-60,4,-32],[-45,11,13],[-58,12,10]];
</script>

{#snippet drainBeans()}
  {@const tilt=1.38*(ease(p,.04,.26)-ease(p,.75,.91))}
  {@const retreat=ease(p,.75,.96)}
  {@const x=135-86*retreat}
  {@const y=65-38*retreat}
  {@const brine=1-ease(p,.19,.72)}
  {@const flow=ease(p,.14,.24)-ease(p,.65,.76)}
  {@const runoff=ease(p,.19,.27)-ease(p,.76,.98)}
  {@render basin()}
  {#each [-31,-14,2,18,29] as dx,i (dx)}
    {@const f=(p*7+i*.23)%1}
    <path d="M{179+dx} {134+17*f}l{dx*.03} {3+5*runoff}" fill="none" stroke="#c6b887" stroke-width={2.2*runoff} opacity={Math.sin(Math.PI*f)*runoff}/>
  {/each}
  <g transform="translate(179 110) scale(.90)">{@render colander()}</g>
  <g transform="translate({x} {y}) rotate({tilt*180/Math.PI}) scale(1.03) translate(-19 0)" opacity={1-retreat}>
    {@render openedCan('bean',0)}
    <ellipse rx={16.6*brine} ry={3.6*brine} fill="#cfc39a" stroke="none"/>
    <g transform="translate(0 22) scale(1.43 1.26)"><ellipse rx="9" ry="6.4" fill="#e4be9e" stroke="none"/>{@render bean(1)}</g>
  </g>
  {#if flow>0}<path d="M{x} {y}Q151 73 173 110" stroke="#c9bc95" stroke-width={5.8*flow} fill="none" opacity=".88"/>{/if}
  {#each pulses as s (s.i)}
    {@const at=.22+.34*s.i/(pulses.length-1)}
    {@const slide=1-ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.18)}
    {@const dx=(-18+12*s.x)*slide}
    {@const dy=2.2*s.y*slide}
    <g transform="translate({mix(x+rotateX(dx,dy,tilt),179+46*s.x,drop)} {mix(y+rotateY(dx,dy,tilt),110+7.6*s.y,drop*drop)}) rotate({s.angle+13*Math.sin(drop*Math.PI)}) scale({.30+.55*drop} {.32+.46*drop})">{@render bean(s.i)}</g>
  {/each}
{/snippet}

{#snippet finishTop()}
  {@const herbs=step===17?part(p,.03,.45):1}
  {@const crumbs=step===17?part(p,.46,.96):1}
  {@const bottle=p*.31}
  {@const drizzle=step===18?part(bottle,.055,.207):0}
  <g transform="translate(158 112)">
    {@render vessel()}{@render braise(.85,true)}
    {@render scattering(herbs,'herbs')}
    {#if step===18 || p>=.45}<g opacity={step===18?1:ease(p,.45,.46)}>{@render scattering(crumbs,'crumbs')}</g>{/if}
    {#if step===18}
      {@render sheen(drizzle)}
      <g transform="translate({oilX(drizzle)-159} {oilY(drizzle)-120})" opacity={1-ease(bottle,.217,.235)}>{@render oilBottle(bottle)}</g>
    {/if}
  </g>
{/snippet}

{#snippet serve()}
  {@const time=2*part(p,.025,.78)}
  {@const k=Math.min(1,Math.floor(time))}
  {@const f=time-k}
  {@const down=ease(f,.04,.16)-ease(f,.22,.35)}
  {@const over=ease(f,.30,.57)-ease(f,.82,1)}
  {@const tip=ease(f,.54,.67)-ease(f,.77,.91)}
  {@const empty=ease(f,.62,.78)}
  {@const full=ease(f,.13,.21)*(1-empty)}
  {@const served=(k+empty)/2}
  {@const settle=ease(p,.78,.97)}
  {@const sx=mix(211,161,settle)}
  {@const sy=mix(136,122,settle)}
  {@const size=1+.32*settle}
  {@const lx=mix(83,211,over)}
  {@const ly=mix(66+24*down,111,over)-28*Math.sin(over*Math.PI)}
  <g transform="translate({79+3*settle} {90-10*settle}) scale(.65)" opacity={1-settle}>
    {@render coveredDish(.95,true,0,0,true,1)}
    {#if time>.2}<path d="M-12 0Q-16 -5 -8 -7Q0 -10 12 -5Q18 -2 12 3Q4 6 -7 5Z" fill={juice(.95)} stroke="#a56d43" stroke-width="1.3" opacity={Math.min(1,k+ease(f,.17,.27))}/>{/if}
    <g opacity=".5">{@render steam(-16,-17,p)}</g>
  </g>
  <g transform="translate({sx} {sy}) scale({size})">
    <g transform="scale(1.48 1.34)">{@render plate()}</g>
    <g transform="translate(47 -7) rotate(-17) scale(.81)">{@render crustyBread()}</g>
    {#each florets as v,i (v)}<g transform="translate({v[0]} {v[1]-3}) rotate({v[2]}) scale({.71-.07*i})">{@render broccoli(1)}</g>{/each}
    {#if served>0}<g transform="translate(-5 6) scale({.55*Math.sqrt(served)} {.81*Math.sqrt(served)})">
      {@render braise(.95,true)}{@render scattering(1,'herbs')}{@render scattering(1,'crumbs',1)}
    </g>{/if}
  </g>
  {#if p<.81}
    {@const angle=tip*.84}
    {@const dx=8*Math.cos(angle)}
    {@const dy=8*Math.sin(angle)}
    {#if empty>0 && empty<1}<path d="M{lx+dx} {ly+dy}Q{lx+5} {ly+17} 208 141" stroke={juice(.94)} stroke-width={5*Math.sin(Math.PI*empty)} fill="none"/>{/if}
    <g transform="translate({lx} {ly}) rotate({angle*180/Math.PI}) scale(.93) translate(11 0)" opacity={1-ease(p,.755,.81)}>
      <KitchenLadle full={full} liquid={juice(.94)}/>
      {#if full>0}<g transform="translate(-13 -2) scale(.47)" opacity={full}>{@render shoulder(1)}<g transform="translate(17 3) scale(1.17)">{@render bean(1)}</g><g transform="translate(-4 -10)">{@render crumb(1,1)}</g></g>{/if}
    </g>
  {/if}
{/snippet}

{#if step===14}{@render drainBeans()}{:else if step===17 || step===18}{@render finishTop()}{:else if step===20}{@render serve()}{/if}
