<svelte:options namespace="svg" />
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import { ease, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { chopped } from './BeefRendangFood.svelte';
  import { leaf } from './NuttyChickenCurryFood.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  import { puree } from './LemongrassBeefStewWithNoodlesFood.svelte';
  let { progress:p }: { progress:number } = $props();
  const id=$props.id();
  const batches=[[-.60,-.3],[-.19,-.52],[.46,-.36],[-.36,.51],[.46,.44]].flatMap(([x,y],j)=>
    sites([5,6,9,5,8][j]).map(s=>({...s,kind:j,key:`${j}-${s.i}`,sx:x+s.x*.30,sy:y+s.y*.38})));
  const t=$derived(part(p,.02,.40));
  const lid=$derived(ease(p,.34,.47)-ease(p,.88,.99));
  const cycles=$derived(3*part(p,.48,.87));
  const f=$derived(cycles%1);
  const spin=$derived(Math.sin(ease(f,.06,.77)*Math.PI*4));
  const fine=$derived((Math.floor(cycles)+ease(f,.06,.77))/3);
</script>

<!-- Only the empty processor body and its matching lid are visible from the shared drawing. -->
<defs>
  <clipPath id="{id}-jug"><rect x="90" y="72" width="155" height="106"/></clipPath>
  <clipPath id="{id}-lid"><path d="M-59 -43q0 -3 5 -3h32l4 -19h-1v-4h31v4h-2l3 19h41q5 0 5 5v2q0 4 -5 4H-54q-6 0 -6 -5Z"/></clipPath>
</defs>
<g transform="translate({19+spin} 3)" clip-path="url(#{id}-jug)"><Processor step={1} progress={0}/></g>
{#if t<1}<g transform={tipPose(t,149,58,56,67)}>{@render plate()}</g>{/if}
{#if fine>0}<g transform="translate({180+spin} 133) scale({.77+1.11*fine} {.70+.55*fine})" opacity={Math.min(1,fine*2.7)}>{@render puree()}</g>{/if}
{#if fine<1}
  {#each batches as b,i (b.key)}
    {@const dx=40*b.sx}
    {@const dy=10*b.sy}
    <g transform="{feedPose(t,149,58,56,b.sx,b.sy,i/(batches.length-1),180+dx,132+dy)} translate({spin*(2+3*b.y)} {spin*2*b.x}) rotate({b.angle+25*spin}) scale({1-fine*.65})" opacity={1-fine}>
      {#if b.kind===3}<g transform="scale(.60)">{@render leaf()}</g>
      {:else if b.kind===4}<g transform="scale(.72)">{@render ring(i)}</g>
      {:else}<g transform="scale(.74)">{@render chopped(b.kind===0?'ginger':b.kind===1?'garlic':'stem',i)}</g>{/if}
    </g>
  {/each}
{/if}
<circle cx={215+spin} cy="163" r="6" fill="#e2a947" stroke="none" opacity={Math.abs(spin)}/>
{#if lid>0}<g transform="translate({180+spin+58*(1-lid)} {125-45*(1-lid)}) rotate({14*(1-lid)})" opacity={Math.min(1,lid*4)} clip-path="url(#{id}-lid)"><g transform="translate(-161 -122)"><Processor step={2} progress={1}/></g></g>{/if}
