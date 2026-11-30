<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { poultry, vegetables, peas, riceBed, morsel, fond } from './CurryRiceWithChickenFood.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const vegPeas=[...vegetables,...peas];
  type Piece=(typeof poultry)[number];

  // Chicken lands to one side of the rice. Folding carries it into the vegetables on the other.
  function place(s:Piece, fold:number, swirl:number) {
    const meat=s.kind==='chicken'||s.kind==='onion';
    const a=swirl*(.68+.12*(s.i%3));
    const x=mix(meat?-15+58*s.x:32+40*s.x,84*s.x,fold);
    const y=mix(meat?13*s.y:11*s.y,18*s.y,fold);
    return [x*Math.cos(a)-y*4.4*Math.sin(a), x*.227*Math.sin(a)+y*Math.cos(a)];
  }
</script>

{#snippet toppings(group:Piece[], fold:number, swirl:number)}
  {#each group as s (s.key)}
    {@const xy=place(s,fold,swirl)}
    <g transform="translate({xy[0]} {xy[1]-1}) rotate({s.angle+swirl*17}) scale({s.kind==='chicken'?.77:s.kind==='pea'?.82:.70})">{@render morsel(s.kind,s.i,1)}</g>
  {/each}
{/snippet}

{#snippet scrapeAndFold()}
  {@const veggies=step===17}
  {@const t=part(p,.035,veggies?.575:.815)}
  {@const tip=ease(t,.055,.23)-ease(t,.82,1)}
  {@const park=ease(p,.80,.97)}
  {@const center=veggies?ease(p,.575,.78):0}
  {@const potX=veggies?mix(121,160,center):mix(121,110,park)}
  {@const potY=mix(133,93,center)}
  {@const size=veggies?mix(.80,1,center):mix(.80,.73,park)}
  {@const fold=veggies?ease(p,.66,.97):0}
  {@const wave=veggies?.58*Math.sin(Math.PI*4*part(p,.655,.96)):0}
  {@const stay=veggies?ease(p,.56,.73):0}
  {@const lipX=veggies?165+180*stay:165+27*park}
  {@const lipY=veggies?75-18*stay:75+54*park}
  {@const panScale=veggies?.49:.49-.052*park}
  {@const angle=-26*tip}
  {@const rad=angle*Math.PI/180}
  {@const group=veggies?vegPeas:poultry}
  {@const oilLeft=1-ease(t,.24,.805)}
  <g transform="translate({potX} {potY}) scale({size})">
    {@render riceBed(veggies?1:1-oilLeft,wave*.36)}
    {#if veggies}{@render toppings(poultry,fold,wave)}{/if}
  </g>
  {#if stay<1}
    {@render stream(lipX,lipY,lipX-16,potY-4,'#dbaf55',4.2,ease(t,.22,.33)-ease(t,.75,.83))}
    <g transform="translate({lipX} {lipY}) rotate({angle}) scale({panScale}) translate(-43 -120)">
      <Skillet />{@render fond()}
      {#if oilLeft>0}
        <g transform="translate({-84*(1-oilLeft)} 0)">{@render oil(.9*oilLeft,1,t)}</g>
      {/if}
    </g>
  {/if}
  {#each group as s,i (s.key)}
    {@const batch=Math.min(2,Math.floor((s.x+1)*1.5))}
    {@const release=.245+batch*.15+(s.i%6)*.016}
    {@const slide=1-ease(t,release-.14,release+.07)}
    {@const fall=part(t,release+.07,release+.21)}
    {@const px=(103+s.x*80)*slide*panScale}
    {@const py=s.y*23*slide*panScale}
    {@const dest=place(s,fold,wave)}
    {@const endSize=s.kind==='chicken'?.77:s.kind==='pea'?.82:.70}
    <g transform="translate({mix(lipX+px*Math.cos(rad)-py*Math.sin(rad),potX+size*dest[0],fall)} {mix(lipY+px*Math.sin(rad)+py*Math.cos(rad),potY+size*(dest[1]-1),fall*fall)}) rotate({s.angle+(1-fall)*angle+wave*17}) scale({mix(panScale*.93,size*endSize,fall)})">
      {@render morsel(s.kind,s.i,1)}
    </g>
  {/each}
  {#if t>.08 && t<.86}
    {@const strokes=part(t,.12,.76)*3}
    {@const k=Math.min(2,Math.floor(strokes))}
    {@const f=strokes-k}
    {@const push=ease(f,.04,.68)}
    {@const back=ease(f,.7,1)}
    {@const reach=58+k*44}
    {@const sx=mix(reach,5,push)+back*(reach+39)}
    <g transform="translate({lipX} {lipY}) rotate({angle}) scale({panScale})" opacity={ease(t,.08,.14)-ease(t,.77,.86)}>
      <WoodenSpoon x={sx} y={7-16*Math.sin(back*Math.PI)} angle={27+9*push} />
    </g>
  {/if}
  {#if veggies && p>.62 && p<.99}
    {@const phase=part(p,.66,.955)*Math.PI*4}
    {@const appear=ease(p,.62,.67)-ease(p,.95,.99)}
    <g transform="translate({potX} {potY}) scale({size})" opacity={appear}>
      <WoodenSpoon x={53*Math.cos(phase)} y={12*Math.sin(phase)-25*(1-appear)} angle={18+13*Math.cos(phase)} />
    </g>
  {/if}
{/snippet}

{#snippet heatThrough()}
  {@const hot=ease(p,.09,.92)}
  {@const stir=part(p,.18,.81)}
  {@const a=stir*2*Math.PI}
  {@const motion=.66*Math.sin(a)}
  {@const contact=ease(p,.12,.21)-ease(p,.81,.9)}
  {@render burner(160,177,.15+.72*ease(p,.03,.35))}
  <g transform="translate(160 93)">
    {@render riceBed(1,motion*.36)}
    {@render toppings(poultry,1,motion)}
    {@render toppings(vegPeas,1,motion)}
    {#if contact>0}<g opacity={contact}><WoodenSpoon x={55*Math.cos(a)} y={13*Math.sin(a)-24*(1-contact)} angle={21+17*Math.cos(a)} /></g>{/if}
  </g>
  <g opacity={hot*.93}>{@render steam(111,73,p)}{@render steam(159,64,p+.19)}{@render steam(202,74,p+.43)}</g>
{/snippet}

{#if step===8 || step===17}{@render scrapeAndFold()}
{:else if step===18}{@render heatThrough()}
{/if}
