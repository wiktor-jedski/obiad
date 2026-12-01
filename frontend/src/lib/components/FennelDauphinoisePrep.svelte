<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { bulb, frond, vegetable } from './FennelDauphinoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fennelSlices=Array.from({length:9},(_,i)=>i);
  const potatoSlices=Array.from({length:11},(_,i)=>i);
</script>

{#snippet reserve()}
  {@const cut=ease(p,.08,.28)}
  {@const away=ease(p,.31,.44)}
  {@const gather=ease(p,.34,.45)}
  {@const fly=ease(p,.45,.86)}
  {@const leave=ease(p,.87,.99)}
  {@const x=mix(99,213,fly)}
  {@const y=mix(97,130,fly)-27*Math.sin(Math.PI*fly)}
  {@render board()}
  <g transform="translate(230 134) scale(.57 .77)">{@render plate()}</g>
  <g transform="translate(102 130)">{@render bulb()}</g>
  <g transform="translate({x} {y}) rotate({33*fly})">
    <path d="M0 0 l-4 -5 m4 5 5 -4" stroke="#8caa68" fill="none" stroke-width="3.2"/>
    <g transform="translate(-4 -4) rotate(-84) scale(1.02)">{@render frond()}</g>
    <g transform="translate(4 -4) rotate(-33) scale(.94)">{@render frond()}</g>
  </g>
  {#if away<1}
    <g opacity={1-away}><ChefKnife transform="translate({142-51*cut+31*away} {85+12*cut-16*away}) rotate(-9) scale(.70) translate(48 22)"/></g>
  {/if}
  {#if gather>0 && leave<1}
    <g transform="translate({x+5+17*(1-gather)+33*leave} {y-6-21*(1-gather)-25*leave}) rotate(8) scale(.63)" opacity={gather*(1-leave)}>{@render tongs(1-gather+leave)}</g>
  {/if}
{/snippet}

{#snippet sliceRow(isFennel:boolean,t:number)}
  {@const indices=isFennel?fennelSlices:potatoSlices}
  {@const n=indices.length}
  {@const y=isFennel?97:145}
  {@const w=isFennel?63:73}
  {@const left=210-w/2}
  {@const key=isFennel?'f':'p'}
  {@const time=t*(n-1)}
  {@const k=Math.min(n-2,Math.floor(time))}
  {@const opening=ease(time-k,.58,.97)}
  {@const intact=opening===0?k:k===n-2?n:k+1}
  <defs>
    <g id="{id}-{key}"><g transform="translate(210 {y}) scale({isFennel?'.89 .67':'1 .77'})">{#if isFennel}{@render bulb()}{:else}{@render potato(true)}{/if}</g></g>
    <clipPath id="{id}-{key}-intact"><rect x={left+w*intact/n} y={y-32} width={w*(n-intact)/n} height="63"/></clipPath>
  </defs>
  {#if intact<n}<use href="#{id}-{key}" clip-path="url(#{id}-{key}-intact)"/>{/if}
  {#each indices as i (i)}
    {@const cut=Math.min(i,n-2)}
    {@const split=ease(time-cut,.58,.97)}
    {@const cx=left+w*(i+.5)/n}
    {@const x=mix(cx,61+(isFennel?24.6:20.55)*i,split)}
    {@const dy=split*(i%2===0?-1.5:2)}
    {@const size=.57+.43*Math.sin(Math.PI*(i+.5)/n)}
    {#if split>0}<g transform="translate({x-cx} {dy})">
      {#if split<1}
        <clipPath id="{id}-{key}-{i}"><rect x={left+w*i/n} y={y-32} width={w/n} height="63"/></clipPath>
        <use href="#{id}-{key}" clip-path="url(#{id}-{key}-{i})" opacity={1-split}/>
      {/if}
      <g transform="translate({cx} {y}) rotate({mix(-88,isFennel?-56:-66,split)}) scale({size*(isFennel?.9:1.04)} {size*(isFennel?.83:.79)})" opacity={split}>
        {@render vegetable(isFennel?1:0)}
      </g>
    </g>{/if}
  {/each}
{/snippet}

{#snippet sliceKnife(isFennel:boolean,t:number,alpha:number)}
  {@const n=isFennel?fennelSlices.length:potatoSlices.length}
  {@const time=t*(n-1)}
  {@const k=Math.min(n-2,Math.floor(time))}
  {@const phase=time-k}
  {@const w=isFennel?63:73}
  {@const x=210-w/2+w*(k+1+ease(phase,.8,1)*(k<n-2?1:0))/n}
  {@const down=ease(phase,.05,.58)-ease(phase,.64,.87)}
  <g opacity={alpha}><ChefKnife transform="translate({x} {(isFennel?71:124)+(isFennel?49:39)*down}) rotate(-102) scale(.50) translate(48 22)"/></g>
{/snippet}

{#if step===2}{@render reserve()}
{:else if step===3}
  {@const f=part(p,.035,.43)}
  {@const s=part(p,.49,.94)}
  {@render board()}
  {@render sliceRow(true,f)}
  {@render sliceRow(false,s)}
  {#if p<.47}{@render sliceKnife(true,f,1-ease(p,.43,.47))}
  {:else if p<.99}{@render sliceKnife(false,s,ease(p,.47,.49)-ease(p,.94,.99))}{/if}
{/if}
