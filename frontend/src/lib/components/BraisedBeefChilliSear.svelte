<svelte:options namespace="svg" />
<script lang="ts">
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { fat, joint, sausage, links } from './BraisedBeefChilliFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=112,cy=114,k=.75;
  const dish={x:170,y:60,r:-67,s:.70};
</script>
{#snippet pan(amount:number,red:number,heat:number)}
  <g transform="translate({cx} {cy}) scale({k}) translate(-160 -93)">{@render fat(heat,amount,red)}</g>
{/snippet}
{#snippet pour(t:number)}
  {#if t<1}<g transform="translate({cx} {cy}) scale(.89) translate(-159 -120)">{@render oilBottle(t*.31)}</g>{/if}
{/snippet}
{#snippet reserve()}
  <g transform="translate(248 149) scale(.93)">{@render plate()}</g>
{/snippet}
{#if step===4}
  {@const load=ease(p,.23,.39)}
  {@const roll=ease(p,.42,.53)+ease(p,.54,.66)+ease(p,.67,.77)}
  {@const rollArc=Math.sin(roll*Math.PI)}
  {@const brown=ease(p,.4,.78)}
  {@const out=ease(p,.79,.96)}
  {@const held=ease(p,.16,.23)-ease(p,.96,.995)}
  {@const x=mix(mix(247,cx,load),248,out)}
  {@const y=mix(mix(64,cy-5,load)-30*Math.sin(load*Math.PI),137,out)-40*Math.sin(out*Math.PI)-6*Math.abs(rollArc)}
  {@render pan(ease(p,.035,.15),0,ease(p,.02,.22))}
  {@render reserve()}
  {#if p<.48}<g transform="translate({247+95*ease(p,.4,.48)} 72) scale(.81)" opacity={1-ease(p,.4,.48)}>{@render plate()}</g>{/if}
  {@render pour(part(p,0,.19))}
  <g transform="translate({x} {y}) rotate({-8*rollArc}) scale(.66 {.57-.19*Math.abs(rollArc)})">
    {@render joint(id,brown)}
    {#if roll>0 && roll<3}<g clip-path="url(#{id}-beef)" opacity={Math.abs(rollArc)*brown*.80}><path d="M-65 -24H65V-9Q30 -14 0 -8T-65 -7Z" transform="translate(0 {16*(1-Math.cos(roll*Math.PI))})" fill="#93572f" stroke="#bc8858" stroke-width="1.7"/></g>{/if}
  </g>
  {#if held>0}<g transform="translate({x+8} {y-2-14*(1-held)}) rotate({12*rollArc}) scale(.75)" opacity={Math.min(1,held*4)}>{@render tongs(1-held)}</g>{/if}
  <g transform="translate({cx-6} {cy-18})">{@render steam(p,.74*brown*(1-out))}</g>
{:else if step===5}
  {@const load=part(p,.12,.38)}
  {@const brown=ease(p,.36,.57)}
  {@const time=2*part(p,.56,.97)}
  {@const batch=Math.min(1,Math.floor(time))}
  {@const f=time-batch}
  {@const gather=ease(f,.07,.29)}
  {@const carry=ease(f,.29,.70)}
  {@const slide=ease(f,.70,.83)}
  {@const reset=ease(f,.84,1)}
  {@const hx=cx+(batch?21:-26)}
  {@const hy=cy+(batch?-2:1)}
  {@const sx=mix(hx,245+batch*13,carry)}
  {@const sy=mix(hy,140+batch*9,carry)-36*Math.sin(carry*Math.PI)}
  {@render pan(1,.75*brown+.25*ease(p,.13,.36),.88)}
  {@render reserve()}
  <g transform="translate(248 137) scale(.66 .57)">{@render joint(id,1)}</g>
  {@render pour(part(p,0,.16))}
  {#if load<1}<g transform={tipped(load,dish)} opacity={1-ease(load,.80,1)}>{@render plate()}</g>{/if}
  {#if time>0 && time<2}<g transform="translate({mix(sx,cx+21,reset)} {mix(sy+2,cy-2,reset)-22*(1-ease(f,0,.12))-14*Math.sin(Math.PI*reset)}) rotate({-9+15*slide}) scale(.82)" opacity={ease(time,0,.08)*(1-ease(time,1.87,2))}>{@render slotted()}</g>{/if}
  {#each links as s,i (s)}
    {@const group=i<3?0:1}
    {@const tx=cx+k*s[0]}
    {@const ty=cy+k*s[1]}
    {@const pos=transfer(load,dish,(i%3-1)*32,Math.floor(i/3)*14-9,tx,ty,i)}
    {@const landX=212+i*12}
    {@const landY=151+(i%3)*1.8}
    {@const on=group===batch}
    {@const dropped=group<batch || time===2}
    {@const x=dropped?landX:on?mix(mix(pos.x,sx+(i%3-1)*10,gather),landX,slide):pos.x}
    {@const y=dropped?landY:on?mix(mix(pos.y,sy-2+(i%3-1)*1.2,gather),landY,slide*slide):pos.y}
    <g transform="translate({x} {y}) rotate({s[2]+pos.turn+8*Math.sin(brown*Math.PI)}) scale(.75)">{@render sausage(i,brown)}</g>
  {/each}
  <g transform="translate({cx} {cy-11})">{@render steam(p,.6*brown*(1-time/2))}</g>
{/if}
