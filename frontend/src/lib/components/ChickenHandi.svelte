<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './ChickenHandiPrep.svelte';
  import Onions from './ChickenHandiOnions.svelte';
  import Dairy from './ChickenHandiDairy.svelte';
  import Serve, { scoopOf } from './ChickenHandiServe.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, wok } from './KitchenWok.svelte';
  import { oilBottle, cover, steam, thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { feeder, transfer, dishTilt, retreat } from './PotatoSaladFood.svelte';
  import { board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { gravy, ring, chicken, seasoning, meat, panX, panY } from './ChickenHandiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const garlic=sites(26),tomatoes=sites(27),chillies=sites(15),ginger=sites(18);
  const orbit=$derived(step===4?part(p,.565,.965):step===6?part(p,.38,.96):step===7?part(p,.40,.96):step===8?part(p,.29,.49)+part(p,.68,.97):step===9?part(p,.58,.97):step===10?part(p,.50,.96):step===13?part(p,.61,.97):step===14?part(p,.52,.96):step===15?part(p,.47,.97):0);
  const cycle=$derived(orbit>0?(orbit>=1 && step===8?orbit-1:orbit):0);
  const stir=$derived(cycle>0 && cycle<1);
  const turn=$derived(part(cycle,.08,.92)*2*Math.PI*1.6);
  const spin=$derived(stir?1.12*Math.sin(turn)*Math.sin(Math.PI*part(cycle,.08,.92)):0);
  const soft=$derived(step===7?ease(p,.44,.94):Number(step>7));
  const spice=$derived(step===10?ease(p,.54,.91):Number(step>10));
  const chickenCook=$derived(step===11?.83*ease(p,.58,.94):step===16?.83+.17*ease(p,.15,.68):step>16?1:step>11?.83:0);
  const yogurt=$derived(step===13?ease(p,.63,.94):Number(step>13));
  const cream=$derived(step===15?ease(p,.50,.92):Number(step>15));
  const oilRim=$derived(step===11?ease(p,.75,.98):step===13?1-.83*yogurt:step>13?.17:0);
  const flame=$derived(step===4?.95*ease(p,.01,.24):step<11?.95:step===11?mix(.95,.50,ease(p,.405,.50)):step===13?mix(.50,.20,ease(p,.13,.255)):step>13?.20:.50);
  const tLabels:Record<number,string>={6:'1 min',7:'5 min',10:'2 min',11:'15 min'};
</script>

{#snippet garlicAndTomato()}
  {#if step>=6}
    {@const load=step===6?part(p,.015,.42):1}
    {@const fry=step===6?ease(p,.40,.95):1}
    {#if load<1}{@render feeder(load)}{/if}
    <g opacity={1-.75*soft}>
      {#each garlic as s (s.i)}
        <g transform={transfer(load,s.i,garlic.length,panX(68*s.x,14*s.y,spin),panY(68*s.x,14*s.y,spin),s.angle+12*spin,.71+.09*(s.i%3))}>
          <path d="M-5 -2l4 -2.4 4.7 2 .3 3.8 -4 1.8 -4.4 -1.6Z" fill="hsl({46-7*fry} 64% {86-18*fry}%)" stroke="#b08f63" stroke-width=".95"/><path d="m-3 -1.8 2 -1 2.8 1" stroke="#f5e3b4" fill="none" stroke-width=".85"/>
        </g>
      {/each}
    </g>
  {/if}
  {#if step===7 && soft<1}
    {@const load=part(p,.015,.43)}
    {#if load<1}{@render feeder(load)}{/if}
    <g opacity={1-soft}>
      {#each tomatoes as s (s.i)}<g transform={transfer(load,s.i,tomatoes.length,panX(71*s.x,15*s.y,spin),panY(71*s.x,15*s.y,spin),s.angle+16*spin,.87)}><g transform="scale({1+.45*soft} {1-.59*soft})">{@render chunk('tomato',s.i)}</g></g>{/each}
    </g>
  {/if}
{/snippet}

{#snippet gingerPaste()}
  {@const t=part(p,.47,.73)}
  {@const tip=ease(t,.06,.33)}
  {@const drop=ease(t,.33,.62)}
  {@const exit=ease(t,.65,.99)}
  {@const dissolve=ease(p,.70,.94)}
  {#if p>=.463 && exit<1}<g transform="translate({155+35*exit} {64-53*exit}) rotate({-41*tip}) scale(.83)" opacity={ease(p,.463,.482)*(1-exit)}>{@render spoon()}</g>{/if}
  {#if p>=.463 && dissolve<1}<g transform="translate({155-5*drop+spin*9} {mix(62,119,drop)}) rotate({-34*tip*(1-drop)}) scale({.88+.67*dissolve} {.88-.47*dissolve})" opacity={ease(p,.463,.482)*(1-dissolve)}>
    <path d="M-12 1q-2 -4 3 -6q1 -4 5 -3q4 -4 8 0q6 -1 7 3q5 3 2 6q-8 7 -25 0Z" fill="#d5b674" stroke="#a58b59" stroke-width="1.2"/><path d="M-8 -2q4 -4 7 -3 M3 0l4 -1" stroke="#f0d9a1" stroke-width="1.5" fill="none"/>
  </g>{/if}
  {#if dissolve>0}<g opacity={dissolve*.76} fill="#d2a968" stroke="none">{#each ginger as s (s.i)}<ellipse cx={mix(150,panX(65*s.x,14*s.y,spin),dissolve)} cy={mix(119,panY(65*s.x,14*s.y,spin),dissolve)} rx="2.4" ry="1.1"/>{/each}</g>{/if}
{/snippet}

{#snippet aromatics()}
  {#if step>=9}
    {@const load=step===9?part(p,0,.32):1}
    {@const cumin=step===9?part(p,.23,.47):1}
    {@const seeds=step===9?part(p,.42,.67):1}
    {@const fold=step===9?ease(p,.59,.93):1}
    {#if load<1}{@render feeder(load)}{/if}
    <g opacity={1-.38*yogurt}>{#each chillies as s (s.i)}<g transform={transfer(load,s.i,chillies.length,panX(70*s.x,15*s.y,spin),panY(70*s.x,15*s.y,spin),s.angle,.73+.09*(s.i%3))}>{@render ring(s.i)}</g>{/each}</g>
    {#if step>9||p>=.23}<g opacity={1-.48*yogurt}>{@render seasoning('cumin',cumin,112,117,fold,spin)}</g>{/if}
    {#if step>9||p>=.42}<g opacity={1-.48*yogurt}>{@render seasoning('coriander',seeds,176,123,fold,spin)}</g>{/if}
  {/if}
  {#if step===10 && spice<1}<g opacity={1-spice}>
    {@render seasoning('turmeric',part(p,.005,.35),113,118,spice,spin)}
    {#if p>=.25}{@render seasoning('chilli',part(p,.25,.57),173,121,spice,spin)}{/if}
  </g>{/if}
{/snippet}

{#snippet meatLayer(taken:number)}
  {@const load=step===11?part(p,0,.40):1}
  {#if load<1}
    <g class="poultry-board" transform="translate({125-174*retreat(load)} {67-20*retreat(load)}) rotate({dishTilt(load)}) scale(.36 .30) translate(-286 -124)">{@render board()}</g>
  {/if}
  {#each meat as m,i (m)}
    {#if scoopOf(i)>=taken}
      <g transform={transfer(load,i,meat.length,panX(m[0],m[1],spin),panY(m[0],m[1],spin),m[3]+spin*13,m[2])}>{@render chicken(chickenCook,.70*chickenCook,yogurt*.45+cream*.55)}</g>
    {/if}
  {/each}
  {#if step===11 && p>=.30 && p<.69}<g opacity={1-ease(p,.53,.69)}>{@render seasoning('salt',part(p,.30,.51),145,119,ease(p,.48,.68),0,true)}</g>{/if}
{/snippet}

{#snippet pan(taken=0)}
  {@render burner(flame)}
  {#if step===11 || step===13}
    {@const adjust=step===11?ease(p,.34,.405)-ease(p,.53,.60):ease(p,.055,.13)-ease(p,.34,.42)}
    {#if adjust>0}
      <g opacity={adjust} transform="translate(222 180)">
        <path d="M-21 -4h32q7 0 7 6v5q0 4 -5 4h-34Z" fill="#625f5a"/>
        <path d="M-8 -4l-2 -2 M0 -8v-3 M8 -4l2 -3" fill="none" stroke="#dacfb6" stroke-width="1.8"/>
        <circle cy="1" r="7" fill="#9c9990"/>
        <path d="M0 1v-5" transform="rotate({-78+156*flame} 0 1)" stroke="#393a37" stroke-width="2.7"/>
      </g>
    {/if}
  {/if}
  <g transform="translate(146 120)">{@render wok(step===4?1.16*ease(p,.04,.22):1.16)}{@render gravy(soft,spice,yogurt,cream,oilRim,spin)}</g>
  <Onions {step} progress={p} {spin} submerge={step===8?ease(p,.57,.97):Number(step>8)}/>
  {@render garlicAndTomato()}
  {#if step===8}{@render gingerPaste()}{/if}
  {@render aromatics()}
  {#if step>=11}{@render meatLayer(taken)}{/if}
  {#if step>=14}
    {@const fold=step===14?ease(p,.55,.93):1}
    <g opacity={1-.42*cream}>{@render seasoning('coriander',step===14?part(p,.015,.35):1,113,119,fold,spin)}</g>
    {#if step>14 || p>=.265}<g opacity={1-.40*cream}>{@render seasoning('fenugreek',step===14?part(p,.265,.59):1,171,119,fold,spin)}</g>{/if}
  {/if}
  {#if step===13 || step===15}<Dairy {step} progress={p}/>{/if}
  {#if step===4}{@render oilBottle(p)}{/if}
  {@const hot=step===4?ease(p,.21,.60):1}
  {@render bubbles(p,146,120,75,15,hot*(step>=13?.34:step===5?.26:.67))}
  {#if step>=6 && step!==11 && !(step===13 && p<.16)}<g opacity={step>=13?.64:.44}>{@render steam(133,95,p)}</g>{/if}
  {#if stir}
    {@const lift=1-ease(cycle,0,.08)+ease(cycle,.92,1)}
    <g opacity={1-lift}><WoodenSpoon x={146+47*Math.sin(turn)} y={120+9*Math.cos(turn)-28*lift} angle={26+18*Math.sin(turn)}/></g>
  {/if}
  {#if step===11 || step===13}
    {@const lift=step===11?1-ease(p,.49,.62):ease(p,.025,.18)}
    <g transform="translate(0 26) scale(1 .784)">{@render cover(lift,step===11?ease(p,.64,.92):1-lift)}</g>
  {/if}
  {#if tLabels[step]}
    {@const elapsed=part(p,step===11?.62:step===10?.55:.41,.97)}
    {#if elapsed>0}<g opacity={ease(elapsed,0,.11)}>{@render clock(56,44,tLabels[step],elapsed)}</g>{/if}
  {/if}
  {#if step===16}<g transform="translate(3 -4)">{@render thermometer(p,'74°C')}</g>{/if}
  {#if step===17}
    {@render seasoning('fenugreek',part(p,0,.20),140,117,0,0,true)}
    {#if p>=.12}{@render seasoning('garam',part(p,.12,.32),155,120,0,0,true)}{/if}
  {/if}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} progress={p}/>
  {:else if step===12}<Dairy {step} progress={p}/>
  {:else if step===17}<Serve progress={p} {pan}/>
  {:else if step>=4 && step<=16}{@render pan()}{/if}
</g>

<style>
  .poultry-board :global([fill='#a6774e']) { fill:#4c7884 }
  .poultry-board :global([fill='#dfb889']) { fill:#a8c8c8 }
  .poultry-board :global([stroke='#be946b']) { stroke:#80a8ae }
  .poultry-board :global([fill='#a37c58']) { fill:#5c8791 }
</style>
