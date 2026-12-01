<svelte:options namespace="svg" />
<script module lang="ts">
  import SalmonFillet from './SalmonFillet.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { meat } from './PrawnFennelBisqueFood.svelte';
  import { spear } from './WarmRoastAsparagusSaladFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';

  export { tip, grilledFish };
  const prawns = [[-32,-4,-14,.50],[31,-5,-22,.50],[2,1,-2,.67],[-23,8,157,.46]];
  const tips = [[-23,-5,18],[15,-6,-12],[-19,3,7],[20,5,-12]];
</script>
<script lang="ts">
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet tip(blanched:number)}
  <!-- Use the bud and the short length of stalk immediately beneath it, not a whole spear. -->
  <svg x="-23" y="-8" width="46" height="16" viewBox="-110 -8 46 16" overflow="hidden">
    {@render spear()}<path d="M-101 -1q5 -3 8 -3m4 6 6 -2m4 -.5 14 .3" fill="none" opacity={blanched} stroke="#9db750" stroke-width="2.2"/>
  </svg>
  <path d="M22.4 -3.2q-1.6 3.2 0 6.8" fill="none" stroke="#b3c781" stroke-width="1.3"/>
{/snippet}

{#snippet grilledFish(cook:number)}
  {#if cook<1}<SalmonFillet />{/if}
  {#if cook>0}<g opacity={cook}>
    <SalmonFillet cooked />
    <path d="M-29 -13q1 3.1 3.4 4.6m5 -6q.4 4 4 6.8m7 -5.8q1 4.1 4.8 7m7 -4.5q1 3.4 4.2 5.6" fill="none" stroke="#b87949" stroke-width="1.6"/>
  </g>{/if}
{/snippet}

{#snippet immersion(shrimp:boolean)}
  {@const lower=ease(p,.025,.27)}
  {@const lift=ease(p,shrimp?.72:.51,shrimp?.88:.77)}
  {@const depth=lower-lift}
  {@const sy=mix(52,126,depth)+(shrimp?26:8)*lift}
  {@const cook=ease(p,.27,shrimp?.55:.49)}
  {@const drain=ease(lift,.17,.51)-ease(p,.90,.98)}
  <defs>
    <clipPath id="{id}-pot-front"><path d="M0 -80h320v207h-81c-2 12 -46 20 -79 20s-77 -8 -79 -20H0Z"/></clipPath>
  </defs>
  {@render burner(160,188,shrimp?.47:.93)}
  <g transform="translate(160 126) scale(1.3 1.1) translate(-160 -112)"><SoupVessel fill="#9fc5c3"/></g>
  <g clip-path="url(#{id}-pot-front)">
    <g transform="translate(160 {sy}) scale(.97 .88)">{@render sieve()}</g>
    {#if shrimp}
      {#each prawns as q (q)}<g transform="translate({160+q[0]} {sy+q[1]}) rotate({q[2]}) scale({q[3]})">{@render meat(cook,true)}</g>{/each}
    {:else}
      {#each tips as q (q)}<g transform="translate({160+q[0]} {sy+q[1]}) rotate({q[2]}) scale(.87)">{@render tip(cook)}</g>{/each}
    {/if}
  </g>
  <ellipse cx="160" cy="126" rx="77.3" ry="16.9" fill="#a7d6d3" opacity=".28" stroke="none"/>
  <path d="M96 124q9 -5 19 -6m77 17q12 -1 18 -4" fill="none" stroke="#daece4" stroke-width="1.8"/>
  {#each [0,1,2,3,4,5,6,7,8,9] as i (i)}
    {@const f=(p*(shrimp?2:5)+i*.317)%1}
    <ellipse cx={160+69*Math.cos(i*2.4)*Math.sqrt((i+.5)/10)} cy={126+14*Math.sin(i*2.4)*Math.sqrt((i+.5)/10)-1.5*f} rx={(shrimp?1:2)+(shrimp?2.3:4.8)*f} ry={.8+(shrimp?1.2:2.6)*f} fill="none" stroke="#e8f4e8" stroke-width={shrimp?1.2:1.55} opacity={Math.sin(Math.PI*f)}/>
  {/each}
  <g opacity={shrimp?.48:.76}>{@render steam(217,107,p)}</g>
  {#if drain>0}
    {#each [-25,-12,1,15,28] as dx,i (dx)}
      {@const f=(p*8+i*.23)%1}
      <path d="M0 -3q-3.1 3.8 0 5q2.8 -1.1 0 -5Z" transform="translate({160+dx} {mix(sy+31,126,f*f)})" fill="#9bcdd4" stroke="#789ea5" stroke-width=".85" opacity={drain*(1-.5*f)}/>
    {/each}
  {/if}
  {#if shrimp && p>.48}
    <!-- Check the thickest prawn in the water; keep the reading visible as the basket drains. -->
    <g transform="translate(-19 {sy-138})">{@render thermometer(.67+.34*part(p,.48,.62),'63°C')}</g>
  {/if}
{/snippet}

{#snippet grill()}
  {@const rack=ease(p,.045,.23)-ease(p,.64,.79)}
  {@const door=1-ease(p,.235,.32)+ease(p,.55,.635)}
  {@const cook=ease(p,.30,.56)}
  {@const x=mix(158,160,rack)}
  {@const y=mix(158,94,rack)}
  {@const size=mix(1.22,.72,rack)}
  {@const fade=ease(p,.79,.92)}
  {#snippet loaded()}
    <g transform="scale(.72 .49) translate(-159 -110)">{@render tray()}</g>
    <g transform="translate(0 1) scale(1.43)">{@render grilledFish(cook)}</g>
  {/snippet}
  <g transform="translate(160 86) scale(.84) translate(-160 -109)" opacity={1-.67*fade}>
    <KitchenOven heat={1} {door} setting="Grill">
      {#if rack===1}<g transform="translate(160 {109+(94-86)/.84}) scale({.72/.84})">{@render loaded()}</g>{/if}
    </KitchenOven>
  </g>
  {#if rack<1}<g transform="translate({x} {y}) scale({size})">{@render loaded()}</g>{/if}
  {#if p>=.77}<g transform="translate({158-20*1.43*1.22-171} {159-8*1.43*1.22-134})">{@render thermometer(.67+.34*part(p,.78,.96),'63°C')}</g>{/if}
{/snippet}

{#if step===10}{@render immersion(false)}{:else if step===11}{@render grill()}{:else if step===12}{@render immersion(true)}{/if}
