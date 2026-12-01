<svelte:options namespace="svg" />

<script lang="ts">
  import { butter } from './RadishPieFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles, cupPour, stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { slurryBowl } from './PoultryHeartGoulashFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { mushrooms, strip, sprinkle, soupColor } from './OysterMushroomSoupFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';

  let { step, progress:p }: {step:number;progress:number} = $props();
  const id = $props.id();
  const flourBits = [-9,-5,1,7,10];
  const melt = $derived(step===4 ? ease(p,.24,.89) : 1);
  const juice = $derived(step===5 ? ease(p,.51,.93) : 1);
  const coat = $derived(step===7 ? ease(p,.29,.88) : Number(step>7));
  const milk = $derived(step===8 ? ease(p,.53,.85) : Number(step>8));
  const surfaceY = $derived(119-3*coat-3*milk);
  const add = $derived(step===5 ? part(p,0,.49) : 1);
  const stir = $derived(step===7 ? part(p,.08,.96) : 0);
  const a = $derived(stir*Math.PI*4);
  const shimmer = $derived(step===9 ? ease(p,.04,.32) : 0);
  const heat = $derived(step===9 ? .30+.12*shimmer : .68);
</script>

{#snippet flourWater()}
  {@const pour=part(p,.28,.59)}
  {@const water=ease(pour,.22,.80)}
  {@const whisk=part(p,.59,.94)}
  {@const beaten=ease(whisk,.06,.91)}
  {@const turn=whisk*6*Math.PI}
  {@const wet=ease(pour,.21,.53)}
  <g transform="translate(154 125) scale(1.05)">{@render slurryBowl(water,beaten)}</g>
  {#each [0,1] as i (i)}
    {@const s=part(p,i*.145,.18+i*.145)}
    {@const tip=ease(s,.06,.31)-ease(s,.77,1)}
    {@const used=ease(s,.26,.68)}
    {@const sx=132+27*i}
    {#if p>=i*.145 && s<1}
      <g transform="translate({sx+6*(1-tip)} {81-10*(1-tip)}) rotate({-44*tip}) scale(.85)" opacity={(i?ease(s,0,.12):1)*(1-ease(s,.77,1))}>
        {@render spoon()}
        <path d="M-12 1q-2 -3 3 -6q2 -4 7 -3q4 -4 8 -.5q7 -1 7 3.5q-5 5 -25 6Z" fill="#fff6df" stroke="#c5b495" stroke-width="1.3" transform="translate({-5*used} 0) scale({1-.6*used} {1-used})"/>
      </g>
    {/if}
    {#each flourBits as dx,j (dx)}
      {@const fall=part(s,.25+j*.065,.56+j*.065)}
      {@const dissolve=ease(whisk,.035+.083*j,.44+.1*j)}
      {#if fall>0 && dissolve<1}
        <g transform="translate({mix(sx-3,140+26*i+dx,fall)+12*dissolve*Math.sin(turn)} {mix(82,125+2*Math.cos(dx),fall*fall)}) scale({(1-.8*dissolve)*(.77+.06*j)})" opacity={1-dissolve}>
          <path d="M-8 2q-1 -4 3 -5q2 -5 5 -3q4 -1 6 3q5 1 4 4q-7 4 -18 1Z" fill={wet?'#f4e7ca':'#fff7dd'} stroke="#c8b994" stroke-width="1.1"/>
        </g>
      {/if}
    {/each}
  {/each}
  {#if pour>0 && pour<1}<g opacity={ease(pour,0,.10)-ease(pour,.86,1)}>{@render cupPour(pour,178,65,161,124,'#a8cdd1',1,1)}</g>{/if}
  {#if whisk>0 && whisk<1}
    {@const reach=ease(whisk,0,.12)-ease(whisk,.88,1)}
    <path d="M122 126q16 8 46 2q17 -4 7 -7q-17 -4 -28 0q-6 4 9 4" fill="none" stroke="#f9f0d7" stroke-width="2.3" opacity={reach*beaten}/>
    <g transform="translate({153+29*Math.sin(turn)} {126+4*Math.cos(turn)-30*(1-reach)}) rotate({24+12*Math.sin(turn)})" opacity={reach}><BalloonWhisk/></g>
  {/if}
{/snippet}

{#if step===6}
  {@render flourWater()}
{:else}
  <g transform="translate(160 109) scale(.91) translate(-160 -113)">
    {@render burner(160,182,heat)}
    {@render pan(160,113,'#756d60')}
    {#if melt>0}
      <g transform="translate(160 119) scale({Math.sqrt(melt)})">
        <ellipse rx="55" ry="7.5" fill="#e9b64d" stroke="#d5a94b" stroke-width="1.25"/>
        <path d="M-44 1q8 3 19 3m40-8q9 0 15 1.5" fill="none" stroke="#ffdf79" stroke-width="1.6"/>
      </g>
    {/if}
    {#if step===4}
      {#if melt<1}<g transform="translate(160 {mix(62,117,ease(p,.025,.24))}) scale({1.38*(1-.65*melt)} {1.38*(1-melt)})">{@render butter()}</g>{/if}
    {:else}
      <defs><clipPath id="{id}-surface"><ellipse cx="160" cy={surfaceY} rx={71+4*coat+5*milk} ry={10+3.5*coat+4.8*milk}/></clipPath></defs>
      <g clip-path="url(#{id}-surface)">
        {#if juice>0}
          {#each [[126,118],[165,112],[198,118],[151,121]] as xy (xy)}
            <ellipse cx={xy[0]} cy={xy[1]} rx={1+70*juice} ry={.5+22*juice} fill="#b88d55" stroke="none" opacity={juice}/>
          {/each}
        {/if}
        {#if coat>0}<ellipse cx="160" cy={surfaceY} rx="81" ry="19" fill="#c4a479" opacity={coat} stroke="none"/>{/if}
        {#if milk>0}<ellipse cx="160" cy={surfaceY} rx="81" ry="19" fill={soupColor} opacity={milk} stroke="none"/>{/if}
        {#if step===7 && coat>0}
          {@const swirl=ease(p,.23,.36)-ease(p,.66,.91)}
          <path d="M137 111 Q146 119 169 118 Q194 115 189 110 Q184 105 165 111 Q149 117 168 115" stroke="#ede4be" fill="none" stroke-width={1+3.1*swirl} opacity={swirl}/>
        {/if}
        {#if step===8 && milk>0}
          {@const cloud=ease(p,.50,.66)-ease(p,.76,.98)}
          <path d="M187 111Q175 120 149 117T115 114M183 108Q166 101 148 105T126 106" stroke="#fff3d8" fill="none" stroke-width={1+4*cloud} opacity={cloud}/>
        {/if}
      </g>
      {#if step===5 && add<1}{@render feeder(add)}{/if}
      {#each mushrooms as s (s.i)}
        {@const turn=s.i*.11+.72*Math.sin(a)+.045*shimmer*Math.sin(s.i+p*9)}
        {@const x=160+62*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
        {@const y=surfaceY+(6+2*coat+3*milk)*(s.y*Math.cos(turn)+s.x*Math.sin(turn))}
        <g transform={transfer(add,s.i,mushrooms.length,x,y,s.angle+20*Math.sin(a),(.97-.21*juice)*(.86+.06*(s.i%4)))} opacity={1-.12*milk}>{@render strip(s.i,juice)}</g>
      {/each}
      {#if juice>0}
        {#if step===9}
          {#each [[105,114],[145,122],[178,103],[208,117]] as [bx,by],i (bx)}
            {@const phase=(p*3+i*.37)%1}
            <ellipse cx={bx} cy={by} rx={1.5+3.5*phase} ry={.9+1.6*phase} fill="#f8e6c6" stroke="#a77f59" stroke-width="1.4" opacity={(.76+.22*shimmer)*(1-ease(phase,.56,1))}/>
          {/each}
        {:else}
          {@render bubbles(p,160,surfaceY,65,8,.45*juice)}
        {/if}
        <g opacity={step===9?.32+.62*shimmer:.37*juice}>{@render steam(170,93,p)}</g>
      {/if}
      {#if step===5 && juice>0}<g opacity={ease(p,.51,.61)}>{@render clock(258,53,'10 min',juice)}</g>{/if}
      {#if step===7}
        {@const tip=ease(p,.09,.25)-ease(p,.70,.84)}
        {@const flow=ease(p,.235,.31)-ease(p,.61,.71)}
        {@const drain=ease(p,.24,.70)}
        {@const leave=ease(p,.76,.91)}
        {@render stream(122,62,137,surfaceY,'#efe7ce',5.2,flow)}
        {#if leave<1}<g transform="translate({122-32*leave} {62-24*leave}) rotate({39*tip}) scale(.62) translate(-71 0)" opacity={1-leave}>{@render slurryBowl(1-drain,1,tip)}</g>{/if}
        {#if stir>0 && stir<1}
          {@const reach=ease(stir,0,.12)-ease(stir,.9,1)}
          <g opacity={reach}><WoodenSpoon x={166+41*Math.sin(a)} y={surfaceY+7*Math.cos(a)-27*(1-reach)} angle={35+10*Math.sin(a)}/></g>
        {/if}
      {:else if step===8}
        {@const pour=part(p,.31,.99)}
        {@render sprinkle(part(p,0,.43),139,surfaceY,false,26)}
        {#if pour>0 && pour<1}<g opacity={ease(pour,0,.10)-ease(pour,.85,1)}>{@render cupPour(pour,200,65,185,surfaceY,'#fff6df',1,.98)}</g>{/if}
      {:else if step===9}
        {@render clock(256,54,'10 min',ease(p,.06,.95))}
      {/if}
    {/if}
  </g>
{/if}
