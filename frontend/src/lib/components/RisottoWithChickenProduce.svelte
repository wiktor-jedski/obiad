<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import ZucchiniCuts from './RatatouilleCuts.svelte';
  import TomatoDice from './ZucchiniLecsoGridDice.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { shower, whole, tomato } from './RatatouilleFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
</script>

{#if step === 5}
  {@const flow = ease(p,.045,.095) - ease(p,.91,.965)}
  <g transform="translate(0 -35) scale(1 1.18)">{@render basin()}</g>
  {#each [0,1] as i (i)}
    {@const t = part(p, i*.46, .52+i*.46)}
    {@const lift = ease(t,0,.2)-ease(t,.78,1)}
    {@const run = ease(t,.19,.77)}
    {@const x = mix(145+i*32,119+92*run,lift)}
    {@const y = mix(i===0?141:162,109,lift)}
    <g transform="translate({x} {y}) rotate({(i?2:-5)+5*Math.sin(Math.PI*2*run)}) scale(1.13)">
      {@render whole('zucchini')}
      {#each [-34,-15,6,25,40] as dx,j (dx)}
        <path d="M{dx} -4 q-4 5 -1 6 q4 0 1 -6Z" fill="#d5efeb" stroke="#80a6a2" stroke-width=".7" opacity={ease(t,.19+(4-j)*.09,.28+(4-j)*.09)} />
      {/each}
    </g>
  {/each}
  {@render shower(164,34,65,flow)}
  {#each [-13,-5,7,13] as dx,i (dx)}
    {@const fall=(p*7+i*.23)%1}
    <path d="M{161+dx+dx*fall*.5} {120+fall*30} l{dx*.13} 5" fill="none" stroke="#a4ccd1" stroke-width="2.3" opacity={flow*(1-fall)} />
  {/each}
{:else if step === 6}
  {@const tilt=ease(p,.025,.23)-ease(p,.71,.88)}
  {@const wet=ease(p,.22,.71)}
  {@const away=ease(p,.78,.97)}
  <g transform="translate(149 135) scale(1.28 .99)">{@render bowl()}</g>
  <ellipse cx="149" cy="136" rx={82*Math.sqrt(wet)} ry={13.3*Math.sqrt(wet)} fill="#a6ced0" stroke="none" />
  {#each [120,176] as x,i (x)}
    <g transform="translate({x+2*wet} {126+2*i+4*wet}) rotate({i?7:-9}) scale(.88)">
      {@render tomato(0)}
    </g>
  {/each}
  <g transform="translate(149 136) scale({Math.sqrt(wet)})" opacity={wet}>
    <path d="M-82 0 Q-44 4 -11 1 T82 0 A82 13.3 0 0 1 -82 0Z" fill="#a5d6dd" fill-opacity=".52" stroke="none" />
    <path d="M-71 1 Q-48 4 -27 2 M2 1 Q22 -1 44 1" fill="none" stroke="#d7ece9" stroke-width="1.6" />
  </g>
  {@render stream(156,74,128,119,'#b4d7d8',5.5,ease(p,.19,.25)-ease(p,.69,.76))}
  <g opacity={1-away} transform="translate({156+47*away} {74-27*away}) rotate({-46*tilt}) scale(.70) translate(66 42)">
    {@render kettle(.84*(1-wet),1,p,`${id}-kettle`,tilt)}
  </g>
  <g opacity={wet*.86}>{@render steam(141,108,p)}</g>
{:else if step === 7}
  {@const onion=part(p,.61,.97)}
  <g transform="translate(-9 -8) scale(.63 .89)">{@render board()}</g>
  <g transform="translate(129 35) scale(.55 .78)">
    <OnionPrep action="peel" progress={onion} />
  </g>
  {#each [[73,87],[91,124]] as xy,i (xy)}
    {#if p<.13}<g opacity={.70*(1-ease(p,0,.13))}>{@render steam(xy[0],xy[1]-17,p)}</g>{/if}
    {@const t=part(p,.12+.244*i,.364+.244*i)}
    {@const peel=ease(t,.14,.83)}
    {@const knife=ease(t,.015,.14)-ease(t,.83,.97)}
    <g transform="translate({xy[0]} {xy[1]}) rotate({i?5:-6}) scale(.83)">
      {@render tomato(1)}
      {#if peel<1}
        <clipPath id="{id}-skin{i}"><rect x={-30+62*peel} y="-29" width="64" height="56" /></clipPath>
        <g clip-path="url(#{id}-skin{i})">{@render tomato(0)}</g>
      {/if}
      {#if peel>0}
        <g transform="translate({mix(-27,57,peel)} {-2+12*peel}) rotate({-23+43*peel}) scale({Math.sqrt(peel)})">
          <path d="M0 -7 C-9 -16 -18 -14 -16 -6 Q-15 -1 -7 0 Q-1 0 2 7 Q2 12 -5 13 Q-15 15 -19 7 Q-17 19 -5 18 Q9 18 9 8 Q8 2 -1 -4 Q-10 -7 -10 -10 Q-7 -13 0 -7Z" fill="#c4543e" stroke="#923f30" stroke-width="1.2" />
          <path d="M-13 -10 q-3 5 7 9 M-10 15 q8 3 13 -2" fill="none" stroke="#f29c72" stroke-width="1.5" />
        </g>
      {/if}
      {#if knife>0}<g opacity={knife}><ChefKnife transform="translate({mix(-24,29,peel)} {-4-22*(1-knife)}) rotate(-16) scale(.56) translate(48 22)" /></g>{/if}
    </g>
  {/each}
{:else if step === 8}
  {@const z=part(p,0,.365)}
  {@const tom=part(p,.365,.69)}
  {@const bulb=part(p,.69,.985)}
  <g transform="translate(-8 25) scale(.55 .54)"><ZucchiniCuts step={4} progress={z} /></g>
  <g transform="translate(154 25) scale(.54 .54)">
    {@render board()}
    {#each [97,200] as x,i (x)}
      <g transform="translate({x} 125) scale(.94)"><TomatoDice kind="tomato" progress={part(tom*2-i)} knife={tom*2>=i && tom*2<i+1 && p>=.365} /></g>
    {/each}
  </g>
  <g transform="translate(56 74) scale(.68 .69)">
    {#if bulb===0}{@render board()}{@render peeledOnion()}
    {:else if bulb<1}<OnionPrep action="dice" progress={bulb} />
    {:else}
      {@render board()}
      <clipPath id="{id}-onion-result"><rect x="93" y="113" width="96" height="50" /></clipPath>
      <g clip-path="url(#{id}-onion-result)"><OnionPrep action="dice" progress={1} /></g>
    {/if}
  </g>
{/if}
