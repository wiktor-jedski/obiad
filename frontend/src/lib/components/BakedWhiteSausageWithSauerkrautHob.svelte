<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat, ripples } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bay, cupPour } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { veg } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { ingredient, oilMeasure, greasedDish, filling, leaves, panX, panY, dinX, dinY } from './BakedWhiteSausageWithSauerkrautFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const load=$derived(step===4?part(p,.29,.60):step===6?part(p,.04,.47):1);
  const work=$derived(step===4?part(p,.57,.97):step===6?part(p,.44,.96):0);
  const brothTime=$derived(step===7?part(p,.025,.34):1);
  const broth=$derived(step===7?ease(brothTime,.23,.80)*(1-.72*ease(p,.70,.97)):step===8?.28:0);
  const stir=$derived(Math.sin(work*Math.PI)*Math.sin(work*4*Math.PI));
</script>

{#snippet season(t:number)}
  {@render seasoning(part(t,.01,.51),'salt',126,120,51)}
  {#if t>.46}{@render seasoning(part(t,.46,.99),'pepper',168,117,49)}{/if}
{/snippet}
{#snippet cook()}
  {@const oilTime=part(p,.01,.27)*2}
  {@const oil=step===4?(ease(oilTime,.65,.82)+ease(oilTime,1.65,1.82))/2:1}
  {@const soft=step===4?ease(work,.05,.91):1}
  {@const juice=step===4?ease(work,0,.32)-ease(work,.38,.91):0}
  {@const heat=step===4?.76*ease(p,.06,.30):step===7?.74-.45*ease(p,.56,.71):step===8?.29*(1-ease(p,0,.26)):.74}
  {@const leafTime=part(p,.31,.55)}
  {@const lid=step===7?1-ease(p,.54,.69):step===8?ease(p,.025,.24):1}
  {@render burner(146,170,heat)}<Skillet />
  {@render fat(.98*oil)}
  {#if juice>0}<ellipse cx="146" cy="120" rx={82*Math.sqrt(juice)} ry={24*Math.sqrt(juice)} fill="#bb9c78" opacity=".8" stroke="#d5b88a" stroke-width="1" />{/if}
  {#if broth>0}<ellipse cx={mix(177,146,Math.min(1,broth*3.5))} cy="120" rx={92*Math.sqrt(broth)} ry={28*Math.sqrt(broth)} fill="#c9a264" stroke="#eacd8b" stroke-width="1.3" />{/if}
  {#if step===4 && p<.27}{@render oilMeasure(oilTime-Math.min(1,Math.floor(oilTime)),146,120)}{/if}
  {#if load<1 && (step===6 || p>.26)}
    <g transform={tipPose(load,128,64,47,step===6?60:67)} opacity={step===4?ease(p,.26,.30):1}>
      {#if step===6}<g transform="scale(-1 1)">{@render sieve()}</g>{:else}{@render plate()}{/if}
    </g>
  {/if}
  {#each step<6?veg:filling as s (s.key)}
    {@const incoming=step===4 || (step===6 && s.kind==='kraut')}
    {@const folded=step===6 && s.kind==='kraut'?ease(work,.03,.87):1}
    {@const x=146+panX(s)*(.67+.33*folded)+14*(1-folded)+13*stir*(1-.5*s.y)}
    {@const y=120+panY(s)*(.76+.24*folded)+4.8*stir*s.x}
    {#if !incoming || step===6 || p>.26}
      <g transform="{incoming?feedPose(load,128,64,47,s.x,s.y,s.order,x,y):`translate(${x} ${y})`} rotate({s.angle*.72+15*stir})" opacity={step===4?ease(p,.26,.30):1}>
        {@render ingredient(s,soft,step>=6)}
      </g>
    {/if}
  {/each}
  {#if step===4 || step===6}
    {@const contact=ease(work,.01,.14)-ease(work,.85,.98)}
    {#if contact>0}<g opacity={Math.min(1,contact*4)}><WoodenSpoon x={146+53*Math.sin(work*4*Math.PI)} y={118+7*Math.cos(work*4*Math.PI)-39*(1-contact)} angle={26+19*Math.sin(work*4*Math.PI)} /></g>{/if}
    {#if step===6}<g opacity={ease(work,0,.13)}>{@render timer('3–4 min',work)}</g>{/if}
    <g opacity={step===4?.86*juice:.61*ease(work,.08,.28)}>{@render steam(158,91,p)}</g>
  {:else if step===5}{@render season(p)}
  {:else if step===7}
    {#if p<.35}<g opacity={1-ease(brothTime,.86,1)}>{@render cupPour(brothTime,202,62,177,120,'#ccab66',1,.84)}</g>{/if}
    {#if p>.30}
      {@const exit=ease(leafTime,.78,1)}
      {#if exit<1}<g transform="translate({155+51*exit} {64-37*exit}) rotate({27*ease(leafTime,.08,.36)}) scale(.89)" opacity={ease(p,.30,.34)*(1-exit)}>{@render spoon()}</g>{/if}
      {#each leaves as l,i (l)}
        {@const drop=ease(leafTime,.20+.16*i,.56+.16*i)}
        <g transform="translate({mix(151+8*i,146+l[0],drop)} {mix(62+2*i,120+l[1],drop*drop)}) rotate({mix(6+i*31,l[2],drop)})" opacity={ease(p,.30,.34)}>{@render bay()}</g>
      {/each}
    {/if}
    <g transform="translate(146 120) scale(1.12 .95)">{@render ripples(p,.45*ease(p,.65,.76))}</g>
    {@render cover(lid,ease(p,.66,.94))}
    <g opacity={ease(p,.66,.79)*.69}>{@render steam(223,102,p)}</g>
    <g opacity={ease(p,.68,.77)}>{@render timer('≈20 min',part(p,.68,.97))}</g>
  {:else if step===8}
    {@const time=part(p,.23,.93)*2}
    {@const appear=ease(p,.17,.28)}
    {@const exit=ease(p,.93,1)}
    {@const bx=66-102*exit}
    {@const by=64-12*exit}
    {#if appear>0}<g transform="translate({bx} {by}) scale(1.02)" opacity={appear}>{@render bowl()}</g>{/if}
    {#each leaves as l,i (l)}
      {@const t=part(time-i)}
      {@const carry=ease(t,.22,.71)}
      {@const release=ease(t,.73,.85)}
      {@const x=mix(146+l[0],bx+(i?7:-6),carry)}
      {@const y=mix(120+l[1],by-10,carry)-32*Math.sin(Math.PI*carry)+9*release}
      {@const grip=ease(t,.03,.21)-ease(t,.72,.84)}
      <g transform="translate({x} {y}) rotate({l[2]+(i?-24:24)*carry})">{@render bay()}</g>
      {#if t>0 && t<1}<g transform="translate({x} {y-25*(1-grip)-9*release}) rotate(-8) scale(.67)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>{/if}
    {/each}
    {@render cover(lid,1-lid)}
  {/if}
{/snippet}

{#snippet spread()}
  {@const tip=ease(p,.04,.24)*-.56}
  {@const exit=ease(p,.60,.78)}
  {@const flatten=part(p,.57,.93)}
  {@const spoonDown=ease(p,.52,.62)-ease(p,.90,.98)}
  <g transform="translate(160 121)">{@render greasedDish()}
    <ellipse cx={-19*(1-flatten)} cy={-1*(1-flatten)} rx={mix(46,104,flatten)*ease(p,.33,.62)} ry={mix(17,32,flatten)*ease(p,.33,.62)} fill="#c9b57d" stroke="none" />
  </g>
  {#if exit<1}<g transform="translate({180+186*exit} {65-47*exit}) rotate({tip*180/Math.PI}) scale(.55) translate(-49 -120)"><Skillet /></g>{/if}
  {#each filling as s (s.key)}
    {@const at=.225+.21*(1+s.x)/2+.035*s.order}
    {@const slip=ease(p,at-.14,at)}
    {@const fall=part(p,at,at+.16)}
    {@const dx=(97+panX(s))*.55*(1-slip)}
    {@const dy=panY(s)*.55*(1-slip)}
    {@const x=mix(141+36*s.x,160+dinX(s),flatten)}
    {@const y=mix(118+12*s.y-7*(1-s.x*s.x),121+dinY(s),flatten)}
    <g transform="translate({mix(180+dx*Math.cos(tip)-dy*Math.sin(tip),x,fall)} {mix(65+dx*Math.sin(tip)+dy*Math.cos(tip),y,fall*fall)}) rotate({s.angle*.72+tip*57*(1-fall)}) scale({mix(.55,1,fall)})">{@render ingredient(s,1,true)}</g>
  {/each}
  {#if spoonDown>0}<g opacity={Math.min(1,spoonDown*4)}><WoodenSpoon x={142+70*Math.sin(flatten*2.7*Math.PI)} y={118-36*(1-spoonDown)+6*Math.cos(flatten*3*Math.PI)} angle={30+14*Math.sin(flatten*3*Math.PI)} /></g>{/if}
{/snippet}

{#if step===11}{@render spread()}{:else}{@render cook()}{/if}
