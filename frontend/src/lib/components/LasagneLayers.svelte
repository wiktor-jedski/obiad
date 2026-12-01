<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Tin,{noodle, noodleX, noodleY, layerY, footprint} from './LasagneTin.svelte';
  import {raguBits, saucePot, red} from './LasagneFood.svelte';
  import {tongs} from './KatsuCoating.svelte';
  import {plate} from './PierogiFood.svelte';
  import {ease,mix,part} from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cx=160,cy=137;
  const time=$derived((step===17?3:1)*part(p,.015,.97));
  const index=$derived(Math.min(step===17?2:0,Math.floor(time)));
  const f=$derived(time-index);
  const soup=$derived(step===15?f:step===17?part(f,0,.50):1);
  const sheetTime=$derived(step===15?0:2*(step===17?part(f,.50,1):f));
  const first=$derived(step===17?2*(index+1):0);
  const level=$derived(step===17?index+1:0);
  const load=$derived(ease(soup,.10,.19));
  const fly=$derived(ease(soup,.20,.43));
  const tip=$derived(ease(soup,.42,.49)-ease(soup,.62,.68));
  const pour=$derived(ease(soup,.48,.62));
  const spread=$derived(ease(soup,.62,.92));
  const ragu=$derived(level+.18*pour+.82*spread);
  const fill=$derived(step===16?1:ragu);
  const pasta=$derived(first+sheetTime);
  const lx=$derived(mix(81,95,fly)+155*spread);
  const ly=$derived(mix(55-6*(1-ease(soup,0,.10)),cy+layerY(level)-24,fly)-23*Math.sin(Math.PI*fly)+22*ease(soup,.62,.68)+8*Math.sin(spread*2*Math.PI)-24*ease(soup,.92,1));
  const sheets=Array.from({length:8},(_,i)=>7-i);
</script>

{#snippet pastaSheet(i:number)}
  <clipPath id="{id}-sheet{i}"><path d={footprint} transform="translate({-noodleX(i)} 0)"/></clipPath>
  <g clip-path="url(#{id}-sheet{i})">{@render noodle()}</g>
{/snippet}

{#if step!==16}
  <g transform="translate(81 55) scale(.73 .65)">{@render saucePot(id+'-sauce')}</g>
{/if}
{#if step!==15}<g transform="translate(241 62) scale(.9 .68)">{@render plate()}</g>{/if}
<g transform="translate({cx} {cy})"><Tin ragu={fill} {pasta} cream={0} cheese={0} parm={0}/></g>
{#if step!==15}
  {#each sheets as i (i)}
    {#if i>=first && pasta<i+1}
      {@const t=part(pasta-i)}
      {@const place=ease(t,.12,.87)}
      {@const n=sheets.length}
      {@const x=mix(243,cx+noodleX(i),place)}
      {@const y=mix(58-(n-1-i)*1.9,cy+noodleY(i),place)-19*Math.sin(Math.PI*place)}
      <g transform="translate({x} {y}) rotate({-5*(1-place)}) scale({mix(.78,1,place)} {mix(.48,1,place)})">{@render pastaSheet(i)}</g>
    {/if}
  {/each}
  {#each sheets as i (i)}
    {#if pasta>i && pasta<i+1}
      {@const t=part(pasta-i)}
      {@const place=ease(t,.12,.87)}
      {@const n=sheets.length}
      {@const x=mix(243,cx+noodleX(i),place)}
      {@const y=mix(58-(n-1-i)*1.9,cy+noodleY(i),place)-19*Math.sin(Math.PI*place)}
      <g transform="translate({x+4} {y-5-8*(1-ease(t,0,.12)+ease(t,.87,1))}) rotate(18) scale(.64)" opacity={ease(t,0,.09)-ease(t,.88,1)}>{@render tongs(1-ease(t,.015,.12)+ease(t,.87,1))}</g>
    {/if}
  {/each}
{/if}
{#if step!==16 && soup<1}
  {#if pour>0 && pour<1}
    {@const w=Math.sin(pour*Math.PI)}
    <path d="M{lx-1} {ly+2}q-5 8 -2 {cy+layerY(level)-ly-2}" fill="none" stroke={red} stroke-width={6.7*w}/>
    {#each [0,1,2] as i (i)}{@const drop=part(soup,.48+.03*i,.54+.032*i)}{#if drop>0 && drop<1}<ellipse cx={lx-2+i} cy={mix(ly+2,cy+layerY(level),drop*drop)} rx="2.3" ry="1.7" fill="#8e4b31" stroke="none"/>{/if}{/each}
  {/if}
  <g transform="translate({lx} {ly}) rotate({-10-47*tip+13*Math.sin(Math.PI*2*spread)}) scale(.95)" opacity={1-ease(soup,.94,.995)}>
    <g transform="translate(11 1)"><KitchenLadle full={load*(1-pour)} liquid={red}/></g>
    {#if load>0 && pour<1}<g transform="scale({.18*load*(1-pour)} {.2*load*(1-pour)})">{@render raguBits()}</g>{/if}
  </g>
{/if}
