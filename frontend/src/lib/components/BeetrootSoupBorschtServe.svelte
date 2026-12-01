<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { dill } from './CabbageSoupShchiFood.svelte';
  import { broth, pieces, morsel, positions, dillSpots, oilDrops, ruby, rad } from './BeetrootSoupBorschtFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const potX=86,potY=94,potScale=.91;
  const bowlX=226,bowlY=122;
  const garnish=$derived(part(p,.012,.305));
  const time=$derived(2*part(p,.31,.98));
  const scoop=$derived(Math.min(1,Math.floor(time)));
  const phase=$derived(time-scoop);
  const take=$derived(ease(phase,.16,.245));
  const pour=$derived(ease(phase,.63,.83));
  const served=$derived((scoop+pour)/2);
  const depleted=$derived((scoop+take)/2);
  const ladledHerbs=[[-19,2,-20],[13,-3,30]];
</script>

{#snippet portion(inPot:boolean)}
  {@const y=inPot?6*depleted:29.9*(1-served)}
  <clipPath id="{id}-{inPot?'pot':'bowl'}"><ellipse rx="60.7" ry="15.2"/></clipPath>
  <g clip-path="url(#{id}-{inPot?'pot':'bowl'})"><g transform="translate(0 {y})">
    {@render broth(1,1)}
    {#each pieces as s (s.i)}
      {@const loc=positions(s)}
      {@const alpha=inPot?(s.i%4===0?1-depleted:1):ease(served,(s.index%6)*.088,.42+(s.index%6)*.088)}
      <g transform="translate({loc.x} {loc.y})" opacity={alpha}>{@render morsel(s,1)}</g>
    {/each}
    {@render oilDrops(inPot?4:4*served)}
    {#if inPot}
      {#each dillSpots as d,i (d)}
        {#if garnish>=.61+i*.066}
          <g transform="translate({d[0]} {d[1]}) rotate({d[2]}) scale(.47)" opacity={i===2?1:1-ease(scoop+take,i,i+1)}>{@render dill()}</g>
        {/if}
      {/each}
    {:else}
      {#each ladledHerbs as d,i (d)}<g transform="translate({d[0]} {d[1]}) rotate({d[2]}) scale(.55)" opacity={ease(scoop+pour,i+.43,i+.92)}>{@render dill()}</g>{/each}
    {/if}
  </g></g>
{/snippet}

{#snippet garnishPot()}
  {@const approach=ease(garnish,.02,.28)}
  {@const turn=ease(garnish,.28,.49)}
  {@const exit=ease(garnish,.72,.98)}
  {@const x=mix(38,95,approach)}
  {@const y=mix(55,57,approach)-10*Math.sin(Math.PI*approach)}
  {#if garnish<1}
    <g transform="translate({x+32*exit} {y-5*exit}) rotate({-46*turn*(1-exit)}) scale(.71)" opacity={1-exit}>{@render spoon()}</g>
  {/if}
  {#each dillSpots as d,i (d)}
    {@const at=.37+i*.066}
    {@const drop=part(garnish,at,at+.24)}
    {#if garnish<at+.24}
      <g transform="translate({mix(x+(i-1)*4-8*turn,potX+d[0]*potScale,drop)} {mix(y-3+2*(i%2)+3*turn,potY+d[1]*potScale,drop*drop)}) rotate({mix(20*i-40-35*turn,d[2],drop)}) scale({mix(.62,.47*potScale,drop)})">{@render dill()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet ladle()}
  {@const dip=ease(phase,0,.165)}
  {@const lift=ease(phase,.235,.395)}
  {@const carry=ease(phase,.34,.61)}
  {@const retreat=ease(phase,.845,1)}
  {@const at=dillSpots[scoop]}
  {@const pickup=mix(87-scoop*9,potX+at[0]*potScale,dip)}
  {@const x=mix(mix(pickup,bowlX-11,carry),scoop===0?78:253,retreat)}
  {@const y=mix(mix(60+(potY-60+(at[1]+6*depleted)*potScale)*dip-33*lift,bowlY-36,carry),scoop===0?60:58,retreat)}
  {@const tilt=48*(ease(phase,.595,.72)-ease(phase,.828,.93))}
  {@const full=take*(1-pour)}
  {@const lipX=x+12.6*Math.cos(tilt*rad)}
  {@const lipY=y+12.6*Math.sin(tilt*rad)}
  {@const landing=bowlY+12-9*served}
  {@const flow=ease(phase,.613,.675)-ease(phase,.792,.852)}
  {#if time>0 && time<2}
    {@render stream(lipX,lipY,bowlX+3,landing,ruby,7.2,flow)}
    {#if phase>.66 && phase<.81}
      {@const fall=part(phase,.66,.81)}
      <g transform="translate({mix(lipX,bowlX+3,fall)} {mix(lipY,landing,fall*fall)}) scale(.75)">{@render morsel(pieces[2+scoop*2],1)}</g>
    {/if}
    <g transform="translate({x} {y}) rotate({tilt})" opacity={ease(time,0,.07)-(scoop===1?retreat:0)}>
      <g transform="translate(11 1)"><KitchenLadle {full} liquid={ruby}/></g>
      {#if full>0}<g transform="translate(1 0) scale({.73*full} {.68*full})">{@render morsel(pieces[2+scoop*2],1)}</g>
        <g transform="translate(-5 -1) scale({.24*full})">{@render dill()}</g>{/if}
    </g>
  {/if}
{/snippet}

<g transform="translate({potX} {potY}) scale({potScale})">
  {@render burner(0,55,0)}<g transform="translate(-160 -112)"><SoupVessel fill="#816e63"/></g>
  {@render portion(true)}<g transform="translate(0 -14)">{@render steam(p,.87)}</g>
</g>
<g transform="translate({bowlX} 166) scale(1.13 .71)">{@render plate()}</g>
<g transform="translate({bowlX} {bowlY})">
  {@render bowl()}<g transform="scale(1.064 .94)">{@render portion(false)}</g>
  <g transform="translate(0 -12)">{@render steam(p+.3,served)}</g>
</g>
{@render garnishPot()}
{@render ladle()}
