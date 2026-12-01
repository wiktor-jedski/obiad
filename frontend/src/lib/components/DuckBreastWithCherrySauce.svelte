<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import EggDropSoup from './EggDropSoup.svelte';
  import Prep from './DuckBreastWithCherrySaucePrep.svelte';
  import Cooking from './DuckBreastWithCherrySauceCooking.svelte';
  import Sauce, { panSauce } from './DuckBreastWithCherrySauceSauce.svelte';
  import { plum, cherry } from './DuckBreastWithCherrySauceFood.svelte';
  import { plate, potato } from './PierogiFood.svelte';
  import { vegetable } from './RoastedPumpkinWithFetaFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';

  let {step,progress}:{step:number;progress:number}=$props();
  const slices=[{x:91,y:133,k:.76},{x:105,y:139,k:.91},{x:120,y:142,k:1},{x:136,y:144,k:1.04},{x:152,y:144,k:1},{x:168,y:142,k:.86},{x:184,y:137,k:.72}];
</script>

{#snippet platedSlice()}
  <path d="M-11 9 Q-13 0 -7 -12 Q-2 -22 5 -25 L11 -22 Q17 -13 14 0 Q11 12 3 18 Q-3 22 -8 18Z" fill="#9a603b" stroke="#79492f" stroke-width="1.5" />
  <path d="M-7 11 Q-9 2 -3 -12 Q1 -20 9 -21 Q15 -17 13 -4 Q11 8 5 15 Q-2 23 -6 15Z" fill="#dfb99f" stroke="#a57358" stroke-width="1.2" />
  <path d="M-4 9 Q-5 0 1 -11 Q5 -17 9 -16 Q12 -13 10 -4 Q9 5 4 12 Q-2 20 -4 9Z" fill="#d5a496" stroke="none" />
  <path d="M-8 -8 Q-4 -21 5 -25 L11 -22 Q3 -20 -3 -8Z" fill="#d39343" stroke="#a66634" stroke-width="1.2" />
  <path d="M-3 -18 l4 2 M2 -23 l4 2" stroke="#89582e" fill="none" stroke-width="1.3" />
  <path d="M0 4 q1 -6 4 -9 m-2 14 3 -5" stroke="#eac7b3" fill="none" stroke-width="1.1" />
{/snippet}

{#snippet serve(t:number)}
  {@const dip=ease(t,.06,.17)}
  {@const travel=ease(t,.19,.42)}
  {@const tip=ease(t,.43,.50)-ease(t,.81,.89)}
  {@const flow=part(t,.45,.51)-part(t,.80,.85)}
  {@const load=ease(t,.10,.18)*(1-ease(t,.46,.82))}
  {@const sweep=ease(t,.51,.78)}
  {@const panOut=ease(t,.84,.99)}
  {@const exit=ease(t,.86,.98)}
  {@const landX=92+92*sweep}
  {@const x=mix(87,82,travel)+92*sweep}
  {@const y=mix(58-5*(1-dip),99,travel)-12*Math.sin(Math.PI*travel)-27*exit}
  {@const deposit=ease(t,.50,.56)}
  <g transform="translate({74-117*panOut} {54-45*panOut}) scale(.44) translate(-146 -120)" opacity={1-panOut}>{@render panSauce(1,1)}</g>
  <g transform="translate(164 141) scale(1.95 1.94)">{@render plate()}</g>
  {#each [[209,125,.42],[230,134,.40],[205,141,.36]] as s,i (s)}
    <g transform="translate({s[0]} {s[1]}) rotate({-17+i*20}) scale({s[2]})">{@render potato()}</g>
  {/each}
  {#each [[190,118],[201,116],[215,117],[233,122],[247,134],[229,145]] as s,i (s)}
    <g transform="translate({s[0]} {s[1]}) rotate({i*21}) scale(.64)">{@render vegetable(i===1||i===4?1:0,1)}</g>
  {/each}
  {#if deposit>0}<g transform="translate(92 140) scale({deposit*(.12+.88*sweep)} {deposit})">
    <path d="M-9 0 Q-8 -9 5 -10 Q33 -16 51 -10 Q77 -16 96 -4 Q108 6 90 12 Q78 15 64 12 Q44 22 17 17 Q-8 16 -9 0Z" fill={plum} stroke="#713744" stroke-width="1.4" />
  </g>{/if}
  {#each slices as s,i (s)}
    {@const cover=deposit*ease(landX,s.x-6,s.x+1)}
    <g transform="translate({s.x} {s.y}) rotate({14-i*2.7}) scale({s.k} {s.k*.86})">
      {@render platedSlice()}
      {#if cover>0}
        <path d="M-6 -11 Q1 -16 10 -13 L11 -8 Q7 -11 4 -5 Q1 0 0 -4 Q1 -10 -3 -7 L-8 -2Z" fill={plum} stroke="none" opacity={cover} />
        <path d="M-4 -10 q4 -4 9 -2" fill="none" stroke="#bf7580" stroke-width="1.1" opacity={cover} />
      {/if}
    </g>
  {/each}
  {#if flow>0}<path d="M{x+10*tip} {y+6*tip} Q{landX+1} {y+14} {landX} {mix(y+6*tip,126,flow)}" fill="none" stroke={plum} stroke-width="5" />{/if}
  {#if exit<1}
    <g transform="translate({x+29*exit} {y}) rotate({35*tip}) scale(.84) translate(11 1)" opacity={1-exit}>
      <KitchenLadle full={load} liquid={plum} />
    </g>
  {/if}
  {#each [.50,.62,.73] as start,i (start)}
    {@const fall=ease(t,start,start+.095)}
    {@const berryX=mix(x,92+92*ease(start,.51,.78),fall)}
    <g transform="translate({berryX-3+i} {mix(y-3,131+(i%2)*5,fall*fall)}) rotate({24*i}) scale(.59)" opacity={ease(t,.105+i*.014,.17+i*.008)}>{@render cherry(1)}</g>
  {/each}
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<KitchenOven setting="80°C" heat={ease(progress,.10,.88)} />
  {:else if (step>=2 && step<=4) || (step>=9 && step<=11)}<Prep {step} {progress} />
  {:else if step>=5 && step<=8}<Cooking {step} {progress} />
  {:else if (step>=12 && step<=15) || step===17}<Sauce {step} {progress} />
  {:else if step===16}<EggDropSoup step={6} {progress} />
  {:else if step===18}{@render serve(progress)}{/if}
</g>
