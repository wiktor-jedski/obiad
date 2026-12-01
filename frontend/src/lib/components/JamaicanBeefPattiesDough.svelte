<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, board, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { plate } from './PierogiFood.svelte';
  import { portion, places, tin, pastryColor } from './JamaicanBeefPattiesFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import ChefKnife from './ChefKnife.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const specks=sites(57);
  const logShape='M64 141 Q62 129 74 126 Q130 122 236 126 Q253 126 254 137 Q256 149 243 152 Q158 156 78 151 Q65 152 64 141Z';
</script>

{#snippet mound(curry:number,crumb:number,collect=0,turn=0)}
  <g transform="translate(160 123) scale({1-.8*collect} {1-.38*collect})" opacity={1-collect}>
    <path d="M-61 4 Q-54 -3 -46 -4 Q-37 -11 -27 -10 Q-17 -17 -7 -16 Q4 -22 15 -14 Q34 -13 45 -5 Q57 -4 61 4 Q55 13 27 13 Q-22 19 -61 4Z" fill={`hsl(${45-1*curry} ${55+10*curry}% ${89-16*curry}%)`} stroke="#bfaa7f"/>
    {#each specks as s (s.i)}
      <g transform="translate({54*s.x+3*Math.sin(turn+s.i)*Math.sin(turn*.25)} {12*s.y-4*(1-Math.abs(s.x))}) rotate({s.angle})">
        <path d="m-2 -1 2.4 -1 2 1.4 -.8 1.8 -2.7 .3Z" fill={s.i%3?'#f8e9ba':'#c6a262'} stroke="#bca474" stroke-width=".45" opacity={.22+.78*crumb} transform="scale({.55+.58*crumb})"/>
      </g>
    {/each}
  </g>
{/snippet}

{#if step===1}
  {@const stir=part(p,.44,.95)}
  <g transform="translate(160 129)">{@render bowl()}</g>{@render mound(ease(stir,.08,.91),0,0,stir*Math.PI*4)}
  {#each ['#faf8eb','#c58d2b'] as color,i (color)}
    {@const from=i*.21}
    {@const t=part(p,from,from+.28)}
    {#if p>=from && t<1}{@render powderSpoon(t,139+39*i,117,color)}{/if}
    {@const dropped=ease(t,.27,.68)}
    {#if dropped>0}<g transform="translate({136+39*i+6*Math.sin(stir*12)} 118) scale({dropped*(1+.8*stir)} {dropped*(1-.5*stir)})" opacity={1-ease(stir,.03,.87)}><path d="M-13 1 Q-9 -2 -5 -3 Q-2 -7 2 -5 Q7 -4 12 0 Q5 4 -13 1Z" fill={color} stroke={i?'#ae7d2c':'#d7cdb5'} stroke-width=".95"/></g>{/if}
  {/each}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.08)-ease(stir,.90,1)}><WoodenSpoon x={160+35*Math.cos(4*Math.PI*stir)} y={122+7*Math.sin(4*Math.PI*stir)} angle={15+17*Math.cos(stir*12)} /></g>{/if}
{:else if step===2}
  {@const leave=ease(p,.23,.38)}
  <g transform="translate(160 129)">{@render bowl()}</g>
  {@render mound(1,ease(p,.32,.94))}
  {#if leave<1}<g transform="translate(73 {61-14*leave}) scale(.59)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each [-33,0,33] as offset,i (offset)}
    {@const drop=ease(p,.025+i*.043,.18+i*.043)}
    {@const rub=part(p,.29+i*.18,.58+i*.18)}
    {@const squeeze=ease(rub,.21,.76)}
    {@const lift=Math.sin(rub*Math.PI)}
    {@const x=mix(52+i*20,160+offset,drop)+5*Math.sin(16*rub)*lift}
    {@const y=mix(59,119,drop*drop)-19*lift}
    {#if squeeze<1}<g transform="translate({x} {y}) rotate({-14+i*10+12*Math.sin(16*rub)}) scale({.69*(1-squeeze)} {.66*(1-squeeze)**1.5})">{@render butter()}</g>{/if}
    {#each [-8,-3,3,8] as dx,j (dx)}
      {@const fall=part(rub,.29+.065*j,.68+.085*j)}
      {#if fall>0 && fall<1}<path transform="translate({mix(x,160+offset+dx,fall)} {mix(y,124,fall*fall)}) rotate({dx*7})" d="m-2 -2 3 -.6 2 2 -1 2 -3.2 -.4Z" fill="#f3d996" stroke="#c6a262" stroke-width=".8"/>{/if}
    {/each}
  {/each}
{:else if step===3}
  {@const gather=.40*ease(p,.14,.40)+.26*ease(p,.43,.63)+.34*ease(p,.68,.94)}
  {@const press=Math.sin(part(p,.14,.95)*Math.PI*4)**2}
  <g transform="translate(160 129)">{@render bowl()}</g>{@render mound(1,1,gather,press*2)}
  {#if gather>0}<g transform="translate({160+3*Math.sin(p*22)*(1-gather)} 125) scale({(2.55+.25*press*(1-gather))*Math.sqrt(gather)} {(1.68-.24*press*(1-gather))*Math.sqrt(gather)})">{@render portion()}</g>{/if}
  {#if p<.45}{@render cupPour(part(p,0,.45),174,119,'#a8cdd5',.54,64)}{/if}
  {#each [.395,.63] as start (start)}
    {@const t=part(p,start,start+.24)}
    {@const left=ease(t,.65,.99)}
    {#if p>=start && t<1}
      <g transform="translate({175+30*left} {79-20*left}) rotate({-42*ease(t,.03,.40)}) scale(.87)" opacity={1-left}>
        {@render spoon()}<ellipse rx={12*(1-ease(t,.25,.54))} ry={4*(1-ease(t,.25,.54))} fill="#b5d7db" stroke="none"/>
      </g>
      {#each [0,.12,.19] as lag (lag)}
        {@const drop=part(t,.23+lag,.50+lag)}
        {#if drop>0 && drop<1}<path transform="translate({167+15*lag} {83+34*drop*drop})" d="M0 -3 q-4 5 0 6 q4 -1 0 -6Z" fill="#9bc9d2" stroke="#80aebc" stroke-width=".8"/>{/if}
      {/each}
    {/if}
  {/each}
{:else if step===4}
  {@const cuts=part(p,.06,.86)*9}
  {@const k=Math.min(8,Math.floor(cuts))}
  {@const beat=cuts-k}
  {@const blade=mix(82+19*k,82+19*Math.min(8,k+1),ease(beat,.82,1))}
  <g transform="translate(0 26) scale(1 .86)">{@render board()}</g>
  <g transform="translate(161 63) scale(.93 .83) translate(-160 -112)">{@render tin(false)}</g>
  <defs>
    <g id="{id}-log"><path d={logShape} fill={pastryColor} stroke="#aa8248"/><path d="M75 132 Q115 126 150 130 M176 145 q31 4 63 -2" fill="none" stroke="#f7de9a" stroke-width="2.3"/></g>
  </defs>
  {#each places as s (s.i)}
    {@const left=s.i===0?62:63+s.i*19}
    {@const right=s.i===9?257:82+s.i*19}
    {@const hit=Math.min(s.i,8)+.53}
    {@const flight=ease(cuts,hit,hit+.47)}
    {@const rounded=ease(flight,.35,.95)}
    {@const center=(left+right)/2}
    {@const cx=mix(center,161+.93*(s.x-160),flight)}
    {@const cy=mix(139,63+.83*(s.y-112),flight)-20*Math.sin(flight*Math.PI)}
    <clipPath id="{id}-slice-{s.i}"><rect x={left} y="119" width={right-left} height="40"/></clipPath>
    <g transform="translate({cx} {cy})">
      {#if rounded<1}<g transform="translate({-center} -139)" opacity={1-rounded}><use href="#{id}-log" clip-path="url(#{id}-slice-{s.i})"/></g>{/if}
      {#if rounded>0}<g transform="scale({.72*rounded})" opacity={rounded}>{@render portion()}</g>{/if}
    </g>
  {/each}
  {#if p<.93}<g opacity={1-ease(p,.85,.93)}><ChefKnife transform="translate({blade} {110+43*(ease(beat,.02,.53)-ease(beat,.56,.81))}) rotate(-105) scale(.70) translate(48 22)"/></g>{/if}
{/if}
