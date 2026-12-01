<svelte:options namespace="svg" />
<script lang="ts">
  import { strip, sites } from './MejadraKitchen.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { panX, panY } from './ChickenHandiFood.svelte';
  let {step,progress:p,spin,submerge=0}:{step:number;progress:number;spin:number;submerge?:number}=$props();
  const clusters=[[-46,-5],[36,-7],[-24,7],[37,6]];
  const offsets=sites(7);
  const onions=clusters.flatMap(([x,y],j)=>offsets.map(s=>({i:7*j+s.i,j,x:x+15*s.x,y:y+4.4*s.y,px:246+(j%2?14:-15)+14*s.x,py:65+(j<2?-4:3)+4*s.y,s})));
  const load=$derived(part(p,.25,.58));
  const brown=$derived(step===4?ease(p,.61,.94):1);
  const clock=$derived(4*part(p,.035,.965));
  const k=$derived(Math.min(3,Math.floor(clock)));
  const fraction=$derived(clock-k);
  const tipTime=$derived(part(p,.015,.35));
  const tilt=$derived(-37*ease(tipTime,.02,.23));
  function lift(j:number,t:number){
    const [x,y]=clusters[j],toX=246+(j%2?14:-15),toY=65+(j<2?-4:3);
    const move=ease(t,.27,.68),back=ease(t,.77,1),dip=ease(t,.015,.18);
    const next=clusters[Math.min(j+1,3)];
    return {x:mix(mix(146+x,toX,move),j===3?309:146+next[0],back),y:mix(mix(120+y-20*(1-dip),toY-1,move)-29*Math.sin(move*Math.PI),j===3?19:120+next[1]-20,back)-16*Math.sin(back*Math.PI)};
  }
</script>

{#if step===4 && p>=.233 && load<1}<g opacity={ease(p,.233,.25)}>{@render feeder(load)}</g>{/if}
{#if step>=5 && step<=8}
  {@const leave=step===8?ease(tipTime,.80,1):0}
  {#if leave<1}<g transform="translate({203+125*leave} {65-48*leave}) rotate({step===8?tilt:0}) translate(43 0) scale(.71 .63)" opacity={1-leave}>{@render plate()}</g>{/if}
{/if}
{#if step===5 && clock<4}
  {@const tool=lift(k,fraction)}
  <g transform="translate({tool.x} {tool.y+1.5}) rotate({-10*ease(fraction,.67,.76)*(1-ease(fraction,.77,1))}) scale(.79)" opacity={ease(p,0,.035)*(1-ease(p,.945,.97))}>{@render slotted()}</g>
{/if}
{#each onions as s (s.i)}
  {@const x=panX(s.x,s.y,spin)}
  {@const y=panY(s.x,s.y,spin)}
  {#if step===4}
    {#if p>=.233}<g transform={transfer(load,s.i,onions.length,x,y,s.s.angle,.67+.10*(s.i%3))} opacity={ease(p,.233,.25)}>{@render strip(s.i,brown)}</g>{/if}
  {:else if step===5}
    {@const f=part(clock-s.j)}
    {@const gather=ease(f,.16,.27)}
    {@const release=ease(f,.68,.77)}
    {@const tool=lift(s.j,Math.min(f,.77))}
    <g transform="translate({mix(mix(x,tool.x+8*s.s.x,gather),s.px,release)} {mix(mix(y,tool.y+2.4*s.s.y,gather),s.py,release)}) rotate({s.s.angle}) scale({mix(.67+.1*(s.i%3),.61,release)})">{@render strip(s.i,1)}</g>
  {:else if step===6 || step===7}<g transform="translate({s.px} {s.py}) rotate({s.s.angle}) scale(.61)">{@render strip(s.i,1)}</g>
  {:else if step===8}
    {@const start=.25+.42*s.i/(onions.length-1)}
    {@const slide=1-ease(tipTime,start-.14,start)}
    {@const fall=part(tipTime,start,start+.18)}
    {@const a=tilt*Math.PI/180}
    {@const dx=(s.px-203)*slide}
    {@const dy=(s.py-65)*slide}
    <g transform="translate({mix(203+dx*Math.cos(a)-dy*Math.sin(a),x,fall)} {mix(65+dx*Math.sin(a)+dy*Math.cos(a),y,fall*fall)}) rotate({s.s.angle+tilt*(1-fall)+12*spin}) scale({mix(.61,.73,fall)})" opacity={1-.58*submerge}>{@render strip(s.i,1)}</g>
  {:else if step>8 && s.i%3!==0}<g transform="translate({x} {y}) rotate({s.s.angle+12*spin}) scale(.73 .61)" opacity={1-.58*submerge}>{@render strip(s.i,1)}</g>{/if}
{/each}
{#if step===5 && clock<4 && fraction>.29 && fraction<.51}
  {@const tool=lift(k,fraction)}
  {#each [-5,5] as dx (dx)}
    {@const fall=part(fraction,dx<0?.29:.34,dx<0?.45:.51)}
    {#if fall>0 && fall<1}<path d="M{mix(tool.x+dx,146+clusters[k][0]+dx,fall)} {mix(tool.y+4,120+clusters[k][1],fall*fall)}l-.6 3.2" stroke="#d5ad50" stroke-width="2.3" fill="none"/>{/if}
  {/each}
{/if}
