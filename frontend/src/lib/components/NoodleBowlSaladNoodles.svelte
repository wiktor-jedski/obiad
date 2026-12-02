<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { tap, drips, liquid } from './KoshariFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { noodles, peas, base, bite, saladBowl, tossedFood, tossingTool } from './NoodleBowlSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet waterSurface(level:number)}
  <ellipse rx={91*Math.sqrt(level)} ry={14.9*Math.sqrt(level)} fill="#94c4d2" opacity={.32*level} stroke="none"/>
  <path d="M-74 -3q12 -4 23 -4m84 17q16 -1 23 -3" fill="none" stroke="#e9f4e3" stroke-width="1.7" opacity={level}/>
{/snippet}

{#if step===2 || step===3}
  {@const addingPeas=step===3}
  {@const transfer=part(p,.035,addingPeas?.49:.43)}
  {@const pour=addingPeas?1:part(p,.45,.95)}
  {@const fill=ease(pour,.24,.79)}
  {@const wait=addingPeas?part(p,.48,.95):0}
  {@const soft=.12+.88*ease(wait)}
  {@const lip=134}
  {@const rim=42}
  <g transform="translate(161 129)">{@render saladBowl()}{@render liquid(0,0,92,15,fill)}</g>
  {#if transfer<1}<g transform={tipPose(transfer,lip,65,rim,67)}>{@render plate()}</g>{/if}
  {#each noodles as b (b.key)}
    {@const move=addingPeas?1:transfer}
    {@const landed=ease(move,.24+.36*b.order,.43+.36*b.order)}
    {@const x=161+b.x*.98}
    {@const y=129+mix(b.y*.94-2,(b.y+3)*.65-1,fill)}
    <g transform="{feedPose(move,lip,65,rim,b.x/80,b.y/18,b.order,x,y)} rotate({mix(-7+b.i*1.3,mix(-7+b.i*1.3,b.a,wait),landed)}) scale({mix(.65,.97,landed)} {mix(.53,.87-.3*fill,landed)})">{@render bite(id,b,soft)}</g>
  {/each}
  {#if addingPeas}
    {#each peas as b (b.key)}
      {@const landed=ease(transfer,.24+.36*b.order,.43+.36*b.order)}
      <g transform="{feedPose(transfer,lip,65,rim,b.x/79,b.y/19,b.order,161+.98*b.x,129+(b.y+3)*.65-1)} rotate({mix(b.a*.53,b.a,landed)}) scale({mix(.67,.97,landed)} {mix(.65,.68,landed)})">{@render bite(id,b)}</g>
    {/each}
  {/if}
  <g transform="translate(161 129)">{@render waterSurface(fill)}</g>
  {#if !addingPeas && pour>0 && pour<1}
    {@const tilt=ease(pour,.05,.22)-ease(pour,.8,.98)}
    {@const arrive=ease(pour,0,.12)}
    {@const leave=ease(pour,.83,1)}
    {@const x=200+74*(1-arrive+leave)}
    {@const y=73-21*(1-arrive+leave)}
    {@render stream(x,y,185,129,'#add9dd',5.9,ease(pour,.20,.27)-ease(pour,.73,.81))}
    <g transform="translate({x} {y}) rotate({-46*tilt}) scale(.64) translate(66 42)" opacity={arrive-leave}>{@render kettle(.86-.71*fill,1,p,id+'-kettle',tilt)}</g>
  {/if}
  <g opacity={fill*(1-.46*wait)}>{@render steam(170,105,p)}</g>
  {#if addingPeas && transfer>.9}<g opacity={ease(transfer,.90,1)}>{@render timer('4 min',wait)}</g>{/if}
{:else if step===4 || step===5}
  {@const rinsing=step===4}
  {@const move=part(p,.025,rinsing?.50:.39)}
  {@const rinse=rinsing?ease(p,.49,.59)-ease(p,.78,.85):0}
  {@const shake=rinsing?3.5*Math.sin(6*Math.PI*part(p,.83,.975))*(ease(p,.81,.87)-ease(p,.95,.98)):0}
  {@const x=rinsing?171+shake:161}
  {@const y=rinsing?112:129}
  {@const rim=rinsing?54:51}
  {@const toss=rinsing?0:part(p,.65,.975)}
  {#if rinsing}{@render basin()}{@render tap(181,29,71,rinse)}{/if}
  <g transform="translate({x} {y})">
    {#if rinsing}<g transform="scale(1.2 .89)">{@render colander()}</g>{:else}{@render saladBowl()}{/if}
  </g>
  {#if move<1}
    <g transform={tipPose(move,137,65,rim,rinsing?71:60)}>
      {#if rinsing}{@render bowl()}{@render liquid(0,0,64,14,1-ease(move,.19,.61))}{:else}{@render colander()}{/if}
    </g>
  {/if}
  {#if rinsing}
    {@render stream(137,65,161,110,'#a1cdd4',6.3,ease(move,.16,.23)-ease(move,.62,.74))}
    {@render drips(x,150,p,ease(move,.24,.46)-ease(p,.86,.98))}
  {/if}
  {#if toss===0}
    {#each base as b (b.key)}
      {@const landed=ease(move,.24+.36*b.order,.43+.36*b.order)}
      {@const dx=x+b.x*(rinsing?.73:1)}
      {@const dy=y+b.y*(rinsing?.57:1)}
      <g transform="{feedPose(move,137,65,rim,b.x/86,b.y/20,b.order,dx,dy)} rotate({b.a+19*(1-landed)*ease(move,.05,.23)}) scale({mix(.56,rinsing?.75:1,landed)} {mix(.49,rinsing?.69:1,landed)})">{@render bite(id,b)}</g>
    {/each}
  {:else}
    <g transform="translate({x} {y})">{@render tossedFood(id,base,toss,false)}{@render tossingTool(toss)}</g>
  {/if}
  {#if rinsing && move<.64}
    <g transform={tipPose(move,137,65,rim,71)} opacity={1-ease(move,.19,.64)}><ellipse rx="63" ry="13" fill="#9cc7d3" opacity=".38" stroke="none"/></g>
  {/if}
  {#if rinse>0}<path d="M178 108l-4 -5m9 6 3 -5m-6 2 1 -5" stroke="#e4f6ed" fill="none" stroke-width="2" opacity={rinse}/>{/if}
  {#if !rinsing}
    {@const oil=2*part(p,.40,.65)}
    {#if oil>0 && oil<2}
      {@const at=oil<1?147:176}
      <g transform="translate({at} 125) scale(.81 .95) translate({-at} -125)">{@render spoonPour(oil%1,at,125,'#deb253',false)}</g>
    {/if}
    <g transform="translate({x} {y})" stroke="#f3d87a" stroke-width="2.5" fill="none">
      <path d="M-23 -4q6 -3 13 -.2t7 .5" opacity={.82*ease(oil,.34,.77)*(1-ease(toss,0,.5))}/>
      <path d="M9 -5q6 -2 12 .5t8 .7" opacity={.82*ease(oil,1.34,1.77)*(1-ease(toss,.45,.94))}/>
    </g>
  {/if}
{/if}
