<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { prepared, bites, strand, veg, vegetable, rice, riceCluster, assembled, oven, teriyaki } from './TeriyakiChickenCasseroleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const servings=[[91,134],[228,109]], kernels=sites(18), poultry=sites(8), greens=sites(6);
  const sauceY=(f:number)=>5.5*Math.sin(f*2.6*Math.PI);
  const curve=Array.from({length:35},(_,i)=>`${i?'L':'M'}${-33+66*i/34} ${sauceY(i/34)}`).join(' ');
</script>

{#snippet cup(x:number,y:number,tilt:number,amount:number,scale:number)}
  <g transform="translate({x} {y}) rotate({-64*tilt}) scale({scale}) translate(27 25)">{@render measuringCup(amount,teriyaki)}</g>
{/snippet}
{#snippet drizzle(f:number)}
  {#if f>0}<path d={curve} pathLength="1" stroke-dasharray="{f} 2" stroke="#7c4328" stroke-width="3.9" fill="none"/><path d={curve} pathLength="1" stroke-dasharray="{f} 2" transform="translate(0 -.65)" stroke="#c58b57" stroke-width="1" fill="none"/>{/if}
{/snippet}
{#snippet serving(i:number,f:number)}
  <g transform="translate({servings[i][0]} {servings[i][1]})">
    <g transform="scale(1.09 1.28)">{@render plate()}</g>
    <path d="M-48 2q-3 -5 5 -9q7 -7 17 -7q12 -10 23 -6q13 -6 21 1q14 -2 20 7q13 4 10 13q-4 8 -22 9q-14 5 -25 2q-13 3 -23 -1q-17 1 -26 -9Z" fill="#b38556" stroke="#977047"/>
    {#each kernels as s (s.i)}<g transform="translate({39*s.x} {12*s.y-3}) rotate({s.angle+i*8})">{@render riceCluster(s.i,1,1)}</g>{/each}
    {#each poultry as s (s.i)}<g transform="translate({44*s.x} {14*s.y-4}) rotate({s.angle+i*15}) scale(.67)">{@render strand(1)}</g>{/each}
    {#each greens as s (s.i)}<g transform="translate({(i?1:-1)*36*s.x} {13*s.y-4}) rotate({s.angle*.5}) scale(.85)">{@render vegetable(s.i,1,1)}</g>{/each}
    <g transform="translate(0 -5)">{@render drizzle(f)}</g>
  </g>
{/snippet}

{#if step===13}
  {@const v=part(p,.035,.465)}
  {@const r=part(p,.50,.96)}
  {@const showRice=ease(p,.455,.51)}
  {@render prepared(id,1,1,1)}
  {#each bites as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.angle}) scale(.78)">{@render strand(0)}</g>{/each}
  {#if v<1}<g transform={tipPose(Math.min(v,.81),115,68,43,61)} opacity={1-ease(v,.80,.99)}>{@render sieve()}</g>{/if}
  {#if showRice>0 && r<1}<g transform={tipPose(Math.min(r,.81),218,70,46,71)} opacity={showRice*(1-ease(r,.80,.99))}>{@render bowl()}</g>{/if}
  {#if showRice>0}<g opacity={showRice}>
    {#each rice as s (s.i)}<g transform="{feedPose(r,218,70,46,s.x,s.y,s.i/35,s.groupX,s.groupY)} rotate({s.angle*.33}) scale(1.08)">{@render riceCluster(s.i,0,0)}</g>{/each}
  </g>{/if}
  {#each veg as s (s.i)}<g transform="{feedPose(v,115,68,43,s.x,s.y,s.i/17,s.groupX,s.groupY)} rotate({s.angle*.28}) scale(.80)">{@render vegetable(s.i,1)}</g>{/each}
{:else if step===14}
  {@const pour=part(p,.08,.42)}
  {@const move=ease(p,.01,.115)}
  {@const tilt=ease(p,.035,.105)-ease(p,.42,.49)}
  {@const away=ease(p,.425,.56)}
  {@const x=mix(mix(238,107,move)+100*pour,239,away)}
  {@const y=mix(49,62,move)-17*away}
  {@const flow=ease(p,.077,.105)-ease(p,.398,.429)}
  {@const turn=part(p,.45,.95)}
  {@const dip=ease(p,.423,.50)-ease(p,.931,.99)}
  {@const a=turn*Math.PI*4}
  {@render prepared(id,1,1,1)}{@render assembled(turn,turn,0)}
  {#if pour>0 && turn<1}<g transform="translate(157 107) scale(1.515 1.2)" opacity={1-turn}>{@render drizzle(pour)}</g>{/if}
  {@render stream(x,y,107+100*pour,107+1.2*sauceY(pour),teriyaki,5,flow)}
  {@render cup(x,y,tilt,.75-.54*pour,.68)}
  {#if dip>0}<g opacity={dip}><WoodenSpoon x={158+54*Math.cos(a)} y={109+10*Math.sin(a)-31*(1-dip)} angle={33+18*Math.cos(a)}/></g>{/if}
{:else if step===15 || step===16}
  {@const load=step===15?ease(p,.045,.36):1-ease(p,.23,.55)}
  {@const door=step===15?1-ease(p,.375,.57):ease(p,.02,.22)}
  {@const bake=step===15?ease(p,.57,.97):1}
  {#snippet food()}
    {@render prepared(id,1,1,1)}{@render assembled(1,1,bake)}
    {#if bake>0}<g opacity={bake*(step===16?.84-.62*ease(p,.56,.98):.67)}>{@render steam(141,84,p)}{@render steam(190,84,p+.3)}</g>{/if}
  {/snippet}
  {@render oven(load,door,'15 min',food)}
  {#if step===16 && p>.48}<g opacity={ease(p,.48,.61)}>{@render clock(254,51,'5 min',part(p,.56,.98))}</g>{/if}
{:else if step===17}
  {@const f=part(p,.12,.41)}
  {@const g=part(p,.62,.91)}
  {@const cross=ease(p,.415,.60)}
  {@const leave=ease(p,.91,.995)}
  {@const tilt=ease(p,.03,.13)-ease(p,.41,.49)+ease(p,.542,.63)-ease(p,.90,.98)}
  {@const flow=ease(p,.105,.139)-ease(p,.394,.43)+ease(p,.604,.642)-ease(p,.892,.932)}
  {@const x=mix(servings[0][0]-33+66*f,servings[1][0]-33+66*g,cross)}
  {@const hitY=mix(servings[0][1]+sauceY(f),servings[1][1]+sauceY(g),cross)-5}
  {@render serving(0,f)}{@render serving(1,g)}
  <g opacity={1-leave}>
    {@render stream(x,hitY-47,x,hitY,teriyaki,2.9,flow)}
    {@render cup(x+24*leave,hitY-47-21*leave,tilt,.21-.105*f-.105*g,.65)}
  </g>
{/if}
