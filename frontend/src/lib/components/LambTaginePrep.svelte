<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { apricot, onion } from './ChickenCouscousFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const roots=[99,139], signs=[-1,1], cuts=[-2,15,34,52,71,89,107,124,142];
  const fruits=[[80,103],[154,100],[228,102],[111,147],[191,148]];
  const onions=[111,225];
</script>

{#snippet bulb()}<g transform="translate(-40 19) scale(1.08 .84)">{@render onionHalf()}</g>{/snippet}
{#snippet sliver(i:number)}<g transform="rotate({76+i%3*3}) scale(1.67 1.62)">{@render onion(0,0,0)}</g>{/snippet}

{@render board()}
{#if step===1}
  {#each onions as x,h (x)}
    {@const local=part(p,h*.48,(h+1)*.48)}
    <g transform="translate({x} 119)">
      <Slices progress={local} whole={bulb} section={sliver} count={7} knife={false}/>
    </g>
    {#if local>0 && local<1}
      {@const t=7*part(local,.035,.94)}
      {@const i=Math.min(6,Math.floor(t))}
      {@const f=t-i}
      {@const cut=x-30+10*(i+(i<6?ease(f,.81,1):0))}
      {@const down=ease(f,.065,.49)-ease(f,.58,.81)}
      <g opacity={ease(local,0,.03)-ease(local,.94,1)}><ChefKnife transform="translate({cut} {85+54*down}) rotate(-89) scale(.57) translate(48 22)"/></g>
    {/if}
  {/each}
{:else if step===2}
  {@const lengthwise=2*part(p,.035,.28)}
  {@const cross=7*part(p,.30,.95)}
  <defs><g id="{id}-root">{@render carrot()}</g></defs>
  {#each roots as y,j (y)}
    {#each signs as side (side)}
      {@const split=ease(lengthwise,j+.78,j+.96)}
      {#each cuts.slice(1) as right,c (right)}
        {@const hit=.08+.64*(y+side*2+Math.min(15,right*.11)*(side<0?0:1)-70)/92}
        {@const release=ease(cross,Math.min(c,6)+hit,Math.min(c,6)+hit+.14)}
        <clipPath id="{id}-c{j}-{side}-{c}"><rect x={cuts[c]} y={side<0?-18:0} width={right-cuts[c]} height="18"/></clipPath>
        {@const edge=c===7?cuts[c]:right}
        {@const height=side*Math.min(13.3,1+edge*.105)}
        <g transform="translate({93+(c-7)*4.8*release} {y+side*(2.5*split+(3+c%3)*release)}) rotate({((c*7+j*5)%17-8)*release} {(right+cuts[c])/2} {height/2})">
          <g clip-path="url(#{id}-c{j}-{side}-{c})"><use href="#{id}-root"/></g>
          {#if release>0}<path d="M{edge} 0v{height}q{c===7?-4:4} 0 {c===7?-4:4} {-height}Z" fill="#ed9343" stroke="#ab6234" stroke-width="1" opacity={release}/>{/if}
        </g>
      {/each}
    {/each}
    {#if lengthwise>j && lengthwise<j+.95}<path d="M94 {y}h{138*part(lengthwise-j,.08,.78)}" fill="none" stroke="#ac592e" stroke-width="1.3" opacity={1-ease(lengthwise-j,.78,.95)}/>{/if}
  {/each}
  {#if p<.30}
    {@const k=Math.min(1,Math.floor(lengthwise))}
    {@const f=lengthwise-k}
    <g opacity={ease(f,0,.07)-ease(f,.81,.99)}><ChefKnife transform="translate({93+141*part(f,.08,.78)} {roots[k]-20*(1-ease(f,0,.08))}) scale(-.55 .55) translate(48 22)"/></g>
  {:else}
    {@const k=Math.min(6,Math.floor(cross))}
    {@const f=cross-k}
    <g opacity={ease(p,.30,.315)-ease(p,.95,.99)}><ChefKnife transform="translate({93+mix(cuts[k+1],cuts[Math.min(7,k+2)],ease(f,.85,1))} {70+92*(part(f,.08,.72)-ease(f,.75,.85))}) rotate(-105) scale(.57) translate(48 22)"/></g>
  {/if}
{:else if step===4}
  {@const time=10*part(p,.025,.97)}
  <defs><g id="{id}-fruit" transform="scale(2.40 2.12)">{@render apricot()}</g></defs>
  {#each fruits as at,i (at)}
    {@const local=time-i*2}
    {@const halves=ease(local,.75,.95)}
    {#each signs as row (row)}
      {@const free=ease(local,1+(row<0?.45:.74),1+(row<0?.60:.92))}
      {#each signs as col (col)}
        <clipPath id="{id}-q{i}-{row}-{col}"><rect x={col<0?-28:0} y={row<0?-20:0} width="28" height="20"/></clipPath>
        <g transform="translate({at[0]+col*5.2*free} {at[1]+row*(2.6*halves+1.5*free)})"><g clip-path="url(#{id}-q{i}-{row}-{col})"><use href="#{id}-fruit"/></g></g>
      {/each}
    {/each}
  {/each}
  {#if time<10}
    {@const k=Math.floor(time)}
    {@const f=time-k}
    {@const at=fruits[Math.floor(k/2)]}
    {@const reach=part(f,.08,.75)}
    <g opacity={ease(f,0,.08)-ease(f,.80,.99)}><ChefKnife transform="translate({at[0]+(k%2?0:mix(-23,26,reach))} {at[1]+(k%2?mix(-22,20,reach):0)-12*(1-ease(f,0,.08))}) {k%2?'rotate(-104) scale(.52)':'scale(-.48 .48)'} translate(48 22)"/></g>
  {/if}
{/if}
