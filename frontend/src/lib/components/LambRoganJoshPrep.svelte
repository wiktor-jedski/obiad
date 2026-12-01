<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Processor from './FlamicheDough.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { roller } from './PierogiDough.svelte';
  import { board, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pod, wedge, onionBit, onionBits } from './LambRoganJoshFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bulbs=[96,224], sides=[-1,1], ontoProcessor=sites(8), coarse=sites(30);
  const pods=[[117,101,-22],[158,108,11],[201,103,34],[130,135,13],[174,141,-24],[204,130,-17]];
</script>

{#snippet quarters()}
  {@const t=6*part(p,.035,.965)}
  {@render board()}
  <defs>
    <g id="{id}-bulb" transform="scale(.86) translate(-148 -115)">{@render peeledOnion()}</g>
    <g id="{id}-half"><path d="M-24 8Q-24 -6 -11 -14Q1 -22 15 -13Q26 -6 25 8Q2 18 -24 8Z" fill="#f0e2b2" stroke="#ae986d" stroke-width="1.45"/><path d="M-19 7q1 -10 11 -18m-1 20q0 -13 8 -23m4 23q4 -12 2 -21m9 17q2 -7 -1 -11" fill="none" stroke="#cabb8d" stroke-width="1.45"/></g>
    {#each sides as s (s)}<clipPath id="{id}-side-{s}"><rect x={s<0?-45:0} y="-42" width="45" height="84"/></clipPath>{/each}
  </defs>
  {#each bulbs as x,i (x)}
    {@const local=t-3*i}
    {@const separate=ease(local,.69,.97)}
    {#each sides as side,j (side)}
      {@const cx=x+31*side*separate}
      {@const cy=121+(j?9:-6)*separate}
      {#if separate<1}
        <g transform="translate({x+side*15*separate} {cy}) rotate({side*14*separate})" opacity={1-ease(separate,.35,1)}><g clip-path="url(#{id}-side-{side})"><use href="#{id}-bulb"/></g></g>
      {/if}
      {#if separate>0}
        {@const free=ease(local,1+j+.69,1+j+.95)}
        <g transform="translate({cx} {cy})" opacity={ease(separate,.35,1)}>
          {#each sides as q (q)}
            {@const peeledFace=ease(free,.04,.90)}
            <g transform="translate({q*(13+5*free)} {q*3*free}) rotate({q*8*free})">
              {#if free<1}<g transform="translate({-q*13} 0)" opacity={1-peeledFace}><g clip-path="url(#{id}-side-{q})"><use href="#{id}-half"/></g></g>{/if}
              {#if peeledFace>0}<g transform="scale({q*.80} .9)" opacity={peeledFace}>{@render wedge()}</g>{/if}
            </g>
          {/each}
        </g>
      {/if}
    {/each}
  {/each}
  {#if t<6}
    {@const cut=Math.floor(t)}
    {@const f=t-cut}
    {@const k=cut%3}
    {@const x=bulbs[Math.floor(cut/3)]+(k===0?0:k===1?-31:31)}
    {@const y=k===0?121:k===1?115:130}
    {@const sweep=part(f,.10,.69)}
    <g opacity={ease(f,.01,.095)-ease(f,.78,.985)}><ChefKnife transform="translate({x} {y+(k===0?-38:-26)+(k===0?70:43)*sweep-14*ease(f,.73,.96)}) rotate(-102) scale(.61) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet processor()}
  {@const load=part(p,.015,.34)}
  {@const close=ease(p,.33,.47)-ease(p,.88,.98)}
  {@const ticks=4*part(p,.485,.872)}
  {@const cycle=Math.min(3,Math.floor(ticks))}
  {@const press=part(ticks-cycle,.13,.77)}
  {@const whirr=Math.sin(press*4*Math.PI)*Math.sin(press*Math.PI)}
  {@const grind=(cycle+ease(press))/4}
  {@const rough=ease(grind,0,.37)}
  {@const fine=ease(grind,.33,1)}
  <!-- Select the empty jug/motor and the matching closed lid from the shared processor. -->
  <defs>
    <clipPath id="{id}-jug"><rect x="90" y="72" width="151" height="106"/></clipPath>
    <clipPath id="{id}-top"><path d="M100 76h38l4 -19h.5v-5h32v5h.5l4 19h43v11H100Z"/></clipPath>
  </defs>
  <g transform="translate({30+1.3*whirr} 0)" clip-path="url(#{id}-jug)"><Processor step={1} progress={0}/></g>
  {#if load<1}<g transform={tipPose(Math.min(load,.8),162,75,53,67)} opacity={1-ease(load,.80,1)}>{@render plate()}</g>{/if}
  {#if rough<1}{#each ontoProcessor as s (s.i)}
    <g transform={feedPose(load,162,75,53,s.x,s.y,s.i/7,191+39*s.x+5*whirr,122+11*s.y+3*whirr)}><g transform="rotate({s.angle+16*whirr}) scale({.73*(1-rough)})">{@render wedge()}</g></g>
  {/each}{/if}
  {#if rough>0 && fine<1}{#each coarse as s (s.i)}<g transform="translate({191+43*s.x+4*whirr} {126+10*s.y+4*whirr}) rotate({s.angle+40*whirr}) scale({rough*(1-fine)*1.95})">{@render onionBit(s.i,0)}</g>{/each}{/if}
  {#if fine>0}<g opacity={Math.min(1,fine*2)}><path d="M145 129q4 -7 16 -9q8 -5 19 -3q12 -6 21 -3q9 -1 16 3q15 0 20 9l-1 10q-42 14 -91 0Z" fill="#eddfb6" stroke="#c5af82" stroke-width=".9" transform="translate(191 132) scale({.65+.35*fine} {fine}) translate(-191 -132)"/>
    {#each onionBits as s (s.i)}<g transform="translate({191+43*s.x+2.6*whirr} {129+10*s.y-4*(1-s.x*s.x)+1.2*whirr}) rotate({s.angle}) scale({.74*fine})">{@render onionBit(s.i,0)}</g>{/each}
  </g>{/if}
  <circle cx={226+1.3*whirr} cy="160" r="7" fill="#e6ac50" stroke="none" opacity={Math.sin(press*Math.PI)}/>
  {#if close>0}<g transform="translate({30+43*(1-close)+1.3*whirr} {-38*(1-close)})" opacity={Math.min(1,3*close)}><g clip-path="url(#{id}-top)"><Processor step={2} progress={1}/></g></g>{/if}
{/snippet}

{#snippet splitPods()}
  {@const y=mix(72,152,ease(p,.14,.81))}
  {@const lifted=ease(p,.82,.98)}
  {@render board()}
  {#each pods as a (a)}
    {@const split=ease(y,a[1]-10,a[1]-1)}
    <g transform="translate({a[0]} {a[1]+1.5*split}) rotate({a[2]+3*split}) scale({.94+.04*split} {.98-.08*split})">{@render pod(split)}</g>
  {/each}
  {#if lifted<1}<g transform="translate({160+6*lifted} {y-5-41*lifted-27*(1-ease(p,0,.14))}) scale(.94)" opacity={1-lifted}>{@render roller()}</g>{/if}
{/snippet}

{#if step===1}{@render quarters()}{:else if step===2}{@render processor()}{:else if step===6}{@render splitPods()}{/if}