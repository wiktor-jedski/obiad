<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { bakedPot, waterPour } from './MolassesBakedBeansFood.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
</script>

{#snippet bake()}
  {@const inRack=ease(p,.025,.27)}
  {@const shut=ease(p,.285,.405)-ease(p,.65,.76)}
  {@const roast=ease(p,.405,.737)}
  {@const out=ease(p,.77,.96)}
  {@const s=mix(.92,.48,inRack)+.53*out}
  {@const x=mix(151,160,inRack)-6*out}
  {@const y=mix(118,89,inRack)+18*out}
  <g transform="translate(160 93) scale({1-.26*out}) translate(-160 -93)" opacity={1-out}>
    <KitchenOven heat={1} setting="160°C" timing="3–5 h" door={1-shut}>
      {#if out===0}<g transform="translate({x} {y}) scale({s})">
        {@render bakedPot(roast)}{@render bubbles(p,0,0,67,13,.49*roast)}
      </g>{/if}
    </KitchenOven>
  </g>
  {#if out>0}<g transform="translate({x} {y-12*Math.sin(Math.PI*out)}) scale({s})">
    {@render bakedPot(1)}{@render bubbles(p,0,0,65,13,.35)}
    <g opacity={out}>{@render steam(-40,-20,p)}{@render steam(27,-23,p+.23)}</g>
  </g>{/if}
{/snippet}
{#snippet correctDryness()}
  {@const inspect=ease(p,.065,.285)}
  {@const dry=ease(p,.03,.24)}
  {@const pour=part(p,.303,.655)}
  {@const water=ease(pour,.19,.75)}
  {@const back=ease(p,.684,.888)}
  {@const shut=ease(p,.888,.972)}
  {@const near=inspect*(1-back)}
  {@const x=160-7*near}
  {@const y=89+19*near}
  {@const s=.48+.53*near}
  {@const continueBake=ease(p,.90,.995)}
  <g transform="translate(160 93) scale({1-.26*near}) translate(-160 -93)" opacity={1-near}>
    <KitchenOven heat={1} setting="160°C" door={1-shut}>
      {#if near===0}<g transform="translate(160 89) scale(.48)">{@render bakedPot(.74+.24*continueBake,dry,water*(1-.46*continueBake))}</g>{/if}
    </KitchenOven>
  </g>
  {#if near>0}
    <g transform="translate({x} {y-10*Math.sin(near*Math.PI)}) scale({s})">
      {@render bakedPot(.74,dry,water)}
      {#if water>0 && back<1}
        <g transform="translate({mix(23,0,water)} 0) scale({.9*water} {water})" opacity={(1-.73*water)*(1-back)}>
          <ellipse rx="76" ry="15.8" fill="#d3a776" opacity=".55" stroke="none" />
          <path d="M-52 -4q12 -4 23 -4m28 19q13 1 24 -1m18 -10 8 -1" fill="none" stroke="#eac498" stroke-width="2" />
        </g>
      {/if}
      <g opacity={.65*near}>{@render steam(-43,-19,p)}{@render bubbles(p,0,0,64,13,.60*water)}</g>
    </g>
  {/if}
  {#if pour>0 && pour<1}<g opacity={ease(pour,0,.09)}>{@render waterPour(pour,180,108,'250 mL')}</g>{/if}
{/snippet}
{#if step===12}{@render bake()}{:else if step===13}{@render correctDryness()}{/if}
