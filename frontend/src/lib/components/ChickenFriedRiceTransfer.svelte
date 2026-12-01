<svelte:options namespace="svg" />
<script lang="ts">
  import { burner,wok } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { spoon,ease,part,mix } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { additions,grains,eggs,chicken,piece,riceBase,drizzle,crumbs,bedY,type Site } from './ChickenFriedRiceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const serving=$derived(step===22);
  const t=$derived(serving?part(p,.42,.99):p);
  const reframe=$derived(ease(t,.06,.36));
  const tilt=$derived(ease(t,.25,.48)-ease(t,.77,.94));
  const finish=$derived(ease(t,.83,1));
  const scale=$derived(mix(1,.70,reframe));
  const stationX=$derived(mix(144,200,reframe));
  const stationY=$derived(mix(120,116,reframe));
  const angle=$derived(-27*tilt*Math.PI/180);
  const panX=$derived(stationX-24*tilt);
  const panY=$derived(stationY-29*tilt);
  const plateX=$derived(mix(-83,78,ease(t,.04,.32))+(serving?82:0)*finish);
  const plateY=$derived(148-(serving?18:0)*finish);
  const dishSize=$derived(.86+(serving?.35:0)*finish);
  const meat=$derived(step===12);
  const items=$derived(serving?additions:meat?chicken:eggs);
  function pose(s:Site){
    const start=.38+.21*(s.x+76)/152+.018*(s.i%3);
    const slide=ease(t,start,start+.11), fall=part(t,start+.11,start+.214);
    const y=serving?bedY(s):s.y-(meat?0:2);
    const dx=mix(s.x,-91,slide)*scale, dy=mix(y,-1+(s.i%3),slide)*scale;
    const fromX=panX+dx*Math.cos(angle)-dy*Math.sin(angle), fromY=panY+dx*Math.sin(angle)+dy*Math.cos(angle);
    const toX=plateX+s.x*.70*dishSize, toY=plateY+(y*.70-(serving?1:2))*dishSize;
    const foodScale=serving?(s.kind==='rice'?1:s.kind==='chicken'?.83:s.kind==='egg'?.85:.86):1;
    return `translate(${mix(fromX,toX,fall)} ${mix(fromY,toY,fall*fall)}) rotate(${s.angle+angle*180/Math.PI*(1-fall)}) scale(${s.size*foodScale*mix(scale,.83*dishSize,fall)})`;
  }
</script>

{#snippet taste()}
  {@const dip=ease(p,.025,.10)-ease(p,.12,.225)}
  {@const lift=ease(p,.115,.245)}
  {#if p<.255}
    <g transform="translate({155+82*lift} {111-35*(1-dip)-63*lift}) rotate({-8-7*lift}) scale(.79)" opacity={1-ease(p,.21,.255)}>
      {@render spoon()}
      {#if p>=.105}<g opacity={ease(p,.105,.128)}><g transform="translate(-5 -3) rotate(-23)">{@render piece('rice',0,1,1)}</g><g transform="translate(1 -5) rotate(34)">{@render piece('rice',1,1,1)}</g><g transform="translate(2 -.5) scale(.66)">{@render piece('pea',1,1)}</g></g>{/if}
    </g>
  {/if}
  {#if p>=.235&&p<.418}{@render drizzle((p-.235)/.183,137,111,'#70402c',23)}{/if}
{/snippet}

<g transform="translate({stationX} {stationY}) scale({scale}) translate(-144 -120)" opacity={serving?1-finish:1}>{@render burner(meat?.81*(1-ease(p,.01,.095)):serving?.81*(1-ease(t,0,.19)):.81)}</g>
<g transform="translate({plateX} {plateY}) scale({dishSize})">{@render plate()}</g>
<g transform="translate({panX} {panY}) rotate({angle*180/Math.PI}) scale({scale})" opacity={serving?1-finish:1}>
  {@render wok(serving?1:1-(meat?.83:.82)*ease(t,.47,.77))}
  {#if meat}{@render crumbs(1)}{/if}
  {#if serving&&t<.77}
    {@const residual=1-ease(t,.40,.77)}
    <g transform="translate({-84*(1-residual)} -3) scale({residual} {Math.sqrt(residual)})">{@render riceBase(1)}</g>
  {/if}
</g>
{#if serving}
  {@const served=ease(t,.505,.80)}
  {#if served>0}<g transform="translate({plateX+37*(1-served)} {plateY-3*dishSize}) scale({.7*dishSize*served} {.7*dishSize*Math.sqrt(served)})">{@render riceBase(1)}</g>{/if}
  {#each grains as s (s.i)}<g transform={pose(s)}>{@render piece('rice',s.i,1,1)}</g>{/each}
{/if}
{#each items as s (s.kind+s.i)}<g transform={pose(s)}>{@render piece(s.kind,s.i,1)}</g>{/each}
{#if t>.28&&t<.82}
  {@const into=ease(t,.28,.40)-ease(t,.73,.82)}
  {@const push=ease(t,.40,.72)}
  <g transform="translate({panX} {panY}) rotate({angle*180/Math.PI}) scale({scale})"><g transform="translate({37-121*push} {-2-46*(1-into)}) rotate({18*push}) scale(.85)" opacity={into}>{@render spatula()}</g></g>
{/if}
{#if serving}
  {#if p<.42}{@render taste()}{/if}
  {#if finish>0}<g opacity={finish*.7}>{@render steam(plateX,plateY-23,p)}</g>{/if}
{/if}
