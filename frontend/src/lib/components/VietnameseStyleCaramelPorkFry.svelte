<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { pork, porkSites, plateX, plateY, plateDX, plateDY, rim, stirrer, turn, orbitX, orbitY } from './VietnameseStyleCaramelPorkFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  let { progress:p }: { progress:number } = $props();
  const batches=[porkSites.slice(0,6),porkSites.slice(6)];
  const positions=[[-39,-8],[0,-10],[40,-7],[-48,5],[-5,7],[44,6]];
  const oil=$derived(ease(p,.03,.13));
</script>

{@render burner(ease(p,.008,.075))}
<g transform="translate(144 121)">{@render wok(oil*(1-.66*ease(p,.31,.98)))}</g>
<g transform="translate({plateX} {plateY}) scale({rim/67})">{@render plate()}</g>
{#each batches as pieces,b (pieces)}
  {@const start=b===0?.158:.565}
  {@const end=b===0?.563:.986}
  {@const t=part(p,start,end)}
  {@const arrival=ease(p,start-.045,start+.006)}
  {@const load=part(t,0,.26)}
  {@const tilt=-35*ease(load,.04,.24)}
  {@const rad=tilt*Math.PI/180}
  {@const out=ease(load,.81,1)}
  {@const lipX=188+158*(1-arrival)}
  {@const stir=part(t,.225,.59)}
  {@const a=turn(stir,1)}
  {@const brown=ease(stir,.135,.89)}
  {@const scoops=2*part(t,.59,.99)}
  {#if arrival>0 && load<1}<g transform="translate({lipX+149*out} {63-49*out}) rotate({tilt}) translate(47 0) scale({47/67})">{@render plate()}</g>{/if}
  {#if arrival>0}
    {#each [0,1] as group (group)}
      {@const scoop=part(scoops-group)}
      {@const catchFood=ease(scoop,.05,.22)}
      {@const carry=ease(scoop,.25,.72)}
      {@const release=ease(scoop,.70,.87)}
      {@const reach=ease(scoop,0,.16)-ease(scoop,.85,1)}
      {@const dx=group===0?-8:7}
      {@const dy=group===0?-7:7}
      {@const sx=mix(144+dx,plateX,carry)}
      {@const sy=mix(121+dy,plateY,carry)-17*Math.sin(Math.PI*carry)}
      {#if reach>0}<g opacity={Math.min(1,3*reach)} transform="translate({sx+14*(1-reach)} {sy+3-mix(35,8,carry)*(1-reach)}) rotate({16+10*release}) scale(.94)">{@render slotted()}</g>{/if}
      {#each pieces as s,j (s.i)}
        {#if Math.floor(j/3)===group}
          {@const releaseAt=.24+.055*j}
          {@const slip=ease(load,releaseAt-.16,releaseAt)}
          {@const fall=part(load,releaseAt,releaseAt+.20)}
          {@const u=(47+(j%3-1)*21)*(1-slip)}
          {@const v=(group===0?-4:4)*(1-slip)}
          {@const startX=lipX+u*Math.cos(rad)-v*Math.sin(rad)}
          {@const startY=63+u*Math.sin(rad)+v*Math.cos(rad)}
          {@const wx=orbitX(positions[j][0],positions[j][1],a)}
          {@const wy=orbitY(positions[j][0],positions[j][1],a)}
          {@const onSpoon=(j%3-1)*12}
          {@const x=mix(startX,sx+mix(mix(wx-dx,onSpoon,catchFood),plateDX(s.x),release),fall)}
          {@const y=mix(startY,sy+mix(mix(wy-dy,(j%2?1:-1)*1.8,catchFood),plateDY(s.y),release),fall*fall)}
          {@const flip=Math.sin(Math.PI*ease(stir,.22+.04*j,.51+.04*j))}
          <g transform="translate({x} {y-5.5*flip}) rotate({s.angle+17*Math.sin(a)+tilt*(1-fall)}) scale({s.size*mix(mix(.69,1,fall),.70,catchFood)} {s.size*mix(mix(.69,1,fall),.70,catchFood)*(1-.65*flip)})">{@render pork(s.i,brown)}</g>
        {/if}
      {/each}
    {/each}
    {@render stirrer(stir,144,121,44,1)}
    {#if stir>0 && stir<1}<g opacity={.55*Math.sin(Math.PI*stir)}>{@render steam(141,108,p)}</g>{/if}
  {/if}
{/each}
{#if p<.16}{@render oilBottle(.3*part(p,0,.16))}{/if}
