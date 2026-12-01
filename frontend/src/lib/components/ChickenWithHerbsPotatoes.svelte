<svelte:options namespace="svg" />

<script lang="ts">
  import VegetablePrep from './BakedChickenDrumsticksWithPotatoesVegetables.svelte';
  import Press from './PaprikaCreamPorkStewPrep.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { potatoBowl, pieces, potatoPiece } from './ChickenWithHerbsFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const grains=sites(18);
  const doses=[{kind:'oil',start:0,end:.096},{kind:'oil',start:.096,end:.192},{kind:'oil',start:.192,end:.288},
    {kind:'lemon',start:.288,end:.399},{kind:'lemon',start:.399,end:.51},
    {kind:'paprika',start:.51,end:.61},{kind:'salt',start:.61,end:.71}];
  function boardCenter(i:number) {
    const c=pieces[i], angle=c.side*(5+c.row*7)*Math.PI/180;
    return [c.sx+c.s*(10*c.side+17*c.side*Math.cos(angle)-10*c.row*Math.sin(angle)),
      118+c.s*(6*c.row+17*c.side*Math.sin(angle)+10*c.row*Math.cos(angle))];
  }
  const centers=pieces.map((_,i)=>boardCenter(i));
</script>

{#snippet bowlful(coat=0,toss=0)}
  {@const pulse=Math.sin(toss*4*Math.PI)*Math.sin(toss*Math.PI)}
  <g transform="translate({5*pulse} {-5*Math.abs(pulse)}) rotate({7*pulse} 160 123)">
    {@render potatoBowl()}
    {#each pieces as c,i (c)}
      {@const fly=Math.max(0,Math.sin(4*Math.PI*toss-(i%3)*.17))*Math.sin(Math.PI*toss)}
      <g transform="translate({c.bx+(i%2?7:-6)*fly} {c.by-21*fly}) rotate({c.a+(i%2?27:-22)*fly}) scale(.83)">{@render potatoPiece(id,i,coat)}</g>
    {/each}
  </g>
{/snippet}

{#if step===11}
  <!-- Split the established peel/rinse/pat scene on its resting board between operations. -->
  <VegetablePrep step={9} progress={.445*p}/>
{:else if step===12}
  <VegetablePrep step={9} progress={.445+.555*p}/>
{:else if step===13}
  <!-- Keep the cutter's instance-scoped SVG references stable across loop resets. -->
  <g display={p<=.49?'inline':'none'}>
    <VegetablePrep step={10} progress={part(p,0,.49)}/>
  </g>
  {#if p>.49}
    {@const setup=ease(p,.49,.66)}
    {@const leave=ease(p,.91,.995)}
    {@const boardX=160-78*setup-234*leave}
    {@const boardY=118-38*setup}
    {@const size=1-.39*setup}
    {@const bowlX=387-182*setup-45*leave}
    {@const bowlY=128-5*leave}
    {@const bowlSize=.77+.23*leave}
    <g transform="translate({boardX} {boardY}) scale({size}) translate(-160 -118)">{@render board()}</g>
    <g transform="translate({bowlX} {bowlY}) scale({bowlSize}) translate(-160 -123)">{@render potatoBowl()}</g>
    {#each pieces as c,i (c)}
      {@const drop=ease(p,.61+i*.035,.75+i*.035)}
      {@const x=boardX+(centers[i][0]-160)*size}
      {@const y=boardY+(centers[i][1]-118)*size}
      <g transform="translate({mix(x,bowlX+(c.bx-160)*bowlSize,drop)} {mix(y,bowlY+(c.by-123)*bowlSize,drop*drop)-22*Math.sin(Math.PI*drop)}) rotate({mix(c.side*(5+c.row*7),c.a,drop)}) scale({mix(c.s*size,.83*bowlSize,drop)})">{@render potatoPiece(id,i)}</g>
    {/each}
  {/if}
{:else if step===14}
  {@render bowlful()}
  <!-- Keep the existing two-clove press, retaining its extrusion but replacing the receiving bowl. -->
  <clipPath id="{id}-press"><rect x="28" y="0" width="256" height="123"/></clipPath>
  <g transform="translate(13 -3)"><g clip-path="url(#{id}-press)"><Press step={8} progress={p}/></g></g>
  {#each [0,1] as i (i)}
    {@const drop=ease(2*p-i,.55,.72)}
    {#if drop>0}<g transform="translate({151+13*i} {118+3*i}) scale({.73*drop})">{@render garlicMash()}</g>{/if}
  {/each}
{:else if step===15}
  {@const toss=part(p,.71,.97)}
  {@const coated=ease(toss,.07,.87)}
  {@render bowlful(coated,toss)}
  <g opacity={1-coated}>
    {#each [0,1] as i (i)}<g transform="translate({151+13*i} {118+3*i}) scale(.73)">{@render garlicMash()}</g>{/each}
  </g>
  {#each doses as d,i (d)}
    {@const f=part(p,d.start,d.end)}
    {@const liquid=i<5}
    {@const pour=ease(f,.50,.82)}
    {@const x=144+(i%3)*14}
    {@const y=83+10*pour}
    {@const color=d.kind==='oil'?'#d8ad4c':d.kind==='lemon'?'#f0d978':d.kind==='paprika'?'#bd4d2e':'#f9eed1'}
    {#if p>=d.start && p<d.end}
      {#if d.kind==='oil' && f<.53}<g transform="translate({x-159*.79} {82-120*.62}) scale(.79 .62)">{@render oilBottle(.30*part(f,0,.53))}</g>{/if}
      {#if d.kind==='lemon' && f<.54}{@render lemonSqueeze(part(f,0,.54),x,49,81,.60)}{/if}
      <g transform="translate({x} {y}) rotate({-4+59*pour}) scale({liquid?.90:.69})" opacity={1-ease(f,.85,1)}>
        {@render spoon()}
        <ellipse rx={(i===6?7:11)*(liquid?ease(f,.12,.43):1)*(1-pour)} ry={liquid?4:i===6?2:4.5} fill={color} stroke={i===6?'#c2af8d':'none'} stroke-width=".8"/>
      </g>
      {#if liquid && f>.51 && f<.86}
        <path d="M{x-4} {y+3} Q{x-3} 106 {x-5} {mix(y+4,118,ease(f,.51,.64))}" fill="none" stroke={color} stroke-width={3*(ease(f,.51,.60)-ease(f,.76,.86))}/>
      {/if}
    {/if}
    {#if f>0 && coated<1}
      <g opacity={1-coated}>
        {#if liquid}
          {#if pour>0}<path d="M{x-16} 117 Q{x-10} 112 {x+2} 114 Q{x+11} 114 {x+13} 118 Q{x} 116 {x-11} 120Z" fill={color} stroke="none" opacity={.69*pour}/>{/if}
        {:else}
          {#each grains as g (g.i)}
            {@const fall=part(f,.50+g.i*.01,.75+g.i*.008)}
            {#if fall>0}<ellipse cx={x-4+g.x*(4+9*fall)} cy={mix(91,117+g.y*3,fall*fall)} rx={i===6?1:1.55} ry="1.05" fill={color} stroke={i===6?'#c1b292':'none'} stroke-width=".5"/>{/if}
          {/each}
        {/if}
      </g>
    {/if}
  {/each}
{/if}
