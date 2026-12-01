<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import Skillet from './Skillet.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { greens } from './ChilliPrawnLinguineFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { tortilla, garnish, transfer } from './SpicedTortillaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const signs=[-1,1];
</script>

{#snippet pan(x:number,y:number,k:number,brown:number)}
  <g transform="translate({x} {y}) scale({k})">
    <g transform="translate(-146 -120)"><Skillet metalHandle/></g>
    {@render tortilla(id,1,mix(.76,1,brown),brown)}
  </g>
{/snippet}

{#snippet grill()}
  {@const stage=ease(p,.025,.165)}
  {@const heat=ease(p,.08,.28)}
  {@const load=ease(p,.35,.482)}
  {@const brown=ease(p,.544,.76)}
  {@const pull=ease(p,.845,.969)}
  {@const door=ease(p,.267,.35)-ease(p,.483,.548)+ease(p,.77,.845)}
  {@const ovenX=330*(1-stage+pull)}
  {@const px=mix(mix(mix(146,85,stage),143,load),146,pull)}
  {@const py=mix(mix(mix(120,147,stage),97,load),120,pull)}
  {@const k=mix(mix(mix(1,.70,stage),.62,load),1,pull)}
  {@const inside=load===1 && pull===0}
  {#if stage<1}<g transform="translate({-200*stage} 0)">{@render burner(146,169,.33*(1-stage))}</g>{/if}
  {#if pull>0}<g transform="translate(146 174)" opacity={pull}>{@render hotPad()}</g>{/if}
  <g transform="translate({ovenX} 0)">
    <KitchenOven {heat} {door} setting="GRILL" timing={load===1?'1–2 min':undefined}>
      {#if inside}{@render pan(px,py,k,brown)}{/if}
    </KitchenOven>
  </g>
  {#if !inside}{@render pan(px,py,k,brown)}{/if}
{/snippet}

{#snippet serve()}
  {@const frame=ease(p,.01,.16)}
  {@const px=mix(146,94,frame)}
  {@const py=mix(120,103,frame)}
  {@const k=mix(1,.83,frame)}
  {@const first=ease(p,.19,.365)}
  {@const splitY=ease(p,.365,.425)}
  {@const second=ease(p,.455,.635)}
  {@const plateX=mix(432,235,frame)}
  {@const move=ease(p,.734,.923)}
  {@const underneath=ease(p,.66,.733)-ease(p,.918,.984)}
  <defs>
    <g id="{id}-whole">{@render tortilla(id,1,1,1,true)}</g>
    {#each signs as y (y)}{#each signs as x (x)}
      <clipPath id="{id}-w{x}-{y}"><rect x={x<0?-100:0} y={y<0?-36:0} width="100" height="36"/></clipPath>
    {/each}{/each}
  </defs>
  <g transform="translate({px} {py}) scale({k}) translate(0 54)">{@render hotPad()}</g>
  <g transform="translate({plateX} 152) scale(.93 1.04)">
    {@render plate()}
    <g transform="translate(32 -2) scale(.53 .68)">{@render greens(0)}</g>
  </g>
  <g transform="translate({px} {py}) scale({k}) translate(-146 -120)"><Skillet metalHandle/></g>
  {#each signs as sy (sy)}
    {#each signs as sx (sx)}
      {@const served=sx===1 && sy===1}
      {@const outX=sy<0?ease(second,.5,.65):ease(p,.635,.689)}
      {@const gap=sx*4.4*outX}
      {@const x=mix(px+k*gap,188,served?move:0)}
      {@const y=mix(py+k*3.1*sy*splitY,145,served?move:0)-(served?35*Math.sin(Math.PI*move):0)}
      <g transform="translate({x} {y}) scale({k})">
        {#if served && underneath>0}<g transform="translate({38+60*(1-underneath)} {11+4*(1-underneath)}) scale(.79)" opacity={underneath}>{@render spatula()}</g>{/if}
        {#if sy<0 && splitY>0}<path d="M0 0 H{sx*90} l{-sx*.4} 3.2 H0Z" fill="#cf984f" stroke="#b4803e" stroke-width=".8" opacity={splitY}/>{/if}
        {#if outX>0}<path d="M0 0 V{sy*27.4} l{sx*.5} 3.3 L0 4Z" fill="#e6b35c" stroke="#ae8244" stroke-width="1" opacity={outX}/>{/if}
        <use href="#{id}-whole" clip-path="url(#{id}-w{sx}-{sy})"/>
        {#if served && outX>0}
          <path d="M.3 0 Q33 .2 89 -.3 L88 3.2 Q45 4.1 .3 3.2Z" fill="#edc577" stroke="#be9255" stroke-width="1" opacity={outX}/>
          <path d="M12 .9 l6 .2 m12 .8 10 -.3 m13 .1 4 -.2" stroke="#fbdfa1" fill="none" stroke-width="1.3" opacity={outX}/>
        {/if}
      </g>
    {/each}
  {/each}
  <g transform="translate({px} {py}) scale({k})">
    {#if first>0 && splitY<1}<path d="M-89 0 H{mix(-89,90,first)}" stroke="#aa7c43" stroke-width="1.7" opacity={1-splitY}/>{/if}
    {#if second>0 && second<1}<path d="M0 -30 V{mix(-30,30,second)}" stroke="#ab8049" stroke-width="1.8"/>{/if}
    {#if p>=.14 && p<.42}
      {@const down=ease(p,.14,.19)-ease(p,.366,.42)}
      <g opacity={Math.min(1,3*down)}><ChefKnife transform="translate({mix(-89,90,first)} {-28*(1-down)}) scale(.72) translate(48 22)"/></g>
    {:else if p>=.42 && p<.66}
      {@const down=ease(p,.42,.455)-ease(p,.635,.66)}
      <g opacity={Math.min(1,3*down)}><ChefKnife transform="translate(0 {mix(-30,30,second)-14*(1-down)}) rotate(-98) scale(.57) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#if step===11}{@render grill()}
{:else if step===12}
  <g transform="translate(146 174)">{@render hotPad()}</g>
  {@render pan(146,120,1,1)}
  <g transform="translate(146 120)">{@render transfer(garnish,part(p,.035,.965),41,-64)}</g>
{:else if step===13}{@render serve()}{/if}
