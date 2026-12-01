<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { vessel, bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { butterPool } from './TiroleanDumplingsFood.svelte';
  import { cover, oilBottle } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { piece } from './ChickenBasquaiseFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { onions, onion, broth } from './FrenchOnionSoupFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const dust = sites(34);
  const garlic = sites(17);
  const wine = $derived(part(p,.06,.55));
  const stock = $derived(part(p,.54,.97));
  const stockIn = $derived(step===7 ? ease(stock,.23,.8) : Number(step>7));
  const wet = $derived(step===7 ? .23*ease(wine,.23,.80)+.77*stockIn : Number(step>7));
  const stir = $derived(step===4 ? part(p,.48,.96) : step===5 ? part(p,.36,.95) : step===6 ? part(p,.58,.96) : step===7 ? part(p,.025,.97) : 0);
  const orbit = $derived(stir*Math.PI*(step===7?7:4));
  const soft = $derived(step===3 ? ease(p,.71,.96) : Number(step>3));
  const brown = $derived(step===4 ? .68*ease(p,.48,.96) : step===5 ? .68+.32*ease(p,.36,.94) : Number(step>5));
  const flour = $derived(step===6 ? ease(p,.59,.94) : step===7 ? 1-ease(wine,.27,.86) : 0);
  const feed = $derived(part(p,.015,step===3?.56:.49));
  const lipY = $derived(step===3?65:55);
  const plateRadius = $derived(step===3?47:34);
  const lidLift = $derived(step===3 ? 1-ease(p,.53,.73) : step===4 ? ease(p,.02,.23) : step===8 ? 1-ease(p,.08,.36) : 1);
  const melt = $derived(ease(p,.23,.91));
  const heat = $derived(step===7 ? .45+.55*ease(p,0,.13) : step===8 ? 1-.64*ease(p,.01,.23) : .45);
</script>

{#snippet powder(t:number, scoop:number, isFlour:boolean)}
  {@const tilt=ease(t,.06,.28)-ease(t,.78,1)}
  {@const leave=ease(t,.78,1)}
  {@const sx=(isFlour ? 119+63*scoop : 162)+8*tilt}
  {@const sy=66+3*tilt}
  {#if t>=0 && t<1}
    <g transform="translate({sx+24*leave} {sy-5*leave}) rotate({16-57*tilt}) scale({isFlour?.80:.64})" opacity={1-leave}>
      {@render spoon()}
      <g transform="scale({1-ease(t,.28,.7)})"><path d="M-13 3 Q-13 -2 -7 -6 Q-5 -10 1 -11 Q7 -11 9 -5 Q11 -2 9 0 Q1 5 -11 5Z" fill={isFlour?'#f3e5c7':'#fff5dc'} stroke="#bda883" stroke-width="1"/>
        <path d="m-7 0 1.6 -.8 m7 -4 1.5 .4 m0 3 2 -.8" stroke="#cabb9e" stroke-width="1.3"/></g>
    </g>
  {/if}
  {#each dust as d (d.i)}
    {@const at=.27+.41*d.i/dust.length}
    {@const fall=part(t,at,at+.18)}
    {#if fall>0 && stir<.87}
      <g transform="translate({mix(sx+5,(isFlour ? 125+66*scoop : 156)+(isFlour?37:30)*d.x,fall)+12*stir*d.y} {mix(sy+5,95+12*d.y,fall*fall)})" opacity={1-ease(stir,0,.85)}>
        {#if isFlour}<ellipse rx={1.6+1.6*fall} ry={1.4+.3*d.x} fill="#f2e5ca" stroke="none"/>
        {:else}<path d="m-1.6 0 1.1 -1.6 1.9 .4 -.2 2 -1.8 .4Z" fill="#fff7de" stroke="#c4b38f" stroke-width=".48"/>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet lid()}
  <g transform="translate(160 94) scale(1.04 .91) translate(-146 -120)" opacity={1-ease(lidLift,.55,1)}>{@render cover(.24*lidLift,step===3?soft:step===4?1:ease(p,.37,.87))}</g>
{/snippet}

<g transform="translate(160 94)">
  {@render vessel(heat)}
  {@render butterPool(step===2 ? .24*ease(p,.075,.29)+.76*melt : (1-.32*soft)*(1-wet),brown)}
  {#if step===2}
    {#if melt<1}<g transform="translate(-13 0) scale({1.35*(1-melt)} {1.28*(1-melt)})">{@render butter()}</g>{/if}
    {@render bubbling(p,melt*.15)}
  {:else}
    {@render broth(wet,stockIn)}
  {/if}
</g>
{#if step===2}
  <g transform="translate(174 94) scale(.8) translate(-159 -120)" opacity={1-ease(p,.33,.365)}>{@render oilBottle(.31*part(p,0,.47))}</g>
{:else}
  {#if (step===3 || step===5) && feed<1}
    <g transform={tipPose(Math.min(feed,.81),step===3?141:130,lipY,plateRadius,85)} opacity={1-ease(feed,.81,1)}>{@render plate()}</g>
  {/if}
  {#each onions as s (s.i)}
    {@const a=.33*orbit + .08*Math.sin(orbit+s.i)*Math.sin(Math.PI*stir)}
    {@const u=Math.cos(a)*s.x-Math.sin(a)*s.y}
    {@const v=Math.sin(a)*s.x+Math.cos(a)*s.y}
    {@const dx=160+78*u}
    {@const dy=94+(18-3*soft)*v-(11-9*soft)*(1-u*u-v*v)}
    <g transform={step===3 ? feedPose(feed,141,lipY,plateRadius,s.x,s.y,s.i/(onions.length-1),dx,dy) : `translate(${dx} ${dy})`} opacity={1-wet*(s.i%3?.63:.18)}>
      <g transform="rotate({s.angle*.72+14*Math.sin(a)}) scale({(1-.13*wet)*(.85+s.i%3*.065)})">{@render onion(s.i,soft,brown,flour)}</g>
    </g>
  {/each}
  {#if step>=5}
    {#each garlic as s (s.i)}
      {@const a=.32*orbit}
      {@const dx=161+69*(Math.cos(a)*s.x-Math.sin(a)*s.y)}
      {@const dy=94+13*(Math.sin(a)*s.x+Math.cos(a)*s.y)}
      <g transform={step===5 ? feedPose(feed,130,lipY,plateRadius,s.x,s.y,s.i/(garlic.length-1),dx,dy) : `translate(${dx} ${dy})`} opacity={1-.58*wet}>
        <g transform="rotate({s.angle*.68}) scale({.78-.13*(step===5?stir:1)})">{@render piece('garlic',s.i)}</g>
      </g>
    {/each}
  {/if}
  {#if step===4 && p>=.22}{@render powder(part(p,.22,.52),0,false)}
  {:else if step===6}
    {#each [0,1] as scoop (scoop)}
      {#if p>=scoop*.275}{@render powder(part(p,scoop*.275,.285+scoop*.275),scoop,true)}{/if}
    {/each}
  {/if}
  {#if step>=4 && step<=7}
    {@const start=step===4?.43:step===5?.31:step===6?.54:0}
    {@const dip=ease(p,start,start+.06)-ease(p,.94,1)}
    {#if dip>0}<g opacity={dip}><WoodenSpoon x={158+54*Math.cos(orbit)+18*(1-dip)} y={98+10*Math.sin(orbit)-24*(1-dip)} angle={26+13*Math.cos(orbit)}/></g>{/if}
  {/if}
  {#if step===7}
    {#if wine<1 && p>=.06}<g opacity={ease(wine,0,.055)-ease(wine,.91,1)}>{@render cupPour(wine,116,53,137,94,'#e7d59b',1,.65)}</g>{/if}
    {#if p>=.54 && stock<1}<g opacity={ease(stock,0,.05)-ease(stock,.92,1)}>
      {@render cupPour(stock,116,54,143,94,'#a3673e',1,.95)}
      <g transform="translate(123 49) scale(.43)">{@render vapour(stock,.7)}</g>
    </g>{/if}
  {/if}
  {#if step>=7}<g transform="translate(160 94)">{@render bubbling(p,step===8?.28:wet*.37)}</g>{/if}
  {#if step===3 || step===4 || step===8}{@render lid()}{/if}
  {#if step===3 && p>.68}
    <g opacity={ease(p,.68,.77)}>{@render timer('10 min',soft)}</g>
  {:else if step===4 && p>.44}<g opacity={ease(p,.44,.55)}>{@render timer('20 min',.82*stir)}</g>
  {:else if step===5}{@render timer('20 min',.82+.18*stir)}
  {:else if step===8}<g opacity={ease(p,.33,.41)}>{@render timer('15–20 min',part(p,.36,.95))}</g>{/if}
{/if}
