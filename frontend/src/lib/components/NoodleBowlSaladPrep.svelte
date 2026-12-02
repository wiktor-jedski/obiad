<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { onionRing, peaHalf, podSeeds, podTop, podBottom } from './NoodleBowlSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pods=[[98,103],[216,103],[98,144],[216,144]];
  const rows=[-22,-7,8,23];
  const ends=Array.from({length:17},(_,i)=>99+i*8.6);
  const skew=-.53;
</script>

{@render board()}
{#if step===1}
  {@const t=pods.length*part(p,.035,.94)}
  {@const n=Math.min(pods.length-1,Math.floor(t))}
  {@const f=t-n}
  <defs>
    <g id="{id}-pod" stroke="#507641" stroke-width="1.55">
      <path d={podTop} fill="#81ae58"/><path d={podBottom} fill="#74a750"/>
      <path d="M-45 0Q-26 -4 -7 -1Q14 2 44 0" fill="none" stroke="#8eba68" stroke-width="3.2"/>
      {#each podSeeds as x (x)}<path d="M{x-3} -4q3 -2 6 0" fill="none" stroke="#a8cb7d" stroke-width="1.5"/>{/each}
      <path d="M-43 1q-4 0 -7 -4m82 8 6 -2" fill="none"/>
    </g>
  </defs>
  {#each pods as at,j (at)}
    {@const cut=part(t-j,.13,.69)}
    {@const edge=mix(-51,48,cut)}
    {@const spread=ease(t-j,.69,.88)}
    <g transform="translate({at[0]} {at[1]})">
      {#if cut<1}
        <clipPath id="{id}-uncut{j}"><rect x={edge} y="-17" width={51-edge} height="34"/></clipPath>
        <use href="#{id}-pod" clip-path="url(#{id}-uncut{j})"/>
      {/if}
      {#if cut>0}
        <clipPath id="{id}-open{j}"><rect x="-52" y="-19" width={edge+52} height="38"/></clipPath>
        <g clip-path="url(#{id}-open{j})">
          <g transform="translate(0 {-5.6*spread})">{@render peaHalf(true)}</g>
          <g transform="translate(0 {5.6*spread})">{@render peaHalf(false)}</g>
        </g>
      {/if}
    </g>
  {/each}
  {#if p<.99}
    {@const next=pods[Math.min(n+1,pods.length-1)]}
    {@const lift=ease(f,.77,1)}
    {@const x=mix(pods[n][0]+mix(-51,48,part(f,.13,.69)),next[0]-51,lift)}
    {@const y=mix(pods[n][1],next[1],lift)-16*(1-ease(f,0,.13))-24*Math.sin(Math.PI*lift)-16*lift}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({x} {y}) rotate(-123) scale(.52) translate(48 22)"/></g>
  {/if}
{:else if step===9}
  {@const last=ends.length-2}
  {@const clock=last*part(p,.035,.94)}
  {@const k=Math.min(last-1,Math.floor(clock))}
  {@const f=clock-k}
  <defs>
    <linearGradient id="{id}-stalk" x1="0" x2="1" y1="0" y2="0"><stop stop-color="#f3efd5"/><stop offset=".22" stop-color="#dce4ba"/><stop offset=".53" stop-color="#90b773"/><stop offset="1" stop-color="#40794e"/></linearGradient>
    <g id="{id}-onion">
      <path d="M100 -2Q102 -5 109 -5Q127 -3 156 -3Q184 -3 202 -4L235 -6L212 -2L235 -1L208 1L234 3Q207 2 190 3Q151 3 127 4Q110 7 103 4Q99 3 100 -2Z" fill="url(#{id}-stalk)" stroke="#6e8b59" stroke-width="1.25"/>
      <path d="M105 -2Q114 -3 123 -2L178 -.7M185 -.7l26 -1.5" fill="none" stroke="#d5e0b1" stroke-width="1.35"/>
    </g>
  </defs>
  {#each rows as row,r (row)}
    {@const hit=.08+.59*(row+6+37)/71}
    {@const count=Math.min(last,Math.floor(clock+1-hit))}
    {#if count<last}
      <clipPath id="{id}-rest{r}"><rect x={ends[count]} y="-9" width={240-ends[count]} height="18"/></clipPath>
      <g transform="translate({skew*row} {123+row}) matrix(1 0 {skew} 1 0 0)"><use href="#{id}-onion" clip-path="url(#{id}-rest{r})"/></g>
    {/if}
    {#each ends.slice(1) as right,c (right)}
      {#if c<count || count===last}
        {@const released=ease(clock,Math.min(c,last-1)+hit,Math.min(c,last-1)+hit+.14)}
        {@const x=mix((ends[c]+right)/2,52.5+c*11.1,released)+skew*row}
        <g transform="translate({x} {123+row+released*((c+r)%2?1.2:-1.2)}) rotate({released*(c%3-1)*7})">{@render onionRing(Math.min(1,c/13))}</g>
      {/if}
    {/each}
  {/each}
  {#if p<.99}
    {@const y=-37+71*(part(f,.08,.67)-ease(f,.69,.86))}
    {@const x=mix(ends[k+1],ends[Math.min(last,k+2)],ease(f,.85,1))+skew*y}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({x} {123+y}) rotate(-64) scale(.58) translate(48 22)"/></g>
  {/if}
{/if}
