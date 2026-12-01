<svelte:options namespace="svg" />
<script lang="ts">
  import StickBlender from './CannelloniWithPumpkinAndBechamelBlender.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { bite } from './SamlarKariKhmerRedCurryFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { jug, juiceColor } from './ThaiGreenChickenSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const limes=[[66,137,-11],[109,139,14],[63,160,1],[110,160,-8]];
  const basil=[[-13,-22,-152],[-.5,-23,-10],[-8,-10,-128],[3,-12,6],[-1,-1,-150],[10,-5,-11],[-16,-30,-155],[12,-28,-18],[4,-33,-56]];
  const cx=196,cy=124,sx=.90,sy=1.27;
  const beat=$derived(4*part(p,.017,.967));
  const k=$derived(Math.min(3,Math.floor(beat)));
  const t=$derived(beat-k);
  const juice=$derived(step===12?(k+ease(t,.365,.697))/4:1);
  const place=$derived(step===13?ease(p,.04,.32):0);
  const down=$derived(step===13?ease(p,.31,.51)-ease(p,.84,.97):0);
  const smooth=$derived(step===13?ease(p,.50,.84):0);
  const spin=$derived(step===13?part(p,.49,.84)*Math.PI*6:0);
  const level=$derived(33.3-19.3*juice-7.5*smooth);
  const color=$derived(`rgb(${mix(199,80,smooth)} ${mix(214,132,smooth)} ${mix(128,73,smooth)})`);
  const height=$derived(cy+level*sy);
</script>

{#snippet bunch()}
  {@const sink=ease(smooth,.02,.84)}
  {@const x=mix(94,cx-3,ease(place,.14,.67))}
  {@const y=138-82*ease(place,0,.37)+93*ease(place,.68,1)}
  {#if smooth<1}<g transform="translate({x+3.5*Math.sin(spin)} {y+7*sink}) rotate({-24*(1-place)+spin*13}) scale({(1-.8*smooth)*mix(1.21,.84,place)} {(1-.67*smooth)*mix(1.21,.84,place)})" opacity={1-ease(smooth,.65,1)}>
    <path d="M8 5Q-4 -5 -8 -29 M7 4Q5 -9 8 -32 M8 5Q12 -11 17 -24" fill="none" stroke="#56814f" stroke-width="2.3"/>
    {#each basil as v,i (v)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]}) scale({.73+.08*(i%3)})">{@render bite('basil',i,0)}</g>{/each}
  </g>{/if}
{/snippet}

{#if step===12}
  <g transform="translate(88 155) scale(.79 1.13)">{@render plate()}</g>
{/if}
<g transform="translate({cx} {cy}) scale({sx} {sy})">{@render jug(id,level,0,color)}</g>
{#if step===12}
  {#each limes as xy,i (xy)}
    {@const f=part(beat-i)}
    {@const rise=ease(f,.01,.32)-ease(f,.72,.99)}
    {@const squeezed=ease(f,.33,.51)}
    {@const press=squeezed-.38*ease(f,.65,.76)}
    {@const x=mix(xy[0],cx-3,rise)}
    {@const y=mix(xy[1],50,rise)-17*Math.sin(Math.PI*rise)}
    <g transform="translate({x} {y}) rotate({mix(xy[2],164+i*6,rise)}) scale({.79+.092*press} {.75-.31*press})">{@render limeHalf()}</g>
    {#if i===k && f>0 && f<1}
      {#each [0,1,2,3,4,5,6] as d (d)}
        {@const drop=part(f,.333+d*.039,.47+d*.039)}
        {#if drop>0 && drop<1}<path transform="translate({cx-3+(d%3-1)*(3+2*drop)} {mix(58,height,drop*drop)})" d="M0 -3.2q-3 .9 -2.3 4.1 .7 2.7 2.8 1.7Q3 .8 0 -3.2Z" fill={juiceColor} stroke="#8f985a" stroke-width=".8"/>{/if}
      {/each}
      <ellipse cx={cx-3} cy={height-.4} rx={10*(1-Math.cos(10*Math.PI*part(f,.47,.71)))/2} ry="1.5" fill="none" stroke="#e9edb7" stroke-width="1.1" opacity={ease(f,.45,.48)-ease(f,.7,.74)}/>
    {/if}
  {/each}
{:else if step===13}
  {@render bunch()}
  {#if down>0}
    {@const x=cx+5*Math.sin(spin)+13*(1-down)}
    {@const y=mix(70,151,down)+down*3*Math.sin(spin*1.6)}
    {@const shaft=`translate(${x} ${y}) rotate(${45*(1-down)+6*Math.cos(spin)}) scale(.94)`}
    <defs><clipPath id="{id}-dry"><rect width="320" height={height+1}/></clipPath><clipPath id="{id}-wet"><rect x={cx-18} y={height+1} width="36" height={168-height}/></clipPath></defs>
    <g opacity={Math.min(1,down*4)}>
      <g clip-path="url(#{id}-dry)"><g transform={shaft}><StickBlender/></g></g>
      <g clip-path="url(#{id}-wet)" opacity=".38"><g transform={shaft}><StickBlender/></g></g>
    </g>
    <g transform="translate({cx-1} {height+4})" opacity={Math.sin(Math.PI*smooth)} fill="none" stroke="#b2cf89" stroke-width="1.7">
      <path d="M-14 -1q6 4 15 1t12 -1 M-9 5q7 2 14 -.1" transform="scale({.82+.14*Math.cos(spin)} 1)"/>
    </g>
  {/if}
{/if}
