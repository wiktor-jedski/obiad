<svelte:options namespace="svg" />

<script lang="ts">
  import ChickenBreast from './ChickenBreast.svelte';
  import CubeChicken from './CurryRiceWithChickenPrep.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { meat, morsel } from './ChickenInChineseStyleWithPeanutsFood.svelte';
  import Alliums from './ChickenInChineseStyleWithPeanutsAlliums.svelte';
  import HeatOil from './PattayaWok.svelte';
  import WokScenes from './ChickenInChineseStyleWithPeanutsWok.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id = $props.id();
  const moisture=[[105,119],[123,112],[136,100],[150,119],[177,132],[192,141]];
</script>

{#snippet blot()}
  {@const press=ease(p,.08,.23)-ease(p,.31,.43)+ease(p,.48,.62)-ease(p,.71,.83)}
  {@const next=ease(p,.32,.48)}
  {@const leave=ease(p,.74,.98)}
  <g style="filter:hue-rotate(133deg) saturate(.35)">{@render board()}</g>
  <g transform="translate(-25 0)">
    <path d="M101 120 q-5 -2 -10 3 q-8 9 -19 6 q4 10 16 6 l13 -6Z" fill="#f2d8be" stroke="#b59080" stroke-width="1.3" />
    <ChickenBreast />
    {#each moisture as xy,i (xy)}
      <ellipse cx={xy[0]} cy={xy[1]} rx="3.4" ry="1.8" fill="#ffe8df" stroke="#d3a39c" stroke-width=".65" opacity={1-ease(p,i<3?.2:.59,i<3?.28:.68)} />
    {/each}
    <g transform="translate({118+56*next+38*leave} {59+54*press+13*next-23*leave}) rotate({-11+18*next}) scale(.89 {1.16-.24*press})" opacity={1-ease(p,.92,1)}>
      {@render towel(.48*ease(p,.21,.29)+.52*ease(p,.6,.7))}
    </g>
  </g>
{/snippet}

{#snippet chickenBowl()}
  {@const garlic=step===3}
  {@const reframe=garlic?ease(p,0,.18):1}
  {@const crush=garlic?part(p,.18,.97):1}
  {@const toss=garlic?0:part(p,.4,.94)*3}
  {@const f=toss-Math.min(2,Math.floor(toss))}
  {@const rock=toss>0 ? Math.sin(2*Math.PI*f) : 0}
  {@const flight=toss>0 ? Math.sin(Math.PI*part(f,.17,.91)) : 0}
  {@const coat=ease(toss,.18,2.7)}
  {@const cx=mix(251,156,reframe)}
  {@const cy=mix(127,133,reframe)}
  <g transform="translate({cx+9*rock} {cy-5*flight}) rotate({-12*rock})">
    <g transform="scale({mix(.66,1.08,reframe)} {mix(.86,.95,reframe)})">{@render bowl()}</g>
    {#each meat as s (s.i)}
      {@const c=s.i%4}
      {@const r=Math.floor(s.i/4)}
      {@const x=mix((c-1.5)*16+(r%2?4:-3),(c-1.5)*24+(r%2?4:-3),reframe)}
      {@const y=mix(-10+r*7+(c%2)*2,-12+r*8+(c%2)*3,reframe)}
      <g transform="translate({x+(c%2?7:-9)*flight} {y-(21+6*((r+c)%3))*flight}) rotate({(c*17+r*21)%46-23+flight*(c%2?35:-24)}) scale({mix(r===0&&c===3?.48:.78,r===0&&c===3?.77:1.04,reframe)})">
        {@render morsel('chicken',s.i,0,coat,0)}
        {#if coat>0}<path d="M-3 -3 q1 -2 3 -1 l1 1 -3 1Z" fill="#e9d3a0" stroke="none" opacity={coat} />{/if}
      </g>
    {/each}
    {#each [0,1] as i (i)}
      {@const drop=ease(2*crush-i,.65,.76)}
      {#if drop>0 && coat<1}<g transform="translate({-5+i*10} {-8-20*flight}) scale({.61*drop*(1-coat)})">{@render garlicMash()}</g>{/if}
    {/each}
    {#if !garlic && coat<1}
      <g transform="translate(-156 {-133-20*flight})" opacity={1-coat}>{@render powder(part(p,.01,.405),155,123,'#fffae7')}</g>
    {/if}
  </g>
  {#if garlic}
    <!-- Keep the approved press and falling garlic, substituting the chicken bowl below the holes. -->
    <clipPath id="{id}-press"><rect x="0" y="0" width="320" height="122" /></clipPath>
    <g transform="translate({cx} {cy-10-99*(1-reframe)}) translate(-145 -122)" opacity={reframe}>
      <g clip-path="url(#{id}-press)"><GarlicPress step={8} progress={crush} /></g>
    </g>
  {/if}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render blot()}
  {:else if step===2}
    {@const widen=ease(p,.19,.40)-ease(p,.745,.98)}
    <g transform="translate({22.4*widen} {45*widen}) scale({1-.14*widen})"><CubeChicken step={3} progress={p} /></g>
  {:else if step===3 || step===4}{@render chickenBowl()}
  {:else if step>=5 && step<=7}<Alliums {step} progress={p} />
  {:else if step===8}<HeatOil step={6} progress={p} />
  {:else if step>=9 && step<=13}<WokScenes {step} progress={p} />
  {/if}
</g>
