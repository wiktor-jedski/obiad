<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { mantle, arms, ring, seaBite } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ends=[-53,-33,-14,5,24,41,60];
  const shells=[[107,127],[144,122],[184,123],[212,131]];
</script>

{#if step===14}
  {@const pull=ease(p,.025,.135)}
  {@const trim=ease(p,.14,.205)}
  {@const aside=ease(p,.205,.28)}
  {@const beak=ease(p,.265,.325)}
  {@const pen=ease(p,.33,.41)}
  {@const stow=ease(p,.41,.46)}
  {@const peel=ease(p,.46,.54)}
  {@const rinse=ease(p,.55,.58)-ease(p,.63,.66)}
  {@const discard=ease(p,.55,.63)}
  {@const cuts=5*part(p,.66,.97)}
  {@const n=Math.min(4,Math.floor(cuts))}
  {@const f=cuts-n}
  <g opacity={1-rinse}>{@render board()}</g>
  {#if rinse>0}<g opacity={rinse}>{@render basin()}<g transform="translate(154 137) scale(1.44 .84)">{@render colander()}</g></g>{/if}
  <g transform="translate({76-141*discard} 67) scale(.71 .91)">{@render plate()}</g>
  <!-- Pull the head and viscera out of the tube; cut below the eyes to retain the arms. -->
  <g transform="translate({mix(122-39*pull,57,aside)-141*discard} {mix(118,65,aside)-16*Math.sin(Math.PI*aside)})">
    {#if pull>0}<g transform="scale({pull} 1)"><path d="M8 -4q12 -10 23 -4q14 -3 25 3q-8 7 -20 5l-20 4Z" fill="#c9af92" stroke="#978576"/><path d="M23 -5q17 -2 31 0" stroke="#f9ebce" fill="none"/></g>{/if}
    <path d="M-12 0q1 -10 12 -11q13 1 11 12q-1 8 -14 9q-10 -1 -9 -10Z" fill="#d5b4bc" stroke="#927881"/>
    <circle cx="-4" cy="-4" r="3" fill="#393f49" stroke="#f6e8df"/>
  </g>
  <g transform="translate({mix(112-39*pull,101,aside)} {mix(119,145,aside)+2*trim})">{@render arms()}</g>
  {#if aside>0}
    {@const bx=mix(101,58,beak)-141*discard}
    {@const by=mix(147,69,beak)-18*Math.sin(Math.PI*beak)}
    <path d="M-3 -3 Q2 -5 5 -2 L1 5 Q0 1 -4 0Z" transform="translate({bx} {by})" fill="#604f40" stroke="#483a35" stroke-width="1" opacity={aside}/>
    {#if p>=.25 && p<.333}<g transform="translate({bx} {by-10*(1-ease(p,.25,.265))}) rotate(-18) scale(.51)" opacity={ease(p,.25,.265)-ease(p,.325,.333)}>{@render tongs(.12)}</g>{/if}
  {/if}
  {#if pen>0}
    <g transform="translate({mix(122-66*pen,49,stow)-141*discard} {mix(110,72,stow)-13*Math.sin(Math.PI*stow)}) rotate({-3*stow})">
      <path d="M0 0Q{23*pen} {-5*pen} {66*pen} 0Q{39*pen} {6*pen} 0 2Z" fill="#dbe5d9" stroke="#798a86" stroke-width="1.2"/>
      <path d="M2 1L{62*pen} 0" fill="none" stroke="#fff5da" stroke-width="1"/>
    </g>
  {/if}
  <g transform="translate(170 118)">
    <defs><g id="{id}-clean">{@render mantle(0)}</g></defs>
    {#each ends.slice(1) as right,k (right)}
      {@const released=ease(cuts,Math.min(4,k)+.54,Math.min(4,k)+.91)}
      {@const cx=(ends[k]+right)/2}
      {@const row=k<3?0:1}
      {@const tx=138+(k%3)*49}
      {@const ty=row?146:104}
      <clipPath id="{id}-band{k}"><rect x={ends[k]} y="-30" width={right-ends[k]} height="58"/></clipPath>
      <g transform="translate({(tx-170-cx)*released} {(ty-118)*released})">
        {#if released<1 || k===5}<g opacity={k===5?1:1-released} clip-path="url(#{id}-band{k})"><use href="#{id}-clean"/></g>{/if}
        {#if released>0 && k<5}<g opacity={released} transform="translate({cx} 0) rotate({-14*released}) scale({(.73+.27*released)*(k===4?.78:1)} {k===4?.80:1})">{@render ring(0)}</g>{/if}
      </g>
    {/each}
    {#if peel<1}
      <clipPath id="{id}-skin"><rect x={-54+115*peel} y="-35" width="121" height="70"/></clipPath>
      <g clip-path="url(#{id}-skin)">{@render mantle(1)}</g>
    {/if}
    {#if peel>0}<g transform="translate({mix(-46+100*peel,-88,ease(p,.53,.555))-141*discard} {mix(-10-28*peel,-51,ease(p,.53,.555))}) rotate({-26*peel})" opacity={peel}><path d="M0 0 q-8 5 -12 1 q-6 -5 -11 -1 l-5 -3 q4 -8 12 -3 q5 4 12 -1Z" fill="#bd97a7" stroke="#977e8d" stroke-width="1"/></g>{/if}
  </g>
  {#if p<.138}<g transform="translate({122-39*pull} {115-13*(1-ease(p,0,.022))}) rotate(-54) scale(.65)" opacity={1-ease(p,.13,.138)}>{@render tongs(.14)}</g>
  {:else if p<.22}<g opacity={1-ease(p,.207,.22)}><ChefKnife transform="translate(73 {94+39*trim}) rotate(-104) scale(.49) translate(48 22)"/></g>
  {:else if p>=.328 && p<.46}<g transform="translate({mix(122-66*pen,49,stow)} {mix(110,72,stow)-13*Math.sin(Math.PI*stow)}) rotate(-35) scale(.53)" opacity={ease(p,.328,.34)-ease(p,.45,.46)}>{@render tongs(.12)}</g>
  {:else if p>=.46 && p<.555}<g transform="translate({mix(124+100*peel,82,ease(p,.53,.555))} {mix(108-28*peel,67,ease(p,.53,.555))}) scale(.57)" opacity={ease(p,.46,.47)-ease(p,.545,.555)}>{@render tongs(.1)}</g>{/if}
  {#if rinse>0}<g opacity={rinse}>{@render shower(143+36*ease(p,.58,.63),53,49,rinse)}</g>{/if}
  {#if p>=.655 && p<.99}
    {@const sweep=part(f,.08,.56)-ease(f,.63,.83)}
    <g opacity={ease(p,.655,.66)-ease(p,.97,.99)}><ChefKnife transform="translate({170+mix(ends[n+1],ends[Math.min(5,n+2)],ease(f,.83,1))} {92+46*sweep}) rotate(-105) scale(.64) translate(48 22)"/></g>
  {/if}
{:else if step===15}
  {@const t=4*part(p,.03,.95)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@render basin()}
  <g transform="translate(161 133) scale(1.34 .93)">{@render colander()}</g>
  {#each shells as spot,i (spot)}
    {@const local=t-i}
    {@const raised=ease(local,.015,.19)-ease(local,.76,.98)}
    {@const x=mix(spot[0],163,raised)}
    {@const y=mix(spot[1],95,raised)}
    <g transform="translate({x} {y}) rotate({(i-1)*11*(1-raised)}) scale({.76+.35*raised})">
      {@render seaBite(i%2?'mussel':'clam',0,0)}
      <g opacity={1-ease(local,.21,.71)} fill="#826844" stroke="none"><ellipse cx="-6" cy="-1" rx="3.4" ry="1.8"/><ellipse cx="4" cy="-5" rx="2.3" ry="1.7"/><ellipse cx="8" cy="1" rx="2.4" ry="1.3"/></g>
    </g>
  {/each}
  {@const scrub=ease(f,.16,.22)-ease(f,.71,.79)}
  {@render shower(158,39,45,scrub)}
  {#if scrub>0}
    {@const dx=8*Math.sin(6*Math.PI*part(f,.20,.72))}
    <g transform="translate({167+dx} {88-22*(1-scrub)}) rotate(38) scale(.75 .65)" opacity={scrub}>{@render brushHead()}</g>
    {#each [-9,3,11] as d (d)}<ellipse cx={161+d+2*dx} cy={97+32*((3*f+d+10)%1)} rx="1.5" ry="2.2" fill="#99cfda" stroke="none" opacity={scrub}/>{/each}
  {/if}
{/if}
