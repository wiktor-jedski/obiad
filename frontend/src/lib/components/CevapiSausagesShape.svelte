<svelte:options namespace="svg" />

<script lang="ts">
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { filmSheet } from './BeefWellingtonFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { mixingBowl, seasonedMeat, sausage } from './CevapiSausagesFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const positions=[[105,111],[205,111],[105,142],[205,142]];
  const arc=(t:number)=>Math.sin(Math.PI*t);
</script>

{#snippet mixer(turn:number)}
  <!-- Two open spiral dough hooks, not wire-whisk beaters. Their tips are at y=0. -->
  {#each [-9,9] as x,i (x)}
    {@const twist=Math.cos(turn+(i?1.4:0))}
    {@const hook=`M${x} -51 V-25 C${x} -20 ${x+10*twist} -20 ${x+10*twist} -13 C${x+10*twist} -7 ${x-10*twist} -9 ${x-10*twist} -3 Q${x-10*twist} 3 ${x-2*twist} 1`}
    <path d={hook} stroke="#425358" stroke-width="4.9" fill="none"/>
    <path d={hook} stroke="#c5d1ce" stroke-width="2.5" fill="none"/>
  {/each}
  <path d="M50 -62 Q62 -60 65 -52 C69 -39 83 -41 84 -55 S98 -70 109 -65" fill="none" stroke="#726c62" stroke-width="3"/>
  <path d="M-24 -64 Q-23 -78 -10 -83 Q-2 -99 17 -98 L38 -95 Q51 -92 54 -77 L57 -63 Q57 -54 48 -52 H-17 Q-26 -53 -24 -64Z M2 -81 Q7 -90 18 -89 L34 -87 Q40 -86 42 -79Z" fill="#81aaa6" fill-rule="evenodd"/>
  <path d="M-24 -62 Q-6 -68 21 -62 Q42 -58 56 -65 L55 -57 Q54 -51 45 -51 H-18 Q-24 -52 -24 -62Z" fill="#527777"/>
  <path d="M-17 -69 h8 m-7 -4 h9 m-6 -4 h9" fill="none" stroke="#476466" stroke-width="1.7"/>
  <path d="M5 -95 l9 -1 1 4 -11 1Z" fill="#d5b17b" stroke-width="1.2"/>
  <path d="M-13 -50 h8 m11 0 h8" stroke="#637274" stroke-width="4"/>
{/snippet}

{#snippet mixMeat()}
  {@const down=ease(p,.025,.17)}
  {@const mixTime=part(p,.17,.80)}
  {@const spin=mixTime*8*Math.PI}
  {@const blend=ease(mixTime,.025,.98)}
  {@const up=ease(p,.805,.99)}
  {@const x=150+22*Math.sin(spin*.52)*Math.sin(Math.PI*mixTime)+110*up}
  {@const y=104+29*down+4.4*Math.cos(spin*.52)*Math.sin(Math.PI*mixTime)-55*up}
  <g transform="translate(160 132) scale(1.1)">{@render mixingBowl()}{@render seasonedMeat(blend,spin)}</g>
  <g transform="translate({x} {y}) rotate({-4+4*Math.sin(spin*.46)*Math.sin(Math.PI*mixTime)+13*up})" opacity={1-up}>{@render mixer(spin)}</g>
  {#if mixTime>0 && mixTime<1}
    <g transform="translate({x} {y+1})" opacity={.88*Math.sin(Math.PI*mixTime)}>
      <path d="M-21 -2 Q-13 3 -5 -.2 M-3 2 Q7 7 18 2" stroke="#9b5b4c" stroke-width="3.4" fill="none"/>
      <path d="M-20 -1 Q-14 3 -6 1 M-2 3 Q7 7 15 4" stroke="#cf8b71" stroke-width="1.55" fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet wrapped(pull:number,seal:number)}
  {@const edge=mix(-76,77,pull)}
  <clipPath id="{id}-film-edge"><rect x="-79" y="-30" width={Math.max(0,edge+78)} height="62"/></clipPath>
  <clipPath id="{id}-film-rim"><path d="M-77 -5 Q-72 -20 -10 -22 Q54 -24 74 -8 L73 9 L68 21 L64 13 Q24 26 -20 20 Q-49 20 -65 12 L-71 21Z"/></clipPath>
  <g clip-path="url(#{id}-film-edge)"><g clip-path="url(#{id}-film-rim)">
    <g transform="translate(0 {-2+seal*2}) scale(.72 .64)">{@render filmSheet()}</g>
    <path d="M-74 0 Q-44 -20 -7 -19 Q39 -22 71 -7 M-69 7 Q-36 23 10 18 Q43 18 66 8" fill="none" stroke="#d5eeee" stroke-width="1.6"/>
    <path d="m-62 8 19 -9 -12 12 M-24 13 l42 -17 M31 13 l28 -9 -7 7" fill="none" stroke="#e9f8f2" opacity=".8" stroke-width="1.3"/>
  </g></g>
  {#if seal<1}
    <g transform="translate({edge+18*seal} {-25*seal}) rotate(9)" opacity={1-seal}>
      <path d="M-6 -25 Q0 -29 7 -25 V24 Q1 29 -6 24Z" fill="#c3deda" stroke="#7c9695" stroke-width="1.35"/>
      <path d="M-2 -23 V21" stroke="#f1faf4" stroke-width="2.2"/>
      <ellipse cy="24" rx="6.6" ry="3.4" fill="#e8e4d0" stroke="#838875" stroke-width="1"/>
      <ellipse cy="24" rx="3.2" ry="1.55" fill="#96886f" stroke="none"/>
    </g>
  {/if}
{/snippet}

{#snippet chill()}
  {@const pull=ease(p,.02,.31)}
  {@const seal=ease(p,.31,.39)}
  {@const reveal=ease(p,.40,.65)}
  {@const slide=ease(p,.50,.75)}
  {@const shut=ease(p,.75,.86)}
  {@const door=1-shut}
  {@const cabinet=184*(1-reveal)}
  <clipPath id="{id}-cabinet"><path d="M0 0 H320 V58 H276 V199 H0Z"/></clipPath>
  <g transform="translate({cabinet} 0)" clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(160,215,slide)-63*Math.sin(Math.PI*reveal)} {mix(132,114,slide)-9*arc(slide)}) scale({mix(1.1,.48,slide)})">
    {@render mixingBowl()}{@render seasonedMeat(1)}{@render wrapped(pull,seal)}
  </g>
  <g transform="matrix({mix(-1,.30,door)} {.105*door} 0 1 {276+cabinet} 60)">
    <path d="M0 0 H116 V112 H0Z M9 9 V103 H107 V9Z" fill="#dbe6db" fill-rule="evenodd"/>
    <rect x="9" y="9" width="98" height="94" fill="#c6e1de" fill-opacity=".26" stroke="#90aaa5" stroke-width="1.5"/>
    <path d="M98 22 l-14 16 m18 -7 -8 9" fill="none" stroke="#ecf4e9" stroke-width="2.3"/>
    <path d="M110 32 v26" stroke="#758b88" stroke-width="4"/>
  </g>
  {#if shut>0}<g transform="translate(25 -7) scale(1.12)" opacity={shut}>{@render clock(57,95,'1–2 h',part(p,.82,1))}</g>{/if}
{/snippet}

{#snippet shape()}
  {@const run=4*part(p,.02,.94)}
  {@const index=Math.min(3,Math.floor(run))}
  {@const f=run-index}
  {@const bx=82}
  {@const by=52}
  {@const remaining=1-.27*run/4}
  {@const target=positions[index]}
  {@const liftPortion=ease(f,.16,.51)}
  {@const press=ease(f,.55,.91)}
  {@const back=ease(f,.88,1)}
  {@const sx=mix(mix(bx+4,target[0],liftPortion)+16*arc(press*2),bx+4,back)}
  {@const sy=mix(mix(by,target[1]+1,liftPortion)-23*arc(liftPortion)-14*(1-ease(f,.015,.15))-12*press,by-14,back)-15*arc(back)}
  {#snippet portionSpoon()}
    <g transform="translate({sx} {sy}) rotate({-9+42*press}) scale(.81)" opacity={index===3?1-back:1}>{@render spoon()}</g>
  {/snippet}
  {@render board()}
  <g transform="translate({bx} {by}) scale(.68)">{@render mixingBowl()}<g transform="scale({remaining} {remaining})">{@render seasonedMeat(1)}</g></g>
  {#if f<.51}{@render portionSpoon()}{/if}
  {#each positions as pos,i (pos)}
    {@const t=part(run-i)}
    {@const carry=ease(t,.16,.51)}
    {@const roll=ease(t,.55,.91)}
    {@const lift=arc(carry)}
    {#if t>=.16}
      <g transform="translate({mix(bx+4,pos[0],carry)} {mix(by,pos[1],carry)-23*lift+3*arc(roll*2)}) rotate({-7*lift}) scale({mix(.65,.94,carry)})">
        {@render sausage(roll,0,roll*2*Math.PI)}
      </g>
    {/if}
  {/each}
  {#if f>=.51 && run<4}{@render portionSpoon()}{/if}
  {#if run>3.74}
    <g opacity={ease(run,3.74,4)}>
      <path d="M173 156 v8 m0 -4 h65 m0 -4 v8" stroke="#765c3e" fill="none" stroke-width="1.4"/>
      <rect x="181" y="153" width="49" height="14" rx="4" fill="#efe6cf" stroke="#8c8069" stroke-width="1"/>
      <text x="205.5" y="164" font-family="system-ui,sans-serif" font-size="11.5" font-weight="650" fill="#504636" stroke="none" text-anchor="middle">7–10 cm</text>
    </g>
  {/if}
  {#if run>.16}
    {@const first=ease(run,.16,.51)}
    {@const x=mix(bx+4,positions[0][0],first)}
    {@const y=mix(by,positions[0][1],first)-23*arc(first)}
    <g transform="translate({x} {y})" opacity={ease(run,.16,.32)}>
      <path d="M12 -8 l18 -20 h20" stroke="#95846c" stroke-width="1.25" fill="none"/>
      <rect x="49" y="-37" width="56" height="17" rx="5" fill="#efe6cf" stroke="#8c8069" stroke-width="1.15"/>
      <text x="77" y="-24.5" text-anchor="middle" fill="#504636" stroke="none" font-size="11.5" font-weight="650" font-family="system-ui,sans-serif">50–55 g</text>
    </g>
  {/if}
{/snippet}

{#if step===5}{@render mixMeat()}{:else if step===6}{@render chill()}{:else if step===7}{@render shape()}{/if}
