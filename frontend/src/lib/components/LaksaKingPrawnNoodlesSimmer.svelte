<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { prawnInk } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { broth, pot, brothSurface, chillies, noodles, scatter, shellfish, garnish } from './LaksaKingPrawnNoodlesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const noodleLoad=$derived(step===10?part(p,0,.47):1);
  const soft=$derived(step===10?ease(p,.42,.91):1);
  const prawnLoad=$derived(step===12?part(p,0,.43):1);
  const cooked=$derived(step===12?ease(p,.39,.78):1);
  const greenLoad=$derived(part(p,.06,.93));
</script>

{#snippet squeezeHalves()}
  <g transform="translate(72 68) scale(.66 .86)">{@render plate()}</g>
  {#each [-1,1] as side,i (side)}
    {@const t=part(p,.015+i*.465,.478+i*.465)}
    {@const raise=ease(t,.05,.30)}
    {@const back=ease(t,.70,.94)}
    {@const carry=raise-back}
    {@const pinch=ease(t,.32,.50)-.64*ease(t,.56,.68)}
    {@const x=mix(72+side*18,160+side*16,carry)}
    {@const y=mix(64+side*2,64,carry)-17*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({side*14+(151-side*14)*carry}) scale({.78-.24*pinch} {.72+.09*pinch-.20*back})">{@render limeHalf()}</g>
    {#if t>0 && t<.98}
      {@const engage=ease(t,0,.08)-ease(t,.91,.98)}
      <g transform="translate({x+8*(1-engage)} {y-2-9*(1-engage)}) rotate(19) scale(.91)" opacity={engage}>{@render tongs(1-.8*pinch)}</g>
    {/if}
    {#each [0,1,2,3,4] as n (n)}
      {@const f=part(t,.37+.033*n,.48+.033*n)}
      {@const hit=ease(t,.48+.033*n,.67+.033*n)}
      {@const dx=160+side*16+(n%3-1)*5}
      {#if f>0 && f<1}<path transform="translate({dx} {mix(71,110,f*f)})" d="M0 -4 q4 4 2.4 5.7 q-2.7 2.8 -4.8 0 q-.7 -2.4 2.4 -5.7Z" fill="#e6eeab" stroke="#b3be70" stroke-width=".8"/>{/if}
      {#if hit>0 && hit<1}<ellipse cx={dx} cy="110" rx={2+11*hit} ry={.8+2.6*hit} fill="none" opacity={1-hit} stroke="#fee4a8" stroke-width="1.5"/>{/if}
    {/each}
  {/each}
{/snippet}

{@render burner(160,182,.47)}{@render pot(broth)}{@render brothSurface(1)}
{@render chillies(0,1,1)}
{@render bubbles(p,160,110,71,15,.71)}
<g opacity=".61">{@render steam(119,88,p)}{@render steam(197,89,p+.4)}</g>
{@render noodles(soft,noodleLoad)}
{#if step===10}
  {#if p<.54}
    {@const t=ease(noodleLoad,0,.94)}
    {@const out=ease(p,.37,.54)}
    <g transform="translate({160+42*out} {mix(48,108,t)-36*out}) rotate(17) scale(.86)" opacity={1-out}>{@render tongs(.12+.88*out)}</g>
  {/if}
  {#if p>.40}<g opacity={ease(p,.40,.48)}>{@render timer('3–4 min',part(p,.42,.95))}</g>{/if}
{:else if step===11}{@render squeezeHalves()}
{:else if step===12 || step===13}
  {@render prawnInk(id,cooked)}
  {#if step===12}{@render scatter(prawnLoad)}{/if}
  {@render shellfish(id,prawnLoad)}
  {#if step===12}
    {#if p>.38}<g opacity={ease(p,.38,.45)}>{@render timer('2–3 min',part(p,.41,.72))}</g>{/if}
    <g transform="translate(24 -35)">{@render thermometer(p,'63°C')}</g>
  {:else}
    {@render scatter(greenLoad)}{@render garnish(greenLoad)}
  {/if}
{/if}
