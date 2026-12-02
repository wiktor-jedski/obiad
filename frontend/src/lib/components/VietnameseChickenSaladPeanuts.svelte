<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { kernel, grain } from './VietnameseChickenSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const nuts=sites(20);
  const columns=[84,122,160,198,236];
  const rows=[94,114,134,154];
  const sides=[-1,1];
</script>

{#if step===14}
  {@const load=part(p,.015,.29)}
  {@const stir=3*part(p,.31,.93)}
  {@const heat=ease(p,.33,.92)}
  {@const k=Math.min(2,Math.floor(stir))}
  {@const f=stir-k}
  {@render burner(146,169,.62)}<Skillet/>
  {#if load<1}<g transform={tipPose(load,128,64,33,71)}>{@render bowl()}</g>{/if}
  {#each nuts as b (b.i)}
    {@const slot=(b.x+1)*.5}
    {@const push=ease(stir,.12+.54*slot,.32+.54*slot)-ease(stir,1.12+.54*(1-slot),1.32+.54*(1-slot))+ease(stir,2.12+.54*slot,2.32+.54*slot)}
    {@const x=146+64*b.x+push*(13-5*b.x)}
    {@const y=119+20*b.y+3*Math.sin(push*Math.PI+b.angle*.05)*push}
    {@const arrive=ease(load,.24+.36*b.i/19,.43+.36*b.i/19)}
    <g transform="{feedPose(load,128,64,33,b.x,b.y,b.i/19,x,y)} rotate({b.angle+push*(b.i%2?54:-37)}) scale({mix(.49,.74,arrive)})">{@render kernel(ease(heat,b.i%3*.045,1))}</g>
  {/each}
  {#if p>=.28 && p<.975}
    {@const enter=ease(p,.28,.325)-ease(p,.93,.975)}
    {@const travel=ease(f,.11,.84)}
    {@const sx=mix(k%2?223:79,k%2?79:223,travel)}
    <g opacity={enter}><WoodenSpoon x={sx} y={116+10*Math.sin(2*Math.PI*travel)-31*(1-enter)} angle={24+15*Math.sin(2*Math.PI*travel)}/></g>
  {/if}
{:else if step===15}
  {@const across=5*part(p,.03,.52)}
  {@const along=4*part(p,.54,.945)}
  {@render board()}
  {#each rows as y,r (y)}
    {#each columns as x,c (x)}
      {@const i=r*5+c}
      {@const cx=x+((i*7)%5-2)*.65}
      {@const cy=y+((i*5)%7-3)*.65}
      {@const v=.08+.51*(cy+6-77)/90}
      {@const h=.08+.54*(cx+10-64)/187}
      {@const open=ease(across,c+v,c+v+.19)}
      {@const split=ease(along,r+h,r+h+.20)}
      <defs>
        <g id="{id}-kernel{i}" transform="translate({cx} {cy}) rotate({(i*41)%73-36})">{@render kernel(1)}</g>
        {#each sides as s (s)}{#each sides as t (t)}
          <clipPath id="{id}-quadrant{i}-{s}-{t}"><rect x={s<0?x-17:x} y={t<0?y-15:y} width="17" height="15"/></clipPath>
        {/each}{/each}
      </defs>
      {#each sides as s (s)}{#each sides as t (t)}
        {@const chip=i*4+(s>0?2:0)+(t>0?1:0)}
        <g transform="translate({s*(2.5+.45*(i%3))*open+(chip*7%12)*split} {t*(2+chip*3%5)*split})">
          {#if split<1}<g opacity={1-split} clip-path="url(#{id}-quadrant{i}-{s}-{t})"><use href="#{id}-kernel{i}"/></g>{/if}
          {#if split>0}<g opacity={split} transform="translate({cx+s*4.4} {cy+t*2.6}) rotate({(chip*53%156-78)*split}) scale({.86+chip%4*.12})">{@render grain(chip)}</g>{/if}
        </g>
      {/each}{/each}
    {/each}
  {/each}
  {#if p<.54}
    {@const k=Math.min(4,Math.floor(across))}
    {@const f=across-k}
    {@const next=ease(f,.78,1)}
    <g opacity={1-ease(p,.52,.54)}><ChefKnife transform="translate({mix(columns[k],columns[Math.min(4,k+1)],next)} {77+90*(part(f,.08,.59)-ease(f,.63,.78))}) rotate(-106) scale(.63) translate(48 22)"/></g>
  {:else if p<.985}
    {@const k=Math.min(3,Math.floor(along))}
    {@const f=along-k}
    {@const back=ease(f,.70,1)}
    <g opacity={ease(p,.53,.555)-ease(p,.945,.985)}><ChefKnife transform="translate({64+187*(part(f,.08,.62)-back)} {mix(rows[k],rows[Math.min(3,k+1)],back)-24*Math.sin(back*Math.PI)}) scale(-.63 .63) translate(48 22)"/></g>
  {/if}
{/if}
