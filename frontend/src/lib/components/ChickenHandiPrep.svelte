<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { strip } from './MejadraKitchen.svelte';
  import GreenChillies from './ChickenTikkaMasalaPrep.svelte';
  import TomatoDice from './ZucchiniLecsoGridDice.svelte';
  import ChickenPieces from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=[51,98,145,192,239], onionRows=[104,152], edges=[0,12,25,38,51,64,76];
  const slices=edges.slice(0,-1);
  const strokes=edges.length-2;
  const onionTime=$derived(strokes*onions.length*part(p,.025,.945));
  function onionEdge(n:number){return onions[Math.floor(n/strokes)]+.46*edges[n%strokes+1]}
  const columns=[48,71,94,117], rows=[105,137], bounds=[-10,-3,3,10];
  const garlicTime=$derived(part(p,.02,.36)*10);
  const k=$derived(Math.min(9,Math.floor(garlicTime)));
  const f=$derived(garlicTime-k);
  const done=$derived(Math.min(10,Math.floor(garlicTime+.45)));
  function blade(n:number){return n<2?[23,rows[n]-4,-15.5,1.37]:[columns[Math.floor((n-2)/2)]+(n%2?3:-3),145,-104,.71]}
</script>

{#snippet sliceOnions()}
  <defs><g id="{id}-onion">{@render onionHalf()}</g></defs>
  {#each onions as x,c (x)}
    {#each onionRows as y (y)}
      {@const hit=.055+.635*(y-74)/86}
      {@const clock=onionTime-c*strokes}
      {@const count=Math.min(strokes,Math.max(0,Math.floor(clock+1-hit)))}
      {#if count<strokes}
        <clipPath id="{id}-rest-{x}-{y}"><rect x={count?edges[count]:-2} y="-51" width="82" height="62"/></clipPath>
        <g transform="translate({x} {y}) scale(.46)" clip-path="url(#{id}-rest-{x}-{y})"><use href="#{id}-onion"/></g>
      {/if}
      {#each slices as left,i (left)}
        {#if i<count || count===strokes}
          {@const away=ease(clock,Math.min(i,strokes-1)+hit,Math.min(i,strokes-1)+hit+.29)}
          {@const center=(left+edges[i+1])*.23}
          {#if away<1}
            <clipPath id="{id}-slice-{x}-{y}-{i}"><rect x={left} y="-51" width={edges[i+1]-left} height="62"/></clipPath>
            <g transform="translate({x-2*away} {y}) scale(.46)" opacity={1-away} clip-path="url(#{id}-slice-{x}-{y}-{i})"><use href="#{id}-onion"/></g>
          {/if}
          <g transform="translate({x+center-(5-i*.45)*away} {y-5+((i%3)*2-1)*away}) rotate({-77+32*away}) scale({i===0||i===5?.50:.72} .61)" opacity={away}>{@render strip(i,0)}</g>
        {/if}
      {/each}
    {/each}
  {/each}
  {#if p<.99}
    {@const n=Math.min(strokes*onions.length-1,Math.floor(onionTime))}
    {@const f=onionTime-n}
    {@const at=mix(onionEdge(n),onionEdge(Math.min(n+1,strokes*onions.length-1)),ease(f,.91,1))}
    <g opacity={1-ease(p,.945,.99)}><ChefKnife transform="translate({at} {74+86*(part(f,.055,.69)-ease(f,.71,.91))}) rotate(-104) scale(.5) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet garlic()}
  {#each rows as y,h (y)}
    {#each columns as x,c (x)}
      {@const halves=done>h}
      {@const n=Math.min(2,Math.max(0,done-2-c*2))}
      {#each [0,1] as r (r)}
        {#if r===0 || halves}
          {#each [0,1,2] as j (j)}
            {#if j<=n}
              {@const left=bounds[j]}
              {@const right=j<n?bounds[j+1]:10}
              {@const top=r===1?0:-14}
              {@const bottom=r===0 && halves?0:12}
              {@const loose=ease(garlicTime,2.55+c*2+Math.min(j,1),2.88+c*2+Math.min(j,1))}
              {@const dx=(j-1)*2.5*loose}
              {@const dy=(r?2.2:-2.2)*ease(garlicTime,h+.55,h+.85)+((j+c+r)%3-1)*4.1*loose}
              <clipPath id="{id}-clove-{h}-{c}-{r}-{j}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
              <g transform="translate({x+dx} {y+dy}) rotate({((j+r+c)%3-1)*32*loose} {(left+right)/2} {r?3:-4})" clip-path="url(#{id}-clove-{h}-{c}-{r}-{j})"><g transform="scale(.38)">{@render whole('garlic')}</g></g>
            {/if}
          {/each}
        {/if}
      {/each}
    {/each}
  {/each}
  {#if p<.372}
    {@const pose=blade(k)}
    {@const next=blade(Math.min(9,k+1))}
    {@const advance=ease(f,.83,1)}
    {@const down=ease(f,.06,.55)-ease(f,.60,.83)}
    <g opacity={1-ease(p,.356,.372)}><ChefKnife transform="translate({mix(pose[0],next[0],advance)} {mix(pose[1],next[1],advance)-26*(1-down)}) rotate({mix(pose[2],next[2],advance)}) scale({mix(pose[3],next[3],advance)}) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}
  <g transform="translate(-5 -34) scale(1.03 1.27)">{@render board()}</g>
  {@render sliceOnions()}
{:else if step===2}
  <g transform="translate(-12 -5) scale(1.08 1.03)">{@render board()}</g>
  {@render garlic()}
  <g class="station" class:rest={p<.375} transform="translate(184 121) scale(.46) translate(-150 -122)"><GreenChillies step={2} progress={part(p,.375,.63)}/></g>
  {#each [0,1] as i (i)}
    {@const t=part(p,.64+i*.17,.81+i*.17)}
    <g class="tomato" transform="translate(251 {i?140:98}) scale(.59)"><TomatoDice kind="tomato" progress={t} knife={t>0 && t<1}/></g>
  {/each}
{:else if step===3}<ChickenPieces step={3} progress={p}/>{/if}

<style>
  .station :global(> path), .station :global(> ellipse), .rest :global(>g:last-child) { display:none }
  .tomato :global(use) { filter: saturate(2.3) brightness(.80) hue-rotate(-11deg) }
</style>
