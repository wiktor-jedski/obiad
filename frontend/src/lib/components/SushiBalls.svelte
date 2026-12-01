<svelte:options namespace="svg" />
<script lang="ts">
  import { filmSheet } from './BeefWellingtonFood.svelte';
  import PadThaiBite from './PadThaiBite.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  import { coin, smoked, grain, waterBowl, platter, soyDish } from './SushiFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const xs=[68,160,252];
  const grains=Array.from({length:29},(_,i)=>{const a=i*2.39996,r=Math.sqrt((i+.5)/29);return [r*Math.cos(a),r*Math.sin(a),i*27%160-80]});
</script>

{#snippet topping(i:number)}
  {#if i===0}{@render coin()}
  {:else if i===1}<g transform="rotate(-20) scale(1.13 .82)"><clipPath id="{id}-prawn-{step}"><path d="M-21 -20 H21 V10 L0 7 L-14 3Z"/></clipPath><g clip-path="url(#{id}-prawn-{step})"><PadThaiBite kind="prawn"/></g></g>
  {:else}{@render smoked(38,23,1)}{/if}
{/snippet}
{#snippet rice(form:number)}
  <!-- Loose grains come in from the sides as the mound rounds, rather than a ball arriving already shaped. -->
  <path d="M{-23+4*form} 1 Q{-24+3*form} {-10-5*form} -11 {-11-6*form} Q{-3*form} {-20-1*form} 10 {-12-5*form} Q{23-3*form} {-12-1*form} {23-4*form} 1 Q{25-6*form} {10+4*form} 11 {10+6*form} Q0 {17+4*form} -10 {11+6*form} Q{-22+4*form} {12+1*form} {-23+4*form} 1Z" fill="#f2ead4" stroke="#b8ad96" stroke-width="1.3"/>
  {#each grains as s,i (s)}<g transform="translate({s[0]*mix(26,17.4,form)} {s[1]*mix(12,17.2,form)+(i%3-1)*(1-form)*2}) rotate({s[2]+20*form})">{@render grain()}</g>{/each}
{/snippet}
{#snippet sheet(x:number,y:number,scale:number)}
  <g transform="translate({x} {y}) scale({.37*scale} {.65*scale})">{@render filmSheet()}</g>
{/snippet}
{#snippet cocoon(t:number,w:number)}
  <!-- Corner tips travel from the worktop to a single neck above the rice. -->
  {@const neck=8-5*w}
  {@const l=mix(-40,-neck,t)}
  {@const r=mix(40,neck,t)}
  {@const h=mix(17,-23,t)}
  {@const ty=mix(20,-40,t)}
  {#if t>0}
    <path d="M-20 1 Q-22 -8 -17 -14 L{l} {h} L{l-7*t} {ty} L{l+3*t} {ty+4*t} L{r+4*t} {ty-3*t} L{r+1*t} {ty+11*t} L{r} {h} Q18 -11 20 1 Q22 17 10 20 Q0 25 -11 20 Q-22 16 -20 1Z" fill="#d5e8e7" fill-opacity={.11+.17*t} stroke="#bdd6d7" stroke-width="1.4"/>
    <path d="M-17 10 Q-20 -5 {l} {h} L{l-3*t} {ty+5*t} M15 12 Q22 1 {r} {h} L{r+3*t} {ty+6*t} M-8 17 q9 5 17 0" fill="none" stroke="#eff9f6" stroke-width="1.45"/>
    {#if w>0}<g opacity={w} transform="rotate({14*w} 0 -25)"><path d="M-5 -29 l11 4 -10 3 8 3" fill="none" stroke="#779b9d" stroke-width="1.5"/></g>{/if}
  {/if}
{/snippet}

{#if step===25}
  {#each xs as x,i (x)}
    {@const move=ease(p,.025+i*.17,.55+i*.17)}
    {@render sheet(x,130,1)}
    <g transform="translate({x-9*(1-move)} {mix(57,130,move)-7*Math.sin(move*Math.PI)}) rotate({mix(-15+i*8,i===1?-6:4,move)})">{@render topping(i)}</g>
  {/each}
{:else if step===26}
  {@render waterBowl(38,49,.36)}
  {#each xs as x,i (x)}
    {@const form=ease(p,i*.12+.025,i*.12+.40)}
    {@const place=ease(p,i*.12+.40,i*.12+.73)}
    {@render sheet(x,130,1)}
    <g transform="translate({x} 130) rotate({i===1?-6:4})">{@render topping(i)}</g>
    <g transform="translate({mix(x+8,x,place)} {mix(78,116,place)-11*Math.sin(place*Math.PI)})">{@render rice(form)}</g>
    {#if form>0 && form<1}<g fill="#d8eeec" stroke="#99bbbb" stroke-width=".8" opacity={Math.sin(Math.PI*form)}><ellipse cx={x-8} cy={63+4*form} rx="1.4" ry="2.3"/><ellipse cx={x+13} cy={66+4*form} rx="1.3" ry="1.9"/></g>{/if}
  {/each}
{:else if step===27}
  {#each xs as x,i (x)}
    {@const gather=ease(p,.03+i*.105,.55+i*.105)}
    {@const twist=ease(p,.51+i*.10,.75+i*.10)}
    {@render sheet(x,130,1-.86*gather)}
    <g transform="translate({x} 116) rotate({4*Math.sin(twist*Math.PI*2)})"><g transform="translate(0 14) rotate({i===1?-6:4})">{@render topping(i)}</g>{@render rice(1)}{@render cocoon(gather,twist)}</g>
  {/each}
{:else if step===28}
  {@const serve=ease(p,.67,.95)}
  <g transform="translate(0 {207*(1-serve)})">{@render platter()}{@render soyDish(252,110,.78)}</g>
  {#each xs as x,i (x)}
    {@const unwrap=ease(p,.02+i*.09,.36+i*.09)}
    {@const turn=ease(p,.31+i*.09,.61+i*.09)}
    {@const place=ease(p,.62+i*.06,.84+i*.06)}
    {@const cx=mix(x,[89,148,202][i],place)}
    {@const cy=mix(116,124+(i%2)*6,place)-16*Math.sin(place*Math.PI)}
    <g transform="translate({cx} {cy})">
      {#if turn<.5}<g transform="translate(0 {14*Math.cos(turn*Math.PI)}) scale(1 {.85*Math.abs(Math.cos(turn*Math.PI))+.16})">{@render topping(i)}</g>{/if}
      {@render rice(1)}
      {#if turn>=.5}<g transform="translate(0 {-14*Math.sin((turn-.5)*Math.PI)}) scale(1 {.25+1.23*(turn-.5)}) rotate({i===1?-6:4})">{@render topping(i)}</g>{/if}
      {#if unwrap<1}<g transform="translate({8*unwrap} {-42*unwrap})" opacity={1-ease(unwrap,.80,1)}>{@render cocoon(1-.7*unwrap,1-ease(unwrap,0,.40))}</g>{/if}
    </g>
  {/each}
{/if}
