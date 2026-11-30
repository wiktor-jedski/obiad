<svelte:options namespace="svg" />

<script lang="ts">
  import OnionPan from './PastaWithMincedMeatAndSpinachPan.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Blender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { cupPour, bubbles } from './OssobucoFood.svelte';
  import { cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { filling, morsel, tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=filling.filter(s=>s.kind==='onion');
  const squash=sites(24).sort((a,b)=>a.y-b.y);
  const garlic=sites(9);
  const add=$derived(step===7?part(p,0,.50):1);
  const stir=$derived(step===7?part(p,.40,.96):0);
  const broth=$derived(step===8?ease(part(p,0,.5),.22,.80):step>8?1:0);
  const tender=$derived(step===8?ease(p,.61,.96):step>8?1:0);
  const blend=$derived(step===9?ease(p,.40,.82):step>9?1:0);
  const whirl=$derived(.73*Math.sin(4*Math.PI*stir)+7*blend);
  const move=$derived(step===11?ease(p,.04,.47):0);
  const spiceTime=(i:number)=>step===11?1:part(p,.21+i*.25,.45+i*.25);
</script>

{#snippet panAndFilling()}
  <Skillet />
  <ellipse cx="146" cy="120" rx="87" ry="25" fill="#c6a657" fill-opacity=".29" stroke="#bca767" stroke-width="1" />
  <path d="M72 112q16 -9 38 -10m45 39q28 0 46 -7" fill="none" stroke="#d6c77e" stroke-width="1.4" />
  {#if broth>0}<g transform="translate({mix(165,146,broth)} 120) scale({Math.sqrt(broth)})"><ellipse rx="94.4" ry="30.5" fill="#c69a54" stroke="#dec58e" stroke-width="1" /><path d="M-78 -3q12 -10 42 -14m67 38q21 -2 32 -9" fill="none" stroke="#e9c884" stroke-width="1.55" /></g>{/if}
  {#if blend>0}
    <g transform="translate(146 120)" opacity={blend}>
      <ellipse rx="94" ry="30.4" fill="#dc8538" stroke="#b8662e" stroke-width="1" />
      <path d="M-77 -4Q-63 -16 -37 -15T6 -17Q21 -21 38 -16M-56 12Q-34 20 -13 14T27 12Q43 14 64 6" fill="none" stroke="#efa454" stroke-width="3" />
      <path d="M-34 -4Q-15 -12 3 -5T39 -5M-24 13q13 2 24 -1" stroke="#c87332" fill="none" stroke-width="2.3" />
    </g>
  {/if}
  {#if blend<1}
    {#each onions as s (s.key)}
      {@const x=(s.x*Math.cos(whirl)-s.y*Math.sin(whirl))*(1-blend)}
      {@const y=(s.y*Math.cos(whirl)+s.x*Math.sin(whirl))*(1-blend)}
      <g transform="translate({146+80*x} {118+21*y-3*(1-x*x)}) rotate({s.angle+whirl*23}) scale({1-blend})">{@render morsel('onion',s.i,1)}</g>
    {/each}
    {#if step===7 && add<.92}<g transform={tipPose(Math.min(add,.85),147,61,44,71)} opacity={1-ease(add,.81,.92)}>{@render bowl()}</g>{/if}
    {#each squash as s (s.i)}
      {@const x=(s.x*Math.cos(whirl)-s.y*Math.sin(whirl))*(1-blend)}
      {@const y=(s.y*Math.cos(whirl)+s.x*Math.sin(whirl))*(1-blend)}
      <g transform={feedPose(add,147,61,44,s.x,s.y,s.i/23,146+79*x,118+23*y+tender*1.7)}>
        <g transform="rotate({s.angle*.5+whirl*18}) scale({(.87-.13*tender)*(1-blend)})">{@render cube()}<path d="M-9 -3L-2 -8 9 -4 9 4 2 9 -9 5Z" fill="#c47831" stroke="none" opacity={.35*tender} /></g>
      </g>
    {/each}
    {#each garlic as s (s.i)}
      <g transform={feedPose(add,147,61,44,.61+s.x*.25,s.y*.4,.65+.32*s.i/8,146+60*(1-blend)*(s.x*Math.cos(whirl)-s.y*Math.sin(whirl)),119+17*(1-blend)*(s.x*Math.sin(whirl)+s.y*Math.cos(whirl)))}>
        <g transform="rotate({s.angle}) scale({.72*(1-blend)})">{@render morsel('garlic',s.i,1)}</g>
      </g>
    {/each}
  {/if}
  {#if step===7}
    {@const reach=ease(stir,0,.12)-ease(stir,.85,1)}
    {#if reach>0}<g opacity={reach}><WoodenSpoon x={146+57*Math.cos(stir*4*Math.PI)} y={117+13*Math.sin(stir*4*Math.PI)-20*(1-reach)} angle={27+17*Math.cos(stir*4*Math.PI)} /></g>{/if}
    <g opacity={ease(p,.46,.54)}>{@render clock(254,51,'5 min',stir)}</g>
  {:else if step===8}
    {#if p<.52}<g opacity={1-ease(p,.43,.52)}>{@render cupPour(part(p,0,.50),178,58,163,120,'#c7a364',.50,1)}</g>{/if}
    {@render bubbles(p,146,119,76,23,.64*tender)}
    {@render cover(1-ease(p,.49,.69),tender)}
    <g opacity={ease(p,.65,.76)}>{@render clock(251,46,'20 min',part(p,.68,.99))}</g>
  {:else if step===9}
    {@render cover(ease(p,.02,.20),1)}
    {@const dip=ease(p,.18,.38)}
    {@const out=ease(p,.83,.97)}
    {@const spin=part(p,.39,.83)}
    {@const x=158+16*Math.sin(4*Math.PI*spin)+46*(1-dip+out)}
    {@const y=126-70*(1-dip+out)}
    {#if dip>0 && out<1}
      <clipPath id="{id}-waterline"><rect x="50" y="-50" width="230" height="170" /></clipPath>
      <g clip-path="url(#{id}-waterline)" opacity={dip*(1-out)}><g transform="translate({x} {y}) rotate({17+12*(1-dip)+11*out})"><Blender /></g></g>
    {/if}
    {#if spin>0 && spin<1}<path d="M{x-21} 120q-12 -7 8 -11t29 2q3 7 -12 7m-37 7q22 9 47 -1" fill="none" stroke="#ffbe64" stroke-width="2" opacity={Math.sin(Math.PI*spin)} />{/if}
  {:else if step===10 || step===11}
    {#if step===10 && p<.23}{@render lemonSqueeze(part(p,0,.23),142,65,120,1)}{/if}
    {#each ['salt','nutmeg','pepper'] as k,i (k)}
      {#if step===11 || p>=.21+i*.25}{@render seasoning(spiceTime(i),k as 'salt'|'nutmeg'|'pepper',117+31*i,119,28)}{/if}
    {/each}
    <g transform="translate(151 96)">{@render steam(p,step===11?1-ease(p,.32,.94):.6)}</g>
  {/if}
{/snippet}

{#if step===6}<OnionPan step={7} progress={p} />
{:else if step===11}
  {@render counterBase(move,0)}
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-7*Math.sin(Math.PI*move)})">{@render panAndFilling()}</g></g>
{:else}
  {@render burner(146,177,step===7?.83:step===8?.59:0)}
  {@render panAndFilling()}
{/if}
