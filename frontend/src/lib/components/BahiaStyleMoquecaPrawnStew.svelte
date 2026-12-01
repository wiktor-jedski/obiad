<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './BahiaStyleMoquecaPrawnStewPrep.svelte';
  import Vegetables from './BahiaStyleMoquecaPrawnStewVegetables.svelte';
  import Hob from './BahiaStyleMoquecaPrawnStewHob.svelte';
  import Onion from './TarbesSaladPrep.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { prawnInk, prawn, prawns, pour, spoonDose, seasoning } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bits=sites(18);
</script>

{#snippet marinate(p:number)}
  {@const juice=part(p,0,.19)}
  {@const salt=part(p,.19,.32)}
  {@const garlic=part(p,.32,.46)}
  {@const turn=2*Math.PI*ease(p,.47,.68)}
  {@const insert=ease(p,.785,.885)}
  {@const open=1-ease(p,.685,.79)}
  {@const fridgeIn=ease(p,.72,.81)}
  {@const shut=ease(p,.89,.965)}
  {@render prawnInk(id,0)}
  {#if fridgeIn>0}
    <clipPath id="{id}-cabinet"><rect x="150" y="7" width="132" height="53"/><rect x="150" y="60" width="126" height="130"/></clipPath>
    <g transform="translate({155*(1-fridgeIn)} 0)" opacity={fridgeIn} clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  {/if}
  <g transform="translate({mix(145,217,insert)} {mix(128,115,insert)-12*Math.sin(insert*Math.PI)}) scale({mix(1.15,.45,insert)})">
    {@render bowl()}
    <ellipse rx={61*ease(juice,.34,.78)} ry={13.5*ease(juice,.34,.78)} fill="#d5dc9c" opacity=".77" stroke="none"/>
    {#each prawns as s,i (s)}
      {@const u=s[0]/47}
      {@const v=s[1]/12}
      {@const a=turn*(1+(i%2)*.07)}
      <g transform="translate({47*(u*Math.cos(a)-v*Math.sin(a))} {12*(u*Math.sin(a)+v*Math.cos(a))-2-3*Math.abs(Math.sin(a))}) rotate({s[2]+a*16}) scale(.79 .65)">{@render prawn(id)}</g>
    {/each}
    {#each bits as s (s.i)}
      {@const isSalt=s.i%2===0}
      {@const arrival=ease(isSalt?salt:garlic,.44+.024*(s.i%13),.50+.024*(s.i%13))}
      {@const spread=ease(p,.46,.62)}
      <g transform="translate({mix((isSalt?-2:15)+s.x*9,52*s.x,spread)} {mix(2*s.y,10*s.y,spread)}) rotate({s.angle}) scale(.77)" opacity={arrival*(isSalt?1-.84*spread:1)}>{@render seasoning(isSalt?'salt':'garlic',s.i)}</g>
    {/each}
    {#if p>=.46 && p<.70}
      {@const reach=ease(p,.46,.49)-ease(p,.67,.70)}
      <g opacity={reach}><WoodenSpoon x={30*Math.cos(turn)} y={-1+7*Math.sin(turn)-30*(1-reach)} angle={24+9*Math.sin(turn)} /></g>
    {/if}
    <g transform="scale(.735 .63) translate(-146 -120)">{@render cover(open,0)}</g>
  </g>
  {#if fridgeIn>0}
    <!-- A viewing panel keeps the covered bowl visible after the door shuts. -->
    <g transform="translate({155*(1-fridgeIn)} 0)" opacity={fridgeIn}>
      <g transform="matrix({mix(-34/116,1,shut)} {-12/116*(1-shut)} 0 1 276 60)">
        <path d="M-111 0 H-4 Q0 0 0 4 V108 Q0 113 -4 113 H-111 Q-116 113 -116 108 V5 Q-116 0 -111 0Z M-95 17 V91 H-12 V17Z" fill="#d5ded2" fill-rule="evenodd"/>
        <rect x="-95" y="17" width="83" height="74" fill="#b9dedb" fill-opacity=".12" stroke="#849f9c"/>
        <path d="m-39 24 -13 8 m19 -7 -8 5" fill="none" stroke="#edf9ef"/>
        <rect x="-108" y="25" width="5" height="25" rx="2.5" fill="#778d8d" stroke-width="1"/>
      </g>
    </g>
  {/if}
  {#if p<.19}{@render pour(juice,139,65,125,'#d7e9a1',.88,true)}
  {:else if p<.32}{@render spoonDose('salt',salt,149,74,128)}
  {:else if p<.46}{@render spoonDose('garlic',garlic,168,75,126)}{/if}
  {#if shut>.85}<g transform="translate(32 40)" opacity={ease(shut,.85,1)}>{@render timer('1 h',part(p,.965,1))}</g>{/if}
{/snippet}

<g stroke="#493c31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===3}<Prep {step} {progress}/>
  {:else if step===2}{@render marinate(progress)}
  {:else if step===4}<Onion step={1} {progress}/>
  {:else if step===5 || step===6}<Vegetables {step} {progress}/>
  {:else if step>=7 && step<=13}<Hob {step} {progress}/>{/if}
</g>
