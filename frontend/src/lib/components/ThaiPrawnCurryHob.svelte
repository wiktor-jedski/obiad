<svelte:options namespace="svg" />
<script lang="ts">
  import WarmOil from './LasagneHob.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Serve, { prawns, scooped, arrange, closer } from './ThaiPrawnCurryServe.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { spoon, bowl, onionDie, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { chopped } from './BeefRendangFood.svelte';
  import { paste, bubbles } from './OssobucoFood.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { prawn, prawnInk } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const id = $props.id();
  const aromatics = sites(38), tomatoes = sites(18);
  const load = $derived(step===3 ? part(p,0,.4) : 1);
  const soft = $derived(step===3 ? ease(p,.40,.91) : 1);
  const coat = $derived(step===4 ? ease(p,.42,.80) : Number(step>4));
  const tomatoCan = $derived(step===5 ? part(p,0,.41) : Number(step>5));
  const creamCan = $derived(step===5 ? part(p,.40,.66) : Number(step>5));
  const tomato = $derived(ease(tomatoCan,.25,.83));
  const cream = $derived(ease(creamCan,.30,.78));
  const blend = $derived(step===5 ? ease(p,.67,.91) : Number(step>5));
  const rolling = $derived(step===6 ? ease(p,.02,.28)-ease(p,.42,.56) : 0);
  const reduced = $derived(step===6 ? ease(p,.51,.95) : Number(step>6));
  const thin = $derived(step===7 ? ease(p,.45,.80) : Number(step>7));
  const sauce = $derived(`hsl(${12+7*blend} ${65-3*blend}% ${47+11*blend-7*reduced+2*thin}%)`);
  const fry = $derived(step===3 ? part(p,.37,.97) : step===4 ? part(p,.39,.86) : step===5 ? part(p,.65,.97) : step===7 ? part(p,.60,.97) : 0);
  const turn = $derived(4*Math.PI*ease(fry,.095,.90));
  const swirl = $derived(Math.sin(turn)*.60);
  const carried = $derived(step===8 ? part(p,0,.42) : Number(step===9));
  const cooked = $derived(step===8 ? ease(p,.41,.78) : Number(step===9));
  const gentle = $derived(step===6 ? ease(p,.06,.33)*(.32+.68*rolling) : step>=7 ? .37 : 0);
  const heat = $derived(step===6 ? 1-.64*ease(p,.41,.53) : .36);
  const service = $derived(step===9 ? arrange(p) : 0);
  const close = $derived(step===9 ? closer(p) : 0);
  const panZoom = $derived(1-.30*service);
  const panX = $derived(mix(146,77,service)-200*close);
  const panY = $derived(mix(120,90,service));
</script>

{#snippet choppedBase()}
  {#if step===3 && load<1}<g transform={tipPose(load,132,72,41,71)}>{@render bowl()}</g>{/if}
  {#each aromatics as s (s.i)}
    {@const dx = 63*(s.x*Math.cos(swirl)-s.y*Math.sin(swirl))}
    {@const dy = 10*(s.x*Math.sin(swirl)+s.y*Math.cos(swirl))}
    <g transform={feedPose(load,132,72,41,s.x,s.y,s.i/37,146+dx,120+dy)}>
      <g transform="rotate({s.angle + 18*swirl}) scale({s.i%4===0 ? .43 : .71} {(s.i%4===0 ? .39 : .71)*(1-.28*soft)})" opacity={1-.24*soft}>
        {#if s.i%4===0}{@render chopped('ginger',s.i)}{:else}{@render onionDie()}{/if}
        {#if coat>0}<path d="M-4 -1l3 1 5 -2v3L0 4l-4 -2Z" fill="#b35230" stroke="none" opacity={.88*coat}/>{/if}
      </g>
    </g>
  {/each}
{/snippet}

{#snippet curryPaste()}
  {#each [134,160] as tx,i (tx)}
    {@const t = step===4 ? part(p,i*.185,.205+i*.185) : 1}
    {@const take = ease(t,.08,.28)}
    {@const tip = ease(t,.23,.47) - ease(t,.66,.85)}
    {@const fall = part(t,.42,.68)}
    {@const exit = ease(t,.70,1)}
    {@const x = tx+38*(1-take)}
    {@const y = 71-15*(1-take)}
    {#if step===4 && p>=i*.185 && t<1}
      <g transform="translate({x+74*exit} {y-28*exit}) rotate({-40*tip}) scale(.72)" opacity={1-exit}>{@render spoon()}</g>
    {/if}
    {#if (step>4 || p>=i*.185) && coat<1}
      <g transform="translate({mix(x,tx-3+26*swirl,fall)} {mix(y-3,120+i*3,fall*fall)}) rotate({-27*tip*(1-fall)}) scale({.48+.65*coat} {.45-.20*coat})" opacity={1-coat}>{@render paste()}</g>
    {/if}
  {/each}
{/snippet}

{#snippet canPour(t:number,coconut:boolean)}
  {@const tip = ease(t,.06,.28)-ease(t,.78,.94)}
  {@const exit = ease(t,.83,1)}
  {@const enter = ease(t,0,.115)}
  {@const x = coconut ? 172 : 132}
  {@const y = coconut ? 71 : 65}
  {@const head = ease(t,.23,.30)}
  {@const tail = ease(t,.73,.81)}
  {#if head>tail}<path d="M{x} {y}Q{x+3} {y+14} {x} 120" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={coconut?'#fff1d2':'#b9472c'} stroke-width={coconut?5.8:8.4}/>{/if}
  {#if t<1}
    <g transform="translate({x-20*(1-enter)-55*exit} {y-8*(1-enter)-38*exit}) rotate({113*tip}) scale({coconut?.73:.97}) translate(-19 0)" opacity={(coconut?enter:1)*(1-exit)}>
      {#if coconut}{@render tin('coconut',1-ease(t,.25,.78))}{:else}{@render openedCan('tomato',1-ease(t,.25,.78))}{/if}
    </g>
  {/if}
{/snippet}

{#snippet tomatoSauce()}
  {@const rx = (82-3*reduced+2*thin)*Math.sqrt(tomato)}
  {@const ry = (16.4-2.4*reduced+1.6*thin)*Math.sqrt(tomato)}
  {@const cx = mix(132,146,tomato)}
  {@const level = 120+1.1*(reduced-thin)}
  {#if tomato>0}<ellipse cx={cx} cy={level} {rx} {ry} fill={sauce} stroke="#aa5331" stroke-width="1" />{/if}
  {#each tomatoes as s (s.i)}
    {@const release = .24+.45*s.i/(tomatoes.length-1)}
    {@const fall = part(tomatoCan,release,release+.14)}
    {@const drift = ease(tomatoCan,release+.14,1)}
    {@const x = 146+70*(s.x*Math.cos(swirl)-s.y*Math.sin(swirl))}
    {@const y = level+11*(s.x*Math.sin(swirl)+s.y*Math.cos(swirl))}
    {#if tomatoCan>=release}
      <g transform="translate({mix(132,mix(132+5*s.x,x,drift),fall)} {mix(65,mix(120+1.8*s.y,y,drift),fall*fall)}) rotate({s.angle+swirl*29}) scale({.60-.16*reduced} {.52-.19*reduced})" opacity={1-.22*blend}>{@render chunk('tomato',s.i,1)}</g>
    {/if}
  {/each}
  {#if cream>0 && blend<1}
    <g transform="translate({172-24*blend+9*swirl} 120) scale({Math.sqrt(cream)})" opacity={1-blend}>
      <ellipse rx={13+18*blend} ry={4.5-2*blend} fill="#fff1d2" stroke="#e9cba4" stroke-width="1" />
      <path d="M-10 2q-15 5 -24 0q-4 -4 6 -6m22 8q18 1 20 -4" transform="scale({.4+blend} 1)" fill="none" stroke="#ffe0b6" stroke-width={1+2*blend}/>
    </g>
  {/if}
  {#if reduced>0}
    <g transform="translate(146 {level})" fill="none" stroke-linecap="round">
      <path d="M-66 -3q12 -6 22 -5m63 17q15 1 22 -3m-30 -13q6 -2 14 -.5" stroke="#a95232" stroke-width={1.2+1.3*(1-thin)} opacity={.75*reduced}/>
      <path d="M-57 2q8 -3 13 -2m26 5q7 1 15 -1m41 -6 9 -2" stroke="#f2a76e" stroke-width="1.7" opacity={.76*reduced}/>
    </g>
  {/if}
{/snippet}

{#snippet water()}
  {@const drag = ease(p,.045,.235)}
  {@const refill = ease(p,.43,.65)}
  {#if drag > refill}
    <path d="M99 121 Q141 111 183 121" pathLength="1" stroke-dasharray="{drag-refill} 2" stroke-dashoffset={-refill} fill="none" stroke="#e79a62" stroke-width={7*(1-refill)} />
    <path d="M99 121 Q141 111 183 121" pathLength="1" stroke-dasharray="{drag-refill} 2" stroke-dashoffset={-refill} fill="none" stroke="#905936" stroke-width={4*(1-refill)} />
  {/if}
  {#if p < .30}
    {@const dip = ease(p,0,.045)-ease(p,.235,.30)}
    <g opacity={Math.min(1,3*dip)}><WoodenSpoon x={99+84*drag} y={121-20*drag*(1-drag)-30*(1-dip)} angle={15+17*drag} /></g>
  {/if}
  {@const t = part(p,.29,.64)}
  {@const enter = ease(t,0,.17)}
  {@const tip = ease(t,.12,.37)-ease(t,.58,.85)}
  {@const exit = ease(t,.76,1)}
  {@const x = 174+50*(1-enter)+70*exit}
  {@const y = 67-22*(1-enter)-34*exit}
  {@const head = ease(t,.36,.43)}
  {@const tail = ease(t,.54,.61)}
  {#if t>0 && t<1}
    {#if head>tail}<path d="M{x} {y}Q168 83 165 119" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} stroke="#9cced2" stroke-width="4.2" fill="none" />{/if}
    <g transform="translate({x} {y}) rotate({-43*tip}) scale(.72) translate(66 42)" opacity={enter*(1-exit)}>{@render kettle(.70-.14*ease(t,.37,.60),1,p,id+'-water',tip)}</g>
  {/if}
  {#if p>.44 && p<.85}
    {@const pool = ease(p,.44,.49)-ease(p,.63,.85)}
    <ellipse cx={165+swirl*16} cy="119.5" rx={16*pool} ry={3.7*pool} fill="#efb781" opacity=".8" stroke="#e29c68" stroke-width="1"/>
  {/if}
{/snippet}

{#snippet seafood()}
  {#if carried<1}<g transform={tipPose(carried,139,70,44,71)}>{@render bowl()}</g>{/if}
  {#each prawns as site,i (site)}
    {@const fall = part(carried,.24+.36*i/7,.43+.36*i/7)}
    {#if step!==9 || !scooped(p,i)}
      <g transform="{feedPose(carried,139,70,44,site[0]/67,site[1]/11,i/7,146+site[0],120+site[1])} rotate({site[2]}) scale({mix(.49,i===7?.85:.70,fall)} {mix(.39,i===7?.65:.55,fall)})">
        {@render prawn(id)}
        {#if cooked<1}<g opacity={(1-cooked)*(1-.67*fall)} fill="#eff8fa" stroke="#a5c1c6" stroke-width=".65"><path d="m-10 -6 3 -3 3 2 -1 3 -4 1Z m15 0 2 -2 2 1 -1 3 -2 0Z"/><path d="m5 -12 2 -1 1 2 -2 1Z"/></g>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{@render prawnInk(id,cooked)}
<g transform="translate({panX} {panY}) scale({panZoom}) translate(-146 -120)">
  {#if step<=5}<WarmOil step={3} progress={1} />
  {:else}
    {@render burner(146,184,heat*(1-service))}
    <g transform="translate(146 120) scale(1.40 1.13)">{@render saucepan(id,0,'')}</g>
  {/if}
  {#if step<=5 && tomato<1}
    {#if coat>0}<ellipse cx="146" cy="120" rx={64*coat} ry={11*coat} fill="#b85c32" stroke="none" opacity={.72*coat}/>{/if}
    {@render choppedBase()}
  {/if}
  {#if step===4}{@render curryPaste()}{/if}
  {#if step>=5}{@render tomatoSauce()}{/if}
  {#if step===5 && tomatoCan<1}{@render canPour(tomatoCan,false)}{/if}
  {#if step===5 && p>=.40 && creamCan<1}{@render canPour(creamCan,true)}{/if}
  {#if gentle>0}
    {@render bubbles(p,146,120,72,12,gentle)}
    {#if rolling>0}
      <g transform="translate(146 120) scale(1.33 1.5)" opacity={rolling}>{@render bubbles(p*1.73+.2,0,0,45,6,1)}</g>
    {/if}
  {/if}
  {#if step===7}{@render water()}{/if}
  {#if step>=8}{@render seafood()}{/if}
  {#if fry>0 && fry<1}
    {@const reach = ease(fry,0,.095)-ease(fry,.90,1)}
    <g opacity={Math.min(1,reach*3)}><WoodenSpoon x={146+45*Math.cos(turn)} y={120+9*Math.sin(turn)-35*(1-reach)} angle={22+16*Math.sin(turn)} /></g>
  {/if}
  <g transform="translate(109 103)">{@render steam(p,step===3 ? .40*soft : step===6 ? .36+.64*rolling : .4)}</g>
  {#if step===8}
    <!-- Probe tip (171,134) meets the upper, fleshy arc of the largest prawn, not its hollow centre. -->
    <g transform="translate(-6 -14)">{@render thermometer(.68+.32*part(p,.79,.97),'63°C')}</g>
  {/if}
</g>
{#if step===4 && p>.44}<g opacity={ease(p,.44,.53)}>{@render clock(52,42,'1 min',part(p,.47,.95))}</g>
{:else if step===6 && p>.44}<g opacity={ease(p,.44,.56)}>{@render clock(52,42,'5 min',part(p,.49,.95))}</g>
{:else if step===8 && p>.39}<g class="prawn-timer" opacity={ease(p,.39,.46)}>{@render clock(57,42,'5–10 min',part(p,.41,.79))}</g>{/if}
{#if step===9}<Serve progress={p} ink={id} {sauce} />{/if}

<style>
  .prawn-timer :global(rect) { width: 78px; }
  .prawn-timer :global(text) { transform: translateX(10px); }
</style>
