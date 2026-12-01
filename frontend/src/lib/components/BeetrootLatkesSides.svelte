<svelte:options namespace="svg" />
<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { cream } from './PotatoAndCarrotPancakesFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { dip,mintFlake,flecks,salad,saladPiece,latke,sheet,traySites } from './BeetrootLatkesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const serving=[[108,130],[148,122],[143,144]];
</script>

{#snippet mintYogurt()}
  {@const reach=ease(p,.02,.22)}
  {@const pour=ease(p,.22,.38)}
  {@const lower=ease(p,.42,.53)}
  {@const stir=part(p,.53,.88)}
  {@const cycle=stir*5*Math.PI}
  {@const exit=ease(p,.88,.97)}
  {@const sx=mix(85,139,reach)+lower*(20+35*Math.sin(cycle))+25*exit}
  {@const sy=mix(69,94,reach)+lower*(36+4*Math.cos(cycle))-37*exit}
  <g transform="translate(160 131)">{@render dip(0,0)}</g>
  {#each flecks as f (f.i)}
    {@const at=.225+.07*f.i/flecks.length}
    {@const fall=part(p,at,at+.13)}
    {#if p>=at}<g transform="translate({mix(mix(139+8*f.x,142+12*f.x,fall),160+56*f.x,ease(stir))} {mix(mix(94+2*f.y,129+5*f.y,fall*fall),131+10*f.y,ease(stir))})" opacity={1-stir*(f.i%4)*.14}>{@render mintFlake(f.i)}</g>{/if}
  {/each}
  <g transform="translate({sx} {sy}) rotate({-43*pour+lower*(51+15*Math.sin(cycle))})" opacity={1-exit}>
    {@render spoon()}
    {#each flecks as f (f.i)}{#if p<.225+.07*f.i/flecks.length}<g transform="translate({10*f.x} {-3+4*f.y})">{@render mintFlake(f.i)}</g>{/if}{/each}
  </g>
{/snippet}

{#snippet tossedSalad()}
  {@const tilt=ease(p,.07,.29)}
  {@const leave=ease(p,.32,.44)}
  {@const t=3*part(p,.41,.95)}
  <g transform="translate(160 140) scale(1.38 .94)">{@render bowl()}</g>
  {#if leave<1}<g transform="translate({96-33*leave} {62-26*leave}) rotate({30*tilt-20*leave}) scale(.57 .52)" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each salad as s (s.i)}
    {@const group=Math.floor(s.i/3)%3}
    {@const at=.105+.12*((s.i*5)%13)/13}
    {@const fall=s.tomato?ease(p,at,at+.115):1}
    {@const f=part(t-group)}
    {@const toss=ease(f,.22,.77)}
    {@const lift=Math.sin(toss*Math.PI)}
    {@const startX=s.tomato?126+18*s.x:168+62*s.x}
    {@const startY=s.tomato?133+10*s.y:135+14*s.y}
    {@const x=mix(mix(96+23*s.x+22*tilt,startX,fall),160+70*s.x,toss)}
    {@const y=mix(mix(60+3*s.y+tilt*(9+11*s.x),startY,fall*fall),135+15*s.y,toss)-lift*(23+4*(s.i%4))}
    <g transform="translate({x} {y}) rotate({s.angle+lift*(s.i%2?38:-32)}) scale({s.tomato?mix(.60,.83,fall):.88})">{@render saladPiece(s.tomato)}</g>
  {/each}
  {#if p>=.39 && p<.98}
    {@const n=Math.min(2,Math.floor(t))}
    {@const f=t-n}
    {@const gather=ease(f,.015,.21)}
    {@const toss=ease(f,.22,.77)}
    {@const lift=Math.sin(Math.PI*toss)}
    {@const reset=ease(f,.79,1)}
    {#each [-1,1] as side (side)}
      {@const x=160+side*(64-36*gather+12*toss+24*reset)}
      {@const y=108+26*gather-27*lift-26*reset}
      <g transform="translate({x} {y}) scale({side*.9} .9) rotate({16-17*lift})" opacity={ease(p,.39,.42)-ease(p,.94,.98)}>{@render spoon()}</g>
    {/each}
  {/if}
{/snippet}

{#snippet dollop()}
  {@render cream()}
  {#each flecks.slice(0,8) as f (f.i)}<g transform="translate({13*f.x} {-1+6*f.y}) scale(.73)">{@render mintFlake(f.i)}</g>{/each}
{/snippet}

{#snippet serve()}
  {@const t=3*part(p,.025,.44)}
  {@const greens=ease(p,.51,.70)}
  {@const saladUnder=ease(p,.45,.51)-ease(p,.71,.76)}
  {@const yogurt=ease(p,.79,.90)}
  {@const release=ease(p,.89,.93)}
  {@const spoonIn=ease(p,.75,.79)-ease(p,.93,.97)}
  {@const clear=ease(p,.955,1)}
  <defs><g id="{id}-latke">{@render latke(1,1)}</g></defs>
  <g transform="translate(0 {-18*clear})">
    <g transform="translate(0 {-94*clear})" opacity={1-clear}>
      <g transform="translate(73 64) scale(.52) translate(-158 -111)">
        {@render sheet()}
        {#each traySites.slice(3) as [x,y],i (x)}<use href="#{id}-latke" transform="translate({x} {y}) rotate({(i-1)*7}) scale(.90)"/>{/each}
      </g>
      <g transform="translate(167 54) scale(.43 .48)">{@render dip(1,1)}</g>
      <g transform="translate(250 62) scale(.67 .57)">{@render bowl()}</g>
      {#each salad as s (s.i)}
        {#if s.i%2 || greens===0}<g transform="translate({250+37*s.x} {58+7*s.y}) rotate({s.angle}) scale(.49)">{@render saladPiece(s.tomato)}</g>{/if}
      {/each}
    </g>
    <g transform="translate(160 139) scale(1.54 1.67)">{@render plate()}</g>
    {#each serving as [px,py],i (px)}
      {@const f=part(t-i)}
      {@const travel=ease(f,.18,.77)}
      {@const under=ease(f,.015,.17)-ease(f,.78,.99)}
      {@const x=mix(73+.52*(traySites[i][0]-158),px,travel)}
      {@const y=mix(64+.52*(traySites[i][1]-111),py,travel)-19*Math.sin(Math.PI*travel)}
      {#if under>0}<g transform="translate({x+3+18*(1-under)} {y+2}) scale({mix(.49,.70,travel)})" opacity={Math.min(1,3*under)}>{@render spatula()}</g>{/if}
      <use href="#{id}-latke" transform="translate({x} {y}) rotate({(i-1)*7}) scale({mix(.52*.90,1.15,travel)})"/>
    {/each}
    {#if greens>0}
      {#each salad as s (s.i)}
        {#if s.i%2===0}<g transform="translate({mix(250+37*s.x,216+26*s.x,greens)} {mix(58+7*s.y,138+9*s.y,greens)-16*Math.sin(Math.PI*greens)}) rotate({s.angle+16*greens}) scale({mix(.49,.75,greens)})">{@render saladPiece(s.tomato)}</g>{/if}
      {/each}
    {/if}
    {#if saladUnder>0}<g transform="translate({mix(250,214,greens)} {mix(56,134,greens)-16*Math.sin(Math.PI*greens)-20*(1-saladUnder)}) scale(.78)" opacity={Math.min(1,3*saladUnder)}>{@render tongs(1-saladUnder+.60*ease(p,.69,.73))}</g>{/if}
    {#if spoonIn>0 || release===1}
      {@const x=mix(167,142,yogurt)}
      {@const y=mix(54,128,yogurt)-12*Math.sin(Math.PI*yogurt)}
      {#if spoonIn>0}<g transform="translate({x+27*(1-spoonIn)} {y-16*(1-spoonIn)}) rotate({-42*release}) scale(.80)" opacity={Math.min(1,spoonIn*3)}>{@render spoon()}</g>{/if}
      <g transform="translate({x} {y-2+10*release}) scale({(.64+.46*yogurt)*ease(p,.77,.79)})">{@render dollop()}</g>
    {/if}
    <g opacity={.38*ease(p,.12,.58)}>{@render steam(125,115,p)}</g>
  </g>
{/snippet}

{#if step===15}{@render mintYogurt()}{:else if step===17}{@render tossedSalad()}{:else if step===18}{@render serve()}{/if}
