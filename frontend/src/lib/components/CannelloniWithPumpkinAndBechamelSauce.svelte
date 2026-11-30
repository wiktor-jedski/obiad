<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose, shavings } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const flour=sites(47), cheese=sites(33);
  const melt=$derived(step===13?ease(p,.24,.89):1);
  const flourIn=$derived(step===14?part(p,0,.53):step>14?1:0);
  const cooked=$derived(step===14?ease(p,.56,.95):step>14?1:0);
  const milk=$derived(step===15?ease(p,.21,.78):step>15?1:0);
  const thick=$derived(step===16?ease(p,.20,.83):step>16?1:0);
  const addCheese=$derived(step===18?part(p,0,.60):0);
  const melting=$derived(step===18?ease(p,.43,.90):0);
  const sauce='#f6e8c6';
  const stir=$derived(step===14?part(p,.17,.97):step===15?part(p,.015,.98):step===16?part(p,.015,.65):step===18?part(p,.35,.98):0);
  const angle=$derived(4*Math.PI*stir);
  const wave=$derived(.84*Math.sin(angle));
</script>

{@render burner(160,182,.68)}
{@render pan(160,113,'#756d60')}
{#if melt>0}
  <ellipse cx="160" cy="114" rx={79*Math.sqrt(melt)} ry={17.2*Math.sqrt(melt)} fill="#e9b64d" stroke="#d5a94b" stroke-width="1.25" />
  <path d="M94 115q13 6 29 5m56-19q13-.3 23 3" fill="none" stroke="#ffdf79" stroke-width="1.6" opacity={melt} />
{/if}
{#if step===13}
  {@const drop=ease(p,.025,.24)}
  {#if melt<1}<g transform="translate(160 {mix(62,112,drop)}) scale({1.38*(1-melt)} {1.38*(1-melt)*(1-.3*melt)})">{@render butter()}</g>{/if}
  {@render bubbles(p,160,113,66,12,.54*melt)}
{:else}
  {@const paste=step===14?ease(p,.28,.60):1}
  {#if paste>0}
    <g transform="translate(160 113) scale({.36+.64*paste} {.39+.61*paste})" opacity={paste}>
      <path d="M-74 -1Q-68 -12 -41 -11Q-19 -19 6 -14Q32 -17 49 -10Q73 -9 76 1Q76 9 50 12Q20 19 -3 14Q-31 19 -47 11Q-76 10 -74 -1Z" fill={`hsl(${46-9*cooked} 68% ${81-16*cooked}%)`} stroke="#bf995e" stroke-width="1.25" />
      <path d="M-62 0q14 -9 35 -7m21 14q24 2 44 -4m-20 -11q15 -1 25 3" stroke={cooked>.6?'#ebc382':'#f1deb0'} fill="none" stroke-width="2.7" />
    </g>
  {/if}
  {#if step===14}
    {#if flourIn<.92}<g transform={tipPose(Math.min(flourIn,.85),151,64,41,71)} opacity={1-ease(flourIn,.81,.92)}>{@render bowl()}</g>{/if}
    {#each flour as s (s.i)}
      {@const disperse=ease(p,.29+s.i*.004,.60+s.i*.003)}
      {#if disperse<1}<g transform={feedPose(flourIn,151,64,41,s.x*.81,s.y*.60,s.i/46,152+s.x*33,112+s.y*7)} opacity={1-disperse}>
        <path transform="rotate({s.angle}) scale({1-.4*disperse})" d="M-6 2Q-8 -2 -5 -3Q-3 -7 0 -4Q5 -6 6 -2Q10 1 4 3Q0 5 -6 2Z" fill="#faf1d9" stroke="#ded0aa" stroke-width=".65" />
      </g>{/if}
    {/each}
  {/if}
  {#if milk>0}
    <g transform="translate({mix(174,160,milk)} 113) scale({Math.sqrt(milk)})">
      <ellipse rx="80.6" ry="18.4" fill={sauce} stroke="#c8ae7e" stroke-width="1" />
      <path d="M-65 -4q11 -5 28 -6m57 23q19 -1 29 -6" stroke="#fffae7" fill="none" stroke-width="2.2" />
      {#if thick>0}<g opacity={thick} fill="none"><path d="M-56 2q19 -10 42 -5t40 .5q15 -5 29 -4M-39 6q14 5 31 1" stroke="#dec79b" stroke-width="2.5" /><path d="M-54 1q17 -8 34 -5m42 3 12 -3" stroke="#fff6dd" stroke-width="2.5" /></g>{/if}
    </g>
  {/if}
  {#if step===15}
    <g opacity={1-ease(p,.86,.98)}>{@render cupPour(p,184,59,174,113,'#faf6e9',1,.98)}</g>
  {:else if step===16}
    {@render bubbles(p,160,113,68,13,.4*(1-.5*thick))}
    <g transform="translate(151 96)">{@render steam(p,.45+.26*thick)}</g>
  {:else if step>=17}
    {@render seasoning(step===17?part(p,0,.5):1,'salt',135,113,31)}
    {#if step===18 || p>=.49}{@render seasoning(step===17?part(p,.49,.98):1,'nutmeg',175,113,44)}{/if}
  {/if}
  {#if step===18}
    {#if addCheese<.92}<g transform={tipPose(Math.min(addCheese,.85),155,63,38,71)} opacity={1-ease(addCheese,.81,.92)}>{@render bowl()}</g>{/if}
    {#each cheese as s (s.i)}
      {@const turn=wave+melting*.55}
      {#if melting<1}<g transform={feedPose(addCheese,155,63,38,s.x,s.y,s.i/32,160+66*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),113+12*(s.y*Math.cos(turn)+s.x*Math.sin(turn)))} opacity={1-melting}>
        <g transform="rotate({s.angle+turn*24}) scale({1-.4*melting})">{@render shavings(s.i)}</g>
      </g>{/if}
    {/each}
  {/if}
  {#if step===14 || step===15 || step===16 || step===18}
    {@const enter=ease(stir,0,.08)}
    {@const lift=step===16?ease(p,.65,.82):ease(stir,.91,1)}
    {@const x=160+46*Math.cos(angle)+17*(1-enter)+8*lift}
    {@const y=113+11*Math.sin(angle)-27*(1-enter)-28*lift}
    {#if enter>0 && (lift<1 || step===16)}
      {#if step===15}<g transform="translate({x} {y}) rotate({-17+19*Math.sin(angle)})" opacity={enter*(1-lift)}><BalloonWhisk /></g>
      {:else}
        <g opacity={enter*(step===16?1:1-lift)}>
          {#if step===16 && lift>0 && p<.95}
            {@const tail=ease(p,.84,.95)}
            <path d="M{x-2} {y+3+22*tail}Q{x-4} 103 {x-5} 113" stroke="#d1bc93" stroke-width={5*(1-tail)} fill="none" />
            <path d="M{x-2} {y+3+22*tail}Q{x-4} 103 {x-5} 113" stroke={sauce} stroke-width={3.1*(1-tail)} fill="none" />
          {/if}
          <WoodenSpoon {x} {y} angle={26+18*Math.sin(angle)} />
          {#if step===16 && lift>0}<g transform="translate({x} {y}) rotate({26+18*Math.sin(angle)})" opacity={lift}><path d="M-7 1Q-8 -7 -4 -12Q-1 -16 3 -12Q9 -5 7 0Q1 8 -7 1Z" fill={sauce} stroke="#bca780" stroke-width="1.1" /><path d="M-3 -9q-3 5 -1 7" fill="none" stroke="#fff9e4" stroke-width="1.5" /></g>{/if}
        </g>
      {/if}
    {/if}
  {/if}
{/if}
