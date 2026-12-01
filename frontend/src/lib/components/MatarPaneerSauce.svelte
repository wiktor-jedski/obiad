<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { steam,plate } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cupPour,bubbles } from './OssobucoFood.svelte';
  import { powder,fond } from './CurryRiceWithChickenFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { feeder,transfer } from './PotatoSaladFood.svelte';
  import { ring,seasoning,panX,panY } from './ChickenHandiFood.svelte';
  import { pea } from './ChickenGratinFood.svelte';
  import { part,ease,mix,spoon } from './ZucchiniKitchen.svelte';
  import { cube,cubes,peas,sauce } from './MatarPaneerFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const aromatics=sites(27), tomatoGroup=sites(4);
  const spices=['#996a3b','#e4aa27','#bc9054'];
  const centers=[[107,113],[162,108],[189,125],[129,131]];
  const stir=$derived(step===9?part(p,.61,.955):step===12?part(p,.29,.71):step===14?part(p,.46,.96):0);
  const turn=$derived(part(stir,.09,.91)*Math.PI*2*(step===14?1:1.75));
  const spin=$derived(.90*Math.sin(turn)*Math.sin(Math.PI*part(stir,.09,.91)));
  const mash=$derived(4*part(p,.30,.895));
  const joined=$derived(ease(p,.85,.96));
  const simmer=$derived(step===11?ease(p,.12,.95):+(step>11));
  const water=$derived(step===12?ease(p,.17,.67):+(step>12));
</script>

{#snippet fryAromatics()}
  {@const load=step===9?part(p,0,.24):1}
  {@const toasted=step===9?ease(p,.59,.94):1}
  {#if load<1}{@render feeder(load)}{/if}
  {#each aromatics as a (a.i)}
    <g transform={transfer(load,a.i,aromatics.length,panX(71*a.x,17*a.y,spin),panY(71*a.x,17*a.y,spin),a.angle+18*spin,.80)}>
      {#if a.i%3===0}{@render ring(a.i)}{:else}<path d="M-7 1q2 -3 5 -1t6 -2" fill="none" stroke="#ae8144" stroke-width="3.2"/><path d="M-7 .5q2 -3 5 -1t6 -2" fill="none" stroke="hsl({46-9*toasted} 64% {77-9*toasted}%)" stroke-width="2"/>{/if}
    </g>
  {/each}
  {#each spices as col,i (col)}
    {@const start=.19+i*.14}
    {@const t=step===9?(p-start)/.15:1}
    {@const disperse=step===9?ease(stir,.11,.73):1}
    {@const x=112+33*i}
    {@const y=117+(i%2)*7}
    {#if t>=0}
      {#if disperse<1}<g opacity={1-disperse}>{@render powder(t,x,y,col,true)}
        <path transform="translate({x} {y}) scale({ease(t,.44,.84)})" d="M-10 1q2 -4 5 -4q5 -5 9 -.5l7 4q-5 5 -21 .5Z" fill={col} stroke="#996b37" stroke-width=".7"/>
      </g>{/if}
      {#if disperse>0}<g fill={col} stroke="none" opacity={disperse}>
        {#each aromatics as a (a.i)}<ellipse cx={mix(x,panX(73*a.y,16*a.x,spin+i),disperse)} cy={mix(y,panY(73*a.y,16*a.x,spin+i),disperse)} rx="2.3" ry="1.1"/>{/each}
      </g>{/if}
    {/if}
  {/each}
{/snippet}

{#snippet tomatoes()}
  {@const t=part(p,.01,.305)}
  {#if t<1}{@render feeder(t)}{/if}
  {#each centers as center,i (center)}
    {@const smashed=ease(mash,i+.31,i+.66)}
    {#if smashed>0 && joined<1}<g transform="translate({center[0]} {center[1]}) scale({Math.sqrt(smashed)})" opacity={1-joined}>
      <path d="M-36 0q1 -6 15 -7q7 -3 17 -2q18 -2 32 5q6 5 -3 9q-10 6 -23 3q-18 4 -34 -3Z" fill="#c66142" stroke="#b45137" stroke-width="1.2"/>
      <path d="m-21 -.5q7 -3 13 -2m14 7 11 -2" fill="none" stroke="#dd8d62" stroke-width="1.7"/>
    </g>{/if}
    {#each tomatoGroup as s (s.i)}
      {@const crushed=ease(mash,i+.31+s.i*.035,i+.61+s.i*.035)}
      {#if crushed<1}<g transform={transfer(t,4*i+s.i,16,center[0]+s.x*(17+8*crushed),center[1]+s.y*6,s.angle,.76)} opacity={1-crushed}>
        <g transform="scale({1+.49*crushed} {1-.78*crushed})">
          <path d="M-12 -4Q-4 -11 11 -7L6 8Q-6 10 -12 -4Z" fill="#efa385" stroke="#a96550" stroke-width="1.3"/>
          <path d="M-10 -4Q-3 -8 9 -6L4 -1Q-3 -1 -10 -4Z" fill="#db8164" stroke="none"/>
          <path d="m-4 -4 1.8 -.5m4 -.1 1.4 -.6" stroke="#ffe2a4" stroke-width="1.4"/>
        </g>
      </g>{/if}
    {/each}
  {/each}
  {#if joined>0}<g transform="translate(146 120)" opacity={joined}>{@render sauce(1,0,0)}</g>{/if}
  {#if p>=.285 && p<.949}
    {@const n=Math.min(3,Math.floor(mash))}
    {@const f=mash-n}
    {@const next=centers[Math.min(n+1,3)]}
    {@const travel=ease(f,.77,1)}
    {@const press=ease(f,.04,.32)-ease(f,.66,.80)}
    {@const x=mix(centers[n][0],next[0],travel)+6*ease(f,.32,.61)*(1-travel)}
    {@const y=mix(centers[n][1],next[1],travel)-23*(1-press)}
    <g transform="translate({x} {y}) rotate({-17+13*press}) scale(1.04)" opacity={ease(p,.285,.315)-ease(p,.898,.949)}>
      {@render spoon()}<ellipse rx="14.3" ry="7.9" transform="rotate(-21)" fill="#a2b3b0" stroke="#718b8a" stroke-width="1"/><path d="M-9 2q3 -6 12 -6" stroke="#e1e9dd" stroke-width="2.2" fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet stirSpoon()}
  {#if stir>0 && stir<1}
    {@const dip=ease(stir,0,.09)-ease(stir,.91,1)}
    <g opacity={dip}><WoodenSpoon x={146+50*Math.cos(turn)} y={121+13*Math.sin(turn)-23*(1-dip)} angle={22+16*Math.cos(turn)}/></g>
  {/if}
{/snippet}

{#snippet peaLayer()}
  {@const t=step===13?part(p,.01,.47):1}
  {#if t<1}{@render feeder(t)}{/if}
  {#each peas as a (a.i)}<g transform={transfer(t,a.i,peas.length,panX(76*a.x,15*a.y,spin),panY(76*a.x,15*a.y,spin),a.angle+12*spin,.93)}>{@render pea()}</g>{/each}
{/snippet}

{#snippet returnPaneer()}
  {@const t=step===14?part(p,.01,.52):1}
  {@const angle=33*ease(t,.015,.25)}
  {@const rad=angle*Math.PI/180}
  {@const exit=ease(t,.83,1)}
  {#if t<1}<g transform="translate({123-145*exit} {64-16*exit}) rotate({angle}) scale(.66) translate(-50 0)">{@render plate()}{@render paper(1)}</g>{/if}
  {#each cubes as a,i (a)}
    {@const at=.24+i*.054}
    {@const slide=1-ease(t,at-.17,at)}
    {@const drop=ease(t,at,at+.18)}
    {@const dx=(-50-33+(i%4)*22)*.66*slide}
    {@const dy=(i<4?-7:7)*.66*slide}
    {@const x=mix(123+dx*Math.cos(rad)-dy*Math.sin(rad),panX(a[0],a[1],spin),drop)}
    {@const y=mix(64+dx*Math.sin(rad)+dy*Math.cos(rad),panY(a[0],a[1],spin),drop*drop)}
    <g transform="translate({x} {y}) rotate({(i%3-1)*7+angle*(1-drop)+spin*12}) scale({mix(.62,1.01,drop)})">{@render cube(1,Math.PI,.64*(step===14?ease(stir,.13,.86):1))}</g>
  {/each}
{/snippet}

{@render burner(146,169,step<=10?.60:step===11?mix(.60,.34,ease(p,.02,.22)):.34)}<Skillet/>
{@render oil(.49,1,p)}<g opacity=".66">{@render fond()}</g>
{#if step===9 || step===10}<g opacity={step===10?1-joined:1}>{@render fryAromatics()}</g>{/if}
{#if step===9}
  {@render bubbles(p,146,120,67,16,.48*ease(p,.09,.29))}{@render stirSpoon()}
  <g transform="translate(151 96)">{@render steam(p,.48*ease(p,.61,.91))}</g>
  {#if stir>0}<g opacity={ease(stir,0,.12)}>{@render clock(251,55,'1 min',stir)}</g>{/if}
{:else if step===10}{@render tomatoes()}
{:else}
  <g transform="translate(146 120)">{@render sauce(1,simmer,water,spin)}</g>
  {#if step===12}
    {@const t=part(p,0,.42)}
    {@const puddle=ease(t,.23,.72)-ease(stir,.10,.64)}
    {#if puddle>0}<g transform="translate({156+11*spin} 121) scale({puddle})"><path d="M-21 0q.5 -4 15 -5q12 -3 24 1q8 6 -3 7q-20 4 -36 -3Z" fill="#d5b19a" fill-opacity=".87" stroke="#dcab7b" stroke-width="1.2"/></g>{/if}
    {#if t<1}<g opacity={1-ease(t,.86,1)}>{@render cupPour(t,149,67,156,121,'#aeced1',.28,.73)}</g>{/if}
    {@render stirSpoon()}
    {#if p>=.67}<g opacity={1-.77*ease(p,.92,1)}>{@render seasoning('salt',part(p,.67,.95),151,119,0,0,true)}</g>{/if}
  {/if}
  {#if step>=13}{@render peaLayer()}{/if}
  {#if step>=14}{@render returnPaneer()}{/if}
  {@render bubbles(p,146,120,step===11?74-8*simmer:73,14,step===13?.21+.63*ease(p,.39,.61):step===11?.37+.32*simmer:.31)}
  <g transform="translate(147 97)">{@render steam(p,step===11?.31+.54*simmer:step===13?.33+.45*ease(p,.39,.62):.41)}</g>
  {#if step===14}{@render stirSpoon()}{/if}
  {#if step===15}{@render seasoning('garam',part(p,.02,.96),146,119,0,0,true)}{/if}
  {#if step===11}{@render clock(244,56,'5 min',part(p,.05,.97))}
  {:else if step===13 && p>.40}<g opacity={ease(p,.40,.48)}>{@render clock(244,56,'2 min',part(p,.41,.95))}</g>{/if}
{/if}
