<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { drips, tap } from './KoshariFood.svelte';
  import { crystals } from './IrishStewFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { basil } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { timer } from './PadThai.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { batches, farfalle, plum } from './MediterraneanPastaSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tomatoes=[[-43,-3,-34],[-15,-8,24],[-28,5,45],[2,2,-16],[-4,-13,46]];
  const sprigs=[[18,1,1],[32,-4,-27],[38,2,-6]];
</script>

{#snippet cook(add:boolean)}
  {@const boil=add?1:ease(p,.31,.89)}
  {@const t=part(p,.015,.43)}
  {@const turn=2*Math.PI*ease(p,.42,.67)}
  {@const cooked=ease(p,.65,.95)}
  {@const spoon=ease(p,.375,.435)-ease(p,.66,.72)}
  {@render burner(151,172,.55+.43*boil)}
  <g transform="translate(151 115) scale(1.13 1.03)">{@render saucepan(id,1,'#93bec4')}</g>
  {#if add}
    {#if t<1}<g transform={tipPose(t,124,62,43,71)} opacity={1-ease(t,.81,1)}>{@render bowl()}</g>{/if}
    {#each batches.pasta as s (s.i)}
      {@const fall=part(t,.24+.36*s.order,.43+.36*s.order)}
      {@const u=s.x*Math.cos(turn)-s.y*Math.sin(turn)}
      {@const v=s.y*Math.cos(turn)+s.x*Math.sin(turn)}
      <g transform="{feedPose(t,124,62,43,s.x,s.y,s.order,151+54*u,114+10*v)} rotate({s.angle+turn*180/Math.PI}) scale({mix(.65,.82,fall)})" opacity={1-.20*fall}>{@render farfalle(cooked)}</g>
    {/each}
  {/if}
  <g transform="translate(151 115) scale(1.13 1)">{@render ripples(p,boil)}</g>
  <g transform="translate(149 94)">{@render steam(p,.82*boil)}</g>
  {#if !add}{@render crystals(part(p,.012,.39),144,60,114,42)}
  {:else}
    {#if spoon>0}<g opacity={Math.min(1,4*spoon)}><WoodenSpoon x={151+35*Math.cos(turn)} y={113+9*Math.sin(turn)-35*(1-spoon)} angle={24+9*Math.cos(turn)} /></g>{/if}
    <g opacity={ease(p,.68,.74)}>{@render timer('≈10 min',part(p,.70,.97))}</g>
  {/if}
{/snippet}

{#snippet drain()}
  {@const t=part(p,.025,.94)}
  {@const empty=ease(t,.20,.74)}
  {@render basin()}
  {#if t<1}<g transform="{tipPose(t,144,82,37,66)} scale(-1 1)" opacity={1-ease(t,.81,1)}>{@render saucepan(id,1-empty,'#a4c5c2',-1)}</g>{/if}
  {@render stream('M144 82 Q156 88 169 111',.19,.76,t,'#a2c6c9',6.5)}
  {@render stream('M143 82 Q155 90 167 111',.19,.75,t,'#e1e9d8',1.8)}
  {@render drips(170,151,p,ease(t,.25,.40)-ease(t,.78,1))}
  <g transform="translate(170 110)">{@render colander()}</g>
  {#each batches.pasta as s (s.i)}
    {@const fall=part(t,.24+.36*s.order,.43+.36*s.order)}
    <g transform="{feedPose(t,144,82,37,s.x,s.y,s.order,170+42*s.x,107+8*s.y-3*(1-s.x*s.x))} rotate({s.angle+27*ease(t,.04,.24)*(1-fall)}) scale({mix(.52,.84,fall)})">{@render farfalle()}</g>
  {/each}
  <g transform="translate({mix(108,172,empty)} {mix(65,84,empty)})">{@render steam(p,.73)}</g>
{/snippet}

{#snippet rinse(produce:boolean)}
  {@const t=part(p,.10,.82)}
  {@const flow=ease(p,.025,.13)-ease(p,.79,.87)}
  {@const x=produce?145+34*Math.sin(t*2*Math.PI):170+30*Math.sin(t*2*Math.PI)}
  {@const tx=produce?145:170}
  {@render basin()}
  {#if produce}
    <g transform="translate(257 61) scale(.43)">
      {@render burner(0,55,.8)}{@render saucepan(id,1,'#9cc0bf')}
      {#each batches.pasta as s (s.i)}<g transform="translate({48*s.x} {10*s.y}) rotate({s.angle}) scale(.82)">{@render farfalle(.45)}</g>{/each}
      {@render ripples(p,.9)}<g transform="translate(-5 -14)">{@render steam(p,.76)}</g>
    </g>
  {/if}
  {@render drips(x,151,p,ease(p,.13,.23)-ease(p,.83,.97))}
  <g transform="translate({x} 110)">{@render colander()}
    {#if produce}
      {#each tomatoes as xy (xy)}<g transform="translate({xy[0]} {xy[1]-3}) rotate({xy[2]}) scale(.55)">{@render plum()}</g>{/each}
      <path d="M50 4 Q40 3 19 -6 M49 5 Q42 -1 36 -11" fill="none" stroke="#76925a" stroke-width="2.3" />
      {#each sprigs as xy (xy)}<g transform="translate({xy[0]} {xy[1]-6}) rotate({xy[2]}) scale(.45)">{@render basil()}</g>{/each}
    {:else}
      {#each batches.pasta as s (s.i)}<g transform="translate({42*s.x} {-3+8*s.y-3*(1-s.x*s.x)+flow*Math.sin(p*32+s.i)}) rotate({s.angle+flow*3*Math.sin(p*21+s.i)}) scale(.84)">{@render farfalle()}</g>{/each}
      <g transform="translate(3 -25)">{@render steam(p,.73*(1-ease(p,.13,.70)))}</g>
    {/if}
  </g>
  {@render tap(tx,37,55*ease(p,.03,.13),flow)}
  {#if flow>0}<g transform="translate({tx-2} {105+1.3*Math.sin(34*p)})" fill="none" stroke="#a9d8dc" opacity={flow} stroke-width="1.7"><path d="m-5 -1 -4 -5 m15 4 5 -4 m-2 8 4 -1" /></g>{/if}
{/snippet}

{#if step===1 || step===2}{@render cook(step===2)}{:else if step===3 || step===9}{@render rinse(step===3)}{:else if step===8}{@render drain()}{/if}
