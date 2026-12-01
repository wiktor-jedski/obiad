<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import Greens from './TunaAndEggBriksGreens.svelte';
  import Filo from './TunaAndEggBriksFilo.svelte';
  import Bake from './TunaAndEggBriksBake.svelte';
  import Salad from './TunaAndEggBriksSalad.svelte';
  let {step,progress}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[94,103,112,121,130,139,148,157];
  const edges=[0,12,24,36,48,60,72,84,96,108,120,132,146];
  const ends=edges.slice(1);
</script>

<g stroke="#493c31" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
  {#if step===1}
    {@const cuts=edges.length-2}
    {@const work=cuts*part(progress,.035,.94)}
    {@const k=Math.min(cuts-1,Math.floor(work))}
    {@const f=work-k}
    {@render board()}
    <defs>
      <linearGradient id="{id}-stalk"><stop stop-color="#f6edce"/><stop offset=".36" stop-color="#d4dfaa"/><stop offset=".65" stop-color="#86ab65"/><stop offset="1" stop-color="#4f804a"/></linearGradient>
      <g id="{id}-onion" stroke-width="1.15"><path d="M1 0 Q1 -6 15 -4 Q35 -2 65 -4 Q100 -5 144 -5 Q119 0 90 0 Q52 1 17 4 Q3 7 1 0Z" fill="url(#{id}-stalk)" stroke="#708452"/><path d="M78 0 Q113 -2 144 3 Q120 5 79 2Z" fill="#668e4f" stroke="#537447"/></g>
      {#each ends as end,j (end)}
        <clipPath id="{id}-slice{j}"><rect x={edges[j]} y="-8" width={end-edges[j]} height="16"/></clipPath>
      {/each}
    </defs>
    {#each rows as y,r (y)}
      {@const hit=.12+.54*(y+4-85)/80}
      {@const done=Math.min(cuts,Math.max(0,Math.floor(work+1-hit)))}
      <g transform="translate(101 {y})">
        {#if done<cuts}
          <clipPath id="{id}-left{r}"><rect x={edges[done]} y="-8" width={146-edges[done]} height="16"/></clipPath>
          <use href="#{id}-onion" clip-path="url(#{id}-left{r})"/>
        {/if}
        {#each ends as end,j (end)}
          {#if j<done || done===cuts}
            {@const release=ease(work,Math.min(j,cuts-1)+hit,Math.min(j,cuts-1)+hit+.23)}
            {@const dx=(j===cuts?5:-(cuts-j)*2.8)*release}
            {@const face=j===cuts?edges[j]:end}
            <g transform="translate({dx} {((j+r)%3-1)*1.5*release}) rotate({((j*7+r*3)%23-11)*release} {(edges[j]+end)/2} 0)">
              <use href="#{id}-onion" clip-path="url(#{id}-slice{j})"/>
              <ellipse cx={face} rx={2.2*release} ry="3.3" fill={j<4?'#ece7c2':'#acca87'} stroke="#6b8755" stroke-width={release}/>
              <ellipse cx={face} rx={1.1*release} ry="1.6" fill="#78955c" stroke="none"/>
            </g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if progress<.99}
      <g opacity={1-ease(progress,.94,.99)}><ChefKnife transform="translate({101+mix(edges[k+1],edges[Math.min(k+2,cuts)],ease(f,.85,1))} {85+80*(part(f,.12,.66)-ease(f,.70,.9))}) rotate(-102) scale(.61) translate(48 22)"/></g>
    {/if}
  {:else if step===2 || step===3 || step===4 || step===7 || step===8}<Greens {step} {progress}/>
  {:else if step===5 || step===6 || step===10 || step===11 || step===12}<Filo {step} {progress}/>
  {:else if step===9}<KitchenOven heat={ease(progress,.04,.94)} setting="200°C · 400°F · Gas 6"/>
  {:else if step>=13 && step<=15}<Bake {step} {progress}/>
  {:else if step>=16 && step<=18}<Salad {step} {progress}/>{/if}
</g>
