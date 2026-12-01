<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import HerbCuts from './GratinPitaSlices.svelte';
  import { sprig, chopped } from './ChickenCouscousFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { lime, limeHalf } from './ThaiSteamedFishFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { ring } from './LaksaKingPrawnNoodlesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-63,-44,-38,-32,-26,-20,-14,-8,-2,4,10,16,22,28,34,41,48];
  const cuts=edges.slice(1,-1);
  const sides=[-1,1];
  const fruits=[90,220];
  function center(x:number){return x < -27 ? -5.8 : x<6 ? -5.8+(x+27)*.29 : 3.8-(Math.max(0,x-23)*.26);}
</script>

{#snippet blade(x:number,y:number,angle:number,k:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({k}) translate(48 22)"/>
{/snippet}
{#snippet fineSlices()}
  {@const t=cuts.length*part(p,.035,.94)}
  {@const k=Math.min(cuts.length-1,Math.floor(t))}
  {@const f=t-k}
  {@const done=Math.min(cuts.length,Math.floor(t+.44))}
  {@const drawn=done+(done===cuts.length?1:0)}
  {@render board()}
  <defs>
    <g id="{id}-pod">{@render chilli(false)}</g>
    {#each edges.slice(0,-1) as left,i (left)}<clipPath id="{id}-slice-{i}"><rect x={left} y="-22" width={edges[i+1]-left} height="40"/></clipPath>{/each}
  </defs>
  <g transform="translate(181 122) scale(1.40 1.57)">
    {#if done<cuts.length}
      <clipPath id="{id}-pod-left"><rect x={edges[done]} y="-22" width={49-edges[done]} height="40"/></clipPath>
      <use href="#{id}-pod" clip-path="url(#{id}-pod-left)"/>
    {/if}
    {#each edges.slice(0,drawn) as left,i (left)}
      {@const at=Math.min(cuts.length-1,i)+.56}
      {@const freed=ease(t,at,at+.24)}
      {@const mid=(left+edges[i+1])/2}
      {@const shift=i===cuts.length?3*freed:-(1.55*Math.max(0,t-at)+1.4*freed)}
      {@const cy=center(mid)}
      <g transform="translate({shift} {freed*(i===0?-8:(i%2?.9:-.9))})">
        {#if i===0 || i===cuts.length || freed<1}
          <g opacity={i===0 || i===cuts.length?1:1-freed}><use href="#{id}-pod" clip-path="url(#{id}-slice-{i})"/></g>
        {/if}
        {#if i>0 && i<cuts.length && freed>0}
          <g transform="translate({mid} {cy}) rotate({6*freed*(i%3-1)}) scale({.37+.18*freed} {Math.max(.55,1.51-.019*Math.max(0,mid+4))})" opacity={freed}>{@render ring(i)}</g>
        {/if}
      </g>
    {/each}
  </g>
  {#if p<.99}
    {@const next=cuts[Math.min(k+1,cuts.length-1)]}
    {@const x=mix(cuts[k],next,ease(f,.80,1))}
    {@const depth=part(f,.09,.56)-ease(f,.63,.83)}
    <g opacity={1-ease(p,.94,.99)}>{@render blade(181+1.4*x,122+center(x)*1.57-24+35*depth,-103,.67)}</g>
  {/if}
{/snippet}

{#snippet bunch()}
  {#each [[-14,4,-12],[3,-5,18],[16,5,-18]] as h (h)}
    <g transform="translate({h[0]} {h[1]}) rotate({h[2]}) scale(.86)">{@render sprig()}</g>
  {/each}
{/snippet}
{#snippet roughLeaves(i:number)}
  {#each [-9,0,9] as y,j (y)}
    <g transform="translate({(i+j)%3*3-3} {y}) rotate({i*33+j*51}) scale(1.35)">{@render chopped()}</g>
  {/each}
{/snippet}

{#snippet limes()}
  {@const t=part(p,.035,.96)*4}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <defs>
    <g id="{id}-whole">{@render lime()}</g>
    <g id="{id}-half">{@render limeHalf()}</g>
    {#each sides as sign (sign)}
      <clipPath id="{id}-hemi-{sign}"><rect x={sign<0?-32:0} y="-30" width="32" height="61"/></clipPath>
      <clipPath id="{id}-quarter-{sign}"><rect x={sign<0?-24:0} y="-16" width="24" height="44"/></clipPath>
    {/each}
  </defs>
  {#each fruits as x,i (x)}
    {@const split=ease(t,i+.55,i+.94)}
    {#each sides as side,h (side)}
      {@const quarter=i?ease(t,2+h+.55,2+h+.94):0}
      <g transform="translate({x+side*27*split} {119+side*4*split})">
        {#if split<1}<g opacity={1-split}><use href="#{id}-whole" clip-path="url(#{id}-hemi-{side})"/></g>{/if}
        {#if split>0}
          <g opacity={split} transform="rotate({side*9*split})">
            {#each sides as q (q)}
              <g transform="translate({q*5*quarter} {q*9*quarter}) rotate({q*22*quarter} 0 0)">
                <use href="#{id}-half" clip-path="url(#{id}-quarter-{q})"/>
                {#if quarter>0}
                  <path d="M0 -12 Q{q*7*quarter} -4 {q*8*quarter} 4 Q{q*6*quarter} 17 0 23Z" fill="#d5e48c" stroke="#90ad5d" stroke-width="1" opacity={quarter}/>
                  <path d="M0 3 l{q*5*quarter} 7" stroke="#f3f2b9" stroke-width="1.5" opacity={quarter}/>
                {/if}
              </g>
            {/each}
          </g>
        {/if}
      </g>
    {/each}
  {/each}
  {#if p<.995}
    {@const hit=part(f,.10,.55)-ease(f,.61,.84)}
    {@const pos=[90,220,193,247]}
    {@const x=mix(pos[k],pos[Math.min(3,k+1)],ease(f,.77,1))}
    {@const y=k===2?115:k===3?123:119}
    <g opacity={1-ease(p,.96,.995)}>{@render blade(x,y-30+55*hit,-104,.58)}</g>
  {/if}
{/snippet}

{#if step===1}{@render fineSlices()}
{:else if step===2}
  {@render board()}
  <g transform="translate(166 131) scale(1.24)"><HerbCuts progress={p} whole={bunch} section={roughLeaves} count={6}/></g>
{:else if step===3}{@render limes()}{/if}
