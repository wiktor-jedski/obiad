<svelte:options namespace="svg" />
<script lang="ts">
  import Cut from './VenezuelanSancochoCut.svelte';
  import { board,bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { leek,ring } from './FishInGreekStyleFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { garlic as mince } from './CoqAuVinFood.svelte';
  import { onion,bell,food,scallionRing,coinFace } from './VenezuelanSancochoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const cloves=[[75,109],[114,140],[165,114],[193,139]];
  const cornEdges=[-55,-25,-1,23,50];
</script>

{#if step===9}
  {@render board()}
  <g transform="translate(104 124)"><Cut t={part(p,.005,.45)} edges={[-26,-14,-4,6,16,25]} height={27} size={.53} gap={3} score>
    {#snippet whole()}{@render onion()}{/snippet}
    {#snippet result(i:number)}
      {#each [-1,0,1] as row (row)}<g transform="translate({row%2*2} {row*7+(i%2)*2}) rotate({i*11+row*8}) scale(.72)">{@render food('onion',id,i)}</g>{/each}
    {/snippet}
  </Cut></g>
  {#each [0,1] as row (row)}
    <g transform="translate(235 {103+row*36})"><Cut t={part(p,.46+.25*row,.69+.25*row)} edges={[-29,-16,-4,8,19,29]} height={14} size={.5} gap={3.5} score>
      {#snippet whole()}{@render bell(true)}{/snippet}
      {#snippet result(i:number)}
        {#each [0,1,2,3] as j (j)}<g transform="translate({(j%2-.5)*5.7} {(Math.floor(j/2)-.5)*7.5}) rotate({j*16}) scale(.61)">{@render food('pepper',id,i+j+row)}</g>{/each}
      {/snippet}
    </Cut></g>
  {/each}
{:else if step===10}
  {@render board()}
  <g transform="translate(165 101) scale(1.33)"><Cut t={part(p,.005,.47)} edges={[-49,-33,-20,-6,8,23,34,45]} height={15} size={.37} gap={3.4}>
    {#snippet whole()}{@render leek()}{/snippet}
    {#snippet result(i:number)}<g transform="rotate(-8) scale({.48+i*.019} .78)">{@render ring()}</g>{/snippet}
  </Cut></g>
  <g transform="translate(178 146) scale(1.22)"><Cut t={part(p,.48,.965)} edges={[-55,-41,-27,-13,1,15,29,43,56]} height={13} size={.59} gap={3.6}>
    {#snippet whole()}
      {#each [-1,0,1] as s (s)}<g transform="translate(0 {s*6}) rotate({s*2})" stroke-width="1.15">
        <path d="M-48 -2.8 Q-31 -5 -12 -3 Q18 -4 54 -4L52 -.4Q20 1 -11 2.8Q-28 3 -44 4Q-54 6 -54 1Q-54 -1 -48 -2.8Z" fill="#93ae6e" stroke="#62834e"/>
        <path d="M-50 -2Q-34 -4 -18 -3l8 4Q-24 2 -43 4Q-53 6 -54 2Z" fill="#e9e9c4" stroke="#c2c391"/><path d="M-50 1 Q-30 -1 -18 0" fill="none" stroke="#cfceac"/>
      </g>{/each}
    {/snippet}
    {#snippet result(i:number)}{#each [-1,0,1] as j (j)}<g transform="translate({j%2*3} {j*8}) rotate({i%3*8}) scale(.81)">{@render scallionRing()}</g>{/each}{/snippet}
  </Cut></g>
{:else if step===11}
  {@const load=ease(p,.737,.817)}
  {@const carry=ease(p,.819,.934)}
  {@const drop=ease(p,.927,.968)}
  {@const away=ease(p,.963,1)}
  {@render board()}<g transform="translate(250 109) scale(.51 .62)">{@render bowl()}</g>
  {#if p>.703 && away<1}<g transform="translate({mix(182,250,carry)+15*away} {mix(150-20*load,98,carry)-17*Math.sin(Math.PI*carry)-16*away}) rotate({-17+34*drop}) scale(.86)" opacity={ease(p,.703,.737)-away}>{@render spoon()}</g>{/if}
  {#each cloves as pt,i (pt)}
    {@const moving=i>=2?load:0}
    {@const x=mix(pt[0],mix(182+(i-2.5)*8,250+(i-2.5)*26,carry),moving)}
    {@const y=mix(pt[1],mix(129+(i-2.5)*3,96,carry)-17*Math.sin(Math.PI*carry)+12*drop,moving)}
    <g transform="translate({x} {y}) scale({1-.12*moving} {1-.22*moving})">
      <Cut t={part(p,.01+i*.175,.176+i*.175)} edges={[-15,-7,0,7,15]} height={19} gap={1.7} size={.47} score>
        {#snippet whole()}<g transform="translate(0 4) scale(.85)">{@render garlic()}</g>{/snippet}
        {#snippet result(c:number)}{#each [-1,0,1] as j (j)}<g transform="translate({j%2*1.6} {j*5.5-(c===2?3:0)}) scale(1.04)">{@render mince(i*3+c+j+1)}</g>{/each}{/snippet}
      </Cut>
    </g>
  {/each}
{:else if step===12}
  {@render board()}
  {#each [0,1] as row (row)}
    {@const shuck=part(p,.01+row*.16,.205+row*.16)}
    {@const pull=ease(shuck,.03,.68)}
    {@const away=ease(shuck,.67,.99)}
    <g transform="translate(164 {98+row*45}) scale(1.15)">
      <Cut t={part(p,.38+row*.30,.663+row*.30)} edges={cornEdges} height={16} gap={7.5} size={row?.60:.43}>
        {#snippet whole()}<use href="#{id}-ear"/>{/snippet}
        {#snippet face(i:number)}<g transform="translate({cornEdges[i===3?3:i+1]} 0)">{@render coinFace(i===0?12:13)}</g>{/snippet}
      </Cut>
      {#if away<1}
        {#each [-1,1] as side (side)}<g transform="translate({-47-58*away} {side*3*away}) rotate({side*(48*pull+13*away)})" opacity={1-away}>
          <path d={side===1?'M-3 -2Q33 -23 97 -6Q103 -5 109 -8Q91 4 65 6Q29 19 -3 4Z':'M-3 -3Q36 -22 76 -11Q94 -5 105 -9Q81 6 50 9Q18 19 -3 4Z'} fill={side===1?'#91b763':'#648e52'} stroke="#5d804b" stroke-width="1.45"/>
          <path d="M3 2Q45 -2 89 -5M8 5Q43 4 68 -1" fill="none" stroke="#bad192" stroke-width="1.45"/>
        </g>{/each}
      {/if}
    </g>
  {/each}
{/if}
