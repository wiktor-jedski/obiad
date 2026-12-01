<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BengaliChickenCurryWithPotatoesPrep.svelte';
  import Serve from './BengaliChickenCurryWithPotatoesServe.svelte';
  import OilScene from './RiceWithMincedMeatAndBroccoli.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fork, measuringCup } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { ease, part, mix, spoon, onionDie } from './ZucchiniKitchen.svelte';
  import { masala, pieces, morsel, cilantro, herbs } from './BengaliChickenCurryWithPotatoesFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const onions=sites(39), tomatoes=sites(24), pasteBits=sites(25);
  const spices=['#b43e28','#c79639','#906346','#e5ac2e','#997344'];
  const spiceX=[95,122,149,174,199];
  const chickenCount=pieces.filter(s=>!s.potato).length;
  const potatoCount=pieces.length-chickenCount;
  const chickenRank=pieces.map((s,i)=>pieces.slice(0,i).filter(q=>q.potato===s.potato).length);
  const labels:Record<number,string>={5:'5 min',6:'5 min',7:'5–10 min',8:'5 min',10:'20 min',11:'10 min'};
  const stir=$derived(step===5 ? part(p,.27,.95) : step===6 ? part(p,.35,.95) : step===7 ? part(p,.40,.96) : step===8 ? part(p,.57,.97) : step===10 ? (p<.30?part(p,.035,.28):part(p,.40,.65)) : 0);
  const orbit=$derived(part(stir,.1,.86)*Math.PI*2*(step===10?1:1.75));
  const swing=$derived(Math.sin(orbit)*Math.sin(Math.PI*part(stir,.1,.86)));
  const soft=$derived(step===5 ? ease(p,.32,.94) : +(step>5));
  const paste=$derived(step===6 ? ease(p,.39,.87) : +(step>6));
  const pulp=$derived(step===7 ? ease(p,.44,.95) : +(step>7));
  const spice=$derived(step===8 ? ease(p,.59,.94) : +(step>8));
  const cooked=$derived(step===10 ? ease(p,.12,.74) : +(step>10));
  const coating=$derived(.12*(step===9?ease(p,.79,.98):+(step>9))+.36*cooked);
  const heat=$derived(step<7 ? .77 : step===7 ? mix(.77,.49,ease(p,.02,.17)) : .49);
</script>

{#snippet onionLayer()}
  {@const load=step===5?part(p,0,.32):1}
  {#if load<1}{@render feeder(load)}{/if}
  <g opacity={1-.68*pulp}>
    {#each onions as s (s.i)}
      {@const a=swing*(.7+.15*(s.i%3))}
      {@const x=146+80*(s.x*Math.cos(a)-s.y*Math.sin(a))}
      {@const y=120+22*(s.x*Math.sin(a)+s.y*Math.cos(a))}
      <g transform={transfer(load,s.i,onions.length,x,y,s.angle+20*swing,1.04)}>
        <g transform="scale({1+.1*soft} {1-.30*soft})" opacity={1-.36*soft}>{@render onionDie()}</g>
      </g>
    {/each}
  </g>
{/snippet}

{#snippet pasteDollop()}
  <path d="M-12 1 q0 -6 6 -6 q0 -5 5 -4 q6 -3 8 3 q5 0 6 6 q-1 5 -10 6 q-13 1 -15 -5Z" fill="#d5b267" stroke="#9f814c" stroke-width="1.3" />
  <path d="M-8 -1 q3 -4 6 -3 M1 1 l4 -2 M6 2 l2 -1" stroke="#f3dc98" stroke-width="1.5" fill="none" />
{/snippet}

{#snippet gingerGarlic()}
  {@const tip=ease(p,.075,.22)}
  {@const drop=ease(p,.22,.35)}
  {@const leave=ease(p,.29,.45)}
  {@const x=145+8*tip}
  {@const y=56+14*tip}
  {#if leave<1}<g transform="translate({x+96*leave} {y-86*leave}) rotate({-46*tip}) scale(.97)">{@render spoon()}</g>{/if}
  {#if paste<1}<g transform="translate({x-6*drop+10*swing*paste} {mix(y-3,119,drop)}) rotate({-39*tip*(1-drop)}) scale({.94+.65*paste} {.88-.60*paste})" opacity={1-paste}>{@render pasteDollop()}</g>{/if}
{/snippet}

{#snippet tomatoesIn()}
  {@const load=part(p,.12,.46)}
  {#if load<1}{@render feeder(load)}{/if}
  {#each tomatoes as s (s.i)}
    {@const a=.79*swing}
    {@const x=146+74*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y=120+22*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform={transfer(load,s.i,tomatoes.length,x,y,s.angle*.55,1.04)} opacity={1-pulp}>
      <g transform="scale({1+.36*pulp} {1-.65*pulp})">{@render chunk('tomato')}</g>
    </g>
  {/each}
{/snippet}

{#snippet season()}
  {#each spices as color,j (color)}
    {@const t=(p-.012-j*.111)/.117}
    {@const heap=ease(t,.47,.86)}
    {@const x=spiceX[j]}
    {@const y=118+(j%2?7:-4)}
    {#if t>=0 && spice<1}
      <g opacity={1-spice} transform="translate({swing*7*spice} 0)">
        {@render powder(t,x,y,color,true)}
        {#if heap>0}<path transform="translate({x} {y}) scale({heap*(1+spice)} {heap*(1-.5*spice)})" d="M-10 1 Q-8 -2 -5 -3 Q-2 -6 1 -5 Q6 -4 9 0 Q11 3 2 4 Q-8 4 -10 1Z" fill={color} stroke="#845432" stroke-width=".65" />{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet chickenAndPotatoes()}
  {@const chickenLoad=step===9?part(p,0,.51):1}
  {@const potatoLoad=step===9?part(p,.45,.97):1}
  {#if chickenLoad<1}{@render feeder(chickenLoad)}{/if}
  {#if potatoLoad<1}<g transform="translate(320 0) scale(-1 1)">{@render feeder(potatoLoad)}</g>{/if}
  {#each pieces as s (s.i)}
    {@const a=swing*.55}
    {@const x=146+(s.x-146)*Math.cos(a)-(s.y-120)*3*Math.sin(a)}
    {@const y=120+(s.x-146)/3*Math.sin(a)+(s.y-120)*Math.cos(a)}
    <g transform={s.potato?'translate(320 0) scale(-1 1)':undefined}>
      <g transform={transfer(s.potato?potatoLoad:chickenLoad,chickenRank[s.i],s.potato?potatoCount:chickenCount,s.potato?320-x:x,y,s.angle+14*swing,s.size)}>
        {@render morsel(s.potato,cooked,coating)}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet scatterLeaves()}
  {@const t=part(p,0,.50)}
  {@const tip=ease(t,.03,.24)}
  {@const gone=ease(t,.82,1)}
  {@const a=-70*tip*Math.PI/180}
  {@const lipX=194-93*ease(t,.19,.72)}
  {@const lipY=61+3*Math.sin(t*12)*tip}
  {#if gone<1}<g transform="translate({lipX+64*gone} {lipY-120*gone}) rotate({-70*tip}) scale(.80) translate(27 25)">{@render measuringCup(0)}</g>{/if}
  {#each herbs as s (s.i)}
    {@const release=.20+s.i/herbs.length*.48}
    {@const slide=1-ease(t,release-.14,release)}
    {@const fall=part(t,release,release+.19)}
    {@const dx=(27+s.x*12)*.80*slide}
    {@const dy=(32+s.y*7)*.80*slide}
    <g transform="translate({mix(lipX+dx*Math.cos(a)-dy*Math.sin(a),146+s.x*80,fall)} {mix(lipY+dx*Math.sin(a)+dy*Math.cos(a),118+s.y*22,fall*fall)}) rotate({s.angle+42*Math.sin(Math.PI*fall)}) scale({mix(.65,.94,fall)})">{@render cilantro(s.i,ease(p,.54,.97))}</g>
  {/each}
{/snippet}

{#snippet stirSpoon()}
  {@const enter=ease(stir,0,.10)}
  {@const leave=ease(stir,.86,1)}
  {#if stir>0 && stir<1}
    <g opacity={enter*(1-leave)}><WoodenSpoon x={146+53*Math.cos(orbit)} y={120+13*Math.sin(orbit)-24*(1-enter+leave)} angle={24+19*Math.cos(orbit)} /></g>
  {/if}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} progress={p} />
  {:else if step===4}<OilScene step={11} progress={p} />
  {:else if step>=5 && step<=11}
    {@render burner(146,169,heat)}<Skillet />
    {@render oil(.57*2**.68,1,p)}
    {@render onionLayer()}
    {#if paste>0}
      <g opacity={paste*(1-.9*pulp)} fill="#e2c47d" stroke="none">
        {#each pasteBits as s (s.i)}<path d="M-2.8 -.5 q2 -2.4 5 -.8 l.8 1.7 q-3 1.5 -5.8 -.9Z" transform="translate({mix(148,146+74*s.x,paste)+5*swing} {mix(120,119+18*s.y,paste)}) rotate({s.angle+26*swing})" />{/each}
      </g>
    {/if}
    {#if step===6}{@render gingerGarlic()}{/if}
    {#if pulp>0}<g transform="translate(146 120)">{@render masala(pulp,spice,cooked)}</g>{/if}
    {#if step===7}{@render tomatoesIn()}{/if}
    {#if step===8}{@render season()}{/if}
    {#if step>=9}{@render chickenAndPotatoes()}{/if}
    {#if step===11}{@render scatterLeaves()}{/if}
    {@render bubbles(p,146,121,82,22,step>=9?.78:step===7?.44*pulp:.23*soft)}
    {#if soft>0}<g opacity={soft*(step<7?.38:.73)}>{@render steam(141,94,p)}</g>{/if}
    {@render stirSpoon()}
    {#if step===10}
      {@const press=ease(p,.65,.71)-ease(p,.75,.80)}
      {#if press>0}<g transform="translate(100 {101+32*press}) rotate(-39) scale(.82)" opacity={Math.min(1,press*3)}>{@render fork()}</g>{/if}
      {@render thermometer(part(p,.14,1),'74°C')}
    {/if}
    {#if labels[step]}
      {@const elapsed=step===10 ? part(p,.01,.77) : part(p,step===11?.48:step===8?.55:step===7?.42:.28,.96)}
      {#if elapsed>0}<g transform="translate({step===10?235:215} 0)" opacity={ease(elapsed,0,.13)}>{@render timer(labels[step],elapsed)}</g>{/if}
    {/if}
  {:else if step===12}<Serve progress={p} />{/if}
</g>
