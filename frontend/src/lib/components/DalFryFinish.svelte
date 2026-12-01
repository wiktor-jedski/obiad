<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { bay, bubbles, stream } from './OssobucoFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { dal, dalColor, finishedSeasoning, naan } from './DalFryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const pollen=[0,1,2,3,4,5,6,7,8,9,10,11];
</script>

{#snippet leaves(amount:number,turn=0)}
  {#each [-1,1] as side (side)}
    {@const dx=side*20*Math.cos(turn)-side*12*Math.sin(turn)}
    {@const dy=side*5*Math.cos(turn)+side*7*Math.sin(turn)}
    <g transform="translate({dx} {dy}) rotate({side*20+20*Math.sin(turn)}) scale(.59)" opacity={amount}>{@render bay()}</g>
  {/each}
{/snippet}
{#snippet potAt(x:number,y:number,scale:number,mixed:number,turn:number,bayAmount:number)}
  <g transform="translate({x} {y}) scale({scale})">
    <g transform="translate(-160 -112)"><SoupVessel fill={dalColor(mixed)}/></g>
    {@render dal(mixed,turn)}{@render leaves(bayAmount,turn)}
  </g>
{/snippet}

{#snippet combine()}
  {@const t=part(p,.035,.52)}
  {@const tilt=ease(t,.04,.3)-ease(t,.84,1)}
  {@const remain=1-part(t,.28,.8)}
  {@const pour=1-remain}
  {@const withdraw=ease(p,.50,.61)}
  {@const stir=part(p,.52,.96)}
  {@const rotation=2*Math.PI*2*ease(stir,.09,.91)}
  {@const uniform=ease(stir,.13,.88)}
  {@const reach=ease(stir,0,.09)-ease(stir,.91,1)}
  {@render burner(160,172,.72)}
  {@render potAt(160,105,1.22,uniform,rotation,0)}
  {#if pour>0 && uniform<1}
    <g transform="translate({141+15*uniform} 105) scale({.37*Math.sqrt(pour)*(1+1.24*uniform)} {.31*Math.sqrt(pour)*(1+.25*uniform)})" opacity={1-uniform}>
      {@render finishedSeasoning()}
    </g>
    {#if uniform>0}
      <g transform="translate(160 105) scale(1 .26) rotate({rotation*180/Math.PI})" opacity={Math.sin(Math.PI*uniform)} fill="none">
        <path d="M-48 -3C-53 21 -12 32 19 23S50 -3 34 -15C21 -25 -3 -20 -10 -12C-18 -3 -5 5 6 2" stroke="#b55631" stroke-width="6"/>
        <path d="M-42 -9Q-53 6 -29 14" stroke="#f6cc66" stroke-width="4"/>
      </g>
    {/if}
  {/if}
  {#if uniform>0}<g transform="translate(160 105) scale(1.22)">{@render leaves(uniform,rotation)}</g>{/if}
  {#if withdraw<1}
    <g transform="translate({26*withdraw} {-8*withdraw})" opacity={1-withdraw}>
      {@render stream(138,74,141,105,'#b65532',5.5,ease(t,.27,.34)-ease(t,.73,.83))}
      <g transform="translate(138 74) rotate({-24*tilt}) scale(.47) translate(-44 -118)">
        <Skillet metalHandle/>
        {#if remain>0}
          <g transform="translate({mix(146,44+35*remain,tilt)} 119) scale({mix(90,35,tilt)*remain/91} {mix(26,13,tilt)*remain/26})">{@render finishedSeasoning()}</g>
        {/if}
      </g>
      {#each pollen as i (i)}
        {@const drop=part(t,.29+i*.034,.395+i*.034)}
        {#if drop>0 && drop<1}
          <g transform="translate({mix(138,141,drop)} {mix(74,105,drop*drop)}) rotate({i*31+52*drop})" stroke="none">
            {#if i===2 || i===9}<g transform="scale(.34)">{@render bay()}</g>
            {:else}<ellipse rx="1.7" ry="1.1" fill={i%3?'#d97d43':'#779043'}/>{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/if}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={160+43*Math.cos(rotation)} y={105+9*Math.sin(rotation)-34*(1-reach)} angle={23+15*Math.cos(rotation)}/></g>{/if}
  <g transform="translate(121 90)">{@render steam(p,.53)}</g>
{/snippet}

{#snippet simmer()}
  {@const heat=.72+.08*Math.sin(p*29)}
  {@render burner(160,172,heat)}
  {@render potAt(160,105,1.22,1,.04*Math.sin(p*Math.PI*6),1)}
  {@render bubbles(p,160,105,63,12,.84)}
  <g transform="translate(151 86) scale(1.2)">{@render steam(p,.84)}</g>
  {@render clock(254,61,'1 min',part(p,.06,.94))}
{/snippet}

{#snippet serve()}
  {@const set=ease(p,0,.17)}
  {@const present=ease(p,.78,.97)}
  {@const dishes=ease(p,.12,.19)}
  {@const potX=mix(160,75,set)}
  {@const potY=mix(105,100,set)}
  {@const potScale=mix(1.22,.73,set)}
  {@const bx=185-67*present}
  {@const by=145-10*present}
  {@const bs=.74+.37*present}
  {@const nx=259-26*present}
  {@const ny=110+11*present}
  {@const ns=.78+.22*present}
  {@const first=part(p,.17,.46)}
  {@const second=part(p,.46,.76)}
  {@const fill=.52*ease(first,.64,.82)+.48*ease(second,.64,.82)}
  <g transform="translate({nx} {ny}) scale({ns})" opacity={dishes}>
    <g transform="scale(1 1.28)">{@render plate()}</g>
    <g transform="translate(-6 -4) rotate(-13) scale(.99 .82)">{@render naan()}</g>
    <g transform="translate(5 3) rotate(8) scale(.91 .77)">{@render naan()}</g>
  </g>
  {#if present<1}
    <g opacity={1-present}>
      {@render potAt(potX,potY,potScale,1,0,1)}
      <g transform="translate({potX} {potY-12}) scale(.70)">{@render steam(p,.56)}</g>
    </g>
  {/if}
  <g transform="translate({bx} {by}) scale({bs})" opacity={dishes}>
    {@render bowl()}
    {#if fill>0}
      <g transform="translate({-5*(1-fill)} {2*(1-fill)}) scale({1.02*Math.sqrt(fill)} {.90*Math.sqrt(fill)})">{@render dal(1)}</g>
    {/if}
  </g>
  {#each [first,second] as t,i (i)}
    {#if t>0 && t<1}
      {@const dip=ease(t,0,.16)}
      {@const carry=ease(t,.21,.63)}
      {@const tip=ease(t,.60,.77)-ease(t,.83,.94)}
      {@const gone=ease(t,.84,1)}
      {@const cx=mix(potX+i*7,bx-6,carry)+15*gone}
      {@const cy=mix(potY,by-39,carry)-32*(1-dip)-31*Math.sin(carry*Math.PI)-32*gone}
      {@const angle=tip*57}
      {@const full=ease(t,.145,.22)-ease(t,.65,.82)}
      {@const flow=ease(t,.63,.695)-ease(t,.77,.84)}
      {@render stream(cx+11*Math.cos(angle*Math.PI/180),cy+11*Math.sin(angle*Math.PI/180),bx+4,by-1,dalColor(1),5.6,flow)}
      <g transform="translate({cx} {cy}) rotate({angle}) scale(.95) translate(11 1)" opacity={ease(t,0,.08)*(1-gone)}>
        <KitchenLadle {full} liquid={dalColor(1)}/>
        {#if full>.55}<path d="m-15 -.7 2 -.3m5 .4 1.5 .2" stroke="#ad652e" stroke-width="1.1" fill="none"/>{/if}
      </g>
    {/if}
  {/each}
  {#if fill>0}<g transform="translate({bx} {by-11})">{@render steam(p,.47*fill)}</g>{/if}
{/snippet}

{#if step===12}{@render combine()}
{:else if step===13}{@render simmer()}
{:else if step===14}{@render serve()}{/if}
