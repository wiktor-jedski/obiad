<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot } from './LaksaKingPrawnNoodlesFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { portions, ingredient, richColor, surface } from './ThaiGreenChickenSoupFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const places=[0,1];
  const set=$derived(ease(p,.018,.20)), finish=$derived(ease(p,.809,.976));
  const srcX=$derived(mix(160,93,set)-185*finish),srcY=$derived(mix(110,104,set));
  const size=$derived(mix(1,.75,set));
  const bx=$derived(mix(360,229,set)-102*finish),by=$derived(135-19*finish),bs=$derived(.99+.30*finish);
  const beat=$derived(2*part(p,.19,.816));
  const fill=$derived((ease(beat,.665,.84)+ease(beat,1.665,1.84))/2);
  // Two patches of morsels are taken from the pot; all of its other contents stay put.
  const group=(x:number)=>x>=-53 && x< -5?0:x>=6 && x<48?1:-1;
  function carry(j:number){
    const t=part(beat-j),dip=ease(t,.014,.15),gather=ease(t,.144,.247),travel=ease(t,.252,.578);
    const tip=ease(t,.562,.684)-ease(t,.81,.94),out=ease(t,.845,.99);
    const sx=srcX+(j?25:-31)*size,sy=srcY+1.4*size;
    const x=mix(sx,bx-11,travel)+12*out,y=mix(sy,by-32,travel)-16*Math.sin(Math.PI*travel)-23*(1-dip)-39*out;
    const angle=44*tip-12*(1-dip),rad=angle*Math.PI/180;
    return {t,gather,tip,angle,x,y,lx:x+14*Math.cos(rad),ly:y+14*Math.sin(rad),fall:part(t,.648,.817),settle:ease(t,.785,.948)};
  }
</script>

{#snippet meatAndVegetables(j:number)}
  {@const c=carry(j)}
  {#each portions as v (v.key)}
    {#if group(v.x)===j}
      {@const dx=mix(srcX+v.x*size,c.x+(v.x-(j?25:-31))*.15+11*c.tip,c.gather)}
      {@const dy=mix(srcY+v.y*size,c.y-1+v.y*.17+6*c.tip,c.gather)}
      {@const tx=bx+v.x*bs*(.26+.65*c.settle)}
      {@const ty=by+v.y*bs*(.25+.53*c.settle)}
      {@const s=mix(mix(size,.35,c.gather),bs*.82,c.fall)}
      <g transform="translate({mix(dx,tx,c.fall)} {mix(dy,ty,c.fall*c.fall)}) rotate({v.angle+c.angle*c.gather*(1-c.fall)}) scale({s})" opacity={v.kind==='onion'?.35:1}>
        {@render ingredient(v.kind,v.i)}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet ladle(j:number)}
  {@const c=carry(j)}
  {@const head=part(c.t,.599,.665)}
  {@const tail=part(c.t,.787,.855)}
  {#if c.t>0 && c.t<1}
    {@const path=`M${c.lx} ${c.ly} Q${c.lx+3} ${c.ly+5} ${bx} ${by+1}`}
    {#if head>tail}<path d={path} fill="none" stroke={richColor} stroke-width="6.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({c.x} {c.y}) rotate({c.angle}) scale(1.18) translate(11 1)" opacity={ease(c.t,0,.048)-ease(c.t,.92,1)}>
      <KitchenLadle full={c.gather-ease(c.t,.616,.795)} liquid={richColor}/>
    </g>
  {/if}
{/snippet}

{#if finish<1}
  <g transform="translate({srcX} {srcY}) scale({size}) translate(-160 -110)">
    {#if set<1}<g opacity={1-set}>{@render burner(160,182,.3*(1-set))}</g>{/if}
    {@render pot('#897765')}
    <g transform="translate(160 {110+2*fill}) scale({1-.05*fill} {1-.15*fill}) translate(-160 -110)">{@render surface(1,1,1)}</g>
    {#each portions as v (v.key)}
      {#if group(v.x)<0}<g transform="translate({160+v.x} {110+v.y+2*fill}) rotate({v.angle})" opacity={v.kind==='onion'?.34:1}>{@render ingredient(v.kind,v.i)}</g>{/if}
    {/each}
    <g opacity=".55">{@render steam(141,84,p)}</g>
  </g>
{/if}
{#if set>0}
  <g transform="translate({bx} {by}) scale({bs})">{@render bowl()}
    {#if fill>0}<g transform="scale({Math.sqrt(fill)} {Math.sqrt(fill)})"><ellipse rx="63" ry="13.5" fill={richColor} stroke="none"/>
      <path d="M-54 -.5q7 -4 15 -4m49 14q10 0 17 -2" fill="none" stroke="#e1e6af" stroke-width="1.5"/></g>{/if}
  </g>
{/if}
{#each places as j (j)}{@render ladle(j)}{@render meatAndVegetables(j)}{/each}
{#if fill>0}<g opacity={.57*fill}>{@render steam(bx,by-19,p+.24)}</g>{/if}
{#if finish>0}
  {@const x=mix(370,242,finish)}
  <g transform="translate({x} 149)"><g transform="scale(.60 .81)">{@render plate()}</g>
    <g transform="translate(-13 -2) rotate(-23) scale(.93)"><PadThaiBite kind="lime"/></g>
    <g transform="translate(13 -4) rotate(20) scale(.97)"><PadThaiBite kind="lime"/></g>
  </g>
{/if}
