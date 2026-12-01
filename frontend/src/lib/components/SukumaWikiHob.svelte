<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  export { strip };
  const onions = sites(52);
  const greens = sites(78).sort((a,b) => a.y-b.y);
  const oilAmount = .57*2**.68;
  const ribbons = [
    'M-14 3 Q-12 -1 -9 -.5 Q-7 1 -5 -1 L-3 -3 Q-1 -5 2 -2 Q4 .5 7 -3 Q9 -6 13 -5 L15 -4 L12 -1 Q10 -2 8 1 Q5 5 1 2 Q-1 0 -3 2 Q-5 5 -9 3 Q-11 2 -12 6Z',
    'M-13 0 Q-8 -5 -4 -2 Q-1 0 2 -1 Q6 -4 10 -2 Q12 -.6 15 -2 L13 1 Q11 3 8 1 Q6 0 4 2 Q0 5 -4 2 Q-7 0 -10 3Z',
    'M-13 -2 Q-10 -5 -6 -2 L-2 2 Q0 3 3 .3 Q5 -2 8 -1 L14 -3 L15 -.5 L10 2 Q7 .5 5 3 Q1 8 -4 4 L-8 0 Q-10 -1 -12 1Z'
  ];
</script>

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { steam, cover } from './ChickenCouscousTools.svelte';
  import { bubbles, cupPour } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { timer } from './PadThai.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const feed = $derived(part(p,.01,.43));
  const fry = $derived(step === 5 ? ease(p,.32,.94) : 1);
  const wilt = $derived(step < 7 ? 0 : step === 7 ? ease(p,.43,.97)*.76 : step === 8 ? .76 : .76+.24*ease(p,.12,.94));
  const lower = $derived(step === 7 ? ease(p,.05,.30) : +(step > 7));
  const lidLift = $derived(step === 7 ? 1-ease(p,.23,.55) : ease(p,.02,.22));
  const salt = $derived(part(p,.22,.46));
  const pour = $derived(part(p,.46,.74));
  const cream = $derived(step < 8 ? 0 : step === 8 ? ease(pour,.22,.81) : 1);
  const blend = $derived(step === 8 ? ease(p,.74,.96) : +(step > 8));
  const thick = $derived(step === 9 ? ease(p,.05,.95) : 0);
  const stir = $derived(step === 5 ? part(p,.30,.90) : step === 6 ? part(p,.32,.91) : step === 8 ? part(p,.71,.96) : step === 9 ? part(p,.06,.91) : 0);
  // Two sweeps separated by a pause, so the occasional stirring reads differently from folding in the kale.
  const turn = $derived(step === 6 || step === 8 ? 2*ease(stir,.12,.87) : ease(stir,.12,.41)+ease(stir,.51,.86));
  const phase = $derived(turn*2*Math.PI);
  const twist = $derived(.63*Math.sin(phase));
  const cos = $derived(Math.cos(twist));
  const sin = $derived(Math.sin(twist));
  const creamColor = '#fff2d6';
</script>

{#snippet strip(i: number, wilt: number, dressed: number)}
  <path d={ribbons[i%3]} fill={`hsl(${117-9*wilt} ${36-9*wilt}% ${37-9*wilt+3*(i%4)+7*dressed}%)`} stroke={`hsl(117 25% ${24-4*wilt+10*dressed}%)`} stroke-width="1" />
  {#if i%3 === 0}<path d="M-10 1.3q2 -2 5 -1.5l4 -2q2 -.8 4 1" stroke="#9ab27b" stroke-width="1.15" opacity={.88-.36*wilt} fill="none" />{/if}
  {#if dressed > 0}<path d={i%3 === 2 ? 'M-9 -2.1q2 -1 5 2l2 2.2' : 'M1 .5q2 1.5 4 -.6l3 -2'} fill="none" stroke="#e9e3b8" stroke-width={1.1+.65*dressed} opacity={dressed*.88} />{/if}
{/snippet}

{@render burner(146,169,.77-.46*lower)}
<Skillet />
{@render oil(oilAmount,1,p)}
{#if cream > 0}
  {@const size = Math.sqrt(cream)}
  <ellipse cx={mix(161,146,cream)} cy="120" rx={(81-9*thick)*size} ry={(23-3*thick)*size} fill={`hsl(${44+6*blend} ${83-49*blend}% ${92-13*blend-5*thick}%)`} stroke="#bfbd93" stroke-width="1.2" />
{/if}
{#if (step === 5 || step === 6) && feed < 1}
  <g transform={tipPose(feed,120,56,step === 6 ? 48 : 40,71)}>{@render bowl()}</g>
{/if}
{#each onions as s (s.i)}
  {@const x = 146+79*(s.x*cos-s.y*sin)}
  {@const y = 120+23*(s.x*sin+s.y*cos)}
  <g transform={step === 5 ? feedPose(feed,120,56,40,s.x,s.y,s.i/51,x,y) : `translate(${x} ${y})`}>
    <g transform="rotate({s.angle+twist*21}) scale({.94+.08*fry} {1-.30*fry})" opacity={1-.24*fry}>{@render onionBit(fry)}</g>
  </g>
{/each}
{#if step >= 6}
  {#each greens as s (s.i)}
    {@const rx = s.x*cos-s.y*sin}
    {@const ry = s.y*cos+s.x*sin}
    {@const crown = 1-s.x*s.x-s.y*s.y}
    {@const landing = step === 6 ? ease(feed,.48,.9) : 1}
    {@const x = 146+(78-3*wilt)*rx}
    {@const y = 121+(24-2*wilt)*ry-crown*(18-12*wilt)}
    <g transform={step === 6 ? feedPose(feed,120,56,48,s.x,s.y,s.i/77,x,y) : `translate(${x} ${y})`}>
      <g transform="translate(0 {-8*crown*(1-landing)}) rotate({s.angle*.88+twist*15}) scale({(.64+.36*landing)*(1-.13*wilt)} {(.67+.33*landing)*(1-.32*wilt)})">
        {@render strip(s.i,wilt,blend*(.47+.53*thick))}
      </g>
    </g>
  {/each}
{/if}
{#if step === 8 && salt > 0 && blend < 1}
  <g opacity={1-blend}>{@render seasoning(salt,'salt',143,111,50)}</g>
{/if}
{#if step === 8 && cream > 0 && blend < 1}
  <!-- Cream strikes the leaves before spreading between them; the spoon draws out the last pale swirls. -->
  <g transform="translate(160 115) scale({Math.sqrt(cream)})" opacity={1-blend}>
    <path d="M-25 1q-2 -4 9 -5q7 -4 16 -1q8 -3 16 -.6q13 .7 11 4q-5 3 -13 3q-5 3 -11 1q-8 4 -14 1q-12 .5 -14 -2Z" fill={creamColor} stroke="#ded5b4" stroke-width="1" />
    <path d="M-16 -1q6 -3 13 -2m7 4 7 -1" stroke="#fffdf2" fill="none" stroke-width="1.4" />
  </g>
{/if}
{@render bubbles(p,146,120,77,20,step === 5 ? .32*fry : step === 9 ? .48-.16*thick : .22)}
<g opacity={step === 5 ? .30*fry : step === 7 || step === 8 ? .47*lidLift : .47}>{@render steam(141,90,p)}</g>
{#if step === 7 || step === 8}
  {@render cover(lidLift,step === 7 ? ease(p,.49,.95) : 1-lidLift)}
{/if}
{#if step === 8 && pour > 0 && pour < 1}
  <g opacity={ease(pour,0,.07)-ease(pour,.88,1)}>{@render cupPour(pour,168,53,160,115,creamColor,1,.90)}</g>
{/if}
{#if stir > 0 && stir < 1}
  {@const dip = ease(stir,0,.12)-ease(stir,.87,1)}
  <g opacity={dip}><WoodenSpoon x={146+53*Math.cos(phase)} y={117+13*Math.sin(phase)-25*(1-dip)} angle={24+13*Math.cos(phase)} /></g>
{/if}
{#if step === 5 || step === 7 || step === 9}
  {@const timed = part(p,step === 5 ? .38 : step === 7 ? .54 : .05,.96)}
  {#if timed > 0}<g transform="translate(224 -1)" opacity={ease(timed,0,.13)}>{@render timer(step === 5 ? '5–7 min' : '5 min',timed)}</g>{/if}
{/if}
