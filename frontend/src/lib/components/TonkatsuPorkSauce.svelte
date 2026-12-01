<svelte:options namespace="svg" />

<script lang="ts">
  import Cutlet from './TonkatsuPorkCutlet.svelte';
  import Rack from './TonkatsuPorkRack.svelte';
  import { bowl, ease, part } from './ZucchiniKitchen.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import { pourWater, sites } from './MejadraKitchen.svelte';
  let { progress:p }: { progress:number } = $props();
  const resting=[[-41,-9],[41,-9],[-41,10],[41,10]];
  const grains=sites(18);
  const tip=$derived(part(p,.03,.245));
  const blended=$derived(ease(p,.29,.585));
  const water=$derived(part(p,.60,.767));
  const loosened=$derived(ease(p,.75,.937));
</script>

<g transform="translate(73 47) scale(.52 .53)"><Rack />
  {#each resting as [x,y] (x+':'+y)}<g transform="translate({x} {y}) scale(.79 .55)"><Cutlet coating={3} brown={1} /></g>{/each}
</g>
<g transform="translate(155 119) scale(1.19 1.07)">
  {@render bowl()}
  <!-- Thin Worcestershire surrounds the thick red ketchup and the mound of caster sugar. -->
  <ellipse rx="63" ry="13" fill="#7e5036" stroke="#67412e" stroke-width="1.2" />
  <g opacity={1-blended}>
    <path d="M-48 1 q-3 -4 5 -5 q-5 -3 6 -4 q2 -4 12 -3 q4 -4 12 -.8 q13 -.3 16 6 Q7 .7 -4 4 q-26 7 -44 -3Z" fill="#b74027" stroke="#953622" stroke-width="1.1" />
    <path d="M-36 -4 q9 3 19 .8 q14 -3 4 -5" stroke="#ed7b49" stroke-width="1.9" fill="none" />
    <path d="M3 4 Q10 .6 13 -4 Q17 -8 23 -6 Q29 -10 34 -4 Q42 -4 46 2 Q40 8 18 9 Q7 9 3 4Z" fill="#f2ead4" stroke="#c6b39a" stroke-width="1.1" />
    {#each grains as g (g.i)}<circle cx={26+13*g.x} cy={1+4*g.y} r=".77" fill="#cfbfa5" stroke="none" />{/each}
    <g transform="translate(-5 4) scale({ease(tip,.3,.76)})">
      <path d="M-15 0 C-16 -4 -6 -3 -5 -6 Q4 -8 10 -4 Q17 -4 17 -.7 Q16 3 5 4 Q-10 6 -15 0Z" fill="#412c24" stroke="#392920" stroke-width="1" />
      <path d="M-7 -1 q5 -2 9 -2" fill="none" stroke="#a77a57" stroke-width="1.6" />
    </g>
  </g>
  <g opacity={blended}>
    <ellipse rx={60+3*loosened} ry={11.3+1.6*loosened} fill="#794029" stroke="#653923" stroke-width="1.3" />
    <g opacity={1-loosened} stroke="#aa6544" fill="none" stroke-width="2.3"><path d="M-47 -1 Q-30 -10 1 -7 Q33 -8 43 -.5 Q45 5 21 6 Q-9 10 -22 5 Q-32 1 -16 -2 Q-1 -5 16 -1" /></g>
    <path d="M-43 1 q10 -5 26 -5 m31 9 q15 -1 22 -5" fill="none" stroke="#c99269" stroke-width="1.5" opacity={loosened} />
    {#if water>.2 && loosened<1}<ellipse cx="13" cy="1" rx={11*ease(water,.2,.79)} ry={3.1*ease(water,.2,.79)} fill="#d5c6a9" opacity={.62*(1-loosened)} stroke="none" />{/if}
  </g>
</g>
{#if tip<1}{@render measure(tip,139,65,149,123,'#412c24',.92)}{/if}
{#if p>=.24 && p<.62}{@render beat(154,119,part(p,.24,.62))}{/if}
{#if p>=.60 && water<1}<g opacity={ease(water,0,.12)}>{@render pourWater(water,175,119,.20)}</g>{/if}
{#if p>=.735}{@render beat(155,119,part(p,.735,.975))}{/if}
