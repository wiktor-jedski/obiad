<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, mix, part, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import { sheetDefs } from './RicePaperDumplingsFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { chilliSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  import { leaf } from './TarbesSaladFood.svelte';
  import { parcel, sprig, dip, chillies } from './VietnameseVegParcelsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sauce=['#a57144','#d2d7b8'];
  const rolls=[[120,108,-11],[131,129,-11],[142,149,-11]];
  const leaves=[[92,112,-23],[79,136,-45],[153,111,19]];
  const herbs=[[181,113,24],[175,142,-60],[87,151,9]];
</script>

{#snippet chill()}
  {@const cover=ease(p,.08,.37)}
  {@const scene=ease(p,.33,.51)}
  {@const slide=ease(p,.52,.78)}
  {@const close=ease(p,.80,.97)}
  {@const x=mix(mix(157,84,scene),216,slide)}
  {@const y=mix(133,131,slide)-21*Math.sin(Math.PI*slide)}
  {@const scale=mix(1.02-.27*scene,.44,slide)}
  <defs><g id="{id}-fridge">{@render fridge()}</g><clipPath id="{id}-case"><rect width="276" height="200"/></clipPath><clipPath id="{id}-door"><rect x="276" width="40" height="200"/></clipPath></defs>
  <g transform="translate({172*(1-scene)} 0)"><use href="#{id}-fridge" clip-path="url(#{id}-case)"/></g>
  <g transform="translate({x} {y}) scale({scale})">
    <g transform="scale(1.43 1.57)">{@render plate()}</g>
    {#each [-18,0,18] as dy,i (dy)}<g transform="translate({(i-1)*11} {dy}) rotate(-9) scale(.93 .68)">{@render parcel(id)}</g>{/each}
    <g transform="translate({-15*(1-cover)} {-85*(1-cover)-2}) rotate({-14*(1-cover)}) scale(1.27 {1.70-.09*cover})">{@render towel(.88)}</g>
  </g>
  <g transform="translate({172*(1-scene)} 0)">
    {#if close<.22}<g transform="translate(276 0) scale({1-close/.22} 1) translate(-276 0)"><use href="#{id}-fridge" clip-path="url(#{id}-door)"/></g>{:else}
      {@const turn=ease(close,.22,1)}
      <path d="M276 60L{276-118*turn} {68-8*turn}V{177-4*turn}L276 173Z" fill="#d5ded2" stroke="#869d99"/><path d="M{276-104*turn} {79-7*turn}v17" stroke="#7f9591" stroke-width={3*turn}/>
    {/if}
  </g>
  {#if scene>0}<g transform="translate(23 24)" opacity={scene}>{@render timer('≤ 1 d',part(p,.51,.96))}</g>{/if}
{/snippet}

{#snippet makeDip()}
  {@const measuring=6*part(p,.015,.48)}
  {@const n=Math.min(5,Math.floor(measuring))}
  {@const f=measuring-n}
  {@const amount=n+ease(f,.55,.80)}
  {@const lime=part(p,.47,.66)}
  {@const squeeze=ease(lime,.27,.68)}
  {@const chilli=part(p,.65,.82)}
  {@const stir=part(p,.81,.975)}
  {@const spin=4*Math.PI*ease(stir,.10,.9)}
  <g transform="translate(161 135) scale(1.05 .92)">{@render dip((amount+.7*squeeze)/6.7,0)}</g>
  {#each [0,1] as kind (kind)}
    {@const sx=kind?256:55}
    {@const left=kind?1-Math.max(0,amount-4)/2:1-Math.min(4,amount)/4}
    <g transform="translate({sx} 76) scale(.49 .55)">{@render bowl()}
      {#if left>0}<ellipse rx={63*Math.sqrt(left)} ry={13*Math.sqrt(left)} fill={sauce[kind]} stroke="none"/>{/if}
      <g transform="translate(0 26)" stroke="#eee3bd" stroke-width="2.6">
        {#if !kind}<path d="M-19 0Q-4 -14 10 -3l8 -5v16l-8 -5Q-4 14 -19 0Z" fill="#547d80"/><circle cx="-10" cy="-1.6" r="1.7" fill="#eee3bd" stroke="none"/>
        {:else}<path d="M-13 9q13 -4 23 -19m-14 15q-6 -4 -5 -8q6 1 7 6m5 -6q-4 -3 -3 -7q5 1 6 4m-9 10q5 -5 11 -4q-3 6 -9 7" fill="none"/>{/if}
      </g>
    </g>
    <text x={sx} y="119" text-anchor="middle" fill="#ecd9ba" stroke="none" font-size="13">{kind?'2':'4'} tbsp</text>
  {/each}
  {#if measuring<6}
    {@const kind=n<4?0:1}
    {@const move=ease(f,.16,.51)}
    {@const reset=ease(f,.82,1)}
    {@const src=kind?256:55}
    {@const x=mix(mix(src,151+kind*18,move),n>=3?256:55,reset)}
    {@const y=mix(76,88,move)-29*Math.sin(Math.PI*move)-19*Math.sin(Math.PI*reset)-12*(1-ease(f,0,.12))}
    {@const tip=ease(f,.51,.59)-ease(f,.77,.87)}
    <g transform="translate({x} {y}) rotate({-49*tip}) scale(.69)">{@render spoon()}
      <ellipse transform="rotate(-20)" rx={11*(ease(f,.07,.17)-ease(f,.55,.78))} ry={5*(ease(f,.07,.17)-ease(f,.55,.78))} fill={sauce[kind]} stroke="none"/>
    </g>
    {#if f>.545 && f<.82}<path d="M{x-6} {y+4}Q{x-11} {y+16} {x-9} {mix(y+4,135,ease(f,.545,.61))}" stroke={sauce[kind]} stroke-width={3.5*(ease(f,.545,.60)-ease(f,.75,.82))} fill="none"/>{/if}
  {/if}
  {@const lift=ease(lime,0,.26)-ease(lime,.76,1)}
  <g transform="translate({mix(112,164,lift)} {mix(53,76,lift)-12*Math.sin(Math.PI*lift)}) rotate({149*lift}) scale({.77*(1-.32*squeeze)} {.77*(1+.07*squeeze)})">{@render limeHalf()}</g>
  {#each [0,1,2,3,4,5,6] as i (i)}
    {@const drop=part(lime,.30+i*.043,.48+i*.043)}
    {#if drop>0 && drop<1}<path d="M0 -3q4 5 1 6q-4 0 -1 -6Z" transform="translate({165+(i%3-1)*(2+6*drop)} {mix(80,134,drop*drop)})" fill="#d2df92" stroke="#9eb366" stroke-width=".8"/>{/if}
  {/each}
  {@const tip=ease(chilli,.04,.30)-ease(chilli,.77,.98)}
  {@const cx=mix(206,184,tip)}
  {@const cy=mix(48,85,tip)}
  <g transform="translate({cx} {cy}) rotate({-32*tip}) scale(.44 .52)">{@render plate()}</g>
  {#each chillies as c (c.i)}
    {@const push=ease(chilli,.15+c.i*.033,.28+c.i*.033)}
    {@const fall=ease(chilli,.28+c.i*.033,.52+c.i*.033)}
    {@const dx=mix(cx+c.x*21,cx-24,push)}
    {@const dy=mix(cy+c.y*5,cy+13,push)}
    <g transform="translate({mix(dx,161+1.05*52*(c.x*Math.cos(spin)-c.y*Math.sin(spin)),fall)} {mix(dy,135+.92*10*(c.x*Math.sin(spin)+c.y*Math.cos(spin)),fall*fall)}) rotate({c.i*31+spin*24}) scale({mix(.62,.79,fall)})">{@render chilliSlice(c.i)}</g>
  {/each}
  {#if stir>0 && stir<1}
    {@const seat=ease(stir,0,.11)-ease(stir,.88,1)}
    <g opacity={seat} transform="translate({161+37*Math.cos(spin)} {135+7*Math.sin(spin)-25*(1-seat)}) scale(.81)">{@render spoon()}</g>
  {/if}
{/snippet}

{#snippet arrange(t:number,selected=true)}
  {@const pile=ease(t,.75,.93)}
  <g transform="translate(125 129) scale(1.49 1.86)">{@render plate()}</g>
  {#if pile<1}<g opacity={1-pile} transform="translate(63 57) scale(.79 1.14)">{@render plate()}</g><g opacity={1-pile} transform="translate(174 47) scale(.77 .91)">{@render plate()}</g>{/if}
  {#each leaves as l,i (l)}
    {@const move=ease(t,.02+i*.06,.22+i*.06)}
    {#if selected || i!==0}<g transform="translate({mix(159+i*9,l[0],move)} {mix(42+i*2,l[1],move)-16*Math.sin(Math.PI*move)}) rotate({mix(7*i,l[2],move)}) scale({mix(.56,.75,move)} {mix(.45,.66,move)})">{@render leaf()}</g>{/if}
  {/each}
  {#each rolls as r,i (r)}
    {@const move=ease(t,.28+i*.115,.47+i*.115)}
    {@const x=mix(56+i*6,r[0],move)}
    {@const y=mix(44+i*12,r[1],move)-29*Math.sin(Math.PI*move)}
    {#if selected || i!==0}<g transform="translate({x} {y}) rotate({mix(-9,r[2],move)}) scale({mix(.71,.91,move)} {mix(.54,.70,move)})">{@render parcel(id)}</g>{/if}
    {#if move>0 && move<1}<g transform="translate({x+2} {y-2}) scale(.56)" opacity={Math.sin(move*Math.PI)**.45}>{@render tongs(.04)}</g>{/if}
  {/each}
  {#each herbs as h,i (h)}
    {@const move=ease(t,.66+i*.045,.80+i*.045)}
    {#if selected || i!==0}<g transform="translate({mix(178+i*8,h[0],move)} {mix(42+i*3,h[1],move)-15*Math.sin(Math.PI*move)}) rotate({h[2]*move}) scale(.76)">{@render sprig(i!==0)}</g>{/if}
  {/each}
{/snippet}

{#snippet eat()}
  {@const separate=ease(p,.014,.235)}
  {@const stack=ease(p,.20,.42)}
  {@const foldA=Math.cos(Math.PI*ease(p,.41,.54))}
  {@const foldB=Math.cos(Math.PI*ease(p,.51,.64))}
  {@const reach=ease(p,.65,.79)}
  {@const plunge=ease(p,.79,.875)}
  {@const rise=ease(p,.882,.978)}
  {@const x=mix(mix(92,112,separate),217,reach)}
  {@const y=mix(mix(112,126,separate),82,reach)+29*plunge-42*rise}
  {@const angle=mix(-23,0,separate)+37*reach}
  <g transform="translate({-299*separate} 0)">{@render arrange(1,false)}</g>
  <g transform="translate(256 132) scale(.70 .72)">{@render dip()}</g>
  <defs><g id="{id}-lettuce">{@render leaf()}</g><clipPath id="{id}-base"><rect x="-48" y="-8" width="96" height="16"/></clipPath><clipPath id="{id}-far"><rect x="-48" y="-43" width="96" height="35"/></clipPath><clipPath id="{id}-near"><rect x="-48" y="8" width="96" height="25"/></clipPath></defs>
  <g transform="translate({x} {y}) rotate({angle}) scale({mix(.75,1.29,separate)} {mix(.66,1.14,separate)})">
    <use href="#{id}-lettuce" clip-path="url(#{id}-base)"/>
    {#each [-1,1] as s (s)}
      {@const factor=s<0?foldA:foldB}
      {#if factor>=0}<g transform="translate(0 {8*s}) scale(1 {factor}) translate(0 {-8*s})"><use href="#{id}-lettuce" clip-path="url(#{id}-{s<0?'far':'near'})"/></g>{/if}
    {/each}
    {#if stack===1}<g transform="scale(.96 .83)">{@render parcel(id)}</g><g transform="translate(-12 -2) rotate(-5) scale(.8)">{@render sprig(false)}</g>{/if}
    {#each [-1,1] as s (s)}
      {@const factor=s<0?foldA:foldB}
      {#if factor<0}<g transform="translate(0 {8*s}) scale(1 {factor}) translate(0 {-8*s})"><use href="#{id}-lettuce" clip-path="url(#{id}-{s<0?'far':'near'})"/></g>{/if}
    {/each}
    {#if plunge>.72}<path d="M34 -7q6 -.8 7 3v8q-2 4 -8 3q2 -3 .4 -5q3 -2 .3 -4Z" opacity={.88*ease(plunge,.72,.95)} fill="#bb814c" stroke="#a47747" stroke-width=".9"/>{/if}
  </g>
  {#if stack<1}
    {@const rx=mix(mix(120,115,separate),112,stack)}
    {@const ry=mix(mix(108,62,separate),126,stack)-10*Math.sin(stack*Math.PI)}
    <g transform="translate({rx} {ry}) rotate({-11*(1-separate)}) scale({mix(.91,1.29*.96,separate)} {mix(.70,1.14*.83,separate)})">{@render parcel(id)}</g>
    <g transform="translate({mix(mix(181,196,separate),96.52,stack)} {mix(mix(113,81,separate),123.72,stack)-12*Math.sin(stack*Math.PI)}) rotate({mix(24,-5,stack)}) scale({mix(.76,1.02,stack)})">{@render sprig(false)}</g>
  {/if}
  {#if reach>0}
    <g transform="translate({x} {y}) rotate({angle}) translate(-28 -3) rotate(-72) scale(.65)" opacity={ease(reach,0,.22)}>{@render tongs(.07)}</g>
    {#if plunge>.60 && rise<.42}<path d="M216 134q25 12 65 3q-25 10 -57 3Z" fill="#b7804d" stroke="none"/><path d="M240 132q8 5 21 3" fill="none" stroke="#e9c796" stroke-width="1.6"/>{/if}
    {#if rise>.14 && rise<.97}<path d="M0 -3q4 5 1 6q-4 0 -1 -6Z" transform="translate(254 {mix(125,132,rise)})" fill="#bb814c" stroke="none"/>{/if}
  {/if}
{/snippet}

{@render sheetDefs(id)}
{#if step===13}{@render chill()}
{:else if step===14}{@render makeDip()}
{:else if step===15}
  {@render arrange(p)}
  {@const move=ease(p,.80,.978)}
  <g transform="translate({mix(266,256,move)} {mix(58,132,move)-13*Math.sin(move*Math.PI)}) scale({mix(.46,.70,move)} {mix(.50,.72,move)})">{@render dip()}</g>
{:else if step===16}{@render eat()}{/if}
