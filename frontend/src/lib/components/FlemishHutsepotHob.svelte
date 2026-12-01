<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { lid, cupPour, bubbles } from './OssobucoFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { timer } from './PadThai.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { onionBit } from './CarbonadaCriollaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { part, ease, mix, spoon } from './ZucchiniKitchen.svelte';
  import { stewBase, tubers, garden, herbs, herb, vegetable, mustard, alliums, soupColor } from './FlemishHutsepotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const melt=$derived(step===3?ease(p,.04,.47):1);
  const wilt=$derived(step===3?ease(p,.41,.92):1);
  const potatoTime=$derived(step===4?part(p,0,.54):1);
  const gardenTime=$derived(step===11?part(p,0,.89):1);
  const stock=$derived(step<12?0:step===12?ease(part(p,0,.36),.24,.8):1);
  const stir1=$derived(part(p,.43,.57));
  const stir2=$derived(part(p,.82,.92));
  const stirring=$derived(step===3?part(p,.44,.92):step===4?part(p,.51,.94):step===12?part(p,.77,.96):step===13?(stir1+stir2):step===16?part(p,.08,.92):0);
  const wave=$derived(Math.sin(4*Math.PI*stirring));
  const thick=$derived(step<13?0:step===13?.27*ease(p,.25,.93):step===15?.27:step===16?.27+.73*ease(p,.12,.87):1);
  const op=$derived(step===13?1-ease(p,.025,.18)+ease(p,.30,.42)-ease(p,.66,.72)+ease(p,.75,.81)-ease(p,.93,.99):step===15?ease(p,.02,.15):1);
  const grab=$derived(6*part(p,.20,.95));
  const bite=$derived(part(p,0,.46));
  const mustardT=$derived(part(p,.36,.56));
</script>

{#snippet stirringSpoon(t:number,phase:number)}
  {@const touch=ease(t,0,.09)-ease(t,.90,.995)}
  {#if touch>0}<g opacity={Math.min(1,touch*3)}><WoodenSpoon x={158+54*Math.sin(phase*4*Math.PI)} y={93+11*Math.cos(phase*4*Math.PI)-39*(1-touch)} angle={26+16*Math.sin(phase*4*Math.PI)} /></g>{/if}
{/snippet}
{#snippet potHerbs()}
  {#each herbs as h,i (h)}
    {@const move=step===15?ease(grab-i,.25,.79):0}
    {@const x=h[0]+3*wave*Math.cos(i)}
    {@const y=h[1]+1.5*wave*Math.sin(i)}
    {#if step===4 && potatoTime<1}
      <g transform={transfer(potatoTime,i+tubers.length,tubers.length+herbs.length,x,y,h[2],.80)}>{@render herb(i)}</g>
    {:else}
      <g transform="translate({mix(x,47+(i%3)*10,move)} {mix(y,151+Math.floor(i/3)*8,move)-36*Math.sin(Math.PI*move)}) rotate({h[2]+25*move}) scale(.80)">{@render herb(i,step===13?ease(p,.2,.96):step===15?1:0)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet potContents()}
  {@render stewBase(stock,thick,melt,step===3?0:1,wilt,wave)}
  {#if step===3}
    {@const t=part(p,.055,.51)}
    {@render feeder(t)}
    {#if melt<1}<g transform="translate(161 95) scale({.83*(1-melt)})">{@render butter()}</g>{/if}
    {#each alliums as s (s.i)}
      {@const x=160+83*s.x+5*wave*Math.sin(s.i)}
      {@const y=94+14*s.y+2*wave*Math.cos(s.i)}
      <g transform={transfer(t,s.i,alliums.length,x,y,s.angle,s.i%4===0?.55:.82)}>{@render onionBit(wilt)}</g>
    {/each}
  {:else}
    {#if step===4 && potatoTime<1}{@render feeder(potatoTime)}{/if}
    {#each tubers as v,i (v)}
      {@const x=v.x+7*wave*Math.cos(i)}
      {@const y=v.y+3*wave*Math.sin(i)}
      {@const size=.86-.1*stock}
      <g transform={step===4?transfer(potatoTime,i,tubers.length+herbs.length,x,y,v.a,size):`translate(${x} ${y}) rotate(${v.a+wave*9}) scale(${size})`}>{@render vegetable('potato',thick)}</g>
    {/each}
    {#if step>=11}
      {#if step===11 && gardenTime<1}{@render feeder(gardenTime)}{/if}
      {#each garden as v,i (v)}
        {@const x=v.x+7*wave*Math.cos(i+2)}
        {@const y=v.y+3*wave*Math.sin(i+2)}
        {@const size=.83-.08*stock}
        <g transform={step===11?transfer(gardenTime,i,garden.length,x,y,v.a,size):`translate(${x} ${y}) rotate(${v.a+11*wave}) scale(${size})`}>{@render vegetable(v.kind)}</g>
      {/each}
    {/if}
  {/if}
{/snippet}
{#snippet mustardDose()}
  {@const t=mustardT}
  {@const fall=ease(t,.36,.67)}
  {@const leave=ease(t,.68,.94)}
  {@const mixIn=ease(p,.78,.9)}
  {#if p>=.35 && leave<1}<g opacity={ease(p,.35,.37)*(1-leave)} transform="translate({152+22*leave} {48-26*leave}) rotate({-43*ease(t,.10,.41)}) scale(.92)">{@render spoon()}</g>{/if}
  {#if p>=.35 && mixIn<1}<g transform="translate({mix(151,142,fall)+15*mixIn} {mix(45,99,fall*fall)}) rotate({-17+24*fall}) scale({.75+.42*mixIn} {.75-.51*mixIn})" opacity={ease(p,.35,.37)*(1-mixIn)}>{@render mustard()}</g>{/if}
{/snippet}
{#snippet herbRemoval()}
  {@const k=Math.min(5,Math.floor(grab))}
  {@const f=grab-k}
  {@const h=herbs[k]}
  {@const next=herbs[Math.min(5,k+1)]}
  {@const carry=ease(f,.25,.79)}
  {@const release=ease(f,.80,.99)}
  {@const dx=47+(k%3)*10}
  {@const dy=151+Math.floor(k/3)*8}
  {@const cx=mix(mix(h[0],dx,carry),next[0],release)}
  {@const cy=mix(mix(h[1],dy,carry)-36*Math.sin(Math.PI*carry),next[1]-26,release)-26*(1-ease(f,.01,.22))*(1-release)}
  {#if p>.17 && p<.975}<g transform="translate({cx} {cy}) scale(.65)" opacity={ease(p,.17,.20)-ease(p,.95,.975)}>{@render tongs(1-ease(f,.10,.24)+ease(f,.77,.87))}</g>{/if}
{/snippet}

{@render burner(160,181,step===3 || step===4?.57:.27)}
{@render potContents()}
{#if step===15}<g transform="translate(57 154) scale(.63 .70)">{@render plate()}</g>{/if}
{#if step>=4 && step<=15}{@render potHerbs()}{/if}
{#if step>=13}{@render bubbles(p,160,93,85,16,.47*(1-.65*thick))}{/if}
<g transform="translate(164 75) scale(1.05)">{@render steam(p,step===3?.64*wilt:.69*op)}</g>
{#if step===3 || step===4}
  {@render stirringSpoon(stirring,stirring)}
  <g transform="translate(213 7) scale(.88)">{@render timer('5 min',stirring)}</g>
{:else if step===12}
  {#if p<.36}<g opacity={1-ease(p,.31,.36)}>{@render cupPour(part(p,0,.36),192,44,189,92,'#d7ad62',1,.84)}</g>{/if}
  {@render mustardDose()}
  {#if p>=.54}<g opacity={1-ease(p,.81,.94)}>{@render seasoning(part(p,.54,.72),'salt',135,93,26)}</g>{/if}
  {#if p>=.63}<g opacity={1-.86*ease(p,.82,.96)}>{@render seasoning(part(p,.63,.81),'pepper',184,98,27)}</g>{/if}
  {@render stirringSpoon(stirring,stirring)}
{:else if step===13 || step===15}
  {#if step===13}
    {@render stirringSpoon(stir1,stir1)}{@render stirringSpoon(stir2,stir2)}
    {#if p>.565 && p<.675}<g opacity={ease(p,.565,.575)-ease(p,.66,.675)}>{@render cupPour(part(p,.575,.66),206,54,184,96,'#9ccdd3',.52,.62)}</g>{/if}
    <g transform="translate(1 5) scale(.84)">{@render timer('20–25 min',ease(p,.12,.97))}</g>
  {/if}
  {#if step===13 || op<1}
    <g transform="translate({160+57*op} {96-53*op}) rotate({12*op}) scale({1-.36*op} {1.19-.57*op})" opacity={1-ease(op,.84,1)}>{@render lid()}</g>
    <g transform="translate(246 91) scale(.5 .82)">{@render steam(p,(1-op)*.84)}</g>
  {/if}
  {#if step===15}{@render herbRemoval()}{/if}
{:else if step===16}
  {#if stirring>0 && stirring<1}
    <g transform="translate({158+54*Math.sin(stirring*4*Math.PI)} {96+11*Math.cos(stirring*4*Math.PI)})" opacity={Math.sin(Math.PI*stirring)*thick}><path d="M-30 2 q13 6 25 0 t23 -3 m-13 7 11 -3" fill="none" stroke="#fae9ba" stroke-width="2.3"/></g>
  {/if}
  {@render stirringSpoon(stirring,stirring)}
{:else if step===17}
  {#if p<.49}
    {@const dip=ease(bite,.08,.46)}
    {@const lift=ease(bite,.48,.96)}
    <g transform="translate({152+41*lift} {56+40*dip-109*lift}) rotate({-13+19*dip}) scale(.75)" opacity={1-ease(bite,.84,1)}>
      {@render spoon()}
      {#if dip>.9}<ellipse cy="-1.6" transform="rotate(-20)" rx="10" ry="4.7" fill={soupColor} stroke="none"/><path d="m-4 -1 3 -2 2 1 -2 2Z" fill="#e59746" stroke="none"/>{/if}
    </g>
  {/if}
  {#if p>.48}<g opacity={ease(p,.48,.53)}>{@render seasoning(part(p,.53,.94),'pepper',159,95,60)}</g>{/if}
{/if}
