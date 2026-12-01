<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import TomatoDice from './ShakshukaDice.svelte';
  import Garlic from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { shallot } from './ChickenParmentierFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const tomatoXs=[80,179], cloves=[122,223];
  const bulbs=[[80,104],[159,102],[240,105],[119,147],[204,146]];
  const edges=[-91,-56,-29,0,29,57,91];
  const slots=edges.slice(0,-1);
  const bend=(x:number)=>6*(1-x*x/(88*88));
</script>

{#snippet bulb()}<g transform="scale(1.70 1.25)">{@render shallot()}</g>{/snippet}
{#snippet slice(i:number)}
  <g transform="rotate({i%2?7:-5})">
    <ellipse rx="7.4" ry="15" fill="#d9aab6" stroke="#9f7486" stroke-width="1.5"/>
    <ellipse cx="-1.6" cy="-.7" rx="6.1" ry="14" fill="#f2dbd8" stroke="#bd90a2" stroke-width="1.1"/>
    <ellipse cx="-1.8" cy="-1" rx="3.7" ry="9.8" fill="none" stroke="#c29ba9" stroke-width="1.1"/>
    <path d="M-2 -6q-2.7 5 .4 12" stroke="#d7b6bd" fill="none" stroke-width="1"/>
  </g>
{/snippet}

{#snippet chorizo()}
  {@const length=part(p,.035,.28)}
  {@const split=ease(length,.70,.97)}
  {@const cross=5*part(p,.31,.945)}
  {@const k=Math.min(4,Math.floor(cross))}
  {@const f=cross-k}
  {@render board()}
  <g transform="translate(161 120)">
    <defs>
      <g id="{id}-link">
        <path d="M-85 -10Q-84 -18 -76 -17Q-1 -5 76 -19Q86 -21 88 -10Q92 3 82 12Q8 30 -78 17Q-90 16 -89 2Q-89 -5 -85 -10Z" fill="#ac4636" stroke="#753b2d" stroke-width="2"/>
        <path d="M-71 -12Q-44 -8 -29 -9M-14 -7Q7 -5 25 -9M42 -10l22 -4M-62 13q17 4 32 3" fill="none" stroke="#de8056" stroke-width="2.6"/>
        <ellipse cx="-81" cy="0" rx="7" ry="15.5" transform="rotate(7 -81 0)" fill="#c56549" stroke="#863b31" stroke-width="1.6"/>
        <path d="m-82 -9 2 2m-5 5 1.8 1.2m2 6 2 -1m-.5 -7 1.2 -.5" stroke="#f3caa2" stroke-width="2.4"/>
      </g>
      {#each [-1,1] as h (h)}
        <clipPath id="{id}-half{h}"><path d="M-92 -.56Q0 12.56 92 -.56V{h*44}H-92Z"/></clipPath>
        <g id="{id}-side{h}" clip-path="url(#{id}-half{h})"><use href="#{id}-link"/>
          <path d="M-88 0Q0 12 88 0" fill="none" stroke="#ec9b75" stroke-width="4" opacity={split}/>
        </g>
      {/each}
      {#each slots as left,j (left)}<clipPath id="{id}-chunk{j}"><rect x={left} y="-42" width={edges[j+1]-left} height="84"/></clipPath>{/each}
    </defs>
    {#if split===0}<use href="#{id}-link"/>{:else}
    {#each [-1,1] as h (h)}
      {@const hit=h<0?.46:.70}
      {@const done=Math.min(5,Math.floor(cross+1-hit))}
      <g transform="translate(0 {h*5.5*split})">
        {#if done<5}
          <clipPath id="{id}-uncut{h}"><rect x={edges[done]} y="-42" width={91-edges[done]} height="84"/></clipPath>
          <use href="#{id}-side{h}" clip-path="url(#{id}-uncut{h})"/>
        {/if}
        {#each slots as left,j (left)}
          {#if j<done || done===5}
          {@const right=edges[j+1]}
          {@const loose=ease(cross-Math.min(j,4),hit,hit+.17)}
          {@const away=j===5?5:-5.2*(5-j)}
          <g transform="translate({away*loose} {h*(2+j%2)*loose})">
            <use href="#{id}-side{h}" clip-path="url(#{id}-chunk{j})"/>
            {#if j<5 && loose>0}
              <g transform="translate({right} {bend(right)}) scale({loose} {h})" stroke-width="1.1">
                <path d="M0 0L-5 1Q-6 10 .2 15Q4 14 4 8Q3 3 0 0Z" fill="#d77b58" stroke="#8d4636"/>
                <path d="m-2 4 1 1m1 4 1 -.7" stroke="#fad3ac" stroke-width="1.8"/>
              </g>
            {/if}
          </g>
          {/if}
        {/each}
      </g>
    {/each}
    {/if}
    {#if p<.30}
      {@const run=part(length,.07,.70)}
      {@const x=mix(-91,91,run)}
      <g opacity={1-ease(p,.272,.30)}><ChefKnife transform="translate({x} {bend(x)-23*(1-ease(length,0,.07))-32*ease(length,.72,1)}) rotate(135) scale(.59) translate(48 22)"/></g>
    {:else if p<.99}
      {@const x=mix(edges[k+1],edges[Math.min(k+2,5)],ease(f,.81,1))}
      {@const y=-38+66*(part(f,.075,.70)-ease(f,.72,.90))}
      <g opacity={ease(p,.30,.32)-ease(p,.946,.99)}><ChefKnife transform="translate({x} {y}) rotate(-100) scale(.75) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#if step===1}
  {#if p<.48}
    {@render board()}
    {#each cloves as x (x)}<g transform="translate({x} 130)">{@render whole('garlic')}</g>{/each}
  {:else}
    <Garlic step={7} progress={part(p,.48,.98)}/>
  {/if}
  {#each tomatoXs as x,i (x)}
    <g transform="translate({x} 94) scale(.74)"><TomatoDice kind="tomato" progress={part(p,.01+i*.23,.24+i*.23)} knife={p>=i*.23 && p<.24+i*.23}/></g>
  {/each}
{:else if step===2}
  {@render board()}
  {#each bulbs as b,i (b)}
    <g transform="translate({b[0]} {b[1]}) scale(.69)"><Slices progress={part(p,.015+i*.19,.205+i*.19)} whole={bulb} section={slice} count={4} knife={p>=.015+i*.19 && p<.205+i*.19}/></g>
  {/each}
{:else if step===3}{@render chorizo()}{/if}
