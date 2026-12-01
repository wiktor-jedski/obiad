<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { grain } from './RisottoPot.svelte';
  import { butter } from './BeefStroganoffFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { morsel } from './CurryRiceWithChickenFood.svelte';
  import { feeder, transfer, dishTilt, retreat } from './PotatoSaladFood.svelte';
  import { cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { fatPan, seasonedCube, season, helping } from './RisottoWithChickenFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const rice=sites(103), onions=sites(22), courgettes=sites(19), tomatoes=sites(14), chicken=sites(12);
  const specks=sites(22).map(s=>({x:146+72*s.x,y:120+16*s.y})).sort((a,b)=>a.x-b.x);
  const riceShape='M-86 2 Q-88 -7 -76 -11 Q-68 -19 -54 -18 Q-43 -24 -30 -21 Q-17 -26 -4 -23 Q9 -27 24 -22 Q38 -25 52 -17 Q68 -19 78 -9 Q91 -7 87 2 Q87 11 71 14 Q58 22 43 20 Q24 26 9 23 Q-5 27 -21 22 Q-35 24 -49 18 Q-64 20 -77 11 Q-86 10 -86 2Z';
  const broth='#d8a85f';
  const brothStep=$derived(step===13 || step===15);
  const cycles=$derived(2*part(p,.035,.97));
  const lap=$derived(Math.min(1,Math.floor(cycles)));
  const f=$derived(cycles-lap);
  const wine=$derived(part(p,0,.49));
  const pool=$derived(step===12 ? ease(wine,.22,.82)-ease(p,.49,.95) : brothStep ? ease(f,.44,.60)-(step===13 && lap===1?0:ease(f,.63,.97)) : step===14 ? 1-ease(p,.025,.36) : 0);
  const cooked=$derived(step<12?0:step===12?.18*ease(p,.47,.95):step===13?.18+.25*p:step===14?.43+.13*ease(p,0,.36):step===15?.56+.44*p:1);
  const onionLoad=$derived(step===10?part(p,0,.42):1);
  const riceLoad=$derived(step===11?part(p,0,.38):1);
  const zLoad=$derived(step===14?part(p,.37,.70):1);
  const tomatoLoad=$derived(step===16?part(p,.015,.30):1);
  const chickenLoad=$derived(step===16?part(p,.31,.59):1);
  const mixTime=$derived(step===10?part(p,.32,.96):step===11?part(p,.27,.96):step===12?part(p,.4,.97):brothStep?part(f,.59,.97):step===14?p<.37?part(p,0,.36):part(p,.63,.97):step===16?part(p,.67,.975):0);
  const phase=$derived(mixTime*4*Math.PI);
  const swirl=$derived(.40*Math.sin(phase));
  const toasted=$derived(step===11?ease(p,.43,.93):Number(step>11));
  const serveClock=$derived(2*part(p,.12,.87));
  const remove=$derived(step===18?(ease(serveClock,.18,.33)+ease(serveClock,1.18,1.33))/2:0);
  function site(s:typeof rice[number],offset=0){
    const a=offset+swirl*(.7+.13*(s.i%3));
    return {x:146+82*(s.x*Math.cos(a)-s.y*Math.sin(a)),y:119+22*(s.x*Math.sin(a)+s.y*Math.cos(a))};
  }
</script>

{#snippet pan()}
  {@const melt=step===9?ease(p,.38,.94):1}
  {@render fatPan(p,1,step>=17?.15:.64)}
  {#if melt>0}
    <ellipse cx="145" cy="120" rx={82*Math.sqrt(melt)} ry={22*Math.sqrt(melt)} fill="#efd27e" stroke="none" opacity=".55" />
    <g fill="none" stroke="#fff0ad" stroke-width="1.7" opacity={melt*.9}><path d="M80 120 q7 -7 26 -9 M167 134 q14 0 29 -6" /></g>
  {/if}
  {#if step>=10}
    {#if step===10 && onionLoad<1}{@render feeder(onionLoad)}{/if}
    {#each onions as s (s.i)}
      {@const xy=site(s,.57)}
      <g transform={transfer(onionLoad,s.i,onions.length,xy.x,xy.y,s.angle+20*swirl,1.18)}>{@render morsel('onion',s.i,.6*(step===10?ease(p,.36,.95):1),0)}</g>
    {/each}
  {/if}
  {#if step>=11}
    {@const cream=ease(cooked,.02,.99)}
    <g transform="translate(146 119) scale({1-.18*remove} {1-.23*remove})">
      {#if cream>0}<path d={riceShape} fill="#e6c997" stroke="#bd9b68" stroke-width="1.15" opacity={.17+.83*cream} />{/if}
      {#if pool>0}
        <ellipse rx={57+36*Math.sqrt(pool)} ry={14+16*Math.sqrt(pool)} fill={step===12?'#edda9e':broth} stroke="none" opacity={Math.min(1,pool*2)} />
        <path d="M-79 -5 q8 -8 25 -9 m75 34 q22 -1 39 -8 M-20 -17 q9 -4 23 -4" stroke="#ffebbf" fill="none" opacity={pool} stroke-width="1.8" />
      {/if}
    </g>
    {#if step===11 && riceLoad<1}{@render feeder(riceLoad)}{/if}
    {#each rice as s (s.i)}
      {@const xy=site(s)}
      <g transform={transfer(riceLoad,s.i,rice.length,146+(xy.x-146)*(1-.18*remove),119+(xy.y-119)*(1-.23*remove),s.angle+19*swirl,1.02)} opacity={1-.22*pool}>{@render grain(toasted,cooked)}</g>
    {/each}
    {#if pool>.02}{@render bubbles(p,146,119,84,20,.62*pool)}{/if}
  {/if}
  {#if step>14 || (step===14 && p>=.36)}
    {@const spread=step===14?ease(p,.63,.94):1}
    {#if step===14 && zLoad<1}<g opacity={ease(p,.36,.39)}>{@render feeder(zLoad)}</g>{/if}
    {#each courgettes as s (s.i)}
      {@const xy=site(s,1.4)}
      <g transform={transfer(zLoad,s.i,courgettes.length,mix(137+24*s.x,xy.x,spread),mix(119+8*s.y,xy.y,spread),s.angle+23*swirl,.71-.08*ease(cooked,.55,.98))}>{@render chunk('zucchini',1)}</g>
    {/each}
  {/if}
  {#if step>=16}
    {@const spread=step===16?ease(p,.68,.96):1}
    {#if step===16 && tomatoLoad<1}{@render feeder(tomatoLoad)}{/if}
    {#each tomatoes as s (s.i)}
      {@const xy=site(s,2.63)}
      <g transform={transfer(tomatoLoad,s.i,tomatoes.length,mix(122+26*s.x,xy.x,spread),mix(121+9*s.y,xy.y,spread),s.angle+25*swirl,.66)}>{@render chunk('tomato',1)}</g>
    {/each}
    {#if step>16 || p>=.30}
      {#if step===16 && chickenLoad<1}<g transform="translate({125-174*retreat(chickenLoad)} {67-20*retreat(chickenLoad)}) rotate({dishTilt(chickenLoad)}) scale(.57 .72) translate(-67 0)" opacity={ease(p,.30,.325)}>{@render plate()}</g>{/if}
      {#each chicken as s (s.i)}
        {@const xy=site(s,-.68)}
        <g transform={transfer(chickenLoad,s.i,chicken.length,mix(169+30*s.x,xy.x,spread),mix(118+10*s.y,xy.y,spread),s.angle+18*swirl,.82)}>{@render seasonedCube(1)}</g>
      {/each}
    {/if}
  {/if}
{/snippet}

{#snippet butterSpoon(t:number,large:boolean)}
  {@const move=ease(t,0,.17)}
  {@const tip=ease(t,.17,.29)}
  {@const fall=part(t,.25,.40)}
  {@const melt=ease(t,.40,.96)}
  {@const gone=ease(t,.34,.52)}
  {@const x=175-24*move}
  {@const y=53+17*move}
  {#if gone<1}<g transform="translate({x+38*gone} {y-28*gone}) rotate({-41*tip}) scale(.93)" opacity={1-gone}>{@render spoon()}</g>{/if}
  {#if large && melt>0 && melt<1}<ellipse cx="145" cy="119" rx={10+18*melt} ry={4+3*melt} fill="#f2cb6a" stroke="none" opacity={1-melt} />{/if}
  {#if melt<1}<g transform="translate({mix(x-5*tip,145,fall)} {mix(y-3+4*tip,119,fall*fall)}) rotate({12+23*fall}) scale({(large?1.06:.83)*(1-melt)} {(large?1.0:.78)*(1-melt)**1.4})">{@render butter()}</g>{/if}
{/snippet}

{#snippet stirring()}
  {@const active=ease(mixTime,0,.095)-ease(mixTime,.90,1)}
  {#if active>0}
    <g opacity={active}><WoodenSpoon x={146+52*Math.cos(phase)} y={117+13*Math.sin(phase)-25*(1-active)} angle={24+15*Math.cos(phase)} /></g>
  {/if}
{/snippet}

{#snippet stockPot()}
  {@const leave=step===15?ease(p,.94,1):0}
  <g transform="translate(57 66) scale(.57) translate(-160 -112)" opacity={1-leave}>
    <SoupVessel fill="#816c52" />
    <ellipse cx="160" cy="113" rx="57" ry="13.5" fill={broth} stroke="#bb894f" stroke-width="1.15" />
    <path d="M116 112 q5 -3 13 -4 m39 11 q15 1 25 -2" fill="none" stroke="#fbe1a6" stroke-width="2" />
    {@render steam(157,93,p)}
  </g>
{/snippet}

{#snippet brothLadle()}
  {@const dip=ease(f,.02,.13)-ease(f,.19,.31)}
  {@const trip=ease(f,.24,.397)-ease(f,.71,.93)}
  {@const tip=ease(f,.39,.45)-ease(f,.59,.68)}
  {@const full=ease(f,.11,.18)-ease(f,.45,.57)}
  {@const exit=ease(p,.935,.985)}
  {@const x=64+72*trip}
  {@const y=45+20*dip+25*trip-8*Math.sin(trip*Math.PI)}
  {@render stream(x,y,142,119,broth,5,ease(f,.442,.48)-ease(f,.57,.60))}
  <g transform="translate({x-20*exit} {y-40*exit}) rotate({49*tip}) scale(.79)" opacity={1-exit}><KitchenLadle {full} liquid={broth} /></g>
{/snippet}

{#snippet taste()}
  {@const t=part(p,0,.48)}
  {@const dip=ease(t,.06,.36)}
  {@const lift=ease(t,.41,.83)}
  {@const sample=ease(t,.31,.44)}
  {#if t<1}
    <g opacity={1-ease(t,.88,1)} transform="translate({205-41*dip+45*lift} {77+40*dip-56*lift}) rotate({-4-10*lift}) scale(.88)">
      {@render spoon()}
      {#if sample>0}<g transform="scale({.42*sample})">{@render helping(0)}</g>{/if}
    </g>
  {/if}
  {@render season(part(p,.47,.98),specks)}
{/snippet}

{#snippet serving()}
  {@const wide=ease(p,0,.12)}
  {@const close=ease(p,.86,.98)}
  {@const splitScale=mix(1,.63,wide)}
  {@const panX=mix(146,89,wide)}
  {@const panY=mix(120,84,wide)}
  {@const dishX=210-50*close}
  {@const dishY=151-11*close}
  {@const dishScale=1.38+.34*close}
  {@const k=Math.min(1,Math.floor(serveClock))}
  {@const f=serveClock-k}
  {@const dip=ease(f,.01,.17)}
  {@const lift=ease(f,.19,.34)}
  {@const travel=ease(f,.30,.57)}
  {@const tip=ease(f,.59,.69)-ease(f,.77,.84)}
  {@const back=ease(f,.78,.99)}
  {@const fromX=panX+8}
  {@const toX=dishX+(k?15:-16)}
  {@const spoonX=mix(mix(fromX,toX,travel),fromX,back)}
  {@const spoonY=mix(mix(panY-21+21*dip-30*lift,dishY-23,travel),panY-21,back)-14*Math.sin(Math.PI*back)}
  <g transform="translate({panX} {panY}) scale({splitScale}) translate(-146 -120)" opacity={1-close}>{@render pan()}</g>
  <g transform="translate({dishX} {dishY}) scale({dishScale} {dishScale*1.1})" opacity={wide}>{@render plate()}</g>
  {#if p>=.1 && p<.89}<g transform="translate({spoonX} {spoonY}) rotate({-37*tip}) scale(1.43)" opacity={ease(p,.10,.15)-ease(p,.84,.89)}>{@render spoon()}</g>{/if}
  {#each [0,1] as i (i)}
    {@const t=part(serveClock-i)}
    {@const load=ease(t,.14,.23)}
    {@const drop=part(t,.63,.76)}
    {@const spread=ease(t,.73,.85)}
    {#if load>0}
      <g transform="translate({mix(spoonX,dishX+(i?15:-16)*(1+.25*close),drop)} {mix(spoonY-2,dishY+(i?1:-5),drop*drop)}) scale({load*(.75+.42*spread)*(1+.25*close)} {load*(.86+.13*spread)*(1+.25*close)})">
        {@render helping(i)}
      </g>
    {/if}
  {/each}
  {#if serveClock>.76}<g opacity={ease(serveClock,.76,1)}>{@render steam(dishX-8,dishY-12,p)}</g>{/if}
{/snippet}

{#if step===18}{@render serving()}
{:else}
  {#if brothStep || step===14}{@render stockPot()}{/if}
  {@render pan()}
  {#if step===9}{@render butterSpoon(p,false)}{/if}
  {#if step===10}
    {@render bubbles(p,146,119,78,18,.53*ease(p,.12,.43))}
    <g opacity={.56*ease(p,.36,.91)}>{@render steam(141,90,p)}</g>
  {/if}
  {#if step===11 && riceLoad>.74}<g transform="translate(197 -1)" opacity={ease(riceLoad,.74,1)}>{@render timer('1–2 min',mixTime)}</g>{/if}
  {#if step===12 && wine<1}
    <g opacity={1-ease(wine,.85,1)}>
      <g transform="translate(67 94) rotate(-5)" stroke="#4e6446" stroke-width="1.5">
        <path d="M-5 -65 H5 V-44 C5 -37 14 -35 14 -27 V-2 Q14 1 11 2 H-11 Q-14 1 -14 -2 V-27 C-14 -35 -5 -37 -5 -44Z" fill="#80955f" />
        <path d="M-10 -25 q8 2 20 0 v18 q-10 2 -20 0Z" fill="#f1e4ba" stroke="#ab9d70" stroke-width=".8" />
        <path d="M-1 -18 q0 -5 5 -6 M0 -21 q-4 -5 -7 -1 q3 2 7 1Z" fill="#7b9256" stroke="#6b7953" stroke-width="1" />
        <g fill="#c6a551" stroke="#a5914e" stroke-width=".65"><circle cx="-3" cy="-18" r="2.6"/><circle cx="2" cy="-18" r="2.6"/><circle cx="-.7" cy="-14" r="2.5"/><circle cx="-.2" cy="-11" r="1.8"/></g>
        <path d="M-6 -65 H6 V-56 H-6Z" fill="#e2c784" /><path d="M-9 -29 q-.5 -4 5 -8" fill="none" stroke="#b8cb91" stroke-width="2" />
      </g>
      {@render cupPour(wine,153,66,143,118,'#eada9f',.77,.87)}
    </g>
  {/if}
  {#if brothStep}{@render brothLadle()}{/if}
  {#if step===16 && p>=.575 && p<.97}{@render butterSpoon(part(p,.575,.97),true)}{/if}
  {#if step>=10 && step<=16}{@render stirring()}{/if}
  {#if step>=12}<g opacity={.47*cooked}>{@render steam(170,89,p)}</g>{/if}
  {#if step===17}{@render taste()}{/if}
{/if}
