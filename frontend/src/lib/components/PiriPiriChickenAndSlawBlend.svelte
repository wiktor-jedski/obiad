<svelte:options namespace="svg" />
<script module lang="ts">
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  export { pour, spice };
</script>
<script lang="ts">
  import Processor from './FlamicheDough.svelte';
  import { cutPiece } from './SpaghettiAllaPuttanescaFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const solids=Array.from({length:26},(_,i)=>({i,kind:i%6<3?0:i%6<5?1:2,x:Math.cos(i*2.4)*43*Math.sqrt((i+.5)/26),y:Math.sin(i*2.4)*7*Math.sqrt((i+.5)/26)}));
  const spices=['#71834b','#b49460','#bd5441'];
  const fine=$derived(ease(p,.66,.94));
  const spin=$derived(part(p,.65,.95)*Math.PI*7);
  const jitter=$derived(1.2*Math.sin(spin*2)*Math.sin(fine*Math.PI));
  const lid=$derived(ease(p,.565,.65));
</script>

{#snippet pour(t:number,x:number,y:number,destY:number,color:string)}
  {@const head=part(t,.23,.39)}
  {@const tail=part(t,.69,.85)}
  {@const tilt=ease(t,.06,.24)-ease(t,.73,.96)}
  {@const leave=ease(t,.85,1)}
  {#if t>0 && t<1}
    <g transform="translate({x+24*(1-ease(t,0,.15)+leave)} {y-16*leave}) rotate({-68*tilt}) scale(.57) translate(27 25)" opacity={ease(t,0,.10)-leave}>{@render measuringCup(.55*(1-ease(t,.23,.72)),color)}</g>
    {#if head>tail}<path d="M{x} {y} Q{x-7} {y+12} {x-9} {destY}" fill="none" stroke={color} stroke-width="3.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/if}
{/snippet}

{#snippet spice(i:number,color:string,herb:boolean)}
  <path d={herb?'m-2.6 0 q1.5 -2.7 5 -1 q-1.6 2.8 -5 1Z':'m-2.1 0 1.6 -1.6 2.4 .3 1 1.7 -2.4 .8Z'} transform="rotate({i*31})" fill={color} stroke="none"/>
{/snippet}

<defs>
  <clipPath id="{id}-jug"><rect x="90" y="72" width="155" height="106"/></clipPath>
  <clipPath id="{id}-cap"><rect x="100" y="51" width="122" height="35"/></clipPath>
</defs>
<g transform="translate({jitter} 0)">
  <g clip-path="url(#{id}-jug)"><Processor step={1} progress={0}/></g>
  {#each ['#ab655d','#d5aa4a'] as color,j (color)}
    {@const arrived=ease(p,.32+.14*j,.409+.14*j)}
    {#if arrived>0}<ellipse cx={161-7*j} cy="131" rx={(46-6*j)*Math.sqrt(arrived)} ry={7.8*arrived} fill={color} opacity={.88-.45*j} stroke="none"/>{/if}
  {/each}
  {#if fine>0}<g opacity={Math.min(1,fine*3)}><path d="M112 124 Q119 115 147 115 Q182 111 209 121 L207 133 Q164 145 116 134Z" fill="#b15034" stroke="#93432f"/><ellipse cx="161" cy="123" rx="48" ry="9" fill="#cb6745" stroke="#b55636"/><path d="M125 124 q13 -6 33 -4 t34 2" fill="none" stroke="#e1935d" stroke-width="2"/></g>{/if}
  {#each solids as s (s.i)}
    <g transform="translate({161+s.x*Math.cos(spin)+4*s.y*Math.sin(spin)} {127+.14*s.x*Math.sin(spin)+s.y*Math.cos(spin)-6*fine}) rotate({s.i*37+spin*14}) scale({mix(1.37,.22,fine)})">
      {#if s.kind===0}{@render cutPiece('chilli',s.i)}{:else if s.kind===1}{@render cutPiece('garlic',s.i)}{:else}<path d="m-4 -1 3 -3 5 1 1 3 -4 3 -4 -1Z" fill="#e3bf7b" stroke="#a77f46" stroke-width=".8"/>{/if}
    </g>
  {/each}
  {#each spices as color,j (color)}
    {@const t=part(p,j*.09,.11+j*.09)}
    {@const x=137+21*j}
    {#if t>0 && t<1}<g transform="translate({x+18*(1-ease(t,0,.2))} {62-19*ease(t,.77,1)}) rotate({-41*ease(t,.2,.47)}) scale(.70)" opacity={1-ease(t,.78,1)}>{@render spoon()}
      {#if t<.69}<path d="M-11 0 Q-6 -9 0 -7 Q7 -11 10 -4 Q4 3 -11 1Z" transform="scale({1-ease(t,.30,.67)})" fill={color} stroke="none"/>{/if}
    </g>{/if}
    {#each solids.slice(0,11) as s (s.i)}
      {@const fall=part(t,.28+.018*s.i,.63+.018*s.i)}
      {#if fall>0}<g transform="translate({mix(x-3,161+(x-161+s.x*.20)*Math.cos(spin)+s.y*Math.sin(spin),fall)} {mix(63,124+s.y*.59+.10*(x-161)*Math.sin(spin),fall*fall)}) scale({1-.48*fine})">{@render spice(s.i,color,j===0)}</g>{/if}
    {/each}
  {/each}
  {@render pour(part(p,.275,.422),159,57,127,'#a55659')}
  {@render pour(part(p,.421,.563),180,59,126,'#d7ad4d')}
  {#if lid>0}<g transform="translate({44*(1-lid)} {-46*(1-lid)})" opacity={Math.min(1,lid*4)}><g clip-path="url(#{id}-cap)"><Processor step={2} progress={1}/></g></g>{/if}
  <circle cx="196" cy="160" r="6.4" fill="#e4a453" stroke="none" opacity={Math.sin(Math.PI*fine)}/>
</g>
