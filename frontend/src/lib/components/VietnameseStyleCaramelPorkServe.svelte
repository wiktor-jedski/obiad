<svelte:options namespace="svg" />
<script lang="ts">
  import { wok } from './KitchenWok.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { pakDefs } from './ThaiSteamedFishFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { aromatic, sauce, pork, onionShred, porkSites, spices, garnish } from './VietnameseStyleCaramelPorkFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const scatter=$derived(part(p,.01,.32));
  const frame=$derived(ease(p,.33,.54));
  const tilt=$derived(-29*ease(p,.515,.66));
  const rad=$derived(tilt*Math.PI/180);
  const size=$derived(mix(1,.52,frame));
  const away=$derived(ease(p,.855,.96));
  const lipX=$derived(mix(62,151,frame)+70*away);
  const lipY=$derived(mix(112,82,frame)-62*away);
  const dishY=$derived(mix(247,141,frame));
  const drained=$derived(ease(p,.62,.80));
  function portion(x:number,y:number,orderX:number,scale:number){
    const at=.641+.081*(orderX+75)/150;
    const slide=ease(p,at-.096,at), fall=part(p,at,at+.135);
    const dx=(94+x)*(1-slide)*size, dy=y*(1-slide)*size;
    const sx=lipX+dx*Math.cos(rad)-dy*Math.sin(rad), sy=lipY+dx*Math.sin(rad)+dy*Math.cos(rad);
    const destX=167+x*.61, destY=dishY+6+y*.94;
    return `translate(${mix(sx,destX,fall)} ${mix(sy,destY,fall*fall)}) rotate(${tilt*(1-fall)}) scale(${mix(size,.87,fall)*scale})`;
  }
</script>

{@render pakDefs(id)}
{#if frame<1}<g opacity={1-frame} transform="translate(156 174)">{@render hotPad()}</g>{/if}
<g transform="translate(160 {dishY})">
  <g transform="scale(1.86 1.75)">{@render plate()}</g>
  <g transform="translate(-58 -1)">{@render riceMound(34,19,1)}</g>
  <g transform="translate(60 -6) rotate(37) scale(.71 .63)"><use href="#{id}-head"/></g>
  <g transform="translate(72 -1) rotate(55) scale(.63 .56)"><use href="#{id}-head"/></g>
</g>
{#if frame>0}
  {@const pool=ease(p,.685,.834)}
  {#if pool>0}<g transform="translate({mix(151,168,pool)} {dishY+7}) scale({Math.sqrt(pool)*.75} {Math.sqrt(pool)*.95})">{@render sauce(1,1,0,p,1)}</g>{/if}
{/if}
{#if away<1}
  <g opacity={1-away} transform="translate({lipX} {lipY}) rotate({tilt}) scale({size}) translate(94 0)">
    {@render wok(0)}
    {#if drained<1}<g transform="translate({-84*drained} 0) scale({1-drained} {1-.91*drained})">{@render sauce(1,1,0,p,1)}</g>{/if}
  </g>
{/if}
{#if p>.635 && p<.825}
  {@const head=part(p,.635,.688)}
  {@const tail=part(p,.788,.825)}
  <path d="M{mix(lipX,151,tail)} {mix(lipY,dishY+7,tail)} Q{mix(lipX-4,151,tail)} {mix(lipY+9,dishY+7,(tail+head)/2)} {mix(lipX,151,head)} {mix(lipY,dishY+7,head)}" stroke="#9f592f" stroke-width={3.6*(1-tail)} fill="none"/>
{/if}
{#each spices as s (s.i)}<g transform={portion(71*s.x,15*s.y,71*s.x,1)}><g transform="rotate({s.angle})">{@render aromatic(s.i,1)}</g></g>{/each}
{#each porkSites as s (s.i)}<g transform={portion(s.x,s.y,s.x,s.size)}><g transform="rotate({s.angle})">{@render pork(s.i,1,1)}</g></g>{/each}
{#if scatter<1}<g transform={tipPose(scatter,141,58,32,67)}>{@render plate()}</g>{/if}
{#each garnish as g (g.i)}
  {@const s=porkSites[g.i%porkSites.length]}
  {@const x=s.x+4*g.x}
  {@const y=s.y-5+2*g.y}
  {#if frame===0}
    <g transform={feedPose(scatter,141,58,32,g.x,g.y,g.i/(garnish.length-1),156+x,112+y)}><g transform="rotate({g.angle}) scale(.72)">{@render onionShred(g.i)}</g></g>
  {:else}
    <g transform={portion(x,y,s.x,.72)}><g transform="rotate({g.angle})">{@render onionShred(g.i)}</g></g>
  {/if}
{/each}
{#if away>0}<g opacity={.55*away}>{@render steam(170,121,p)}</g>{/if}
