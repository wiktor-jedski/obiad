<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { broccoliDefs, broccoliEdges, segment } from './DrunkenNoodlesPadKeeMaoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const groups=[{name:'garlic',cx:107,edges:[-24,-10,-4,2,8,14,24]}, {name:'chilli',cx:216,edges:[-31,-20,-12,-4,4,12,20,31]}];
  const rows=[102,123,144];
  const stems=[104,141];
  const cutTop=90, cutDepth=66;
</script>

{#snippet blade(x:number,y:number,angle:number,size:number)}
  <ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>
{/snippet}

{@render board()}
{#if step===4}
  <defs>
    <g id="{id}-garlic" transform="scale(1 .72) rotate(54) translate(0 5)">{@render garlic()}</g>
    <clipPath id="{id}-trimmed"><rect x="-45" y="-15" width="94" height="32"/></clipPath>
    <g id="{id}-chilli" transform="scale(.66 .65)" clip-path="url(#{id}-trimmed)">{@render chilli(false)}</g>
    <clipPath id="{id}-upper"><rect x="-36" y="-24" width="76" height="24"/></clipPath>
    <clipPath id="{id}-lower"><rect x="-36" width="76" height="24"/></clipPath>
  </defs>
  {#each groups as g,k (g.name)}
    {@const progress=part(p,k?.48:.015,k?.98:.465)}
    {@const count=g.edges.length-2}
    {@const t=count*part(progress,.02,.65)}
    {@const n=Math.min(count-1,Math.floor(t))}
    {@const beat=t-n}
    {@const cross=3*part(progress,.67,.97)}
    {#each rows as row,r (row)}
      {@const touch=.04+.52*(row+7-cutTop)/cutDepth}
      {@const done=n+Number(beat>=touch)}
      {@const split=ease(cross,r+.50,r+.89)}
      <g transform="translate({g.cx} {row})">
        {#if done<count}
          <clipPath id="{id}-{k}-{r}-left"><rect x={g.edges[done]} y="-24" width={g.edges[count+1]-g.edges[done]} height="48"/></clipPath>
          <use href="#{id}-{g.name}" clip-path="url(#{id}-{k}-{r}-left)"/>
        {/if}
        {#each g.edges.slice(1) as right,i (right)}
          {#if i<done || done===count}
            {@const freed=ease(t,Math.min(i,count-1)+touch,Math.min(i,count-1)+touch+.28)}
            {@const shift=(i===count?3:-(count-i)*3.1)*freed}
            <clipPath id="{id}-{k}-{r}-{i}"><rect x={g.edges[i]} y="-24" width={right-g.edges[i]} height="48"/></clipPath>
            <g transform="translate({shift} 0)">
              {#each [-1,1] as side (side)}
                <g transform="translate({((i+r)%2?.5:-.5)*split} {side*(2.0+(i%2)*.7)*split})" clip-path="url(#{id}-{side<0?'upper':'lower'})">
                  <use href="#{id}-{g.name}" clip-path="url(#{id}-{k}-{r}-{i})"/>
                </g>
              {/each}
            </g>
          {/if}
        {/each}
      </g>
    {/each}
    {#if progress>0 && progress<1}
      {#if progress<=.66}
        {@const x=mix(g.edges[n+1],g.edges[Math.min(n+2,count)],ease(beat,.82,1))}
        {@const push=part(beat,.04,.56)-ease(beat,.60,.84)}
        <g opacity={ease(progress,0,.03)*(1-ease(progress,.635,.66))}>{@render blade(g.cx+x,cutTop+cutDepth*push,-105,.64)}</g>
      {:else}
        {@const row=Math.min(2,Math.floor(cross))}
        {@const phase=cross-row}
        {@const down=ease(phase,.05,.5)-ease(phase,.59,.79)}
        {@const y=mix(rows[row],rows[Math.min(2,row+1)],ease(phase,.8,1))}
        <g opacity={ease(progress,.66,.69)*(1-ease(progress,.97,1))}>{@render blade(g.cx-(k?55:44),y-23+23*down,-16,k?1.18:1.04)}</g>
      {/if}
    {/if}
  {/each}
{:else if step===5}
  {@const t=3*part(p,.035,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const beat=t-n}
  {@render broccoliDefs(id)}
  {#each stems as row,r (row)}
    {@const touch=.085+.465*(row+4-cutTop)/cutDepth}
    {@const done=n+Number(beat>=touch)}
    <g transform="translate(164 {row})">
      {#if done<3}
        <clipPath id="{id}-remain{r}"><rect x={broccoliEdges[done]} y="-24" width={77-broccoliEdges[done]} height="48"/></clipPath>
        <use href="#{id}-stem" clip-path="url(#{id}-remain{r})"/>
      {/if}
      {#each broccoliEdges.slice(1) as right,i (right)}
        {#if i<done || done===3}
          {@const away=ease(t,Math.min(i,2)+touch,Math.min(i,2)+touch+.32)}
          <g transform="translate({(i===3?9:-(3-i)*9)*away} {((i+r)%2?2:-2)*away})">
            {@render segment(id,i)}
            {#if i<3}<ellipse cx={right-.7} cy={i===0?0:1} rx={1.9*away} ry="3.3" fill="#d5e4ad" stroke="#799956" stroke-width=".9"/>{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.99}
    {@const x=mix(broccoliEdges[n+1],broccoliEdges[Math.min(3,n+2)],ease(beat,.81,1))}
    {@const push=part(beat,.085,.55)-ease(beat,.60,.83)}
    <g opacity={1-ease(p,.94,.99)}>{@render blade(164+x,cutTop+cutDepth*push,-105,.64)}</g>
  {/if}
{/if}
