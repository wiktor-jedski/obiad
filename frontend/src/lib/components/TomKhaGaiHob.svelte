<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { pot, surface, simmer } from './PrawnFennelBisqueFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { bite, chicken, herbs, mushrooms, paste, peppers, seasoned, tint, type Piece } from './TomKhaGaiFood.svelte';
  import Season from './TomKhaGaiSeason.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const lip={x:148,y:64,r:67,s:.76};
  const veg=[...mushrooms,...peppers];
  const aromatics=herbs.filter(s=>s.kind!=='root');
  const roots=herbs.filter(s=>s.kind==='root');
  const stock=$derived(step===8?ease(p,.15,.37):1);
  const milk=$derived(step===8?ease(p,.63,.85):1);
  const level=$derived(.51*stock+.49*milk);
  const color=$derived(step>=13?seasoned:step===12?`rgb(${mix(246,239,ease(p,.80,.99))} ${mix(232,224,ease(p,.80,.99))} ${mix(201,192,ease(p,.80,.99))})`:tint(216,171,105,milk));
  const stir=$derived(step===9?part(p,.61,.855):step===11?part(p,.37,.67):step===12?part(p,.775,.98):0);
  const contact=$derived(ease(stir,.02,.15)-ease(stir,.86,1));
  const angle=$derived(2*Math.PI*ease(stir,.14,.87));
  const cooked=$derived(step===10?ease(p,.35,.76):Number(step>10));
  const soft=$derived(step===11?ease(p,.53,.9):Number(step>11));
  const heat=$derived(step===8?1:step===9?1-.36*ease(p,.66,.90):.64);
  const bubbling=$derived(step===8?0:step===9?.42*ease(p,.67,.91):.42);
  const dish=$derived(step===9?part(p,.29,.615):step===10?part(p,.015,.43):step===11?part(p,.015,.39):1);
  const batchVisible=$derived((step===9 && p>=.26 && p<.63) || (step===10 && p<.45) || (step===11 && p<.41));
</script>

{#snippet pieces(group:Piece[],adding:boolean)}
  {#each group as s (s)}
    {@const dx=160+s.x*Math.cos(angle)-s.y*4.85*Math.sin(angle)}
    {@const dy=109+s.y*Math.cos(angle)+s.x/4.85*Math.sin(angle)}
    {@const pos=adding?transfer(dish,lip,s.x*.81,s.y*.90,dx,dy,s.i):null}
    <g transform="translate({pos?.x??dx} {pos?.y??dy}) rotate({s.a+(pos?.turn??0)+17*Math.sin(angle)}) scale({adding?mix(.80,1,pos?.fall??1):1})" opacity={adding && step===9?ease(p,.26,.29):1}>{@render bite(s.kind,s.i,s.kind==='thigh'?cooked:s.kind==='oyster'?soft:1)}</g>
  {/each}
{/snippet}
{@render burner(160,182,.66*heat)}{@render pot()}{@render surface(color,level)}
{#if step===8}
  {@const t=part(p,.465,.985)}
  {@const tilt=ease(t,.06,.24)-ease(t,.73,.92)}
  {@const out=ease(t,.81,1)}
  {@render pour(part(p,0,.49),147,57,109+18*(1-level),'#d8ab69',.97)}
  {#if p>=.44 && t<1}<g transform="translate({183+30*out} {60-12*out}) rotate({-98*tilt}) scale(.94) translate(18 0)" opacity={ease(p,.44,.49)*(1-out)}>{@render tin('coconut',1-ease(t,.23,.70))}</g>{/if}
  {@render jet(t,.23,.68,183,60,172,109+18*(1-level),'#fff4d8',7)}
  {#if milk>0 && milk<1}<g transform="translate(172 {109+18*(1-level)}) scale(.68 .72) translate(-160 -109)" opacity={Math.sin(Math.PI*milk)}>{@render swirl(milk,'#fff6df',.95,160,109)}</g>{/if}
{:else}
  {@render simmer(p,bubbling)}
  <g opacity={bubbling}>{@render steam(111,91,p)}{@render steam(208,93,p+.25)}</g>
  {#if batchVisible}<g transform={tipped(dish,lip)} opacity={(step===9?ease(p,.26,.29):1)*(1-ease(dish,.84,.99))}>{@render plate()}</g>{/if}
  {#if step!==9 || p>=.26}{@render pieces(aromatics,step===9)}{/if}
  {#if step===9}
    {#each roots as s,i (s)}
      {@const landed=ease(p,.26*(i+.79)/2,.26*(i+.88)/2)}
      {@const dispersed=ease(stir,.14,.87)}
      <g transform="translate({mix(153+i*3,160+s.x,dispersed)} {mix(110+i*2,109+s.y,dispersed)})" opacity={landed}>
        <g transform="scale({mix(.72,.31,dispersed)})" opacity={1-dispersed}>{@render paste()}</g><g opacity={dispersed}>{@render bite('root',i)}</g>
      </g>
    {/each}
  {:else}{@render pieces(roots,false)}{/if}
  {#if step>=10}{@render pieces(chicken,step===10)}{/if}
  {#if step>=11}{@render pieces(veg,step===11)}{/if}
  {#if step===9 || step===12 || step===13}<Season {step} progress={p}/>{/if}
  {#if contact>0}
    {@render swirl(stir,step===12?'#c29860':'#efd5a2',.6*contact)}
    <g opacity={Math.min(1,contact*3)}><WoodenSpoon x={160+46*Math.sin(angle)} y={113+8*Math.cos(angle)-47*(1-contact)} angle={22-17*Math.sin(angle)}/></g>
  {/if}
  {#if step>=9 && step<=11}
    {@const elapsed=step===9?part(p,.70,.97):step===10?part(p,.37,.78):part(p,.63,.95)}
    {#if elapsed>0}<g opacity={Math.min(1,elapsed*8)}>{@render timer(step===9?'6–8 min':step===10?'8–10 min':'3–5 min',elapsed)}</g>{/if}
  {/if}
  {#if step===10}<g transform="translate({160+chicken[4].x-171} {109+chicken[4].y-134})">{@render thermometer(p,'74°C')}</g>{/if}
{/if}
