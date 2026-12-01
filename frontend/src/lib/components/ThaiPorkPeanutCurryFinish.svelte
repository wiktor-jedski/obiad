<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { vessel } from './SamlarKariKhmerRedCurryFood.svelte';
  import { coldCabinet } from './PrawnFennelBisqueFood.svelte';
  import { snowflake } from './CurryRiceWithChickenFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { leaf } from './StuffedPepperFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { portion, medallion, cob, curry } from './ThaiPorkPeanutCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const garnish=sites(8);
</script>

{#snippet pan(x:number,y:number,k:number,left:number)}
  <g transform="translate({x} {y}) scale({k})">{@render vessel('#998171')}
    {#if left>0}<g transform="scale({Math.sqrt(left)})">{@render portion()}</g>{/if}
    <g opacity={Math.min(1,left*3)}>{@render steam(1,-12,p)}</g>
  </g>
{/snippet}
{#snippet ladle(t:number,sx:number,sy:number,dx:number,dy:number,k:number)}
  {@const dip=ease(t,.055,.18)}
  {@const across=ease(t,.24,.54)}
  {@const turn=ease(t,.53,.70)}
  {@const empty=ease(t,.64,.85)}
  {@const full=ease(t,.18,.24)*(1-empty)}
  {@const x=mix(sx,dx,across)}
  {@const y=mix(sy-22*(1-dip),dy-26,across)-28*Math.sin(across*Math.PI)}
  {@const lipX=dx+10*k}
  {@const lipY=dy-26+7*k}
  {@render stream(`M${lipX} ${lipY} Q${lipX+1} ${dy-9} ${lipX} ${dy}`, .63,.86,t,curry,5*k)}
  {#each [0,1] as i (i)}
    {@const drop=part(t,.66+i*.035,.80+i*.035)}
    {#if drop>0 && drop<1}<g transform="translate({lipX+i*2} {mix(lipY,dy,drop*drop)}) rotate({-14+i*18}) scale(.40)">{#if i}{@render cob(i,1)}{:else}{@render medallion(i,1,1)}{/if}</g>{/if}
  {/each}
  {#if t<1}<g transform="translate({x+16*ease(t,.87,1)} {y-16*ease(t,.87,1)}) rotate({38*turn}) scale({k}) translate(11 0)" opacity={1-ease(t,.87,1)}>
    <KitchenLadle {full} liquid={curry}/>
    {#if full>0}<g transform="translate(-12 -2) scale({.48*full} {.46*full})">{@render medallion(2,1,1)}</g><g transform="translate(-7 -1.5) rotate(-17) scale({.35*full})">{@render cob(1,1)}</g>{/if}
  </g>{/if}
{/snippet}
{#snippet packed(fill:number,lid:number,frost:number)}
  <g transform="scale(1 .60)">{@render bowl()}</g>
  {#if fill>0}<g transform="scale({.82*Math.sqrt(fill)} {.44*Math.sqrt(fill)})">{@render portion()}</g>{/if}
  {#if lid>0}
    <g transform="translate(0 {-24*(1-lid)})" opacity={Math.min(1,lid*4)}>
      <ellipse cy="-1" rx="72" ry="11" fill="#d4e5e2" fill-opacity=".48" stroke="#547c80" stroke-width="2.7"/>
      <path d="M-66 2 Q-50 10 -16 10 M-47 -5 Q-30 -9 -12 -8" fill="none" stroke="#e7f2ef" stroke-width="2.3"/>
    </g>
  {/if}
  {#if frost>0}<g opacity={frost}>
    <path d="M-48 1 l9 -3 8 2 7 -4 m-7 4 2 3 M22 -4 l6 3 12 -3 m-13 3 4 5" fill="none" stroke="#e9f4ed" stroke-width="1.6"/>
    <g transform="translate(-37 17) scale(.8)">{@render snowflake()}</g><g transform="translate(34 13) scale(.60)">{@render snowflake()}</g>
  </g>{/if}
{/snippet}
{#snippet freeze()}
  {@const t=part(p,.015,.43)}
  {@const amount=ease(t,.68,.86)}
  {@const move=ease(p,.69,.90)}
  {@const cabinet=ease(p,.46,.68)}
  {@const cool=ease(p,.41,.62)}
  {@const seal=ease(p,.59,.70)}
  {@const x=mix(211,214,move)}
  {@const y=mix(138,35,move)-16*Math.sin(Math.PI*move)}
  <g opacity={cabinet}>{@render coldCabinet()}</g>
  <g opacity={1-cabinet}>{@render pan(87,88,.67,1-.34*ease(t,.18,.29))}</g>
  <g transform="translate({x} {y}) scale({mix(1.08,.46,move)})">
    {@render packed(amount,seal,ease(p,.87,.98))}
    <g opacity={amount*(1-cool)}>{@render steam(0,-8,p)}</g>
  </g>
  {#if t<1}{@render ladle(t,87,88,201,138,.90)}{/if}
  {#if move>0}<g transform="translate(89 104)" opacity={move} stroke="#748d91" stroke-width="1.6">
    <rect x="-28" y="-24" width="56" height="46" rx="4" fill="#faf2db"/>
    <path d="M-25 -24 h50 q3 0 3 4 v8 h-56 v-8 q0 -4 3 -4Z" fill="#84a7a5"/><path d="M-16 -28v9 m32 -9v9" stroke-width="3.2"/>
    <text y="9" text-anchor="middle" stroke="none" fill="#455759" font-size="13" font-family="system-ui,sans-serif" font-weight="650">≤2 mo</text>
  </g>{/if}
{/snippet}
{#snippet thaw()}
  {@const out=ease(p,.035,.28)}
  {@const into=ease(p,.32,.61)}
  {@const frost=1-ease(p,.63,.95)}
  {@const x=mix(mix(214,87,out),214,into)}
  {@const y=mix(mix(35,91,out),118,into)}
  {@render coldCabinet()}
  <g transform="translate({x} {y}) scale({mix(mix(.46,1.05,out),.62,into)})">{@render packed(1,1,frost)}
  </g>
{/snippet}
{#snippet serve()}
  {@const load=part(p,.02,.49)}
  {@const amount=ease(load,.68,.86)}
  {@const exchange=ease(p,.46,.58)}
  {@const scatter=part(p,.57,.97)}
  <g opacity={1-exchange}>{@render pan(82,80,.62,1-.34*ease(load,.18,.29))}</g>
  <g transform="translate(163 141) scale(1.94 1.65)">{@render plate()}</g>
  <g transform="translate(215 138)">{@render riceMound(43,15,1)}<g opacity=".77">{@render steam(1,-16,p)}</g></g>
  {#if amount>0}<g transform="translate(119 141) scale({.81*Math.sqrt(amount)} {.92*Math.sqrt(amount)})">{@render portion()}</g>{/if}
  {#if load<1}{@render ladle(load,82,80,110,141,.95)}{/if}
  {#if exchange>0}
    <g opacity={exchange}>
      {#if scatter<1}<g transform={tipPose(Math.min(scatter,.81),118,71,41,71)} opacity={1-ease(scatter,.81,1)}>{@render bowl()}</g>{/if}
      {#each garnish as s (s.i)}
        <g transform="{feedPose(scatter,118,71,41,s.x,s.y,s.i/7,119+s.x*45,139+s.y*10)} rotate({s.angle+ease(scatter,.24,.8)*48}) scale(.72)">{@render leaf()}</g>
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===13}{@render freeze()}{:else if step===14}{@render thaw()}{:else if step===16}{@render serve()}{/if}
