<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { bowl as pinchBowl } from './KitchenWok.svelte';
  import { mound, paddle, soyDish } from './SushiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { cutletDefs, filling, shoot } from './JapaneseKatsudonFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[83,237];
  const herbs=sites(18);
  const rim=135;
  const t=$derived(2*part(p,.035,.92));
  const clear=$derived(ease(p,.905,.99));

  // Each loaded utensil follows its portion from the donor to the rice, then withdraws empty.
  function portion(i:number, rice:boolean) {
    const f=part(t-i);
    const move=ease(f,.22,.71);
    const gather=ease(f,.10,.22), release=ease(f,.72,.90);
    const startX=rice?156+(i?30:-30):154+.70*(i?44:-44);
    const startY=rice?57:61;
    const x=mix(startX,bowls[i],move);
    const y=mix(startY,rim-(rice?2:6),move)-22*Math.sin(Math.PI*move);
    return {f,move,x,y,toolX:x+25*(1-gather)+37*release,toolY:y+2-16*(1-gather)-25*release,
      toolOpacity:ease(f,.02,.12)*(1-ease(f,.80,.95))};
  }
</script>

{#snippet dishes(rice:boolean)}
  {#each bowls as x (x)}
    <g transform="translate({x} {rim}) scale(.89 .91)">{@render bowl()}</g>
    {#if rice}{@render mound(x,rim-2,54,14.4)}{/if}
  {/each}
{/snippet}

{#snippet serveHalf(i:number, x:number, y:number, kx:number, ky:number)}
  <g transform="translate({x} {y}) scale({kx} {ky}) translate({i===0?44:-44} 0)">
    <g clip-path="url(#{id}-portion{i})"><use href="#{id}-dinner" /></g>
  </g>
{/snippet}

{#snippet garnish()}
  {@const stage = 2*part(p,.05,.79)}
  {@const travel = ease(stage,.76,1.14)}
  {@const depart = ease(p,.79,.91)}
  {@const tilt = ease(stage,0,.19)-ease(stage,.59,.78)+ease(stage,1.09,1.24)-ease(stage,1.68,1.87)}
  {@const lipX = mix(83,237,travel)+84*depart}
  {@const lipY = 76+3*Math.sin(stage*Math.PI)-39*depart}
  {#if depart<1}
    <g transform="translate({lipX} {lipY}) rotate({-36*tilt}) scale(.77) translate(26 0)">
      {@render pinchBowl()}
      {#each bowls as _,i (i)}
        {#each herbs as h (h.i)}
          {@const at=i+.22+h.i*.019}
          {#if stage<at}
            {@const slide=ease(stage,at-.14,at)}
            <g transform="translate({mix(3+h.x*18,-26,slide)} {h.y*4*(1-slide)}) rotate({h.angle}) scale(.71)">{@render shoot(h.i+i)}</g>
          {/if}
        {/each}
      {/each}
    </g>
  {/if}
  {#each bowls as bx,i (bx)}
    {#each herbs as h (h.i)}
      {@const at=i+.22+h.i*.019}
      {@const fall=part(stage,at,at+.18)}
      {#if stage>=at}
        {@const x=bx+(i?1:-1)*36*h.x}
        {@const y=rim-8+9*h.y}
        <g transform="translate({mix(bx,x,fall)} {mix(76+3*Math.sin(at*Math.PI),y,fall*fall)}) rotate({h.angle+90*(1-fall)}) scale(.69)">{@render shoot(h.i+i)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#if step===11}
  <g transform="translate({156+237*clear} {59-26*clear}) scale(.98 .83)">{@render bowl()}</g>
  {@render dishes(false)}
  {#each bowls as bx,i (bx)}
    {@const s=portion(i,true)}
    {#if s.toolOpacity>0}<g transform="translate({s.toolX} {s.toolY}) rotate({47+19*s.move}) scale(.83)" opacity={s.toolOpacity}>{@render paddle()}</g>{/if}
    {@const settle=ease(s.f,.70,.84)}
    {@render mound(s.x,s.y,mix(32,54,settle),mix(12,14.4,settle))}
  {/each}
{:else}
  {@render cutletDefs(id)}
  <defs>
    <g id="{id}-dinner">{@render filling(id)}</g>
    {#each bowls as _,i (i)}<clipPath id="{id}-portion{i}"><rect x={i===0?-97:0} y="-32" width="97" height="65" /></clipPath>{/each}
  </defs>
  {#if step===12}
    <g transform="translate({154-284*clear} {61-8*clear}) scale(.70 .68) translate(-146 -120)"><Skillet /></g>
    {@render dishes(true)}
    {#each bowls as bx,i (bx)}
      {@const s=portion(i,false)}
      {#if s.toolOpacity>0}<g transform="translate({s.toolX} {s.toolY}) rotate(18) scale(.88)" opacity={s.toolOpacity}>{@render spatula()}</g>{/if}
      {@render serveHalf(i,s.x,s.y,mix(.70,.96,s.move),mix(.68,.57,s.move))}
    {/each}
  {:else}
    {@render dishes(true)}
    {#each bowls as bx,i (bx)}
      {@render serveHalf(i,bx,rim-6,.96,.57)}
      <g opacity=".55">{@render steam(bx,108,p)}</g>
    {/each}
    {@render garnish()}
    {@const soy=ease(p,.79,.97)}
    {#if soy>0}{@render soyDish(157,171+56*(1-soy),.77)}{/if}
  {/if}
{/if}
