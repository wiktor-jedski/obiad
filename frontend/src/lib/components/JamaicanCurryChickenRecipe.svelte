<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './JamaicanCurryChickenRecipePrep.svelte';
  import Hob from './JamaicanCurryChickenRecipeHob.svelte';
  import Serve from './JamaicanCurryChickenRecipeServe.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { timer } from './PadThai.svelte';
  import { chicken, aromatic, meat, herbs } from './JamaicanCurryChickenRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const toss=$derived(step===4?2*part(p,.61,.955):0);
  const jump=$derived(Math.sin(Math.PI*(toss%1))**2);
  const rock=$derived(Math.sin(2*Math.PI*toss));
  const load=$derived(step===4?part(p,0,.32):1);
  const coat=$derived(step===4?ease(toss,.04,1.66):1);
</script>

{#snippet chickenLayer(coating:number,bounce=0)}
  {#each meat as v,i (v)}
    <g transform="translate({.79*v[0]+(i%3-1)*3*bounce} {.76*v[1]-(13+i%4*3)*bounce}) rotate({(i%4-1.5)*9+(i%2?17:-21)*bounce}) scale({.88+(i%3)*.035})">{@render chicken(0,coating)}</g>
  {/each}
{/snippet}
{#snippet coldBowl()}
  {@render bowl()}{@render chickenLayer(1)}
  {#each herbs as s (s.i)}<g transform="translate({57*s.x} {10*s.y}) rotate({s.angle}) scale(.89)">{@render aromatic(s.i)}</g>{/each}
{/snippet}

{#if step<=3 || step===12}
  <Prep {step} progress={p}/>
{:else if step===4}
  <g transform="translate({156+6*rock} {122-6*jump}) rotate({5*rock}) scale(1.34 1.17)">{@render bowl()}{@render chickenLayer(coat,jump)}</g>
  {#if load<1}{@render feeder(load)}{/if}
  {#each herbs as s (s.i)}
    <g transform={transfer(load,s.i,herbs.length,156+76*s.x+6*rock-5*s.y*rock,122+11.7*s.y-(21+3*s.i%8)*jump+7*s.x*rock,s.angle+20*rock,1.17)}>{@render aromatic(s.i)}</g>
  {/each}
  {#each [0,1] as i (i)}
    {@const start=.27+i*.155}
    {#if p>=start && coat<1}<g opacity={1-coat}>{@render powder(part(p,start,start+.18),141+i*36,119+i*4,i?'#887047':'#d7a232',!!i)}</g>{/if}
  {/each}
{:else if step===5}
  {@const cover=ease(p,.02,.22)}
  {@const slide=ease(p,.25,.64)}
  {@const shut=ease(p,.68,.89)}
  <clipPath id="{id}-cabinet"><rect x="151" y="4" width="126" height="191"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(77,217,slide)} {mix(124,121,slide)-16*Math.sin(Math.PI*slide)}) scale({mix(1,.32,slide)})">
    {@render coldBowl()}<g transform="translate(0 {-53*(1-cover)})" opacity={.6+.4*cover}>{@render film()}</g>
  </g>
  {@const edge=mix(310,158,shut)}
  {@const lip=12*(1-shut)}
  <path d="M276 60 L{edge} {60+lip} V{173+lip} L276 173Z" fill={edge>276?'#dbe6db':'#c3d2c8'} stroke="#788f8d"/>
  {#if edge>276}{#each [103,139] as y (y)}<path d="M277 {y} l{edge-278} {lip} v7 l{278-edge} {-lip}Z" fill="#bbcebd" stroke="#94a99f" stroke-width="1"/>{/each}
  {:else}<path d="M{edge+.08*(276-edge)} {77+lip} l{(276-edge)*.26} {-lip*.26}" stroke="#748c89" stroke-width="4"/>{/if}
  <g opacity={ease(p,.71,.83)} transform="translate(12 22)">{@render timer('≥ 1 h',part(p,.73,.98))}</g>
{:else if step===6}
  {@const t=3*part(p,.02,.97)}
  <g transform="translate(85 119) scale(1.04)">{@render bowl()}{@render chickenLayer(1)}</g>
  <g transform="translate(235 139) scale(.87 .74)">{@render bowl()}</g>
  {#each [0,1,2] as batch (batch)}
    {@const f=part(t-batch)}
    {@const gather=ease(f,.16,.28)}
    {@const carry=ease(f,.28,.69)}
    {@const unload=ease(f,.68,.83)}
    {@const startX=49+36*batch}
    {@const x=mix(startX,223+12*batch,carry)}
    {@const y=mix(119,116,carry)-33*Math.sin(carry*Math.PI)}
    {#if t>=batch && t<batch+1}<g transform="translate({x} {y-26*(1-ease(f,.01,.16))-35*ease(f,.81,.98)}) rotate({-24*unload}) scale(.76)" opacity={ease(f,0,.085)-ease(f,.86,1)}>{@render slotted()}</g>{/if}
    {#each herbs as s (s.i)}
      {#if Math.min(2,Math.floor((s.x+1)*1.5))===batch}
        {@const restX=85+59.28*s.x}
        {@const restY=119+10.4*s.y}
        {@const tx=mix(x+(s.i%5-2)*3.2,235+45*s.x,unload)}
        {@const ty=mix(y-1+(s.i%3-1)*2,138+9*s.y,unload*unload)}
        <g transform="translate({mix(restX,tx,gather)} {mix(restY,ty,gather)}) rotate({s.angle+12*carry}) scale(.94)">{@render aromatic(s.i)}</g>
      {/if}
    {/each}
  {/each}
{:else if step>=7 && step<=14}<Hob {step} progress={p}/>
{:else if step===15}<Serve progress={p}/>{/if}
