<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { eggBowl, oil, eggSheet, curd, crumbs, eggSites, foldedX, world, slide } from './ChineseTomatoEggStirFryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const strips=[[-27,-7],[-7,7],[7,27]];
  const work=$derived(part(p,.06,.925)*3);
  const pass=$derived(Math.min(2,Math.floor(work)));
  const f=$derived(work-pass);
</script>

{#if step===3}
  {@const t=part(p,.035,.966)}
  <g transform="translate(155 122) scale(1.34 1.17)">{@render eggBowl(ease(t,.15,.83),1,t)}</g>
  {@render beat(154,121,t)}
{:else if step===4}
  {@const heat=ease(p,.708,.86)}
  {@const tilt=ease(p,.285,.405)-ease(p,.625,.719)}
  {@const enter=ease(p,.24,.31)}
  {@const exit=ease(p,.68,.77)}
  {@const head=part(p,.393,.448)}
  {@const tail=part(p,.595,.65)}
  {@const amount=ease(p,.446,.654)}
  {@const set=ease(p,.78,.978)}
  {@render burner(.66*heat)}<Skillet/>
  {@render oil(ease(p,.052,.186))}
  {#if amount>0}<g transform="translate({mix(149,146,amount)} 120) scale({Math.sqrt(amount)})">{@render eggSheet(set)}</g>{/if}
  {#if head>tail}<path d="M139 57 Q146 73 148 120" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#edbf53" stroke-width={5.8+3.1*Math.sin(Math.PI*amount)}/>{/if}
  {#if enter>0 && exit<1}
    <g transform="translate({139-48*(1-enter)-45*exit} {57-35*(1-enter)-33*exit}) rotate({48*tilt}) scale(.65) translate(-71 0)" opacity={enter*(1-exit)}>
      {@render eggBowl(1,1-ease(p,.393,.603))}
    </g>
  {/if}
  {@render oilBottle(p)}
{:else if step===5}
  {@const push=ease(f,.16,.71)}
  {@const back=ease(f,.73,1)}
  {@const x=mix(mix(-88,78,push),pass===2?81:-88,back)}
  {@const down=ease(f,.012,.16)-ease(f,.72,.83)}
  {@render burner(.65)}<Skillet/>
  <g transform="translate(146 120)">
    {#each strips as [top,bottom],row (top)}
      {@const front=work<row?-89:work>row+1?89:mix(-89,89,ease(work-row,.16,.71))}
      {#if front<86}<clipPath id="{id}-liquid{row}"><rect x={front} y={top} width={90-front} height={bottom-top+.04}/></clipPath><g clip-path="url(#{id}-liquid{row})">{@render eggSheet(1)}</g>{/if}
      {#each eggSites as e (e.i)}
        {#if e.y>=top && e.y<bottom}
          {@const fold=ease(front,e.x-17,e.x+13)}
          {#if fold>0}<g transform="translate({mix(e.x-7,foldedX(e.x),fold)} {e.y-2.4*Math.sin(fold*Math.PI)}) rotate({e.angle*fold}) scale({.34+.66*fold} {.32+.68*fold})" opacity={Math.min(1,fold*3)}>{@render curd(e.i)}</g>{/if}
        {/if}
      {/each}
    {/each}
  </g>
  {#if p<.967}<g transform="translate({146+x} {120+(pass-1)*13-26*(1-down)}) rotate({-12+9*push}) scale(.71)" opacity={ease(p,.008,.072)*(1-ease(p,.918,.967))}>{@render spatula()}</g>{/if}
  <g opacity={ease(p,.11,.21)}>{@render clock(263,50,'2–5 min',work/3)}</g>
{:else if step===6}
  {@const lift=ease(p,.072,.336)}
  {@const pose={x:146+65*lift,y:120-40*lift,k:1-.31*lift,a:-22*lift}}
  {@const lip=world(pose,-94,4)}
  {@const plateX=mix(-97,104,lift)}
  <g opacity={1-ease(lift,0,.4)}>{@render burner(.65*(1-lift))}</g>
  <g transform="translate({plateX} 148) scale(1 .99)">{@render plate()}</g>
  <g transform="translate({pose.x} {pose.y}) rotate({pose.a}) scale({pose.k})"><g transform="translate(-146 -120)"><Skillet/></g><g opacity={ease(p,.44,.82)}>{@render crumbs()}</g></g>
  {#each eggSites as e (e.i)}
    {@const at=.326+.23*(e.x+69)/133}
    {@const t=part(p,at,at+.328)}
    {@const from=world(pose,foldedX(e.x),e.y)}
    {@const spot=slide(t,from,{x:lip.x+.15*e.y,y:lip.y+.22*e.y},{x:plateX+.83*foldedX(e.x),y:146+.81*e.y})}
    <g transform="translate({spot.x} {spot.y}) rotate({e.angle+pose.a*(1-t)}) scale({mix(pose.k,.86,t)})">{@render curd(e.i)}</g>
  {/each}
{:else if step===7}
  {@const touch=ease(p,.10,.245)}
  {@const sweep=ease(p,.245,.746)}
  {@const lift=ease(p,.756,.95)}
  {@const x=mix(67,221,sweep)}
  {@render burner(0)}<Skillet/>
  <g transform="translate(146 120)">{@render crumbs(x+20-146)}</g>
  {#if lift<1}<g transform="translate({x+28*lift} {119-47*(1-touch)-51*lift+2*Math.sin(sweep*7)}) rotate({-13+16*sweep}) scale(.50 .77)" opacity={1-lift}>
    {@render towel(0)}
    {#each [[-14,4],[5,7],[21,3]] as [dx,dy],i (dx)}<path d="M{dx} {dy} q3 -4 7 -1 l-1 3 -5 1Z" fill="#d5b875" stroke="none" opacity={ease(p,.34+.103*i,.41+.103*i)}/>{/each}
  </g>{/if}
{/if}
