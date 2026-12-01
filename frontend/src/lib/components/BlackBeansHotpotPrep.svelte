<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import PepperDice from './ShakshukaDice.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let { step, progress:p }: {step:number; progress:number} = $props();
  const id=$props.id();
  const edges=[56,86,114,142,171,199,225,249];
</script>

{#snippet celery(t:number)}
  {@const clock=part(t,.015,.94)*(edges.length-2)}
  {@const n=Math.min(edges.length-3,Math.floor(clock))}
  {@const f=clock-n}
  {@render board()}
  <defs><g id="{id}-rib">
    <path d="M59 120 Q109 125 178 113 Q203 108 229 102 Q236 100 243 104 L245 122 Q234 129 214 126 Q152 144 61 136 Q52 128 59 120Z" fill="#aecb7c" stroke="#668454" />
    <path d="M60 122 Q135 131 231 106 M62 132 Q145 139 231 116" fill="none" stroke="#e1e9ab" stroke-width="2.6" />
    <path d="M61 128 Q131 135 229 112" fill="none" stroke="#88aa60" />
    <path d="M230 103 Q236 108 241 103 L245 122 Q240 130 232 124Z" fill="#d5e59d" stroke="#8dab6d" />
  </g></defs>
  {#each edges.slice(1) as right,i (right)}
    {@const release=ease(clock,Math.min(i,5)+.52,Math.min(i,5)+.9)}
    {@const dx=i===6 ? 6*release : -(7-i)*3.3*release}
    {@const cy=130-(i/6)**2*17}
    <clipPath id="{id}-rib-{i}"><rect x={edges[i]} y="94" width={right-edges[i]} height="52" /></clipPath>
    <g transform="translate({dx} {(i%2 ? 3 : -2)*release})">
      <g clip-path="url(#{id}-rib-{i})"><use href="#{id}-rib" /></g>
      {#if i<6 && release>0}<path d="M{right-3} {cy-6} q4 5 6 0 l1 9 q-4 5 -8 0Z" fill="#d6e5a5" stroke="#87a263" stroke-width="1" opacity={release} />{/if}
    </g>
  {/each}
  {#if t>0 && t<.99}
    {@const x=mix(edges[n+1],edges[Math.min(n+2,6)],ease(f,.81,1))}
    {@const down=ease(f,.06,.52)-ease(f,.57,.81)}
    <g opacity={Math.min(1,t*55)*(1-ease(t,.94,.99))}><ChefKnife transform={`translate(${x} ${103+34*down}) rotate(-104) scale(.66) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#if step===1}
  <g transform="translate(-5 -3) scale(.56)"><OnionPrep action="dice" progress={part(p,0,.49)} /></g>
  <g transform="translate(149 -3) scale(.56)">{@render celery(part(p,.36,.91))}</g>
  <g transform="translate(-11 23) scale(1.07 .91)">{@render board()}</g>
  {#each [0,1] as color (color)}
    {#each [0,1] as half (half)}
      {@const start=.06+color*.29+half*.20}
      {@const t=part(p,start,start+.35)}
      <g transform="translate({64+61*half+133*color} {137+half*5}) scale({color===1 && half===1?-.6:.6} .6)">
        <PepperDice kind="pepper" red={color===1} progress={t} knife={t>0 && t<1} />
      </g>
    {/each}
  {/each}
{:else if step===2}
  <!-- Run the approved two-load press twice over the same bowl. The second pair
       queues at the left; the first two mounds remain when the press reloads. -->
  {@const second=p>=.5}
  {@const phase=second ? part(p,.5,1) : Math.min(.938,part(p,0,.5))}
  <GarlicPress step={8} progress={phase} />
  {#if !second}
    {@const move=ease(p,.34,.5)}
    {#each [0,1] as i (i)}
      <g transform="translate({mix(47-22*i,91-28*i,move)} {mix(100-i*19,55,move)-7*Math.sin(Math.PI*move)}) rotate({-14+i*28}) scale(.52)">{@render garlic()}</g>
    {/each}
  {:else}
    {@const makeRoom=ease(phase,0,.25)}
    {#each [0,1] as i (i)}<g transform="translate({137+i*15+(i?18:-20)*makeRoom} {138+3*makeRoom}) scale(.88)">{@render garlicMash()}</g>{/each}
  {/if}
{/if}
