<svelte:options namespace="svg" />

<script lang="ts">
  import { spoon, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cupPour, batterBowl } from './PancakeBatter.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  let { progress:p }: {progress:number} = $props();
  const milk = $derived(part(p,.02,.28));
  const stock = $derived(ease(p,.29,.39));
  const pepper = $derived(part(p,.36,.53));
  const nutmeg = $derived(ease(p,.50,.61));
  const stir = $derived(part(p,.61,.94));
  const grains = Array.from({length:18},(_,i)=>i);
</script>

{#snippet seasoning(color:string, amount:number, cx:number, cy:number, scale:number, seed:number)}
  {#each grains as i (i)}
    {@const arrival = ease(amount,i*.018,.62+i*.018)}
    {@const radius = Math.sqrt((i+.5)/18)}
    {@const angle = i*2.4+seed+stir*8}
    {@const tx = mix(cx,155,stir)+Math.cos(angle)*radius*mix(10,65,stir)}
    {@const ty = mix(cy,125,stir)+Math.sin(angle)*radius*mix(3.5,12,stir)}
    {#if arrival>0}
      <circle cx={mix(cx,tx,arrival)} cy={mix(82,ty,arrival*arrival)} r={scale*(1-.48*stir)} fill={color} opacity={1-stir*(seed===1?.96:.2)} stroke="none" />
    {/if}
  {/each}
{/snippet}

<g transform="translate(155 125) scale(1.13 1.1)">
  {@render batterBowl(milk>.63 ? '#f5ead1' : '#f3e1ba',.45+.53*ease(milk,.2,.7))}
  <path d="M-36 1 q10 -10 18 -8 q9 -4 17 2 q13 -2 17 3 q-10 3 -22 3" fill="#fcf0d7" stroke="#dac69e" stroke-width="1.3" opacity={1-ease(stir,0,.53)} />
</g>
{@render cupPour(milk,168,124,'#fffae9',.95,57)}

{#if p<.45}
  {@const inPlace = ease(p,.20,.29)}
  {@const retreat = ease(p,.39,.45)}
  <g transform="translate({mix(66,128,inPlace)-43*retreat} {mix(62,81,inPlace)-23*retreat}) rotate({-15-57*stock}) scale(.92)" opacity={1-retreat}>
    {@render spoon()}
    {#if stock<1}<g transform="scale({1-stock})"><path d="M-12 1 q3 -4 6 -4 q6 -5 10 0 q5 1 7 3 q-12 6 -23 1Z" fill="#ceab5e" stroke="#ad8948" stroke-width="1.1" /><path d="m-7 -1 1 1 2 -1 m4 -2 1 1 m2 2 2 -1" stroke="#ead091" fill="none" stroke-width="1.5" /></g>{/if}
  </g>
{/if}
{@render seasoning('#b59653',stock,128,124,1.65,1)}

{#if p>.32 && p<.55}
  <g transform="translate(0 13)" opacity={ease(p,.32,.38)-ease(p,.51,.55)}>{@render shaker(154,true,pepper)}</g>
{/if}
{@render seasoning('#685544',ease(pepper,.1,.86),154,125,1.28,2)}

{#if p<.66}
  {@const arrive = ease(p,.43,.5)}
  {@const away = ease(p,.6,.66)}
  <g transform="translate({mix(265,182,arrive)+60*away} {mix(126,80,arrive)-20*away}) rotate({-61*nutmeg}) scale(.31) translate(68 0)" opacity={1-away}>
    {@render bowl()}
    <ellipse rx={51*(1-nutmeg)} ry={11*(1-nutmeg)} fill="#ab7450" stroke="none" />
  </g>
  <g transform="translate(280 142) rotate(-23)" opacity={1-away}>
    <ellipse rx="8" ry="6.5" fill="#c79c71" stroke="#835e43" stroke-width="1.3" />
    <path d="M-4 -4 q5 1 2 4 t3 4 m0 -9 q5 1 2 5 m-7 -1 q3 1 3 3" stroke="#805c43" stroke-width="1.2" fill="none" />
  </g>
{/if}
{@render seasoning('#ac7650',nutmeg,182,124,1.28,3)}

{#if p>.59 && p<.99}
  {@const touch = ease(p,.59,.65)-ease(p,.91,.99)}
  {@const angle = stir*6*Math.PI}
  {#if stir>0 && stir<1}
    <g transform="translate(155 125) rotate({3*Math.sin(angle)})" fill="none" stroke-linecap="round" opacity={touch}>
      <path d="M-50 2 Q-34 12 -6 9 M46 -3 Q35 -10 8 -8" stroke="#d5bf98" stroke-width="2" />
      <path d="M-23 4 Q-4 9 10 3 Q15 0 3 -1" stroke="#fff6df" stroke-width="2.3" />
    </g>
  {/if}
  <g opacity={Math.min(1,2.4*touch)}><WoodenSpoon x={155+39*Math.cos(angle)*touch+21*(1-touch)} y={125+7*Math.sin(angle)-30*(1-touch)} angle={22+16*Math.sin(angle)} /></g>
{/if}
