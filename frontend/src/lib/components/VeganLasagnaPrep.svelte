<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import CarrotCut from './PrawnFennelBisqueCut.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, zucchini, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { sites, lentil } from './MejadraKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { veg } from './VeganLasagnaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[4,21,38,55,72,97];
  const veggies=sites(26), pulses=sites(55);
  const pour=$derived(step===3?part(p,0,.61):1);
  const soft=$derived(step===3?ease(p,.39,.9):1);
  const grain=$derived(part(p,.012,.44));
  const swell=$derived(ease(p,.50,.92));
  const stir=$derived(part(p,.49,.93));
  const theta=$derived(2*Math.PI*stir);
</script>

{#snippet zuke(t:number)}
  {@const slit=ease(t,.06,.22)}
  {@const spread=ease(t,.22,.30)}
  {@const cuts=part(t,.32,.94)*4}
  {@const k=Math.min(3,Math.floor(cuts))}
  {@const f=cuts-k}
  {@const done=k+Number(f>=.55)}
  <defs><g id="{id}-z">{@render zucchini()}</g></defs>
  {#each [-1,1] as side (side)}
    <g transform="translate(0 {side*3*spread})">
      {#if done<4}
        <clipPath id="{id}-rem{side}"><rect x={edges[done]} y={side<0?-18:0} width={98-edges[done]} height="18"/></clipPath>
        <use href="#{id}-z" clip-path="url(#{id}-rem{side})"/>
        {#if slit>0}<path d="M91 0 H{Math.max(edges[done],mix(91,6,slit))}" stroke="#d7df95" stroke-width="1.6" fill="none"/>{/if}
      {/if}
      {#each edges.slice(1) as right,i (right)}
        {#if i<done || done===4}
          {@const sep=ease(cuts,Math.min(i,3)+.55,Math.min(i,3)+.88)}
          {@const left=edges[i]}
          {@const dx=i===4?4*sep:-3.7*(Math.max(0,cuts-Math.min(i,3)-.55)+sep)}
          {@const face=(i===4?3:-3)*sep}
          <clipPath id="{id}-piece{side}-{i}"><rect x={left} y={side<0?-18:0} width={right-left} height="18"/></clipPath>
          <g transform="translate({dx} {side*2.7*sep}) rotate({(i%2?7:-5)*sep} {(left+right)/2} {side*4})">
            <g clip-path="url(#{id}-piece{side}-{i})">
              <use href="#{id}-z"/>
              <path d="M6 0H91" stroke="#d7df95" stroke-width="1.6"/>
              <path d="M{i===4?left:right} 0v{side*7.4}q{face} {-side*2} {face} {-side*7.4}Z" fill="#c7d797" stroke="none"/>
            </g>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if t>0 && t<.31}
    <ChefKnife transform="translate({mix(94,4,slit)} {-17*(1-ease(t,0,.06))-25*spread}) rotate(-14) scale(.66) translate(48 22)"/>
  {:else if t>=.31 && t<.98}
    {@const down=ease(f,.04,.55)-ease(f,.59,.83)}
    <g opacity={1-ease(t,.94,.98)}><ChefKnife transform="translate({mix(edges[k+1],edges[Math.min(k+2,4)],ease(f,.83,1))} {-21+38*down}) rotate(-104) scale(.58) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}
  <g transform="translate(-7 -25) scale(.58 .72)">{@render board()}</g>
  <g transform="translate(33 62) scale(.76)"><CarrotCut kind="carrot" progress={part(p,.02,.32)}/></g>
  <g transform="translate(-7 58) scale(.58 .72)">{@render board()}</g>
  <g transform="translate(39 147) scale(1.13)">{@render zuke(part(p,.32,.65))}</g>
  <g transform="translate(141 45) scale(.58)">
    {#if p<.65}{@render board()}{@render peeledOnion()}{:else}<OnionPrep action="dice" progress={part(p,.65,.99)}/>{/if}
  </g>
{:else}
  {@const boiling=step===3?ease(p,.29,.68):1-.58*ease(p,.36,.53)}
  {@render burner(151,180,step===3?.92:.92-.44*ease(p,.38,.53))}
  {@render pan(151,113,'#accac0')}
  {#if step===4}<ellipse cx="151" cy="113" rx="80.5" ry="18.5" fill="#9a8d59" opacity={.88*swell} stroke="none"/>{/if}
  {#if step===3 && pour<1}<g transform={tipPose(pour,143,62,40,71)} opacity={1-ease(pour,.85,1)}>{@render bowl()}</g>{/if}
  {#each veggies as s (s.i)}
    {@const a=step===4?theta:0}
    {@const x=151+73*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y=113+13.5*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform={feedPose(pour,143,62,40,s.x,s.y,s.i/25,x,y)}><g transform="rotate({s.angle+12*Math.sin(a)}) scale(.86)">{@render veg(s.i,soft)}</g></g>
  {/each}
  {#if step===4}
    {@const tilt=ease(grain,.03,.24)-ease(grain,.81,.97)}
    {@const out=ease(grain,.82,1)}
    {#if grain<1}<g transform="translate({160+67*out} {63-37*out}) rotate({-68*tilt}) scale(.94) translate(27 25)" opacity={1-out}>
      {@render measuringCup(0)}
      {#if grain<.77}<path d="M-16 {mix(-16,17,ease(grain,.22,.77))}q13 -4 32 0v{18-mix(-16,17,ease(grain,.22,.77))}q-16 4 -32 0Z" fill="#a2945c" stroke="none"/>
        {#each pulses.slice(0,14) as s (s.i)}<g transform="translate({s.x*12} {mix(-16,17,ease(grain,.22,.77))+s.y*2}) scale(.63)">{@render lentil(s.i,0,0)}</g>{/each}
      {/if}
    </g>{/if}
    {#each pulses as s (s.i)}
      {@const fall=part(grain,.24+.35*s.i/54,.42+.35*s.i/54)}
      {#if fall>0}<g transform="translate({mix(160,151+73*(s.x*Math.cos(theta)-s.y*Math.sin(theta)),fall)} {mix(63,113+14*(s.x*Math.sin(theta)+s.y*Math.cos(theta)),fall*fall)}) rotate({s.angle}) scale({.73+.16*swell})">{@render lentil(s.i,0,swell)}</g>{/if}
    {/each}
    {#if p>.32 && p<.61}
      {@const fall=ease(p,.35,.47)}
      <g transform="translate({191-15*fall} {mix(41,111,fall*fall)}) rotate({-12+37*fall}) scale({1.2*(1-ease(p,.47,.61))})" opacity={ease(p,.32,.35)}>{@render stockCube()}</g>
    {/if}
  {/if}
  {@render bubbles(p,151,113,74,14,boiling)}
  <g transform="translate(133 94)">{@render steam(p,boiling*.76)}</g>
  {#if step===4 && p>.44 && p<.97}
    {@const dip=ease(p,.44,.51)-ease(p,.91,.97)}
    <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={151+52*Math.cos(theta)} y={113+12*Math.sin(theta)-27*(1-dip)} angle={19+15*Math.sin(theta)}/></g>
  {/if}
  {@render clock(263,161,step===3?'5–7 min':'20 min',step===3?part(p,.41,.92):stir)}
{/if}
