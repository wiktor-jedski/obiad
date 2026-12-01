<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { timer } from './PadThai.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { foil } from './CheeseBurekFood.svelte';
  import { part, ease, mix, bowl } from './ZucchiniKitchen.svelte';
  import { bowlSites, panSites, chicken, marinade } from './ShawarmaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet shimmer(heat:number)}
  <g fill="none" stroke="#d5ba95" stroke-width="2" opacity={heat*.68}>
    {#each [106,151,192] as x,i (x)}
      {@const wave=Math.sin(p*15+i)*3.1}
      <path d="M{x} {101-i%2*4}q{-4-wave} -7 0 -12t{wave+1} -12"/>
    {/each}
  </g>
{/snippet}

{#snippet turningThigh(s:number[], flip:number, grip:number, secondSear:number)}
  {@const lift=Math.sin(flip*Math.PI)}
  {@const brownedFace=flip>=.5}
  {@const x=s[0]+3*lift}
  {@const y=s[1]-19*lift}
  <g transform="translate({x} {y}) rotate({s[2]-9*lift}) scale(1.22 {.98*Math.max(.09,Math.abs(Math.cos(flip*Math.PI)))})">
    {@render chicken(1,brownedFace?1:.54,brownedFace?1:0,brownedFace?secondSear:1)}
  </g>
  {#if grip>0}
    <g transform="translate({x} {y-1-18*(1-grip)}) rotate({-10+20*lift}) scale(.72)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#snippet firstSide()}
  {@const set=4*part(p,.035,.43)}
  {@const leave=ease(p,.425,.51)}
  {@render burner(146,169,.78)}<Skillet/>
  {#if leave<1}<g transform="translate(66 54) scale(.71 .66)" opacity={1-leave}>{@render bowl()}{@render marinade()}</g>{/if}
  {#each panSites as dst,i (dst)}
    {@const f=set-i}
    {@const place=ease(f,.15,.78)}
    {@const s=bowlSites[i]}
    {@const x=mix(66+s[0]*.71,dst[0],place)}
    {@const y=mix(54+s[1]*.66,dst[1],place)-20*Math.sin(Math.PI*place)}
    {@const sear=ease(p,.46+i*.025,.81+i*.025)}
    {#if i===0 && p>=.81}
      {@render turningThigh(dst,.75*ease(p,.84,.97),ease(p,.81,.84),0)}
    {:else}
      <g transform="translate({x} {y}) rotate({mix(s[2],dst[2],place)}) scale({mix(.65,1.22,place)} {mix(.48,.98,place)})">{@render chicken(1,.54*sear,0,sear)}</g>
    {/if}
    {#if f>0 && f<1}
      {@const grip=ease(f,0,.15)-ease(f,.78,1)}
      <g transform="translate({x} {y-2-8*(1-grip)}) rotate(10) scale(.70)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
    {#if sear>0}<g fill="none" stroke="#e9bf76" stroke-width="1.15" opacity={sear*(.55+.33*Math.sin(p*28+i))}><path d="M{dst[0]-22} {dst[1]+6}q-3 1 -2 2 m44 -8q3 -2 5 0"/></g>{/if}
  {/each}
  <g opacity={ease(p,.42,.49)}>{@render timer('4–5 min',part(p,.45,.97))}</g>
  {@render shimmer(.45*ease(p,.49,.80))}
{/snippet}

{#snippet secondSide()}
  {@const turn=4*part(p,.035,.54)}
  {@render burner(146,169,.78)}<Skillet/>
  {#each panSites as s,i (s)}
    {@const f=turn-i}
    {@const flip=mix(i===0?.75:0,1,ease(f,.15,.78))}
    {@const grip=(i===0?1:ease(f,0,.15))-ease(f,.78,1)}
    {@render turningThigh(s,flip,grip,ease(p,.55,.88))}
  {/each}
  <g opacity={ease(p,.46,.56)}>{@render timer('3–4 min',part(p,.53,.9))}</g>
  {@render shimmer(.36*(1-ease(p,.65,.82)))}
  <g transform="translate(13 -6)">{@render thermometer(p,'74°C')}</g>
{/snippet}

{#snippet plateAndRest()}
  {@const reframe=ease(p,.01,.17)}
  {@const size=mix(1,.50,reframe)}
  {@const px=mix(146,75,reframe)}
  {@const py=mix(120,70,reframe)}
  {@const t=4*part(p,.17,.62)}
  {@const away=ease(p,.615,.72)}
  {@const cx=183-27*away}
  {@const cy=mix(152,132,reframe)}
  {@const cover=ease(p,.68,.85)}
  <g transform="translate({px-162*away} {py}) scale({size}) translate(-146 -120)">{@render burner(146,169,.78*(1-reframe))}<Skillet/></g>
  <g transform="translate({cx} {cy}) scale(1.12 1.3)" opacity={ease(reframe,.48,1)}>{@render plate()}</g>
  {#each panSites as s,i (s)}
    {@const f=t-i}
    {@const carry=ease(f,.15,.79)}
    {@const x=mix(px+(s[0]-146)*size,cx+(s[0]-146)*1.12,carry)}
    {@const y=mix(py+(s[1]-120)*size,cy+(s[1]-120)*.94,carry)-21*Math.sin(Math.PI*carry)}
    {#if f>0 && f<1}
      {@const slide=ease(f,0,.15)-ease(f,.79,1)}
      <g transform="translate({x+5+19*(1-slide)} {y+3-10*(1-slide)}) scale(.71)" opacity={Math.min(1,slide*3)}>{@render spatula()}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({s[2]+6*Math.sin(carry*Math.PI)}) scale({mix(1.22*size,1.25,carry)} {mix(.98*size,1.02,carry)})">{@render chicken(1,1,1,1)}</g>
  {/each}
  {#if p>=.67}
    <g transform="translate({cx+24*(1-cover)} {cy-80*(1-cover)})" opacity={ease(p,.67,.715)}>
      <!-- Open, peaked foil tent: its lower edge is lifted off the hot meat. -->
      <clipPath id="{id}-tent"><path d="M-85 4 -62 -18 -27 -31 33 -34 64 -19 83 0 64 6 40 4 22 8 2 4 -18 8 -41 4 -62 8Z"/></clipPath>
      <g clip-path="url(#{id}-tent)"><g transform="scale(.93 .50) translate(-160 -135)">{@render foil()}</g></g>
      <path d="M-85 4 -62 -18 -27 -31 33 -34 64 -19 83 0 64 6 40 4 22 8 2 4 -18 8 -41 4 -62 8Z" fill="none" stroke="#839395" stroke-width="1.5"/>
      <path d="M-83 3l55 -31 60 -4m-63 7 11 28m55 -28 28 27" fill="none" stroke="#f1f3eb" stroke-width="2"/>
    </g>
  {/if}
  <g opacity={ease(p,.83,.88)}>{@render timer('5 min',part(p,.84,.99))}</g>
{/snippet}

{#if step===7}
  {@const heat=ease(p,.17,.88)}
  {@const land=ease(p,.025,.40)}
  {@render burner(146,169,.78*heat)}<g transform="translate({14*(1-land)} {-33*(1-land)}) rotate({-4*(1-land)} 146 120)"><Skillet/></g>
  {@render shimmer(heat)}
{:else if step===8}{@render firstSide()}{:else if step===9}{@render secondSide()}{:else if step===10}{@render plateAndRest()}{/if}
