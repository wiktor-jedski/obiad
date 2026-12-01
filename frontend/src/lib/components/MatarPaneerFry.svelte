<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { fond } from './CurryRiceWithChickenFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  import { cubes,cube } from './MatarPaneerFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const load=$derived(part(p,.01,.32));
  const shuffle=$derived(4*part(p,.44,.945));
  const aside=$derived(ease(p,.018,.19));
  const panSize=$derived(mix(1,.645,aside));
  const cx=$derived(mix(146,78,aside));
  const cy=$derived(mix(120,113,aside));
  const paperX=$derived(mix(415,235,aside));
  const clock=$derived(4*part(p,.195,.975));
  const k=$derived(Math.min(3,Math.floor(clock)));
  const f=$derived(clock-k);
  function path(j:number,t:number) {
    const col=j%4;
    const reach=ease(t,.04,.22), carry=ease(t,.22,.66), release=ease(t,.63,.77), back=ease(t,.82,1);
    const src=cx+cubes[col][0]*panSize, dst=paperX-33+22*col;
    const lift=20*Math.sin(Math.PI*carry);
    const sy=cy, dy=133;
    const x=mix(src,dst,carry), y=mix(sy,dy,carry)-lift;
    return {x,y,carry,release,toolX:mix(x,cx+cubes[Math.min(3,col+1)][0]*panSize,back)+12*(1-reach),
      toolY:mix(y+2,cy-15,back)-16*(1-reach)-19*Math.sin(Math.PI*back)-8*release*(1-back)};
  }
</script>

{#if step===7}
  {@const hot=mix(.77,.60,ease(p,.18,.33))}
  {@const edge=ease(p,.29,.45)}
  {@const pass=Math.min(3,Math.floor(shuffle))}
  {@const beat=shuffle-pass}
  {@const roll=ease(beat,.12,.43)*.5+ease(beat,.48,.80)*.5}
  {@const toolIn=ease(p,.385,.44)-ease(p,.947,.985)}
  {@render burner(146,169,hot)}<Skillet/>
  {@render oil(mix(.57,.72,load),1,p)}
  <g opacity={edge*.66}>{@render fond()}</g>
  {#if load<1}{@render feeder(load)}{/if}
  {@render bubbles(p,146,120,68,18,.66*ease(p,.18,.32))}
  {#if toolIn>0}
    {@const next=Math.min(3,pass+1)}
    <g transform="translate({146+mix(cubes[pass][0],cubes[next][0],ease(beat,.82,1))+8-7*Math.sin(Math.PI*roll)} {124-27*(1-toolIn)-13*Math.sin(Math.PI*roll)}) rotate({-17+34*roll}) scale(.90)" opacity={toolIn}>{@render spatula()}</g>
  {/if}
  {#each cubes as a,i (a)}
    {@const r=ease(shuffle,i%4+.12,i%4+.43)*.5+ease(shuffle,i%4+.48,i%4+.80)*.5}
    <g transform={transfer(load,i,8,146+a[0]-4*Math.sin(r*Math.PI),120+a[1]-13*Math.sin(r*Math.PI),(i%3-1)*7,1.01)}>{@render cube(edge,Math.PI*r)}</g>
  {/each}
{:else}
  {@const pose=path(k,f)}
  <g transform="translate({cx} {cy}) scale({panSize}) translate(-146 -120)">
    {@render burner(146,169,.60)}<Skillet/>{@render oil(mix(.72,.49,clock/4),1,p)}
    <g opacity=".66">{@render fond()}</g>{@render bubbles(p,146,120,68,18,.66*(1-clock/4))}
  </g>
  <g transform="translate({paperX} 136) scale(.96 1.18)">{@render plate()}{@render paper(clock/4)}</g>
  {#if p>=.185 && clock<4}
    <g transform="translate({pose.toolX} {pose.toolY+4}) rotate({-10*pose.carry+18*pose.release}) scale(.80)" opacity={ease(p,.185,.213)-ease(p,.948,.975)}>{@render slotted()}</g>
  {/if}
  {#each cubes as a,i (a)}
    {@const col=i%4}
    {@const q=path(col,part(clock-col))}
    {@const x=q.x+((i<4?-1:1)*3.3)*Math.sin(Math.PI*q.carry)}
    {@const y=q.y+mix(a[1]*panSize,i<4?-7:7,q.carry)}
    <g transform="translate({x} {y}) rotate({(i%3-1)*7+12*Math.sin(Math.PI*q.carry)}) scale({mix(1.01*panSize,.77,q.carry)})">{@render cube(1,Math.PI)}</g>
  {/each}
{/if}
