<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, sieve, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { prawn, seamX, seamY, shrimp, soy, slurry, sauce, tipped, transfer, chestnut, chestnuts } from './KungPoPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const specimens=[[109,102,1.56],[187,133,1.35]];
  const crystals=sites(16), drips=sites(9);
  const prepPlate={x:111,y:62,r:67,s:.76}, canLip={x:114,y:48,r:19,s:1.28};
  const flour='#f7f2dc', white='#f6ead3', brown='#a9774a', puree='#a6412b';
</script>

{#snippet butterfly()}
  {@render board()}
  {#each specimens as at,i (at)}
    {@const q=part(p,.015+i*.465,.475+i*.465)}
    {@const cut=ease(q,.12,.48)}
    {@const edge=seamX(cut)}
    {@const opened=.31+.40*ease(q,.43,.57)}
    {@const lift=ease(q,.64,.92)}
    {@const peel=ease(q,.64,.86)}
    {@const vx=seamX(0)-15*lift}
    {@const vy=seamY(0)-42*lift}
    <g transform="translate({at[0]} {at[1]}) scale({at[2]})">
      {#if cut<1}
        <clipPath id="{id}-uncut-{i}"><rect x={cut===0?-36:edge} y="-24" width="70" height="50"/></clipPath>
        <g clip-path="url(#{id}-uncut-{i})">{@render prawn(0)}</g>
      {/if}
      {#if cut>0}
        <clipPath id="{id}-split-{i}"><rect x="-36" y="-24" width={cut===1?73:edge+36} height="50"/></clipPath>
        <g clip-path="url(#{id}-split-{i})">{@render prawn(opened)}</g>
      {/if}
      <!-- The knife hooks the exposed vein at the broad end and pulls away a single strand. -->
      {#if q<.975}
        {@const cx=seamX(peel)}
        {@const cy=seamY(peel)-13*ease(q,.86,.92)}
        <path d="M{vx} {vy} Q{mix(vx,cx,.67)} {mix(vy,cy,.65)+12*lift} {cx} {cy} Q{mix(cx,19,.5)} {cy+(1-peel)*(-7+18*peel)} 19 {5-13*ease(q,.86,.92)}" fill="none" stroke="#514e41" stroke-width={1+.52*cut} opacity={1-ease(q,.92,.975)}/>
      {/if}
      {#if (i===0 || p>=.48) && q<.975}
        {@const reach=ease(q,.01,.12)}
        {@const back=ease(q,.48,.63)}
        {@const kx=mix(edge,vx,back)}
        {@const ky=mix(seamY(cut),vy,back)-24*(1-reach)-19*Math.sin(Math.PI*back)}
        <g opacity={1-ease(q,.92,.975)}><ChefKnife transform="translate({kx} {ky}) rotate({-21+28*back}) scale(.57) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet powder(kind:string)}
  {#if kind===puree}
    <path d="M-11 0 Q-12 -3 -9 -5 Q-8 -9 -4 -7 Q-2 -10 1 -7 Q8 -7 8 -3 Q13 -2 9 2 Q4 5 -6 4Z" fill={puree} stroke="#813623" stroke-width="1.2"/>
    <path d="M-7 -4 q3 -3 6 -1 t5 -1" stroke="#de7853" stroke-width="1.6" fill="none"/>
  {:else}
    <path d="M-12 1 Q-9 -3 -6 -4 Q-4 -9 0 -7 Q4 -8 6 -5 L12 0 Q8 4 0 3 Q-8 5 -12 1Z" fill={kind} stroke={kind===brown?'#815a38':'#c6bca0'} stroke-width="1"/>
    {#each crystals as s (s.i)}<path d="m-.6 -.8 1.4 -.45 .5 1.1 -1.15 .6Z" transform="translate({8*s.x} {-1.8+3*s.y}) rotate({s.angle})" fill={kind===brown?'#ddb078':kind===flour?'#fffced':'#fffcf0'} stroke="none"/>{/each}
  {/if}
{/snippet}

{#snippet dose(kind:string,t:number,from:number,to:number,y:number,dissolve:number,stir:number)}
  {@const tilt=ease(t,.06,.36)}
  {@const fall=part(t,.32,.72)}
  {@const leave=ease(t,.69,1)}
  {@const x=mix(from,to+4,ease(t,0,.25))}
  {#if leave<1}<g transform="translate({x+32*leave} {y-26*leave}) rotate({-43*tilt}) scale(.94)" opacity={1-leave}>{@render spoon()}</g>{/if}
  {#if dissolve<1}
    <g transform="translate({mix(x-3*tilt,to,fall)+12*Math.sin(stir)*dissolve} {mix(y-3+2*tilt,127,fall*fall)}) rotate({-32*tilt*(1-fall)+11*fall}) scale({1+.34*fall+.6*dissolve} {1-.38*fall-.52*dissolve})" opacity={1-dissolve}>{@render powder(kind)}</g>
    {#if kind!==puree && fall>0 && fall<1}
      {#each crystals as s (s.i)}
        {@const f=part(fall-s.i*.014)}
        <circle cx={x-5+8*s.x} cy={mix(y+2,126+s.y*3,f*f)} r="1.1" fill={kind} stroke="none"/>
      {/each}
    {/if}
  {/if}
{/snippet}

{#snippet mixBowl(sauceBatch:boolean)}
  {@const stir=part(p,sauceBatch?.57:.42,.91)}
  {@const angle=4*Math.PI*stir}
  {@const dissolve=ease(stir,.04,.86)}
  {@const volume=sauceBatch?.43+.57*ease(p,.31,.60):.79+.21*dissolve}
  {@const dip=ease(p,sauceBatch?.54:.38,sauceBatch?.60:.45)-ease(p,.87,.96)}
  <g transform="translate(156 127) scale(1.13 1.06)">{@render bowl()}
    <ellipse rx={57*Math.sqrt(volume)} ry={11.8*Math.sqrt(volume)} fill={soy} stroke="none"/>
    <ellipse rx={57*Math.sqrt(volume)} ry={11.8*Math.sqrt(volume)} fill={sauceBatch?sauce:slurry} opacity={dissolve} stroke="none"/>
    {#if stir>0 && stir<1}
      <g transform="rotate({3*Math.sin(angle)})" opacity={Math.sin(Math.PI*stir)} fill="none" stroke={sauceBatch?'#ce7f4e':'#f0d7b2'} stroke-width="2.7">
        <path d="M-45 0 Q-27 -10 11 -7 Q46 -5 39 1 Q34 7 3 6 M-23 4 Q-34 2 -15 -.5 Q-6 -2 4 -1"/>
      </g>
    {/if}
    <path d="M-36 -3 q9 -3 19 -3" fill="none" stroke={sauceBatch?'#dca27e':'#ecd6b6'} stroke-width="1.7"/>
  </g>
  {#if sauceBatch}
    {@render dose(puree,part(p,0,.26),89,123,74,dissolve,angle)}
    {@render dose(white,part(p,.06,.31),144,156,56,dissolve,angle)}
    {@render dose(brown,part(p,.13,.37),215,192,77,dissolve,angle)}
    {#if p>=.265 && p<.48}<g opacity={ease(p,.265,.29)}>{@render pour(part(p,.265,.48),135,60,125,'#debc7d',.75)}</g>{/if}
    {#if p>=.388 && p<.60}<g opacity={ease(p,.388,.414)}>{@render pour(part(p,.388,.60),186,64,126,'#b5d4ce',.8)}</g>{/if}
  {:else}
    {@render dose(flour,part(p,.02,.40),109,150,76,dissolve,angle)}
  {/if}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={156+39*Math.cos(angle)+18*(1-dip)} y={125+7*Math.sin(angle)-35*(1-dip)} angle={24+11*Math.cos(angle)}/></g>{/if}
{/snippet}

{#snippet coatPrawns()}
  {@const load=part(p,.01,.34)}
  {@const toss=part(p,.35,.72)*2}
  {@const rock=Math.sin(2*Math.PI*toss)}
  {@const high=Math.sin(Math.PI*(toss%1))**2}
  {@const marinated=ease(p,.34,.69)}
  {#if load<1}<g transform={tipped(load,prepPlate)} opacity={1-ease(load,.79,1)}>{@render plate()}</g>{/if}
  <g transform="translate({156+8*rock} {127-4*high}) rotate({8*rock}) scale(1.13 1.06)">
    {@render bowl()}<ellipse rx="57" ry="11.8" fill={slurry} stroke="none"/>
  </g>
  {#each shrimp as s,i (s)}
    {@const landingX=156+s[0]*1.02}
    {@const landingY=125+s[1]*.92}
    {@const pos=transfer(load,prepPlate,s[0]*.91,s[1]*1.19,landingX,landingY,i)}
    <g transform="translate({pos.x+8*rock+s[1]*.7*high} {pos.y-(27+(i%3)*10)*high+.12*s[0]*rock}) rotate({s[2]+pos.turn+20*rock}) scale({mix(.46,.51,pos.fall)} {mix(.48,.57,pos.fall)})">{@render prawn(.71,0,marinated)}</g>
  {/each}
  {#if p>.71}<g opacity={ease(p,.71,.76)}>{@render timer('10 min',part(p,.74,.98))}</g>{/if}
{/snippet}

{#snippet drain()}
  {@const load=part(p,.02,.77)}
  {@const lift=ease(p,.75,.93)}
  {@const sy=99-10*lift}
  {@const brine=ease(p,.26,.81)}
  <g transform="translate(153 152) scale(.96 .81)">{@render bowl()}<ellipse rx={55*Math.sqrt(brine)} ry={11*Math.sqrt(brine)} fill="#bbcbc0" stroke="none"/></g>
  {#each drips as s (s.i)}
    {@const cycle=part(p,.17+.018*s.i,.87)*4}
    {@const f=cycle%1}
    {#if cycle>0 && cycle<4}<path d="M{153+36*s.x} {mix(sy+31-8*Math.abs(s.x),149,f*f)} l-.4 {3+4*f}" fill="none" stroke="#a4c7c2" stroke-width="2.2"/>{/if}
  {/each}
  <g transform="translate(153 {sy}) scale(.95 .85)">{@render sieve()}</g>
  {#if load<1}
    <g transform={tipped(load,canLip)} opacity={1-ease(load,.82,1)}>
      {@render openedCan('corn',0)}
      <path d="M-18.4 9 Q0 15.2 18.4 9 V31 Q0 37 -18.4 31Z" fill="#8eb4a3" stroke="none"/>
      <g transform="translate(0 22) scale(.89)">{@render chestnut()}</g>
      <ellipse rx={16*(1-ease(load,.21,.76))} ry={3.5*(1-ease(load,.21,.76))} fill="#c4d2c3" stroke="none"/>
    </g>
    {@const head=part(load,.15,.25)}
    {@const tail=part(load,.61,.73)}
    {#if head>tail}<path d="M114 48 Q119 58 124 99" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#aac9c2" stroke-width="5"/>{/if}
  {/if}
  {#each chestnuts as s,i (s)}
    {@const release=.20+i*.073}
    {@const f=part(load,release,release+.216)}
    {#if load>=release}
      <g transform="translate({mix(114,153+s[0]*.72,f)} {mix(48,sy+s[1]*.61,f*f)}) rotate({mix(63,s[2],f)}) scale({.59+.24*f})">{@render chestnut()}</g>
    {/if}
  {/each}
{/snippet}

{#if step===1}{@render butterfly()}
{:else if step===2 || step===4}{@render mixBowl(step===4)}
{:else if step===3}{@render coatPrawns()}
{:else if step===5}{@render drain()}{/if}
