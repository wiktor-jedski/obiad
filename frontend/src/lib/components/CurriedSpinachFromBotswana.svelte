<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CurriedSpinachFromBotswanaPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import OilScene from './RiceWithMincedMeatAndBroccoli.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { onions as onionDie } from './KaspressknodelCheeseDumplingsFood.svelte';
  import { sites, pourWater } from './MejadraKitchen.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { masala } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const dice = sites(36), tomatoes = sites(24), greens = sites(46).sort((a,b) => a.y-b.y);
  const spoons = [121, 164];
  const leafEdges = ['M-21 -20H5L-2 17H-21Z','M-3 -18H23V18H3Z','M-12 -17H14L8 16H-8Z'];
  const load = $derived(part(p, 0, step === 6 ? .36 : .40));
  const fry = $derived(step === 4 ? ease(p,.34,.94) : 1);
  const spice = $derived(step === 5 ? ease(p,.58,.90) : +(step > 5));
  const water = $derived(part(p,.30,.62));
  const pulp = $derived(step === 6 ? ease(p,.58,.97) : +(step === 7));
  const wilt = $derived(step === 7 ? ease(p,.44,.96) : 0);
  const stir = $derived(step === 4 ? part(p,.31,.89) : step === 5 ? part(p,.56,.89) : step === 6 ? part(p,.47,.86) : part(p,.32,.88));
  const orbit = $derived(part(stir,.10,.89)*4*Math.PI);
  const swing = $derived(.54*Math.sin(orbit));
  const cs = $derived(Math.cos(swing));
  const sn = $derived(Math.sin(swing));
</script>

{#snippet pouringDish(rim: number)}
  {#if load < 1}<g transform={tipPose(load,116,54,rim,71)}>{@render bowl()}</g>{/if}
{/snippet}

{#snippet onionLayer()}
  {#each dice as s (s.i)}
    {@const x = 146+78*(s.x*cs-s.y*sn)}
    {@const y = 120+23*(s.x*sn+s.y*cs)}
    <g transform={step === 4 ? feedPose(load,116,54,41,s.x,s.y,s.i/35,x,y) : `translate(${x} ${y})`}>
      <g transform="rotate({s.angle+26*swing}) scale(.98 {1-.23*fry})" opacity={1-.43*pulp}>
        {@render onionDie((.55+.18*(s.i%3))*fry)}
        {#if spice > 0}<path d="M-4 -2 L0 -5 L5 -3 V3 L1 5 L-4 3Z" fill="#d49832" stroke="#a87936" stroke-width=".9" opacity={spice*.73}/>{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet seasonOnion()}
  <g opacity={1-spice}>
    {#each spoons as x,i (x)}
      {@const t = (p-.215*i)/.215}
      {#if t >= 0}
        {@render powder(t,x,119+i*5,'#e1a340',true)}
        {@const deposited = ease(t,.47,.86)}
        {#if deposited > 0}<path transform="translate({x} {119+i*5}) scale({deposited*(1+spice)} {deposited*(1-.5*spice)})" d="M-9 1Q-7 -2 -5 -2Q-1 -6 3 -3Q7 -3 10 1Q4 4 -9 1Z" fill="#d59b35" stroke="#af7f36" stroke-width=".9" />{/if}
      {/if}
    {/each}
    {#if p >= .425}{@render seasoning(part(p,.425,.645),'salt',151,121,30)}{/if}
  </g>
{/snippet}

{#snippet tomatoLayer()}
  {#each tomatoes as s (s.i)}
    {@const x = 146+79*(s.x*cs-s.y*sn)}
    {@const y = 120+23*(s.x*sn+s.y*cs)}
    {@const soft = pulp*(.62+.19*(s.i%3))}
    <g transform={step === 6 ? feedPose(load,116,54,43,s.x,s.y,s.i/23,x,y) : `translate(${x} ${y})`}>
      <g transform="rotate({s.angle*.72+22*swing}) scale({.83+.18*soft} {.9-.52*soft})" opacity={1-.62*soft}>{@render chunk('tomato')}</g>
    </g>
  {/each}
{/snippet}

{#snippet spinachLayer()}
  <defs>
    <g id="{id}-fresh">{@render spinach(0)}</g>
    <g id="{id}-soft" transform="scale({1/.7} {1/.47})">{@render spinach(1)}</g>
    {#each leafEdges as edge,i (edge)}<clipPath id="{id}-leaf-{i}"><path d={edge} /></clipPath>{/each}
  </defs>
  {#each greens as s (s.i)}
    {@const x = 146+(78-4*wilt)*(s.x*cs-s.y*sn)}
    {@const height = (1-s.x*s.x-s.y*s.y)*(17-14*wilt)}
    {@const y = 118+(23-2*wilt)*(s.x*sn+s.y*cs)-height}
    <g transform={feedPose(load,116,54,48,s.x,s.y,s.i/45,x,y)}>
      <g transform="rotate({s.angle*2.7+29*swing+((s.i%3)-1)*19*wilt}) scale({.91-.17*wilt} {.88-.41*wilt})">
        <g clip-path="url(#{id}-leaf-{s.i%3})">
          <use href="#{id}-fresh" />
          {#if wilt > 0}<use href="#{id}-soft" opacity={wilt} />{/if}
        </g>
      </g>
    </g>
  {/each}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}<OnionPrep action="dice" progress={p} />
  {:else if step === 2}<Prep progress={p} />
  {:else if step === 3}<OilScene step={11} progress={p} />
  {:else if step >= 4 && step <= 7}
    {@render burner(146,169,.77)}<Skillet />
    {@render oil(.57*2**.68,1,p)}
    {#if spice > 0}<ellipse cx="146" cy="120" rx="71" ry="17" fill="#cd8c30" stroke="none" opacity={spice*.68} />{/if}
    {#if step === 6}
      {@const pool = ease(water,.2,.77)}
      {#if pool > 0}
        <ellipse cx={mix(165,146,pool)} cy="120" rx={86*Math.sqrt(pool)} ry={24*Math.sqrt(pool)} fill="#d5b16a" stroke="#e9c88b" stroke-width="1.1" opacity={pool*(1-pulp)*.76} />
      {/if}
    {/if}
    {#if pulp > 0}<g transform="translate(146 120)">{@render masala(pulp,.65,.3*pulp)}</g>{/if}
    {#if step === 4}{@render pouringDish(41)}{/if}
    {@render onionLayer()}
    {#if step === 5}{@render seasonOnion()}{/if}
    {#if step >= 6}
      {#if step === 6}{@render pouringDish(43)}{/if}
      {@render tomatoLayer()}
      {#if step === 6 && water > 0 && water < 1}{@render pourWater(water,169,121,.25)}{/if}
    {/if}
    {#if step === 7}{@render pouringDish(48)}{@render spinachLayer()}{/if}
    {@render bubbles(p,146,119,78,20,step === 4 ? .35*fry : step === 5 ? .3 : .63*pulp)}
    <g opacity={step === 4 ? .30*fry : step === 5 ? .30 : .32+.39*pulp}>{@render steam(141,91,p)}</g>
    {#if stir > 0 && stir < 1}
      {@const dip = ease(stir,0,.1)-ease(stir,.89,1)}
      <g opacity={dip}><WoodenSpoon x={146+53*Math.cos(orbit)} y={120+13*Math.sin(orbit)-24*(1-dip)} angle={22+16*Math.cos(orbit)} /></g>
    {/if}
    {#if step >= 6}
      {@const elapsed = part(p,step === 6 ? .59 : .43,.97)}
      {#if elapsed > 0}<g transform="translate(220 0)" opacity={ease(elapsed,0,.16)}>{@render timer(step === 6 ? '5–7 min' : '7–10 min',elapsed)}</g>{/if}
    {/if}
  {/if}
</g>
