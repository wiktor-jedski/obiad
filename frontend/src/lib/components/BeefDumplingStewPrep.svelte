<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import MinceGarlic from './MeatballsInTomatoSauceWithMozzarellaAlliums.svelte';
  import ChopParsley from './ShopskaSalad.svelte';
  import { board, spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole } from './BrunLapskausNorwegianBeefVegetableStewFood.svelte';
  import { leek } from './FishInGreekStyleFood.svelte';
  import { celeryFace } from './TangyCabbageSlawSlice.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const roots=[{kind:'celery',y:104},{kind:'carrot',y:132}] as const;
  const leekRows=[99,139];
  const edges=[-2,33,65,99,144];
  const swedeEdges=[-46,-13,15,47];
  const parsleyCuts=[-32,-23,-13,-4,6,16,27,37];
</script>

{#snippet stalk(kind:'celery'|'carrot'|'leek')}
  {#if kind==='carrot'}{@render whole('carrot',false)}
  {:else if kind==='leek'}<g transform="translate(73 0) scale(1.48 1.33)">{@render leek(.24)}</g>
  {:else}<path d="M0 -5Q15 -4 40 -5Q86 -3 124 -8L139 -10Q144 -6 138 5Q126 8 114 4Q68 3 28 8L1 8Q-3 3 0 -5Z" fill="#b2ca81" stroke="#728d51"/><path d="M4 -2Q53 0 124 -5M5 4Q54 6 127 -.6" fill="none" stroke="#e1e9b3" stroke-width="2"/>{/if}
{/snippet}

{#snippet crosscut(kind:'celery'|'carrot'|'leek',row:number,run:number,hit:number)}
  <defs><g id="{id}-stalk{row}">{@render stalk(kind)}</g></defs>
  {#each edges.slice(1) as right,c (right)}
    {@const free=ease(run,Math.min(c,2)+hit,Math.min(c,2)+hit+.23)}
    <clipPath id="{id}-slice{row}-{c}"><rect x={edges[c]} y="-29" width={right-edges[c]} height="58"/></clipPath>
    <g transform="translate({(c-2.1)*9*free} {(c%2?1:-1)*2*free}) rotate({(c%2?3:-3)*free} {(right+edges[c])/2} 0)">
      <use href="#{id}-stalk{row}" clip-path="url(#{id}-slice{row}-{c})"/>
      {#if free>0 && c<3}
        <g transform="translate({right} 0)" opacity={free}>
          {#if kind==='celery'}<g transform="rotate(-87) scale(1.4 .68)">{@render celeryFace()}</g>
          {:else if kind==='carrot'}<ellipse rx="3" ry={3.5+3*c} fill="#ffb967" stroke="#b97a3b" stroke-width="1.3"/><ellipse rx="1.4" ry={1.8+c} fill="#e79142" stroke="none"/>
          {:else}<ellipse cy="-1.6" rx="3.8" ry="10" fill="#e2e8bc" stroke="#96ac7c" stroke-width="1.1"/><ellipse cy="-1.6" rx="2.1" ry="6.4" fill="none" stroke="#acbf91" stroke-width="1"/>{/if}
        </g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet cutBlade(run:number,x:number,top:number,bottom:number,s:number)}
  {@const n=Math.min(2,Math.floor(run))}
  {@const f=run-n}
  <ChefKnife transform="translate({x+s*mix(edges[n+1],edges[Math.min(3,n+2)],ease(f,.81,1))} {top+(bottom-top)*(part(f,.07,.63)-ease(f,.69,.88))}) rotate(-104) scale(.49) translate(48 22)"/>
{/snippet}

{#snippet swede(t:number)}
  {@const parting=ease(t,.08,.28)}
  {@const run=2*part(t,.32,.94)}
  <defs><g id="{id}-root">{@render whole('swede',true)}</g></defs>
  {#each [-1,1] as side,r (side)}
    {@const split=4*side*ease(t,.28,.32)}
    {@const hit=r?.59:.34}
    {#each swedeEdges.slice(1) as right,c (right)}
      {@const free=ease(run,Math.min(c,1)+hit,Math.min(c,1)+hit+.22)}
      <clipPath id="{id}-sw{r}-{c}"><rect x={swedeEdges[c]} y={r?0:-42} width={right-swedeEdges[c]} height="42"/></clipPath>
      <g transform="translate({(c-1)*11*free} {split+side*2*free})">
        <use href="#{id}-root" clip-path="url(#{id}-sw{r}-{c})"/>
        {#if parting>0}<path d="M{Math.max(-41,swedeEdges[c])} 0H{Math.max(Math.max(-41,swedeEdges[c]),Math.min(42,right,mix(-45,46,parting)))}" stroke="#f6d88e" stroke-width="2.7"/>{/if}
        {#if c<2 && free>0}<path d="M{right-3} 0v{r?25:-26}l4 4v{r?-24:24}Z" opacity={free} fill="#f6d995" stroke="#b18e5c" stroke-width=".8"/>{/if}
      </g>
    {/each}
  {/each}
  {#if t>0 && t<.31}<ChefKnife transform="translate({mix(-45,46,parting)} {-14*(1-ease(t,0,.08)+ease(t,.29,.31))}) scale(-.55 .55) translate(48 22)"/>
  {:else if t>=.31 && t<.98}
    {@const n=Math.min(1,Math.floor(run))}
    {@const f=run-n}
    <ChefKnife transform="translate({mix(swedeEdges[n+1],swedeEdges[Math.min(2,n+2)],ease(f,.82,1))} {-47+94*(part(f,.07,.70)-ease(f,.74,.91))}) rotate(-104) scale(.59) translate(48 22)"/>
  {/if}
{/snippet}

{#if step===2}
  <g transform="translate(7 5) scale(.93)"><OnionPrep action="peel" progress={p}/></g>
{:else if step===5}
  <MinceGarlic step={7} progress={p}/>
{:else if step===3}
  {@const run=3*part(p,.025,.51)}
  {@render board()}
  {#each roots as v,i (v.kind)}
    <g transform="translate(53 {v.y}) scale(.83 .92)">{@render crosscut(v.kind,i,run,.07+.56*(v.y+3-83)/64)}</g>
  {/each}
  <g transform="translate(229 126) scale(.78)">{@render swede(part(p,.515,.965))}</g>
  {#if p<.515}{@render cutBlade(run,53,83,147,.83)}{/if}
{:else if step===4}
  {@const run=3*part(p,.035,.94)}
  {@render board()}
  {#each leekRows as y,i (y)}<g transform="translate(81 {y}) scale(1.17 1.09)">{@render crosscut('leek',i,run,.07+.56*(y+4-72)/86)}</g>{/each}
  {#if p<.98}<g opacity={1-ease(p,.94,.98)}>{@render cutBlade(run,81,72,158,1.17)}</g>{/if}
{:else if step===6}
  {@const collect=ease(p,.66,.79)}
  {@const carry=ease(p,.79,.91)}
  {@const empty=ease(p,.91,.975)}
  <g transform="translate(267 67) scale(.51)">{@render bowl()}</g>
  <!-- Keep the chopping scene's clip path ID stable when the loop rewinds. -->
  <g display={p<.65?undefined:'none'}><ChopParsley step={7} progress={part(p,0,.65)}/></g>
  {#if p>=.65}
    {@render board()}
    {@const sx=mix(256,210,collect)+55*carry}
    {@const sy=127-70*carry}
    {#if empty<1}<g transform="translate({sx} {sy}) rotate({-28*empty}) scale(.74)" opacity={ease(p,.65,.68)*(1-empty)}>{@render spoon()}</g>{/if}
    {#each parsleyCuts as v,i (v)}
      {#each [-1,0,1] as b (b)}
        {@const x=164+1.8*(v-7+b*2)}
        {@const y=123+1.8*(b*6+Math.sin(i)*2)}
        {@const lift=i>=6?ease(collect,(7-i)*.30,.64+(7-i)*.30):0}
        <g transform="translate({mix(x,sx+(i-6.5)*7+b*2,lift)} {mix(y,sy-2+b*1.6+10*empty,lift)}) rotate({(i+b)*34}) scale(.99)">{@render garnish(1)}</g>
      {/each}
    {/each}
  {/if}
{/if}
