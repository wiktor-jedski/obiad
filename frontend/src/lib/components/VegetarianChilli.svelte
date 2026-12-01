<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { casserole, can } from './VegetarianChilliFood.svelte';
  import Finish from './VegetarianChilliFinish.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
</script>

{#snippet oven(isChilli: boolean)}
  {@const inside = ease(progress,.055,.31)-ease(progress,.814,.976)}
  {@const door = 1-ease(progress,.315,.43)+ease(progress,.70,.81)}
  {@const heated = ease(progress,.45,.69)}
  {@const filled = Number(isChilli)}
  <KitchenOven {door} heat={1} setting="200°C" timing={isChilli?'10–15 min':'15 min'}>
    <g transform="translate(160 {mix(145,98,inside)}) scale({mix(.86,.54,inside)})">
      {@render casserole(filled,filled,filled,filled,filled,isChilli?heated:0,progress)}
      <g opacity={heated*(isChilli?1:.76)}>{@render steam(-20,-13,progress)}</g>
      {#if isChilli}<g transform="translate(37 -5) scale(.83)" opacity={heated*.82}>{@render steam(0,0,progress+.25)}</g>{/if}
    </g>
  </KitchenOven>
{/snippet}

{#snippet mixCans()}
  {@const bt = part(progress,0,.285)}
  {@const tt = part(progress,.285,.565)}
  {@const stir = part(progress,.564,.976)}
  {@const angle = 2*Math.PI*1.22*ease(stir,.09,.91)}
  {@const dip = ease(stir,0,.10)-ease(stir,.90,1)}
  <g transform="translate(160 123)">
    {@render casserole(bt,tt,stir,0,0,0,progress)}
    {#if bt<1}{@render can(true,bt)}{/if}
    {#if progress>=.285 && tt<1}<g opacity={ease(tt,0,.065)}>{@render can(false,tt)}</g>{/if}
    {#if dip>0}
      <g opacity={Math.min(1,2.4*dip)}>
        <WoodenSpoon x={65*Math.cos(angle)} y={15*Math.sin(angle)-40*(1-dip)} angle={26+18*Math.cos(angle)}/>
      </g>
    {/if}
  </g>
{/snippet}

<g stroke="#493d32" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}
    {@const heat = ease(progress,.04,.94)}
    <KitchenOven setting="200°C" fanSetting="180°C" {heat}/>
    <path d="M202 38h30q3 0 3 3v14q0 3-3 3h-30" fill="#353e3d"/>
    <text x="216.5" y="52" text-anchor="middle" fill="#f3d89a" stroke="none"
      font-family="system-ui, sans-serif" font-size="11.5" font-weight="700">{heat > .12 ? 'GAS 6' : '–––'}</text>
  {:else if step===2}{@render oven(false)}
  {:else if step===3}{@render mixCans()}
  {:else if step===4}
    <g transform="translate(160 123)">
      {@render casserole(1,1,1,part(progress,.006,.50),part(progress,.50,.985),0,progress)}
    </g>
  {:else if step===5}{@render oven(true)}
  {:else if step===6 || step===7}<Finish {step} {progress}/>{/if}
</g>
