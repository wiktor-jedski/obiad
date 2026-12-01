<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { fat } from './CarbonaraFood.svelte';
  import { spoonPour, mustardColor } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { crumb } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { mound, bacon, ingredient, vegetables, shreds, lardons } from './RunnerBeanMashSnijbonenStamppotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const plates=[83,234];
  function stirAngle(t:number){ return Math.PI*4*part(t,.11,.88); }
</script>

{#snippet foldSpoon(t:number)}
  {@const reach=ease(t,0,.13)-ease(t,.86,1)}
  {@const a=stirAngle(t)}
  {#if reach>0}<g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+42*Math.cos(a)} y={109+6.6*Math.sin(a)-7*Math.max(0,-Math.sin(a))-31*(1-reach)} angle={22+22*Math.cos(a)}/></g>{/if}
{/snippet}
{#snippet fold()}
  {@const veg=part(p,.01,.35)}
  {@const cheese=part(p,.33,.62)}
  {@const turn=part(p,.58,.98)}
  {@const blend=ease(turn,.08,.91)}
  {@const a=stirAngle(turn)}
  <SoupVessel/>
  <g transform="translate(160 111) scale(1.71 .97)">{@render mound(blend)}</g>
  {#if veg<1}<g transform="{tipPose(veg,140,64,43,97)} scale(-1 1) translate(-146 -120)"><Skillet/></g>{/if}
  {#each vegetables as s (s.key)}
    {@const rx=s.x*Math.cos(a)-s.y*Math.sin(a)}
    {@const ry=s.y*Math.cos(a)+s.x*Math.sin(a)}
    {#if blend<1}<g transform="{feedPose(veg,140,64,43,s.x,s.y,s.order,160+(37+11*blend)*rx,108+8.5*ry-4*(1-rx*rx))} rotate({s.angle+54*Math.sin(a)}) scale({mix(.49,.85,veg)*(1-.55*blend)})" opacity={1-blend}>{@render ingredient(s.kind,s.i)}</g>{/if}
  {/each}
  {#if p>=.33}
    {#if cheese<1}<g transform={tipPose(cheese,188,61,34,71)}>{@render bowl()}</g>{/if}
    {#each shreds as s (s.i)}
      {@const rx=s.x*Math.cos(a)-s.y*Math.sin(a)}
      {@const ry=s.x*Math.sin(a)+s.y*Math.cos(a)}
      {#if blend<1}<g transform="{feedPose(cheese,188,61,34,s.x,s.y,s.i/38,164+33*rx,107+8*ry-5*(1-rx*rx))} rotate({s.angle+36*Math.sin(a)}) scale({.97-.46*blend})" opacity={1-blend}>{@render crumb('cheese',s.i)}</g>{/if}
    {/each}
  {/if}
  {@render foldSpoon(turn)}
{/snippet}

{#snippet season()}
  {@const add=part(p,.012,.31)}
  {@const turn=part(p,.29,.68)}
  {@const blend=ease(turn,.11,.86)}
  {@const a=stirAngle(turn)}
  <SoupVessel/>
  <g transform="translate(160 111) scale(1.71 .97)">{@render mound()}</g>
  <g opacity={ease(add,.38,.77)*(1-blend)}>
    <path d="M-10 1 Q-12 -3 -7 -4 Q-4 -9 1 -6 Q5 -8 10 -6 Q16 -5 16 -1 Q10 2 4 3 Q-4 5 -10 1Z" transform="translate({148+18*Math.sin(a)*blend} {107-3*Math.cos(a)*blend}) scale({1+1.3*blend} {1-.5*blend})" fill={mustardColor} stroke="#aa7e36" stroke-width="1.1"/>
  </g>
  {#if add<1}{@render spoonPour(add,147,107,mustardColor,true)}{/if}
  {@render foldSpoon(turn)}
  {#if p>=.64}{@render seasoning(part(p,.64,.82),'salt',146,106,27)}{/if}
  {#if p>=.80}{@render seasoning(part(p,.80,.98),'pepper',173,107,29)}{/if}
{/snippet}

{#snippet serve()}
  {@const portion=2*part(p,.018,.49)}
  {@const scatter=2*part(p,.50,.92)}
  {@const done=ease(p,.923,.99)}
  <!-- Two small cooking vessels behind the plates; the same spoonful travels the whole route. -->
  <g transform="translate({80-155*done} {69-30*done}) scale(.61) translate(-160 -112)"><SoupVessel/></g>
  <g transform="translate({233+154*done} {71-30*done}) scale(.54) translate(-146 -120)"><Skillet metalHandle/>{@render fat(1,1)}</g>
  {#each plates as cx,h (cx)}
    {@const py=143-8*done}
    {@const f=part(portion-h)}
    {@const dip=ease(f,.015,.15)}
    {@const carry=ease(f,.18,.77)}
    {@const off=ease(f,.78,.97)}
    {@const x=mix(80+(h?13:-13),cx,carry)}
    {@const y=mix(67,py-5,carry)-22*Math.sin(Math.PI*carry)}
    <g transform="translate({cx} {py}) scale(1.07 1.18)">{@render plate()}</g>
    {#if portion>h && portion<h+1}<g transform="translate({x+29*off} {y+4-27*(1-dip)-29*off}) rotate({-21*carry+24*off}) scale(1.09)" opacity={dip-off}>{@render spoon()}</g>{/if}
    <g transform="translate({x} {y}) scale({mix(.70,1.22,carry)} {mix(.53,1.13,carry)})">
      {@render mound()}
      {#each [-18,-7,4,16] as dx,i (dx)}<ellipse cx={dx} cy={i%2?2:-5} rx=".75" ry=".59" fill="#624a32" stroke="none"/>{/each}
    </g>
  {/each}
  {#each plates as tx,h (tx)}
    {@const f=part(scatter-h)}
    {@const dlg=ease(f,.005,.14)}
    {@const gather=ease(f,.11,.27)}
    {@const move=ease(f,.28,.61)}
    {@const away=ease(f,.81,.99)}
    {@const sx=mix(233,tx,move)}
    {@const sy=mix(70,107,move)-29*Math.sin(Math.PI*move)}
    {#if scatter>h && scatter<h+1}<g transform="translate({sx+23*away} {sy+3-24*(1-dlg)-29*away}) rotate({37*ease(f,.60,.82)}) scale(.95)" opacity={dlg-away}>{@render spoon()}</g>{/if}
    {#each lardons as s (s.i)}
      {#if s.i%2===h}
        {@const at=.608+(s.i%7)*.018}
        {@const fall=part(f,at,at+.18)}
        {@const x=mix(sx+mix(37,8,gather)*s.x,tx+25*s.x,fall)}
        {@const y=mix(sy+mix(10,2.4,gather)*s.y,135-8*done+6*s.y-9*(1-s.x*s.x),fall*fall)}
        <g transform="translate({x} {y}) rotate({s.angle*.72+180+17*fall}) scale({mix(.50,.73,fall)})">{@render bacon(1)}</g>
      {/if}
    {/each}
  {/each}
  {#each plates as x,h (x)}<g transform="translate({x} {117-8*done})">{@render steam(p,.58*ease(portion,h+.70,h+1))}</g>{/each}
{/snippet}

{#if step===17}{@render fold()}{:else if step===18}{@render season()}{:else if step===21}{@render serve()}{/if}
