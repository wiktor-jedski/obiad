<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BeefStroganoffPrep.svelte';
  import Fry from './BeefStroganoffFry.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { mushroomSection } from './SoupPrep.svelte';
  import { onion, chopped } from './ChickenCouscousFood.svelte';
  import { steam, cover } from './ChickenCouscousTools.svelte';
  import { bubbles, cupPour, paste, stream } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { strip, stick, fond, vegetables, sauce, seasoning, panBeef, pickleSites, onionSites } from './BeefStroganoffFood.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const grainColors = ['#b95632','#a24b2d','#c46b3c'];
  const spiceMound = 'M-12 1 q2 -4 5 -5 q3 -4 6 -4 q6 1 11 6 q4 2 -1 4 q-10 3 -21 -1Z';
  const herbs = [[-40,-6],[-26,4],[-14,-8],[-1,0],[11,-6],[27,1],[39,-4],[17,8],[-9,8],[-34,-2]];
</script>

{#snippet pan(heat: number)}
  {@render burner(146,174,heat)}<Skillet metalHandle />{@render fond()}{@render fat(1.04,.25)}
{/snippet}
{#snippet stir(t: number, turns = 2)}
  {@const angle = t*Math.PI*2*turns}
  {@const reach = ease(t,0,.1)-ease(t,.86,1)}
  {#if reach>0}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={151+39*Math.sin(angle)+12*(1-reach)} y={120+9*Math.cos(angle)-45*(1-reach)} angle={32+14*Math.sin(angle)} /></g>
  {/if}
{/snippet}
{#snippet prepDish(t: number, kind: 'onions'|'mushrooms'|'pickles'|'beef')}
  {@const tip = ease(t,0,.29)-ease(t,.77,.97)}
  {@const leave = ease(t,.84,1)}
  {#if t<1}
    <g transform="translate({220+54*leave} {62-24*leave}) rotate({-37*tip}) scale(.55) translate(58 0)" opacity={1-leave}>
      {@render bowl()}
      {#if kind==='beef' && t<.82}<ellipse rx={57*(1-ease(t,.3,.81))} ry={10*(1-ease(t,.3,.81))} fill="#875234" stroke="none" />{/if}
      {#each (kind==='pickles'?pickleSites:panBeef) as site,i (site)}
        {@const departure = ease(t,.10+i*.06,.24+i*.06)}
        {#if departure<1}
          <g transform="translate({site[0]*(1-departure)-56*departure} {site[1]*.6-5}) rotate({site[2]})" opacity={1-departure}>
            {#if kind==='onions'}{@render onion(0,0,0)}<g transform="translate(-5 4) rotate(25)">{@render onion(0,0,0)}</g>
            {:else if kind==='mushrooms'}<g transform="scale(.7 .58)">{@render mushroomSection()}</g>
            {:else if kind==='pickles'}{@render stick()}
            {:else}{@render strip(1)}{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet sweat()}
  {@const toss = part(p,.11,.5)}
  {@const soft = ease(p,.37,.93)}
  {@render pan(.57)}
  {@render vegetables(toss,soft,0,0,0,part(p,.44,.93)*Math.PI*4)}
  {@render prepDish(part(p,.03,.5),'onions')}
  {@render stir(part(p,.44,.94))}
  {#if soft>0}<g opacity={soft*.64}>{@render steam(141,96,p)}</g>{/if}
{/snippet}
{#snippet fryMushrooms()}
  {@const add = part(p,.11,.44)}
  {@const water = ease(p,.2,.53)-ease(p,.54,.88)}
  {@const brown = ease(p,.67,.95)}
  {@render pan(.57)}
  {#if water>0}<ellipse cx="146" cy="121" rx={82*Math.sqrt(water)} ry={23*Math.sqrt(water)} fill="#a49879" stroke="#c5b69a" stroke-width="1.3" />{/if}
  {@render vegetables(1,1,add,brown,0,part(p,.46,.95)*Math.PI*4)}
  {@render prepDish(part(p,.03,.45),'mushrooms')}
  {@render bubbles(p,146,119,76,15,water*.8)}
  {@render stir(part(p,.44,.96))}
  <g opacity={.24+.72*water}>{@render steam(147,92,p)}</g>
{/snippet}
{#snippet seasonVegetables()}
  {@const tipped = ease(p,.05,.22)}
  {@const mixIn = ease(p,.44,.93)}
  {@render pan(.57)}
  {@render vegetables(1,1,1,1,.28*mixIn,Math.PI*4*mixIn)}
  {#each onionSites as s,i (s)}
    {@const f=ease(p,.12+i*.005,.26+i*.005)}
    <ellipse cx={mix(115+s[0]*.1,115+s[0]*.18,f)+s[0]*.39*mixIn} cy={mix(65+s[1]*.1,119+s[1]*.17,f)+s[1]*.31*mixIn} rx="2.1" ry="1.5" fill={grainColors[i%3]} stroke="none" />
  {/each}
  {#if p<.44}<g transform="translate(115 {65-28*ease(p,.32,.44)}) rotate({-22-47*tipped}) scale(.81)" opacity={1-ease(p,.32,.44)}>
    {@render spoon()}<path d={spiceMound} transform="scale({1-ease(p,.12,.36)})" fill="#b95632" stroke="#89432e" stroke-width="1" />
  </g>{/if}
  {@render seasoning(part(p,.16,.51),162,198,120)}
  {@render stir(part(p,.42,.98))}
  <g transform="translate(-2 -2) scale(.85)">{@render timer('10–15 s',part(p,.45,.95))}</g>
{/snippet}
{#snippet tomatoPaste()}
  {@const fall = ease(p,.21,.39)}
  {@const mixIn = ease(p,.4,.91)}
  {@render pan(.57)}
  {#if mixIn>0}<ellipse cx="146" cy="120" rx={78*mixIn} ry={19*mixIn} fill="#ad5534" stroke="#985039" />{/if}
  {@render vegetables(1,1,1,1,.28+.56*mixIn,Math.PI*4*mixIn)}
  {#if p<.45}<g transform="translate({mix(199,180,ease(p,.02,.2))} {mix(62,75,ease(p,.02,.2))-25*ease(p,.3,.45)}) rotate({-41*fall})" opacity={1-ease(p,.32,.45)}>{@render spoon()}</g>{/if}
  {#if mixIn<1}<g transform="translate({mix(mix(199,180,ease(p,.02,.2)),157,fall)} {mix(mix(59,73,ease(p,.02,.2)),120,fall)}) scale({.72*(1-mixIn)} {.66*(1-mixIn)})">{@render paste()}</g>{/if}
  {#if mixIn>0 && mixIn<1}<path d="M155 120 q-22 11 -43 4 q-17 -9 5 -14 q25 -7 53 -2" fill="none" stroke="#bd5d37" stroke-width="4" pathLength="1" stroke-dasharray="{mixIn} 2" opacity={1-mixIn} />{/if}
  {@render stir(part(p,.38,.96))}
  <g transform="translate(-2 -2) scale(.85)">{@render timer('≈1 min',mixIn)}</g>
{/snippet}
{#snippet broth()}
  {@const t = part(p,.16,.98)}
  {@const fill = ease(t,.22,.79)}
  {@render pan(mix(.57,.24,ease(p,0,.19)))}
  <ellipse cx="146" cy="120" rx="78" ry="19" fill="#ad5534" stroke="#985039" />
  {@render sauce(fill,0)}
  {@render vegetables(1,1,1,1,.84)}
  {@render cupPour(t,176,66,156,118,'#bb8d53',1,1)}
  <g opacity={.65*(1-fill)}>{@render steam(199,52,p)}</g>
  <g opacity={.67*fill}>{@render steam(147,92,p)}</g>
{/snippet}
{#snippet simmerVegetables()}
  {@const lid = ease(p,.04,.32)}
  {@const cook = part(p,.31,.97)}
  {@render pan(.24)}{@render sauce(1,0,cook)}{@render vegetables(1,1,1,1,.84)}
  {@render bubbles(p,146,119,74,20,.48)}
  {@render cover(1-lid,.08+.9*cook)}
  <g opacity={.18+.48*cook}>{@render steam(217,94,p)}</g>
  <g transform="translate(-2 -2) scale(.85)">{@render timer('20–40 min',cook)}</g>
{/snippet}
{#snippet toppings(beef: number, gherkins: number, coated: number)}
  {#each pickleSites as s,i (s)}
    {@const f = ease(gherkins,i*.085,.54+i*.085)}
    {#if f>0}<g transform="translate({mix(218,146+s[0],f)} {mix(62,119+s[1],f)}) rotate({s[2]*f}) scale(.88)">{@render stick()}</g>{/if}
  {/each}
  {#each panBeef as s,i (s)}
    {@const f = ease(beef,i*.056,.55+i*.056)}
    {#if f>0}<g transform="translate({mix(218,146+s[0],f)} {mix(62,120+s[1],f)}) rotate({s[2]*f}) scale(.98)">
      {@render strip(1)}<path d="M-11 0 q5 -2 9 -1 m4 2 7 -1" fill="none" stroke="#dfb48b" stroke-width="2.4" opacity={coated*.81} />
    </g>{/if}
  {/each}
{/snippet}
{#snippet combine()}
  {@const open = ease(p,0,.13)}
  {@const dairy = part(p,.09,.34)}
  {@const cream = ease(dairy,.22,.8)}
  {@const mustard = part(p,.32,.47)}
  {@const drop = ease(mustard,.25,.68)}
  {@const gherkins = part(p,.45,.64)}
  {@const beef = part(p,.62,.85)}
  {@const fold = ease(p,.82,.98)}
  {@render pan(.24)}{@render sauce(1,.51*cream+.43*fold,1)}{@render vegetables(1,1,1,1,.84-.32*fold,fold*Math.PI*4)}
  {#if cream>0 && fold<1}<path d="M156 118 q-9 -4 -21 0 q-13 6 3 9 q15 3 31 -4 m-42 5 q-9 -1 -12 -4" fill="none" stroke="#eddabe" stroke-width={5-2*fold} opacity={cream*(1-fold)} />{/if}
  {@render toppings(beef,gherkins,fold)}
  {#if dairy>0 && dairy<1}{@render cupPour(dairy,170,65,156,118,'#f1e4cc',.75,.91)}{/if}
  {#if mustard>0 && mustard<1}<g transform="translate(169 {68-23*ease(mustard,.67,1)}) rotate({-46*drop}) scale(.78)" opacity={1-ease(mustard,.71,1)}>{@render spoon()}</g>{/if}
  {#if mustard>0 && fold<1}<path d={spiceMound} fill="#c39b44" stroke="#917132" transform="translate({mix(169,159,drop)} {mix(67,119,drop)}) scale({.7*(1-fold)})" />{/if}
  {#if gherkins>0 && gherkins<1}{@render prepDish(gherkins,'pickles')}{/if}
  {#if beef>0 && beef<1}
    {@render stream(219,61,169,123,'#885332',4,ease(beef,.22,.38)-ease(beef,.72,.86))}
    {@render prepDish(beef,'beef')}
  {/if}
  {@render stir(part(p,.81,.99),1.5)}
  {#if open<1}{@render cover(open,.94*(1-open))}{/if}
{/snippet}
{#snippet hotDish(cook: number)}
  {@render sauce(1,.94,1)}{@render vegetables(1,1,1,1,.52)}{@render toppings(1,1,1)}
  {@render bubbles(p,146,120,72,17,.47)}
  {#if cook>0}<g opacity={.28+.47*cook}>{@render steam(145,91,p)}</g>{/if}
{/snippet}
{#snippet finish()}
  {@const season = part(p,0,.46)}
  {@const herb = part(p,.48,.97)}
  {@const sweep = ease(herb,.12,.76)}
  {@const tip = ease(herb,.08,.28)}
  {@const retreat = ease(herb,.76,1)}
  {@render pan(.24)}{@render hotDish(1)}
  {#each onionSites as s,i (s)}<circle cx={146+s[0]} cy={121+s[1]} r="1.2" fill={i%2?'#4b392b':'#f9e9c9'} stroke="none" opacity={ease(season,.13+i*.021,.28+i*.021)} />{/each}
  {@render seasoning(season,122,174,121)}
  {#if p>.46 && herb<1}
    <g transform="translate({103+86*sweep} {81-25*retreat}) rotate({-42*tip}) scale(.76)" opacity={ease(p,.46,.49)*(1-retreat)}>{@render spoon()}</g>
  {/if}
  {#if p>.46}{#each herbs as s,i (s)}
    {@const start = .12+i*.059}
    {@const fall = ease(herb,start,start+.24)}
    {@const source = 103+86*ease(Math.min(herb,start),.12,.76)}
    <g transform="translate({mix(source+s[0]*.12,146+s[0]*1.45,fall)} {mix(79+s[1]*.12,120+s[1]*1.7,fall)}) rotate({i*31+73*fall}) scale(.63)" opacity={ease(p,.46,.49)}>{@render chopped()}</g>
  {/each}{/if}
{/snippet}

<g stroke="#42382e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=8}<Prep {step} progress={p} />
  {:else if step>=9 && step<=14}<Fry {step} progress={p} />
  {:else if step===15}{@render sweat()}
  {:else if step===16}{@render fryMushrooms()}
  {:else if step===17}{@render seasonVegetables()}
  {:else if step===18}{@render tomatoPaste()}
  {:else if step===19}{@render broth()}
  {:else if step===20}{@render simmerVegetables()}
  {:else if step===21}{@render combine()}
  {:else if step===22}{@render pan(.24)}{@render hotDish(part(p,.04,.95))}<g transform="translate(-2 -2) scale(.85)">{@render timer('≈5 min',part(p,.04,.95))}</g>
  {:else if step===23}{@render finish()}{/if}
</g>
