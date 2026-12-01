<svelte:options namespace="svg" />
<script lang="ts">
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { scallion } from './SichuanEggplantFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { tuna, tunaTin } from './TunaNicoiseFood.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, mix, part, bowl, sieve } from './ZucchiniKitchen.svelte';
  import { onionSites, leafSites, fishSites, greens, filling } from './TunaAndEggBriksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet cook()}
  {@const onions=step===2}
  {@const tip=ease(p,onions?.22:.01,onions?.35:.10)-ease(p,onions?.53:.27,onions?.65:.39)}
  {@const go=ease(p,onions?.54:.27,onions?.70:.4)}
  {@const wilt=onions?0:ease(p,.31,.92)}
  {@const stirring=onions?part(p,.61,.90):part(p,.57,.74)}
  {@const orbit=stirring*2*Math.PI*(onions?1.7:1.35)}
  {@const lid=1-ease(p,.26,.4)+ease(p,.47,.56)-ease(p,.74,.83)+ease(p,.89,.99)}
  {@render burner(151,173,.34)}
  <g transform="translate(151 117)">{@render saucepan(id,onions?.67*ease(p,.045,.19):.67,'#d7bb68')}</g>
  {#if go<1 && (!onions || p>.15)}<g opacity={onions?ease(p,.15,.22):1} transform="translate({74-98*go} {62-66*go}) rotate({25*tip}) scale(.61 .8)">{@render plate()}</g>{/if}
  {#each onionSites as s (s.i)}
    {@const f=onions?ease(p,.29+s.i*.004,.44+s.i*.004):1}
    {@const slide=onions?ease(p,.26+s.i*.004,.32+s.i*.004):1}
    {@const baseX=151+50*s.x}
    {#if !onions || p>.15}<g opacity={onions?ease(p,.15,.22):1} transform="translate({mix(74+31*s.x+22*slide,baseX+4*Math.sin(orbit+s.i)*Math.sin(Math.PI*stirring),f)} {mix(61+6*s.y+12*slide,117+10*s.y,f*f)}) rotate({s.angle+12*stirring}) scale(.75 {onions?.75-.14*stirring:.61})">{@render scallion(s.i,f)}</g>{/if}
  {/each}
  {#if onions}
    <g transform="translate(-8 -4)">{@render oilBottle(p)}</g>
  {:else}
    {#each leafSites as s (s.i)}
      {@const fall=ease(p,.045+s.i*.007,.15+s.i*.007)}
      {@const slide=ease(p,.01+s.i*.007,.08+s.i*.007)}
      <g transform="translate({mix(74+34*s.x+18*slide,151+(49-5*wilt)*s.x+4*Math.sin(orbit+s.i)*Math.sin(Math.PI*stirring),fall)} {mix(58+6*s.y+10*slide,117+(11-2*wilt)*s.y-(1-s.x*s.x)*(12-9*wilt),fall*fall)}) rotate({s.angle+15*Math.sin(orbit)*Math.sin(Math.PI*stirring)}) scale(.83)">{@render spinach(wilt)}</g>
    {/each}
  {/if}
  {#if stirring>0 && stirring<1}
    {@const reach=ease(stirring,0,.13)-ease(stirring,.86,1)}
    <g opacity={reach}><WoodenSpoon x={151+39*Math.sin(orbit)} y={113+6*Math.cos(orbit)-45*(1-reach)} angle={33+14*Math.sin(orbit)}/></g>
  {/if}
  {#if !onions}<g transform="translate(151 117) scale(.67 .64) translate(-146 -120)">{@render cover(lid,wilt)}</g>{/if}
  {#if onions || lid>.75}<g opacity={onions?.48*ease(p,.65,.95):.48*wilt}>{@render steam(141,90,p)}</g>{/if}
{/snippet}

{#snippet drops(x:number,y:number,dy:number,t:number,strength:number)}
  {#if strength>0}
    {#each [-9,0,8] as dx,i (dx)}
      {@const f=(t*4+.32*i)%1}
      <path d="M0 -3 Q-3 1 -2 2 Q0 5 2 2 Q3 1 0 -3Z" transform="translate({x+dx} {y+dy*f*f}) scale(.85)" fill="#93ae75" stroke="#71895e" stroke-width=".7" opacity={strength*Math.sin(Math.PI*f)}/>
    {/each}
  {/if}
{/snippet}

{#snippet drain()}
  {@const tip=ease(p,.07,.30)-ease(p,.57,.72)}
  {@const out=ease(p,.58,.77)}
  {@const x=84+32*tip-148*out}
  {@const y=65-98*out}
  {@const angle=tip*46*Math.PI/180}
  <g transform="translate(178 165) scale(.65)">{@render bowl()}<ellipse rx={45*ease(p,.28,.8)} ry={5*ease(p,.28,.8)} fill="#92a36c" stroke="none"/></g>
  {@render drops(177,134,30,p,ease(p,.21,.38)-ease(p,.65,.98))}
  <g transform="translate(177 104) scale(.80)">{@render sieve()}</g>
  <g transform="translate({x} {y}) rotate({46*tip}) scale(-.77 .77)">{@render saucepan(id,0,'')}</g>
  {#each [...onionSites,...leafSites] as s,k (k)}
    {@const slide=ease(p,.1+(k%17)*.009,.24+(k%17)*.009)}
    {@const fall=ease(p,.24+(k%17)*.009,.41+(k%17)*.009)}
    {@const ox=mix(38*s.x,48,slide)}
    {@const oy=mix(7*s.y-2,0,slide)}
    <g transform="translate({mix(x+ox*Math.cos(angle)-oy*Math.sin(angle),177+38*s.x,fall)} {mix(y+ox*Math.sin(angle)+oy*Math.cos(angle),103+6*s.y-4*(1-s.x*s.x),fall*fall)}) rotate({s.angle+25*Math.sin(fall*Math.PI)}) scale(.61)">{#if k<onionSites.length}{@render scallion(s.i,1)}{:else}{@render spinach(1)}{/if}</g>
  {/each}
  <g opacity={.75*(1-ease(p,.45,.92))}>{@render steam(164,86,p)}</g>
{/snippet}

{#snippet squeeze()}
  {@const press=ease(p,.09,.24)-.48*ease(p,.27,.39)+.48*ease(p,.39,.52)}
  {@const lift=ease(p,.54,.67)-ease(p,.73,.85)}
  {@const move=ease(p,.61,.83)}
  {@const release=ease(p,.81,.9)}
  {@const away=ease(p,.91,.99)}
  {@const gx=mix(84,224,move)}
  {@const gy=mix(103,125,move)-44*lift}
  <g transform="translate(84 160) scale(.64)">{@render bowl()}<ellipse rx="34" ry="5" fill="#94a573" stroke="none"/></g>
  {@render drops(84,130,28,p,ease(p,.14,.26)-ease(p,.51,.63))}
  <g transform="translate(84 104) scale(.74)">{@render sieve()}</g>
  <g transform="translate(224 126) scale(.94)">{@render bowl()}</g>
  <g transform="translate({gx} {gy}) scale({.72-.37*press+.30*release} {.77-.18*press+.15*release})">{@render greens(1)}</g>
  <g opacity={1-away} transform="translate({gx+42*away} {gy-48*(1-ease(p,.01,.14))-53*away}) scale(1.38)">{@render tongs(1-press+release)}</g>
{/snippet}

{#snippet combine()}
  {@const stir=part(p,.68,.96)}
  {@const swirl=stir*2*Math.PI*1.65}
  {@const turn=ease(p,.045,.12)-ease(p,.245,.31)}
  {@const leave=ease(p,.235,.32)}
  {@const mixed=ease(stir,.2,.96)}
  <g transform="translate(157 119) scale(1.25 1.24)">{@render bowl()}</g>
  <g transform="translate(157 119) scale({.96-.3*mixed} .98)" opacity={1-mixed}>{@render greens(1)}</g>
  {#if leave<1}<g transform="translate({71-105*leave} {68-54*leave}) rotate({50+83*turn}) scale(.86)">{@render tunaTin(1-ease(p,.09,.25))}</g>{/if}
  <g opacity={1-mixed}>
    {#each fishSites as s (s.i)}
      {@const fall=ease(p,.075+s.i*.007,.17+s.i*.007)}
      {#if fall>0}<g transform="translate({mix(71,131+s.x*28+14*Math.sin(swirl)*stir,fall)} {mix(68,116+s.y*11,fall*fall)}) rotate({s.angle+stir*90}) scale(.72)">{@render tuna(s.i)}</g>{/if}
    {/each}
    {#each [145,188] as x,i (x)}
      {@const egg=part(p,.255+.10*i,.425+.10*i)}
      {@const fall=ease(egg,.26,.65)}
      {#if egg>0 && egg<1}<g transform="translate({x} 60) scale(.72) translate(-179 -58)">{@render shells(egg)}</g>{/if}
      {#if fall>0}<g transform="translate({x+8*Math.sin(swirl)*stir} {mix(61,119,fall*fall)}) scale({.56+.31*fall} {.6+.50*Math.sin(fall*Math.PI)})">{@render eggContents()}</g>{/if}
    {/each}
  </g>
  {@const dash=part(p,.48,.60)}
  {#if dash>0 && dash<1}
    <g transform="translate(174 74) rotate({35+24*Math.sin(Math.PI*dash)})" opacity={ease(dash,0,.15)-ease(dash,.82,1)}>
      <path d="M-3 0 h6 v-9 l5 -5 v-25 q0 -3 -4 -3 h-8 q-4 0 -4 3 v25 l5 5Z" fill="#bd5540" stroke="#814237" stroke-width="1.5"/><path d="M-8 -31 h16 v13 H-8Z" fill="#eac686" stroke="none"/><path d="M-5 -22 q5 4 9 -5 q-5 5 -9 5" fill="#b93728" stroke="#a33a29" stroke-width="1"/>
    </g>
    {#each [0,1] as i (i)}{@const f=part(dash,.22+i*.2,.55+i*.2)}{#if f>0 && f<1}<ellipse cx="174" cy={mix(74,114,f*f)} rx="2.3" ry="3.2" fill="#bc4530" stroke="none"/>{/if}{/each}
  {/if}
  <ellipse cx="174" cy="115" rx={5*ease(dash,.5,.9)} ry="2.2" fill="#b85133" stroke="none" opacity={1-mixed}/>
  {@render season('salt',part(p,.545,.66),115,119)}{@render season('pepper',part(p,.594,.71),191,119)}
  {#if mixed>0}<g transform="translate(157 119) scale({2.28+.28*mixed} 1.15)" opacity={mixed}>{@render filling()}</g>{/if}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.1)-ease(stir,.85,1)}
    <g opacity={reach}><WoodenSpoon x={156+48*Math.sin(swirl)} y={116+9*Math.cos(swirl)-42*(1-reach)} angle={36+17*Math.sin(swirl)}/></g>
  {/if}
{/snippet}

{#if step===2 || step===3}{@render cook()}{:else if step===4}{@render drain()}{:else if step===7}{@render squeeze()}{:else if step===8}{@render combine()}{/if}
