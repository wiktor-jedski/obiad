<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil, stir } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { seasoningBit, openedCan, bubbles, sauce } from './ChiliConCarneFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { ingredient, panCenter, portions } from './ChickenTortillaFood.svelte';

  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const grains=sites(13);
  const load=$derived(step===7?0:part(p,.015,step===5?.46:.49));
  const turn=$derived(step===5?0:part(p,step===6?.47:.48,.965));
  const salt=$derived(step===5?part(p,.43,.70):1);
  const pepper=$derived(step===5?part(p,.705,.96):1);
  const cooked=$derived(step===5?.32*ease(p,.42,.94):step===6?.32+.68*ease(p,.48,.97):1);
  const can=$derived(step===7?part(p,.015,.61):0);
  const juice=$derived(ease(can,.25,.72));
</script>

{@render burner(146,169,step===7?.64:.93)}<Skillet />
{@render oil(.9,1,p)}
{#if step===7 && juice>0}{@render sauce(juice,turn)}{/if}
{#if step<7 && load<1}
  <g transform={tipPose(load,125,66,step===5?53:58,step===5?71:67)}>
    {#if step===5}{@render bowl()}{:else}{@render plate()}{/if}
  </g>
{/if}
{#each portions as portion,g (portion)}
  {@const center=panCenter(g)}
  {#each portion as b (b.i)}
    {@const chicken=b.kind==='chicken'}
    {@const tomato=b.kind==='tomato'}
    {@const adding=step===5?chicken:step===6?!chicken&&!tomato:false}
    {@const order=(g+(b.i%4)/4+.1)/4}
    {@const a=Math.sin(turn*Math.PI*4)*.36}
    {@const dx=center[0]-146+b.x}
    {@const dy=center[1]-120+b.y}
    {@const x=146+dx*Math.cos(a)-dy*3.1*Math.sin(a)}
    {@const y=120+dx/3.1*Math.sin(a)+dy*Math.cos(a)}
    {@const drop=part(can,.22+order*.35,.40+order*.35)}
    {#if chicken || (step>=6 && !tomato) || (step===7 && drop>0)}
      {@const pose=adding?feedPose(load,125,66,step===5?53:58,dx/78,dy/22,order,x,y):tomato?`translate(${mix(142,x,drop)} ${mix(61,y,drop*drop)})`:`translate(${x} ${y})`}
      <g transform="{pose} rotate({b.angle+7*Math.sin(turn*Math.PI*4)}) scale({adding?mix(.64,1,ease(load,.24+.36*order,.43+.36*order)):1})">
        {@render ingredient(b,id,chicken?cooked:step===6?turn:1,ease(salt,.24,.84),ease(pepper,.24,.84))}
      </g>
    {/if}
  {/each}
{/each}
{#if step===5}
  {#each [salt,pepper] as t,k (k)}
    {@const x=k?174:123}
    {#if t>0 && t<1}<g opacity={ease(t,0,.1)-ease(t,.84,1)}>{@render shaker(x,!!k,t)}</g>{/if}
    {#each grains as g (g.i)}
      {@const fall=part(t,.13+.04*g.i,.39+.04*g.i)}
      {#if fall>0 && fall<1}<g transform="translate({mix(x+5*Math.sin(g.i),x+42*g.x,fall)} {mix(62,120+14*g.y,fall*fall)}) scale(.89)">{@render seasoningBit(k)}</g>{/if}
    {/each}
  {/each}
{:else if step===7}
  {@const away=ease(can,.76,.98)}
  {@const tilt=ease(can,.04,.22)-ease(can,.72,.90)}
  {@const flow=ease(can,.2,.26)-ease(can,.65,.76)}
  {#if away<1}
    <g transform="translate({142-167*away} {61-27*away}) rotate({100*tilt}) scale(.9) translate(-19 0)">{@render openedCan('tomato',1-ease(can,.22,.71))}</g>
    {#if flow>0}<path d="M142 61 Q151 72 146 {61+58*ease(can,.20,.25)}" fill="none" stroke="#c55c3b" stroke-width={6*flow} />{/if}
  {/if}
  {#if turn>0}{@render bubbles(p,.84*turn)}{/if}
{/if}
{#if step>=6}{@render stir(turn)}{/if}
<g opacity={step===5?.36*ease(p,.36,.91):step===6?.36+.26*turn:.62}>{@render steam(141,94,p)}</g>
