<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './LambAndLemonSouvlakiPrep.svelte';
  import Grill from './LambAndLemonSouvlakiGrill.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { roast } from './BeefStewFood.svelte';
  import { timer } from './PadThai.svelte';
  import { chunks, dressing, lamb, lambBowl, stick } from './LambAndLemonSouvlakiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[76,119,158,198,243];
  const skewers=[-9,-3,3,9];
  const fatCap='M80 103Q84 89 99 86Q117 81 136 85Q160 79 181 84Q215 79 233 94Q209 87 181 90Q162 86 136 91Q112 86 98 92Q87 95 80 103Z';
</script>

{#snippet trim()}
  {@const trim=ease(p,.025,.21)}
  {@const away=ease(p,.21,.285)}
  {@const split=part(p,.306,.456)}
  {@const cuts=3*part(p,.495,.952)}
  {@const pass=Math.min(2,Math.floor(cuts))}
  {@const f=cuts-pass}
  {@render board()}
  <defs>
    <g id="{id}-leg">{@render roast()}</g>
    <g id="{id}-fat"><path d={fatCap} fill="#f2dfbe" stroke="#b08f79" stroke-width="1.3"/><path d="M94 90q13 -7 33 -4m19 -1q14 -4 27 -1m18 1q14 -3 25 1" stroke="#fff0d4" fill="none" stroke-width="1.8"/></g>
    <clipPath id="{id}-attached"><rect x={79+156*trim} y="77" width="162" height="36"/></clipPath>
    <clipPath id="{id}-trimmed"><rect x="77" y="77" width={2+156*trim} height="36"/></clipPath>
  </defs>
  {#each chunks as c (c.i)}
    {@const col=c.i%4}
    {@const row=Math.floor(c.i/4)}
    {@const cx=(edges[col]+edges[col+1])/2}
    {@const cy=row?131:98}
    {@const gap=ease(split,.1+.21*col,.24+.21*col)}
    {@const release=Math.min(col,2)+(row?.72:.46)}
    {@const free=ease(cuts,release,release+.19)}
    <clipPath id="{id}-block{c.i}"><rect x={edges[col]} y={row?115:79} width={edges[col+1]-edges[col]} height="36"/></clipPath>
    <g transform="translate({mix(cx,76+54*col,free)} {mix(cy+(row?3:-3)*gap,row?144:99,free)})">
      {#if free<1}<g transform="translate({-cx} {-cy})" opacity={1-free}><use href="#{id}-leg" clip-path="url(#{id}-block{c.i})"/></g>{/if}
      {#if free>0}<g transform="scale(1.13)" opacity={free}>{@render lamb(c.i,0)}</g>{/if}
    </g>
  {/each}
  {#if p<.30}
    {#if trim<1}<use href="#{id}-fat" clip-path="url(#{id}-attached)"/>{/if}
    <g transform="translate({-21*away} {-3*trim-24*away})" opacity={1-away}><use href="#{id}-fat" clip-path="url(#{id}-trimmed)"/></g>
    <g opacity={1-away}><ChefKnife transform="translate({79+156*trim} {100-13*Math.sin(Math.PI*trim)-7*trim-20*(1-ease(p,0,.025))}) scale(-.53 .53) translate(48 22)"/></g>
  {:else if p<.49}
    <g opacity={ease(p,.30,.306)-ease(p,.457,.49)}><ChefKnife transform="translate({76+166*split} {115-16*(1-ease(p,.30,.306))-18*ease(p,.456,.49)}) scale(-.55 .55) translate(48 22)"/></g>
  {:else}
    <g opacity={ease(p,.49,.5)-ease(p,.952,.99)}><ChefKnife transform="translate({mix(edges[pass+1],edges[Math.min(pass+2,3)],ease(f,.83,1))} {80+72*(part(f,.08,.71)-ease(f,.76,.98))}) rotate(-105) scale(.57) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet toss()}
  {@const tip=ease(p,.03,.20)}
  {@const clear=ease(p,.38,.52)}
  {@const stir=part(p,.45,.91)}
  {@const turn=2*Math.PI*stir}
  <g transform="translate(161 119) scale(1.25 1.12)">{@render bowl()}{@render dressing(1)}</g>
  {#if clear<1}<g transform="translate({112-86*clear} {54-37*clear}) rotate({14*tip}) scale(.59 .49) translate(-159 -122)" opacity={1-clear}>{@render board()}</g>{/if}
  {#each chunks as c (c.i)}
    {@const drop=ease(p,.10+.022*c.i,.255+.022*c.i)}
    {@const a=turn}
    {@const x=c.x*Math.cos(a)-2.5*c.y*Math.sin(a)}
    {@const y=c.y*Math.cos(a)+.21*c.x*Math.sin(a)}
    {@const flip=Math.sin(Math.PI*stir)*Math.max(0,Math.sin(2*turn+c.i*.63))}
    {@const bx=112+(c.i%4-1.5)*27-(c.i<4?-1:1)*2.5*tip}
    {@const by=52+(c.i<4?-9:9)+(c.i%4-1.5)*6.5*tip}
    <g transform="translate({mix(bx,161+1.25*x,drop)} {mix(by,119+1.12*y,drop*drop)-11*flip}) rotate({(1-drop)*14*tip+17*flip}) scale({mix(.65,c.size*1.25,drop)} {mix(.6,c.size*.98,drop)*(1-.18*flip)})">
      {@render lamb(c.i,ease(p,.245+.045*c.i,.48+.054*c.i))}
    </g>
  {/each}
  {#if p>.40 && p<.98}
    {@const inBowl=ease(p,.40,.48)-ease(p,.90,.98)}
    <g opacity={inBowl}><WoodenSpoon x={163+45*Math.cos(turn)+28*(1-inBowl)} y={120+9*Math.sin(turn)-35*(1-inBowl)} angle={33+15*Math.sin(turn)}/></g>
  {/if}
{/snippet}

{#snippet chill(remove:boolean)}
  {@const cover=remove?1:ease(p,.045,.30)}
  {@const shelf=remove?1-ease(p,.13,.61):ease(p,.35,.72)}
  {@const open=remove?ease(p,0,.13)-ease(p,.61,.75):1-ease(p,.72,.82)}
  {@const clockStart=remove?.62:.82}
  {@const elapsed=ease(p,clockStart,.975)}
  <clipPath id="{id}-cabinet"><path d="M0 0H320V58H276V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate(72 157) scale(.49 .29) translate(-160 -117)">{@render board()}</g>
  <g transform="translate({mix(77,217,shelf)} {mix(128,115,shelf)-11*Math.sin(Math.PI*shelf)}) scale({mix(.89,.55,shelf)} {mix(.81,.44,shelf)})">
    {@render lambBowl()}
    <g transform="translate(0 {-57*(1-cover)}) rotate({-9*(1-cover)})">{@render film()}</g>
  </g>
  <g transform="matrix({mix(-1,.30,open)} {.105*open} 0 1 276 60)">
    <path d="M0 0H116V112H0Z M9 9V103H107V9Z" fill="#dbe6db" fill-rule="evenodd"/>
    <rect x="9" y="9" width="98" height="94" fill="#c6e1de" fill-opacity=".29" stroke="#90aaa5" stroke-width="1.5"/>
    <path d="M98 22l-14 16m18 -7 -8 9" fill="none" stroke="#ecf4e9" stroke-width="2.4"/>
    <path d="M110 32v26" stroke="#758b88" stroke-width="4"/>
  </g>
  {#if p>clockStart}
    <g transform="translate(16 18) scale(.88)" opacity={ease(p,clockStart,clockStart+.045)}>{@render timer(remove?'30 min':'≥ 2 h',elapsed)}</g>
  {/if}
  {#if remove && p<.61}
    <g transform="translate(108 39)" opacity={1-ease(p,.31,.61)}><path d="M8 -12q-13 0 -14 12q-1 13 14 15q-10 -9 0 -27Z" fill="#dfce91" stroke="#aa995f" stroke-width="1.2"/><path d="m14 -7 1 3 3 .3 -2.6 2 1 3 -2.9 -1.6 -2.6 1.5 .6 -3 -2.3 -2 3 -.3Z" fill="#f5dda1" stroke="none"/></g>
  {/if}
{/snippet}

{#snippet soak()}
  {@const drop=ease(p,.08,.77)}
  <g transform="translate(160 118) scale(1.67 .98)">{@render bowl()}<ellipse rx="63.2" ry="13.5" fill="#98c8cb" stroke="#75a8ae" stroke-width="1"/></g>
  {#each skewers as dy,i (dy)}
    {@const lower=ease(p,.09+i*.07,.57+i*.065)}
    <g transform="translate({151+9*lower} {66+dy*.66+dy*.34*lower+52*lower}) rotate({-17*(1-lower)+dy*.085}) scale(.99)" opacity={1-.37*ease(lower,.82,1)}>{@render stick()}</g>
  {/each}
  <g fill="none" stroke="#d7eeeb" stroke-width="1.8" opacity={.32+.65*drop}>
    <path d="M66 116q6 -4 20 -6m61 19q21 2 45 -.9m29 -18q11 .4 20 3"/>
    {#each [0,1,2,3] as i (i)}
      {@const wave=part(p,.49+.067*i,.73+.067*i)}
      {#if wave>0 && wave<1}<ellipse cx={94+i*29} cy={117+i} rx={6+13*wave} ry={1.4+3.1*wave} opacity={Math.sin(Math.PI*wave)}/>{/if}
    {/each}
  </g>
{/snippet}

<g stroke="#433c32" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=6}<Prep {step} progress={p}/>
  {:else if step===7}{@render trim()}
  {:else if step===8}{@render toss()}
  {:else if step===9}{@render chill(false)}
  {:else if step===10}{@render soak()}
  {:else if step===11}{@render chill(true)}
  {:else if step>=12 && step<=17}<Grill {step} progress={p}/>{/if}
</g>
