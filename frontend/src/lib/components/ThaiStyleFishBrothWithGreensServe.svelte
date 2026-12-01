<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { liquid } from './ThaiCoconutVegBrothFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { broth, sides, portion, foodDefs } from './ThaiStyleFishBrothWithGreensFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const place=$derived(step===10?ease(p,0,.15):1);
  const scoops=$derived(step===10?2*part(p,.15,.90):2);
  const away=$derived(step===10?ease(p,.90,.995):1);
  const panSize=$derived(mix(1,.68,place));
  const panY=$derived(mix(110,64,place)-52*away);
  const bowlY=133;
  const bowlX=(s:number)=>160+77*s;
  const herbs=sites(9);
</script>

{#snippet saucepan()}
  {@const first=ease(scoops,.16,.28)}
  {@const last=ease(scoops,1.16,1.28)}
  {@const level=1-(first+last)/2}
  <g transform="translate(160 {panY}) scale({panSize}) translate(-160 -110)" opacity={1-away}>
    {#if place<1}<g opacity={1-place}>{@render burner(160,182,.62*(1-place))}</g>{/if}
    {@render pot('#897665')}
    {#if level>0}
      {@render liquid(160+18*(first-last),110+4*(1-level),77*Math.sqrt(level),19.4*Math.sqrt(level),broth,1)}
      <g opacity={.5*level}>{@render steam(126,89,p)}{@render steam(194,90,p+.27)}</g>
    {/if}
  </g>
{/snippet}

{#snippet servePortion(side:number,j:number)}
  {@const t=part(scoops-j)}
  {@const dip=ease(t,.015,.16)}
  {@const gather=ease(t,.16,.28)}
  {@const carry=ease(t,.28,.59)}
  {@const tip=ease(t,.58,.68)-ease(t,.84,.96)}
  {@const drop=part(t,.66,.85)}
  {@const leave=ease(t,.87,.99)}
  {@const sourceX=160+side*34*panSize}
  {@const sourceY=panY+2*j*panSize*ease(scoops,.16,.28)}
  {@const x=mix(sourceX,bowlX(side)-12,carry)+24*leave}
  {@const y=mix(sourceY,bowlY-43,carry)-12*Math.sin(Math.PI*carry)-20*(1-dip)-35*leave}
  {@const angle=43*tip-16*(1-dip)}
  {@const rad=angle*Math.PI/180}
  {@const lipX=x+14*Math.cos(rad)}
  {@const lipY=y+14*Math.sin(rad)}
  {#if t>0 && t<1}
    {@render jet(t,.62,.795,lipX,lipY,bowlX(side),bowlY,broth,6.8)}
    <g transform="translate({x} {y}) rotate({angle}) scale(1.13) translate(11 1)" opacity={ease(t,0,.055)-ease(t,.94,1)}><KitchenLadle full={gather-ease(t,.63,.82)} liquid={broth}/></g>
  {/if}
  <g transform="translate({mix(mix(sourceX,x+9*tip,gather),bowlX(side),drop)} {mix(mix(sourceY,y-2+6*tip,gather),bowlY,drop*drop)}) rotate({angle*gather*(1-drop)}) scale({mix(mix(panSize,.33,gather),1.49,drop)} {mix(mix(panSize,.35,gather),.95,drop)})">
    {@render portion(id,side)}
  </g>
{/snippet}

{#snippet garnish()}
  {@const travel=ease(p,.405,.56)}
  {@const exit=ease(p,.92,.995)}
  {@const x=mix(bowlX(-1)+12,bowlX(1)+12,travel)+47*exit}
  {@const y=68-15*Math.sin(Math.PI*travel)-42*exit}
  {@const a=35*(ease(p,.02,.12)-ease(p,.34,.43)+ease(p,.56,.64)-ease(p,.85,.94))}
  {@const angle=a*Math.PI/180}
  {#if exit<1}<g transform="translate({x} {y}) rotate({a}) translate(-33 0) scale(.465)" opacity={1-exit}>{@render bowl()}</g>{/if}
  {#each sides as s,j (s)}
    {@const t=part(p,.02+.52*j,.413+.52*j)}
    {#each herbs as h (h.i)}
      {@const release=.20+.44*h.i/(herbs.length-1)}
      {@const slide=ease(t,release-.17,release)}
      {@const fall=part(t,release,release+.29)}
      {@const dx=(-33+18*h.x+5*s)*(1-slide)}
      {@const dy=(3*h.y+s*1.4)*(1-slide)}
      {@const bx=bowlX(s)+s*47*h.x}
      {@const by=bowlY+8*h.y}
      <g transform="translate({mix(x+dx*Math.cos(angle)-dy*Math.sin(angle),bx,fall)} {mix(y+dx*Math.sin(angle)+dy*Math.cos(angle),by,fall*fall)}) rotate({s*h.angle+a*(1-fall)+47*Math.sin(fall*Math.PI)}) scale({mix(.49,.70+.06*(h.i%3),fall)})"><PadThaiBite kind="coriander"/></g>
    {/each}
  {/each}
{/snippet}

{@render foodDefs(id,1)}
{#if step===10 && away<1}{@render saucepan()}{/if}
{#each sides as s,j (s)}
  {@const fill=ease(scoops-j,.685,.865)}
  <g transform="translate({bowlX(s)} {bowlY+23*(1-place)})" opacity={place}>
    {@render bowl()}
    {#if fill>0}{@render liquid(0,1.5*(1-fill),63*Math.sqrt(fill),13.3*Math.sqrt(fill),broth,fill)}{/if}
  </g>
{/each}
{#each sides as s,j (s)}
  {@render servePortion(s,j)}
  {#if scoops-j>.69}<g opacity={.46*ease(scoops-j,.69,.88)}>{@render steam(bowlX(s)-10,bowlY-19,p+j*.4)}</g>{/if}
{/each}
{#if step===11}{@render garnish()}{/if}
