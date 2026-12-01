<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { ease, mix, onionDie, part, spoon } from './ZucchiniKitchen.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { grain } from './RisottoPot.svelte';
  import { rice, sites } from './MejadraKitchen.svelte';
  import { dishTilt, feeder, retreat, transfer } from './PotatoSaladFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { zest } from './ChickenQuinoaGreekSaladFood.svelte';
  import { citrusBowl, curls } from './SalmonPrawnRisottoLemon.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=sites(30), pepper=sites(18);
  const stock='#dca952', wine='#eddaa1';
  const clock=$derived(2*part(p,.015,.97));
  const lap=$derived(Math.min(1,Math.floor(clock)));
  const f=$derived(clock-lap);
  const load=$derived(step===3 || step===4 ? part(p,0,.46) : 1);
  const melt=$derived(step===2?ease(p,.31,.93):1);
  const soft=$derived(step===3?ease(p,.38,.94):Number(step>3));
  const coat=$derived(step===4?ease(p,.34,.92):Number(step>4));
  const plump=$derived(step===5?.12*ease(p,.40,.96):step===6?.12+.88*clock/2:Number(step>6));
  const pool=$derived(step===5?ease(p,.19,.38)-ease(p,.49,.95):step===6?ease(f,.41,.55)-ease(f,.61,.90):0);
  const stir=$derived(step===3 || step===4?part(p,.34,.96):step===5?part(p,.43,.98):step===6?part(f,.58,.98):step===9?part(p,.20,.98):0);
  const orbit=$derived(stir*Math.PI*(step===6?2:4));
  const swirl=$derived(.4*Math.sin(orbit));
  const sin=$derived(Math.sin(swirl));
  const cos=$derived(Math.cos(swirl));
  const stirIn=$derived(ease(stir,0,.09)-ease(stir,.9,1));
  const lemon=$derived(part(p,0,.34));
  const season=$derived(part(p,.49,.77));

  function pos(site:typeof rice[number],rx:number,ry:number) {
    return {x:160+rx*(site.x*cos-site.y*sin),y:111+ry*(site.x*sin+site.y*cos)};
  }
</script>

{#snippet meltingButter()}
  {@const slide=ease(p,0,.14)}
  {@const tip=ease(p,.12,.23)}
  {@const fall=part(p,.21,.32)}
  {@const gone=ease(p,.24,.43)}
  {#if gone<1}<g transform="translate({139+17*slide+42*gone} {65-31*gone}) rotate({-42*tip})" opacity={1-gone}>{@render spoon()}</g>{/if}
  {#if melt<1}<g transform="translate({mix(139+17*slide-5*tip,160,fall)} {mix(61+3*tip,112,fall*fall)}) scale({1.38*(1-melt)} {1.38*(1-melt)**1.4})">{@render butter()}</g>{/if}
{/snippet}

{#snippet pourWine()}
  {@const tip=ease(p,.01,.16)-ease(p,.36,.48)}
  {@const empty=ease(p,.16,.37)}
  {@const gone=ease(p,.39,.52)}
  {@const glass='M-32 0 Q-38 16 -32 28 Q-27 39 -16 39 Q-5 39 0 28 Q5 16 0 0Z'}
  {#if gone<1}
    {@render stream(125,65,141,112,wine,4.7,ease(p,.16,.20)-ease(p,.36,.39))}
    <g transform="translate({95+30*tip-55*gone} {57+8*tip-38*gone}) rotate({68*tip})" opacity={1-gone}>
      <path d="M-16 38v18 M-28 58q12 -4 24 0q-10 4 -24 0Z" fill="#d5dedb" stroke="#8fabae" stroke-width="2.3" />
      <clipPath id="{id}-wine"><path d={glass}/></clipPath>
      <path d={glass} fill="#bed2d3" fill-opacity=".6" stroke="none" />
      <g clip-path="url(#{id}-wine)">{#if empty<1}<rect x="-65" y={9*(1-tip)+19*empty} width="108" height="70" transform="rotate({-68*tip})" fill={wine} stroke="none"/>{/if}</g>
      <path d={glass} fill="none" stroke="#91a9a9"/><path d="M-29 5q-3 10 0 16" fill="none" stroke="#f3f5e8"/>
    </g>
  {/if}
{/snippet}

{#snippet stockPot()}
  <g transform="translate(59 73) scale(.59) translate(-160 -112)">
    {@render burner(160,170,.61)}<SoupVessel fill={stock}/>
    <path d="M113 111q7 -4 15 -4m49 10q8 0 15 -2" fill="none" stroke="#ffe2a1" stroke-width="2.2"/>
    {@render steam(155,96,p)}
  </g>
{/snippet}

{#snippet addStock()}
  {@const dip=ease(f,.01,.10)-ease(f,.14,.26)}
  {@const trip=ease(f,.19,.36)-ease(f,.66,.92)}
  {@const turn=ease(f,.35,.41)-ease(f,.55,.64)}
  {@const full=ease(f,.09,.15)-ease(f,.41,.54)}
  {@const x=69+68*trip}
  {@const y=55+18*dip+13*trip-12*Math.sin(Math.PI*trip)}
  {@render stream(x,y,147,111,stock,5,ease(f,.40,.44)-ease(f,.53,.57))}
  <g transform="translate({x} {y}) rotate({53*turn}) scale(.83)"><KitchenLadle {full} liquid={stock}/></g>
{/snippet}

{#snippet finishRice()}
  {@const angle=dishTilt(lemon)}
  {@const radians=angle*Math.PI/180}
  {@const leave=retreat(lemon)}
  {@const blend=ease(p,.26,.56)}
  {#if leave<1}
    <g transform="translate({125-174*leave} {67-20*leave}) rotate({angle}) scale(.54) translate(-71 0)">{@render citrusBowl(1-ease(lemon,.24,.72))}</g>
    {@render stream(125,67,144,111,'#f1df8e',4.1,ease(lemon,.19,.28)-ease(lemon,.68,.78))}
  {/if}
  {#each curls as c (c.i)}
    {@const at=.24+.37*c.i/curls.length}
    {@const slide=1-ease(lemon,at-.14,at)}
    {@const drop=part(lemon,at,at+.18)}
    {@const u=.54*(-71+50*c.x)*slide}
    {@const v=.54*10*c.y*slide}
    {@const end=pos(c,71,16)}
    <g transform="translate({mix(125+u*Math.cos(radians)-v*Math.sin(radians),mix(144+12*c.x,end.x,blend),drop)} {mix(67+u*Math.sin(radians)+v*Math.cos(radians),mix(111+3*c.y,end.y,blend),drop*drop)}) rotate({c.angle+17*blend}) scale({mix(.56,.82,drop)})">{@render zest(c.i)}</g>
  {/each}
  {#if season>0 && season<1}<g opacity={ease(season,0,.1)-ease(season,.88,1)}>{@render shaker(147+35*ease(season,.1,.79),true,season)}</g>{/if}
  {#each pepper as s (s.i)}
    {@const at=.12+.51*s.i/pepper.length}
    {@const fall=part(season,at,at+.22)}
    {@const end=pos(s,69,15)}
    {#if fall>0}<ellipse cx={mix(147+35*ease(at,.1,.79)+5*Math.sin(at*7*Math.PI),end.x,fall)} cy={mix(63+3*Math.sin(at*9*Math.PI),end.y,fall*fall)} rx="1.5" ry="1.1" fill="#504337" stroke="none"/>{/if}
  {/each}
{/snippet}

{#if step===6}{@render stockPot()}{/if}
{@render burner(160,184,.45)}
<g transform="translate(160 111) scale(1.37 1.28) translate(-160 -112)"><SoupVessel fill="#837667"/></g>
<g transform="translate(160 112) scale(.97 .82)">{@render butterPool(melt,0)}</g>
{#if step>=4}
  {@const bed=step===4?ease(load,.28,.84):1}
  {#if bed>0}<ellipse cx="160" cy="112" rx={78*bed} ry={17*bed} fill={plump>.35?'#ecd6aa':'#dec89b'} stroke="#bda57c" stroke-width=".9"/>{/if}
  {#if pool>0}<ellipse cx="160" cy="111" rx={44+38*pool} ry={9+10*pool} fill={step===5?wine:stock} opacity={Math.min(1,2.4*pool)} stroke="none"/><path d="M92 112q8 4 15 4m68 -17q8 0 16 2m4 23q9 -1 15 -3" fill="none" stroke="#fff0c1" opacity={pool}/>{/if}
{/if}
{#if (step===3 || step===4) && load<1}{@render feeder(load)}{/if}
{#if step>=3}
  {#each onions as s (s.i)}
    {@const pt=pos(s,74,16)}
    <g transform={transfer(step===3?load:1,s.i,onions.length,pt.x,pt.y,s.angle,.88)}><g opacity={1-.24*soft} transform="scale(1 {1-.23*soft})">{@render onionDie()}</g></g>
  {/each}
{/if}
{#if step>=4}
  {#each rice as s (s.i)}
    {@const pt=pos(s,74,16)}
    <g transform={transfer(step===4?load:1,s.i,rice.length,pt.x,pt.y,s.angle+20*swirl,1)}>{@render grain(coat,plump)}</g>
  {/each}
{/if}
{#if step===2}{@render meltingButter()}
{:else if step===5}{@render pourWine()}
{:else if step===6}{@render addStock()}
{:else if step===9}{@render finishRice()}{/if}
{#if step>=3}<g opacity={step===3?.43*soft:.48}>{@render steam(169,91,p)}</g>{/if}
{#if stirIn>0}<g opacity={stirIn}><WoodenSpoon x={160+48*Math.cos(orbit)} y={111+12*Math.sin(orbit)-24*(1-stirIn)} angle={22+13*Math.cos(orbit)}/></g>{/if}
