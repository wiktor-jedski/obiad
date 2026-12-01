<svelte:options namespace="svg" />
<script lang="ts">
  import RiceNoodlePrep from './RiceNoodlePrep.svelte';
  import NoodleNest from './NoodleNest.svelte';
  import { bowl } from './KitchenWok.svelte';
  import { ease, part, spoon } from './ZucchiniKitchen.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { soy, oyster, sauce } from './BeefAndBroccoliStirFryFood.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id=$props.id();
</script>

{#if step===1}
  <!-- Keep the shared hot-water action, but use the noodle packet's directions
       in place of its recipe-specific minute counter. -->
  <clipPath id="{id}-prep"><rect x="99" width="221" height="200"/></clipPath>
  <g clip-path="url(#{id}-prep)"><RiceNoodlePrep action="soak" minutes={2} progress={p}/></g>
  <g transform="translate(66 81) rotate(-8)">
    <path d="M-24 -38 l5 2 4 -2 5 2 5 -2 5 2 5 -2 5 2 4 -2 5 2 5 -2 -1 75 -5 -2 -5 2 -5 -2 -5 2 -5 -2 -5 2 -4 -2 -5 2 -5 -2 -4 2Z" fill="#d5a361" stroke="#88683e"/>
    <rect x="-19" y="-24" width="40" height="26" rx="4" fill="#6e9290"/>
    <g transform="translate(1 -10) rotate(-8) scale(.43 .65)"><NoodleNest bend={0}/></g>
    <rect x="-17" y="8" width="36" height="20" rx="2" fill="#f2e7c7" stroke="none"/>
    <path d="M-13 18 h11 q-1 6 -5.5 6 q-4.5 0 -5.5 -6 M-10 15 q-2 -2 0 -4 M-6 15 q-2 -2 0 -4 M2 13 h12 M2 17 h10 M2 21 h12" fill="none" stroke="#79694f" stroke-width="1.25"/>
  </g>
{:else if step===2}
  {@const t=part(p,0,.79)}
  {@const aside=ease(p,.80,.97)}
  <defs>
    <g id="{id}-drain"><RiceNoodlePrep action="drain" minutes={2} progress={t}/></g>
    <clipPath id="{id}-upper"><rect width="320" height="94"/></clipPath>
    <clipPath id="{id}-lower"><rect y="94" width="320" height="106"/></clipPath>
  </defs>
  {#if aside===0}<use href="#{id}-drain"/>
  {:else}
    <g transform="translate({-84*aside} {-42*aside})" opacity={1-aside}><use href="#{id}-drain" clip-path="url(#{id}-upper)"/></g>
    <g transform="translate({17*aside} {12*aside-9*Math.sin(Math.PI*aside)})"><use href="#{id}-drain" clip-path="url(#{id}-lower)"/></g>
  {/if}
{:else if step===3}
  {@const a=part(p,0,.19)}
  {@const b=part(p,.19,.38)}
  {@const c=part(p,.38,.53)}
  {@const sugar=part(p,.53,.73)}
  {@const stir=part(p,.72,.98)}
  {@const blended=ease(stir,.1,.79)}
  {@const amount=.48*ease(a,.23,.81)+.48*ease(b,.24,.81)+.04*ease(c,.28,.75)}
  <g transform="translate(160 124) scale(2.07 1.77)">{@render bowl(sauce,amount)}</g>
  {#if b>0 && blended<1}<path d="M171 122 q6 -5 19 -2 q12 3 6 6 q-11 5 -30 2 q-8 -3 5 -6Z" fill={oyster} stroke="none" transform="translate(173 123) scale({ease(b,.25,.79)}) translate(-173 -123)" opacity={1-blended}/>{/if}
  {#if a<1}{@render cupPour(a,138,67,140,123,soy,.8,.70)}
  {:else if b<1}{@render cupPour(b,176,67,177,123,oyster,.8,.70)}
  {:else if c<1}<g transform="translate(156 123) scale(.70) translate(-156 -123)">{@render spoonPour(c,156,123,'#b78349',false)}</g>{/if}
  {#if p>=.53 && blended<1}<g opacity={1-blended}>{@render powder(sugar,148,123,'#fff2cd')}</g>{/if}
  {#if p<.73}
    <!-- Ingredient pictograms distinguish the two equal measures of dark sauce. -->
    <g transform="translate(82 82)" stroke-width="1.45">
      {#if p<.19}
        <path d="M-14 3 Q-12 -7 -1 -7 Q7 -11 15 -7 Q14 3 2 7 Q-9 12 -14 3Z" fill="#94ae62" stroke="#63774a"/>
        <g fill="#d5d899" stroke="#839054"><ellipse cx="-7" cy="3" rx="3.4" ry="2.7"/><ellipse cx="1" cy="0" rx="3.4" ry="2.7"/><ellipse cx="9" cy="-4" rx="3.4" ry="2.7"/></g>
      {:else if p<.38}
        <path d="M-14 7 Q-19 1 -12 -6 L-9 -5 Q-8 -13 -1 -10 Q6 -13 9 -7 Q18 -6 15 1 L7 9 L-3 11Z" fill="#b2a898" stroke="#756859"/><path d="M-11 4 Q-10 -4 -2 -5 Q7 -8 10 -3 Q12 4 2 7 Q-7 11 -11 4Z" fill="#f2d6ae" stroke="#8f806b"/>
      {:else if p<.53}
        <path d="M-16 0 Q-6 -12 7 -3 L14 -9 L13 7 L7 2 Q-6 12 -16 0Z" fill="#94b3ac" stroke="#536e69"/><circle cx="-9" cy="-1.6" r="1.35" fill="#42453d" stroke="none"/>
      {:else}
        <path d="M-14 -3 l8 -5 8 3 -1 9 -8 4 -8 -4Z M2 1 l8 -5 7 3 -1 8 -8 4 -6 -3Z" fill="#fff0cc" stroke="#af9977"/>
      {/if}
    </g>
  {/if}
  {#if stir>0 && stir<1}
    {@const dip=ease(stir,0,.12)-ease(stir,.88,1)}
    {@const angle=4*Math.PI*part(stir,.12,.88)}
    <g transform="translate(160 123) scale(1 .26) rotate({angle*180/Math.PI})" opacity={dip*(1-.75*blended)} stroke="#c19769" stroke-width="4" fill="none"><path d="M-34 -8 Q-12 -32 23 -19 Q46 -5 23 10 Q7 19 -8 10"/></g>
    <g transform="translate({160+33*Math.cos(angle)+14*(1-dip)} {123+5*Math.sin(angle)-27*(1-dip)}) scale(.83)" opacity={dip}>{@render spoon()}</g>
  {/if}
{/if}
