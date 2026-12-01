<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  let {progress:p}:{progress:number}=$props();
  const scoops=[116,131,145,159,171];
  const clock=$derived(5*part(p,.02,.405));
  const index=$derived(Math.min(4,Math.floor(clock)));
  const f=$derived(clock-index);
  const pick=$derived(ease(f,.04,.22));
  const carry=$derived(ease(f,.22,.52));
  const drop=$derived(ease(f,.54,.71));
  const back=$derived(ease(f,.73,1));
  const stir=$derived(ease(p,.75,.96));
  const stock=$derived(ease(p,.45,.57));
  const yogurt=$derived(ease(p,.64,.755));
</script>

{#snippet nutButter()}
  <path d="M-11 1 Q-12 -4 -6 -5 Q-4 -9 3 -8 Q11 -8 12 -3 Q13 3 6 6 Q-5 8 -11 1Z" fill="#b57a3e" stroke="#85572d" stroke-width="1.2"/>
  <path d="M-8 -.5 Q-3 -5 5 -4 M1 2 l5 -1.5" fill="none" stroke="#e1ab68" stroke-width="1.5"/>
{/snippet}
{#if p<.44}
  {@const leave=ease(p,.40,.44)}
  <g transform="translate({66-68*leave} {68-9*leave})" opacity={1-leave}>
    <path d="M-20 -1 L-20 5 Q-25 9 -24 14 L-22 42 Q-22 49 1 50 Q22 49 23 43 L24 14 Q25 8 20 5 V-1Z" fill="#b3814a" stroke="#805d41"/>
    <ellipse rx="20" ry="6" fill="#d5ab73" stroke="#8f734e"/><ellipse cy=".4" rx="16.7" ry="3.8" fill="#9d6834" stroke="none"/>
    <path d="M-23 17 Q0 23 24 17 L23 37 Q0 43 -23 37Z" fill="#efce85" stroke="none"/>
    <g transform="translate(-5 28) rotate(-23) scale(2)"><PadThaiBite kind="peanut"/></g><g transform="translate(6 31) rotate(33) scale(1.7)"><PadThaiBite kind="peanut"/></g>
  </g>
{/if}
{#each scoops as x,i (x)}
  {@const settle=ease(clock-i,.54,.71)}
  {#if settle>0 && stir<1}
    <g transform="translate({x+6*Math.sin(stir*Math.PI)*Math.cos(i)} {mix(88,117+7*(i%2),settle*settle)}) scale({(.64+.1*settle)*(1+.45*stir)} {.71*(1-.83*stir)})" opacity={1-stir}>{@render nutButter()}</g>
  {/if}
{/each}
{#if p<.422}
  {@const exit=ease(p,.402,.422)}
  {@const x=mix(mix(67,scoops[index],carry),index===4?228:67,back)}
  {@const y=mix(mix(67-13*(1-pick),88,carry)-17*Math.sin(Math.PI*carry),index===4?50:54,back)-13*Math.sin(Math.PI*back)}
  <g transform="translate({x} {y}) rotate({-27*drop*(1-back)}) scale(.79)" opacity={1-exit}>{@render spoon()}
    {#if pick>0 && f<=.54}<g transform="translate(-1 -3) scale({.83*pick})">{@render nutButter()}</g>{/if}
  </g>
{/if}
{#if p>.38 && p<.62}
  {@const tip=ease(p,.388,.448)-ease(p,.57,.614)}
  {@const flow=ease(p,.45,.465)-ease(p,.558,.575)}
  <g transform="translate({144+72*(1-tip)} {65-23*(1-tip)}) rotate({-62*tip}) scale(.78) translate(27 25)" opacity={ease(p,.38,.42)-ease(p,.58,.62)}>{@render measuringCup(.76*(1-stock),'#c49555')}</g>
  {#if flow>0}<path d="M144 65 Q138 79 141 119" stroke="#ccaa6e" fill="none" stroke-width={5.5*flow}/>{/if}
{/if}
{#if p>.565 && p<.81}
  {@const tip=ease(p,.58,.64)-ease(p,.753,.801)}
  {@const flow=ease(p,.637,.663)-ease(p,.738,.756)}
  <g transform="translate({179+65*(1-tip)} {65-13*(1-tip)}) rotate({-65*tip}) scale(.46) translate(70 0)" opacity={ease(p,.565,.6)-ease(p,.78,.81)}>
    {@render bowl()}
    {#if yogurt<1}<g transform="translate({-56*yogurt} 0) scale({1-yogurt} {1-yogurt})"><path d="M-60 1 Q-59 -7 -36 -8 Q-25 -14 0 -11 Q20 -15 43 -8 Q67 -5 61 2 Q33 14 -6 11 Q-43 13 -60 1Z" fill="#fffae8" stroke="#d7ceaf"/><path d="M-36 -2q18 -8 36 -4t29 2" fill="none" stroke="#e1d9bf" stroke-width="2.3"/></g>{/if}
  </g>
  {#if flow>0}<path d="M179 65 C177 76 162 89 165 118" fill="none" stroke="#fff8e4" stroke-width={10*flow}/>{/if}
{/if}
{#if yogurt>0 && stir<1}
  <g transform="translate({165-13*stir} 118) scale({Math.sqrt(yogurt)*(1+.8*stir)} {Math.sqrt(yogurt)*(1-.55*stir)})" opacity={1-stir}>
    <path d="M-21 2 Q-25 -2 -17 -5 Q-14 -9 -6 -8 Q0 -11 7 -6 Q15 -8 17 -4 Q26 -1 19 3 Q0 12 -21 2Z" fill="#fff7e2" stroke="#d8cbb1" stroke-width="1.2"/>
    <path d="M-15 0q8 -5 15 -2t12 -1" stroke="#e3d8be" fill="none" stroke-width="1.5"/>
  </g>
{/if}
