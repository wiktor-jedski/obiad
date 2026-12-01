<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { bowl as pinchBowl } from './KitchenWok.svelte';
  import { platter } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { arch, dip, dipBowl, herbBit, herbs } from './BabaGhanoushFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ys=[87,101,110,120,130,148];
  const xs=Array.from({length:15},(_,i)=>82+i*10.4);
  const rows=ys.slice(0,-1),cols=xs.slice(0,-1);
</script>

{#snippet chill()}
  {@const cover=ease(p,.025,.31)}
  {@const kitchen=ease(p,.32,.50)}
  {@const inside=ease(p,.49,.79)}
  {@const door=ease(p,.79,.95)}
  {@const bx=mix(mix(156,85,kitchen),217,inside)}
  {@const by=mix(124,113,inside)-10*arch(inside)}
  {@const size=mix(1.22-.33*kitchen,.46,inside)}
  <g transform="translate({155*(1-kitchen)} 0)" opacity={kitchen}>
    <clipPath id="{id}-cabinet"><path d="M0 0H320V58H277V200H0Z"/></clipPath>
    <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  </g>
  <g transform="translate({bx} {by}) scale({size})">
    {@render dipBowl(1,1,1)}
    <g transform="translate({18*(1-cover)} {-42*(1-cover)}) rotate({-8*(1-cover)}) scale({1+.09*(1-cover)} {1+.38*(1-cover)})">{@render film()}</g>
  </g>
  <g transform="translate({277+155*(1-kitchen)} 60) matrix({mix(.30,-1,door)} {.11*(1-door)} 0 1 0 0)" opacity={kitchen}>
    <path d="M0 0H116V111H0ZM8 8V101H108V8Z" fill="#d5e0d4" fill-rule="evenodd"/>
    <rect x="8" y="8" width="100" height="93" fill="#c1dbd9" fill-opacity=".36" stroke="#8ca6a2"/>
    <path d="M98 23l-15 17m19 -8 -9 10" fill="none" stroke="#ecf4e9" stroke-width="2.5"/><path d="M111 32v27" stroke="#738a87" stroke-width="3.8"/>
  </g>
{/snippet}

{#snippet chop()}
  {@const length=4*part(p,.025,.36)}
  {@const across=13*part(p,.38,.95)}
  {@const row=Math.min(3,Math.floor(length))}
  {@const lf=length-row}
  {@const k=Math.min(12,Math.floor(across))}
  {@const f=across-k}
  {@render board()}
  <defs>
    <g id="{id}-leaves">
      <g transform="translate(111 116) rotate(-8) scale(1.1)">{@render mint()}</g>
      <g transform="translate(146 114) rotate(-7) scale(.92)">{@render sprig()}</g>
      <g transform="translate(166 130) rotate(4) scale(.81)">{@render sprig()}</g>
      <g transform="translate(195 110) rotate(-6) scale(.86)">{@render sprig()}</g>
    </g>
  </defs>
  <!-- Every finished chip retains only the original leaf inside its two cut planes. -->
  {#each rows as top,r (top)}
    {#each cols as left,c (left)}
      {@const bottom=ys[r+1]}
      {@const x=xs[c+1]}
      {@const lx=.10+.55*(x-80)/150}
      {@const shiftY=r<4?-2.8*ease(length,r+lx,r+lx+.15):0}
      {@const hit=.08+.51*(bottom+shiftY-83)/69}
      {@const stroke=Math.min(c,12)+hit}
      {@const free=ease(across,stroke,stroke+.25)}
      {@const dx=(c===13?1:-1)*(2+(r*7+c*3)%5)*free}
      {@const dy=shiftY+((r*3+c*5)%9-4)*free}
      {@const angle=((r*23+c*37)%77-38)*free}
      <clipPath id="{id}-tile-{r}-{c}"><rect x={left} y={top} width={x-left+.02} height={bottom-top+.02}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({angle} {(left+x)/2} {(top+bottom)/2})" clip-path="url(#{id}-tile-{r}-{c})"><use href="#{id}-leaves"/></g>
    {/each}
  {/each}
  {#if p<.38}
    {@const cut=part(lf,.10,.65)}
    {@const reset=ease(lf,.69,1)}
    <g opacity={1-ease(p,.36,.38)}><ChefKnife transform="translate({mix(80+150*cut,80,reset)} {ys[row+1]-13*(1-ease(lf,0,.10))-19*arch(reset)+((ys[Math.min(row+2,4)]-ys[row+1])-13)*reset}) rotate(19) scale(-.54 .54) translate(48 22)"/></g>
  {:else}
    {@const contact=part(f,.08,.59)}
    {@const retract=ease(f,.63,.94)}
    <g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({xs[k+1]+10.4*ease(f,.72,1)} {83+69*(contact-retract)}) rotate(-101) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet stirIn()}
  {@const unwrap=ease(p,.025,.15)}
  {@const tilt=ease(p,.14,.24)-ease(p,.49,.60)}
  {@const leave=ease(p,.49,.61)}
  {@const stir=part(p,.56,.94)}
  {@const blended=ease(stir,.08,.84)}
  {@const down=ease(p,.54,.60)-ease(p,.92,.99)}
  {@const a=5*Math.PI*stir}
  <g transform="translate(156 124) scale(1.29 1.16)">
    {@render dipBowl(1,1,1,blended,stir)}
    {#if unwrap<1}<g transform="translate({62*unwrap} {-55*unwrap}) rotate({13*unwrap})" opacity={1-unwrap}>{@render film()}</g>{/if}
  </g>
  {#if leave<1}<g transform="translate({131-52*leave} {65-31*leave}) rotate({57*tilt}) scale(.79) translate(-30 0)" opacity={1-leave}>
    {@render pinchBowl()}
    {#each herbs as s (s.i)}{#if p<.23+s.i*.0048}<g transform="translate({19*s.x} {4*s.y-1}) rotate({s.angle}) scale(.74)">{@render herbBit(s.i)}</g>{/if}{/each}
  </g>{/if}
  {#each herbs as s (s.i)}
    {@const at=.23+.0048*s.i}
    {@const fall=part(p,at,at+.135)}
    {#if fall>0 && blended===0}<g transform="translate({mix(130,156+1.29*(-15+15*s.x),fall)} {mix(65,124+1.16*(-2+3*s.y),fall*fall)}) scale(1.29 1.16) rotate({s.angle}) scale(.79)">{@render herbBit(s.i)}</g>{/if}
  {/each}
  {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={156+42*Math.sin(a)} y={124+7*Math.cos(a)-35*(1-down)} angle={27+12*Math.cos(a)}/></g>{/if}
{/snippet}

{#snippet spoonful(scale:number)}
  <g transform="translate(0 -2) scale({.21*scale} {.31*scale})">{@render dip(1,1,1,1)}</g>
{/snippet}

{#snippet serving()}
  {@const taste=ease(p,.025,.11)}
  {@const raise=ease(p,.12,.25)}
  {@const season=part(p,.28,.44)}
  {@const table=ease(p,.47,.60)}
  {@const t=3*part(p,.60,.90)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const zoom=ease(p,.91,.995)}
  {@const bx=mix(156,67,table)-167*zoom}
  {@const by=124-7*table}
  {@const size=mix(1.29,.82,table)}
  {@const px=mix(mix(406,226,table),160,zoom)}
  {@const py=137-9*zoom}
  {@const ps=mix(.76,1.14,zoom)}
  {@const removed=(k+ease(f,.08,.24))/3}
  {@const served=(k+ease(f,.56,.75))/3}
  <g transform="translate({bx} {by}) scale({size} {mix(1.16,.82,table)})">
    {@render bowl()}
    {#if removed<1}<g transform="translate(0 {3*removed}) scale({Math.sqrt(1-removed)} {Math.sqrt(1-removed)})">{@render dip(1,1,1,1)}</g>{/if}
  </g>
  {#if taste<1 || raise<1}<g transform="translate({mix(197,156,taste)-58*raise} {mix(68,122,taste)-143*raise}) rotate({-6-12*raise}) scale(.86)">
    {@render spoon()}{@render spoonful(ease(p,.09,.13))}
  </g>{/if}
  {#if p>.245 && p<.48}
    <g opacity={ease(p,.245,.28)-ease(p,.44,.48)}>{@render shaker(154,false,season)}</g>
    {#each herbs.slice(0,13) as s (s.i)}
      {@const fall=part(season,.02+s.i*.036,.34+s.i*.036)}
      {#if fall>0}<path d="m-1 0 .4 -1.5 1.5 -.2 .8 1.2 -1.3 1Z" transform="translate({mix(154+s.x*4,157+s.x*24,fall)} {mix(64,124+s.y*5,fall*fall)})" fill="#f9f1dd" stroke="#b3a78a" stroke-width=".45" opacity={1-ease(p,.44,.48)}/>{/if}
    {/each}
  {/if}
  <g transform="translate({px} {py}) scale({ps})">
    {@render platter()}
    {#if served>0}<g transform="translate({-22*(1-served)} 0) scale({1.22*Math.sqrt(served)} {1.52*Math.sqrt(served)})">
      {@render dip(1,1,1,1)}
      <path d="M-48 1q-2 -9 28 -12q28 -2 48 4q16 6 -4 10q-21 4 -37 -1q-7 -3 3 -5q13 -2 20 1" fill="none" stroke="#bfaa87" stroke-width="2.2" opacity={served}/>
      <path d="M-44 1q-1 -5 16 -8m31 12q14 1 23 -4" fill="none" stroke="#f4e5c8" stroke-width="1.7" opacity={served}/>
    </g>{/if}
  </g>
  {#if p>.585 && p<.935}
    {@const carry=ease(f,.20,.57)}
    {@const back=k<2?ease(f,.76,1):0}
    {@const out=ease(p,.9,.935)}
    {@const sx=mix(mix(bx+7,px-15+k*10,carry),bx+7,back)}
    {@const sy=mix(mix(by-1,py-2,carry),by-1,back)-28*arch(carry)-18*arch(back)}
    <g transform="translate({sx+19*out} {sy-21*out-8*(1-ease(f,0,.1))}) rotate({-16*carry}) scale(.97)" opacity={ease(p,.585,.60)-out}>
      {@render spoon()}{@render spoonful(1.18*(ease(f,.08,.20)-ease(f,.57,.72)))}
    </g>
  {/if}
{/snippet}

{#if step===13}{@render chill()}{:else if step===14}{@render chop()}{:else if step===15}{@render stirIn()}{:else if step===16}{@render serving()}{/if}
