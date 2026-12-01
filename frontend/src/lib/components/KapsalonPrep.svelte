<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { lettuceHead } from './TarbesSaladFood.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { ribbons } from './KapsalonFood.svelte';

  let {id,step,progress:p}:{id:string;step:number;progress:number}=$props();
  const vegs = [0,1,2], columns = [0,1,2,3];
  const xs = [-45,-14,0,14,45], ys = [-42,-7,7,42];
  const dx = (k:number)=>78+k*81;
  const vegClock = $derived(3*part(p,.025,.97));
  const meatClock = $derived(8*part(p,.05,.92));
  const contact=(t:number)=>ease(t,.51,.73);
  const bladeX=(cut:number)=>cut<2?5:xs[cut-1]+5;
  const bladeY=(cut:number)=>cut<2?ys[cut+1]+5:0;
</script>

{#snippet vegetable(k:number)}
  {#if k===0}<g transform="scale(.7 .77)">{@render lettuceHead()}</g>
  {:else if k===1}<g transform="scale(.90 1.02)">{@render tomato(0)}</g>
  {:else}
    <path d="M-22 -13 Q-7 -16 17 -16 Q27 -13 27 0 Q28 13 20 15 L-22 16Z" fill="#4e8550" stroke="#385e3d" stroke-width="1.7"/>
    <path d="M-17 -9 q13 -4 30 -3 M-16 7 q16 1 36 -2 M-10 12 l17 -.8" stroke="#96b66a" stroke-width="2" fill="none"/>
    <ellipse cx="-21" cy="1" rx="8" ry="15" fill="#d5e8a4" stroke="#59844a" stroke-width="2"/>
    <path d="M-21 -7 l1.6 2 m-4 3 2 1 m-1 5 1.7 -1.5 m-.5 4.7 2 -1.8" stroke="#a8be76" stroke-width="1.7"/>
  {/if}
{/snippet}

{#snippet saladCuts()}
  {#each vegs as k (k)}
    {@const clock=5*part(vegClock-k)}
    {@const made=Math.min(5,Math.floor(clock+.49))}
    {@const rowsMade=Math.min(2,made)}
    {@const colsMade=Math.max(0,made-2)}
    <defs>
      <g id="{id}-veg{k}">{@render vegetable(k)}</g>
      <mask id="{id}-surface{k}" x="-45" y="-42" width="90" height="84" maskUnits="userSpaceOnUse" style="mask-type:alpha"><use href="#{id}-veg{k}"/></mask>
      {#each vegs as r (r)}
        {#each columns as c (c)}
          <clipPath id="{id}-cell{k}-{r}-{c}"><rect x={xs[c]} y={ys[r]} width={(c===colsMade?45:xs[c+1])-xs[c]} height={(r===rowsMade?42:ys[r+1])-ys[r]}/></clipPath>
        {/each}
      {/each}
      <g id="{id}-opened{k}">
        <use href="#{id}-veg{k}"/>
        <g mask="url(#{id}-surface{k})" fill="none" stroke={['#d7e8a4','#f39a65','#d6e5a5'][k]} stroke-width="4">
          {#each [0,1] as r (r)}<path d="M-42 {ys[r+1]} h84" opacity={contact(clock-r)}/>{/each}
          {#each vegs as c (c)}<path d="M{xs[c+1]} -40 v80" opacity={contact(clock-2-c)}/>{/each}
        </g>
      </g>
    </defs>
    <g transform="translate({dx(k)} 121)">
      {#if made===0}<use href="#{id}-veg{k}"/>
      {:else}
        {#each vegs as r (r)}
          {#if r<=rowsMade}
            {#each columns as c (c)}
              {#if c<=colsMade}
                {@const drift=-4.5*((c===0?contact(clock-2):0)+(c<=1?contact(clock-3):0)+(c<=2?contact(clock-4):0))}
                {@const loosen=contact(clock-2-Math.min(c,2))}
                {@const cx=c===0?-21:c===3?21:(xs[c]+xs[c+1])/2}
                {@const cy=(r-1)*15}
                {@const dy=(r===0?-4*contact(clock):r===2?4*contact(clock-1):0)+((c*7+r*3)%5-2)*loosen}
                <g transform="translate({drift} {dy}) rotate({((c*17+r*13+k*7)%29-14)*loosen} {cx} {cy})"><g clip-path="url(#{id}-cell{k}-{r}-{c})"><use href="#{id}-opened{k}"/></g></g>
              {/if}
            {/each}
          {/if}
        {/each}
      {/if}
    </g>
  {/each}
  {#if vegClock<3}
    {@const k=Math.floor(vegClock)}
    {@const clock=5*(vegClock-k)}
    {@const cut=Math.min(4,Math.floor(clock))}
    {@const f=clock-cut}
    {@const plunge=ease(f,.04,.5)-ease(f,.72,1)}
    {@const move=ease(f,.78,1)}
    {@const next=cut<4?cut+1:0}
    {@const last=k===2 && cut===4}
    {@const travel=last?0:move}
    {@const x=mix(dx(k)+bladeX(cut),dx(cut<4?k:k+1)+bladeX(next),travel)}
    {@const y=mix(mix(cut<2?71:78,121+bladeY(cut),plunge),next<2?71:78,travel)}
    {@const angle=mix(mix(cut<2?-3:-48,cut<2?-9:-104,plunge),next<2?-3:-48,travel)}
    <g opacity={last?1-move:1}><ChefKnife transform="translate({x} {y}) rotate({angle}) scale(.8)"/></g>
  {/if}
{/snippet}

{#snippet meatCuts()}
  {@const n=Math.min(7,Math.floor(meatClock))}
  {@const f=meatClock-n}
  {@const made=Math.min(8,Math.floor(meatClock+.49))}
  {@const plunge=ease(f,.03,.5)-ease(f,.74,1)}
  <defs>
    <g id="{id}-stack"><use href="#{id}-shave" transform="translate(0 6)" style="--roast:#966144"/><use href="#{id}-shave"/></g>
    <clipPath id="{id}-remaining"><rect x={-54+12*made} y="-33" width={109-made*12} height="70"/></clipPath>
  </defs>
  <g transform="translate(176 118)">
    {#if made<8}<g clip-path="url(#{id}-remaining)"><use href="#{id}-stack"/></g>{/if}
    {#each ribbons as i (i)}
      {#if i<made || made===8}
        {@const gap=i>=made?0:Math.min(8-i,Math.floor(Math.max(0,meatClock-i)))+((meatClock-i>=0 && meatClock<8)?contact(meatClock-Math.floor(meatClock)):0)}
        <g transform="translate({-5.8*gap} 0)"><g clip-path="url(#{id}-band{i})"><use href="#{id}-stack"/></g></g>
      {/if}
    {/each}
  </g>
  {#if p<.98}<g opacity={1-ease(p,.93,.98)}><ChefKnife transform="translate({138+12*n+12*ease(f,.82,1)} {mix(76,120,plunge)}) rotate({mix(-46,-104,plunge)}) scale(.83)"/></g>{/if}
{/snippet}

{@render board()}
{#if step===1}{@render meatCuts()}{:else}{@render saladCuts()}{/if}
