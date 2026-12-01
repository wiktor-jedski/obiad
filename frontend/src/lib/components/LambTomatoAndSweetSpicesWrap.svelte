<svelte:options namespace="svg" />
<script lang="ts">
  import { pot, bubbles } from './OssobucoFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bowl, board, spoon, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { vine, roll, bedPiece, liner, leafBed, fennelSites, filling, sauce } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const plateX=59, plateY=139;
</script>

{#snippet lining()}
  {@const fennel=step===15}
  {@const bed=fennel?fennelSites:leafBed}
  {@const run=part(p,.035,.94)*bed.length}
  <!-- The red sauce keeps simmering in its own, smaller saucepan behind the work area. -->
  <g transform="translate(73 50) scale(.57)">{@render burner(0,59,.46)}{@render saucepan(id,1,'#ab4832')}{@render sauce(1)}{@render bubbles(p,0,0,48,9,.5)}{@render steam(9,-14,p)}</g>
  <g transform="translate(202 111) scale(.82 .98) translate(-160 -93)">{@render pot('#88786b')}</g>
  <g transform="translate({plateX} {plateY}) scale(.69 .85)">{@render plate()}</g>
  <clipPath id="{id}-inside"><ellipse cx="202" cy="111" rx="76" ry="22"/></clipPath>
  {#if fennel}<g clip-path="url(#{id}-inside)"><g transform="translate(202 111) scale(.82 .98)">{@render liner()}</g></g>{/if}
  {#each bed as s,i (s)}
    {@const f=run-i}
    {@const travel=ease(f,.16,.71)}
    {@const sx=plateX+(i%3-1)*15}
    {@const sy=plateY-5+Math.floor(i/3)*2.5}
    {@const x=mix(sx,202+.82*s[0],travel)}
    {@const y=mix(sy,111+.98*s[1],travel)-33*Math.sin(travel*Math.PI)}
    <g clip-path={travel===1?`url(#${id}-inside)`:undefined}><g transform="translate({x} {y}) scale(.82 .98)">{@render bedPiece(fennel,i,travel)}</g></g>
  {/each}
  {#if run<bed.length}
    {@const k=Math.floor(run)}{@const f=run-k}{@const s=bed[k]}{@const sx=plateX+(k%3-1)*15}{@const sy=plateY-5+Math.floor(k/3)*2.5}{@const travel=ease(f,.16,.71)}{@const leave=ease(f,.78,1)}
    <g transform="translate({mix(sx,202+.82*s[0],travel)} {mix(sy,111+.98*s[1],travel)-33*Math.sin(travel*Math.PI)-15*(1-ease(f,0,.15))-16*leave}) scale(.64)" opacity={1-leave}>{@render tongs(1-ease(f,.04,.16)+leave)}</g>
  {/if}
{/snippet}

{#snippet squeeze()}
  {@const rise=ease(p,.08,.28)}
  {@const beat=part(p,.26,.74)*2}
  {@const f=beat-Math.min(1,Math.floor(beat))}
  {@const press=ease(f,.025,.40)-.76*ease(f,.63,.94)}
  {@const drain=ease(p,.34,.81)}
  {@const leave=ease(p,.78,.96)}
  {@const x=160+46*leave}
  {@const y=108-24*rise+16*leave}
  <g transform="translate(160 144) scale(1.11 .88)">{@render bowl()}{#if drain>0}<ellipse rx={57*Math.sqrt(drain)} ry={11*drain} fill="#bc7a63" stroke="#a06651" stroke-width="1"/><path d="M-36 1 q9 -4 17 -4 m19 7 q9 1 17 -2" fill="none" stroke="#e9b598" opacity={drain}/>{/if}</g>
  {#if beat>0 && beat<2}{#each [-13,1,16] as dx,i (dx)}{@const drop=(f*2+i*.33)%1}<path d="M0 -4 q-4 5 -2 7 q5 4 5 -1Z" transform="translate({x+dx} {mix(y+32,144,drop)})" opacity={Math.min(1,press*2)*Math.sin(drop*Math.PI)} fill="#dc9b85" stroke="#a8705b" stroke-width=".8"/>{/each}{/if}
  <g transform="translate({x} {y}) scale(.96 .86)">{@render sieve()}<g transform="translate(0 {-2-3*press}) scale({.94-.24*press} {1.06+.21*press-.18*drain})">{@render filling()}</g>
    {#if beat>0 && beat<2}{#each [-1,1] as side (side)}<g transform="scale({side} 1) translate({53-12*press} -8)" opacity={Math.sin(Math.PI*f)} stroke="#f1dfbb" stroke-width="2.8"><path d="M17 0 H1 m5 -4 -5 4 5 4" fill="none"/></g>{/each}{/if}
  </g>
{/snippet}

{#snippet lay()}
  {@const lay=ease(p,.025,.25)}
  {@const load=2*part(p,.27,.95)}
  {@render board()}
  <g transform="translate(63 93) scale(.55 .63)">{@render bowl()}{@render filling()}</g>
  <g transform="translate({202-10*lay} {114+13*lay-22*Math.sin(Math.PI*lay)}) scale(1.08 {(.82+.13*lay)*Math.cos(Math.PI*lay)})">
    {#if lay<.5}{@render vine(false,1)}{:else}<g transform="scale(1 -1)">{@render vine(true,1)}</g>{/if}
  </g>
  {#each [0,1] as i (i)}
    {@const f=part(load-i)}
    {@const take=ease(f,.04,.20)}
    {@const fly=ease(f,.19,.63)}
    {@const deposit=ease(f,.64,.76)}
    {@const back=ease(f,.79,1)}
    {@const tx=185+i*15}
    {@const x=mix(64,tx,fly)}
    {@const y=mix(91,141,fly)-28*Math.sin(fly*Math.PI)}
    {#if f>0 && f<1}<g transform="translate({mix(x,64,back)} {y-16*(1-take)-28*Math.sin(back*Math.PI)-50*back}) rotate({-24*deposit}) scale(.66)" opacity={1-(i===1?back:0)}>{@render spoon()}</g>{/if}
    {#if take>0}<g transform="translate({x} {y-3+3*deposit}) scale({(.22+.02*deposit)*take} {.36*take})">{@render filling()}</g>{/if}
  {/each}
{/snippet}
{#snippet folded()}
  {@const left=ease(p,.025,.24)}
  {@const right=ease(p,.24,.46)}
  {@const turn=ease(p,.49,.93)}
  {@const y=mix(24,-46,turn)}
  {@render board()}
  <g transform="translate(160 131) scale(1.32 .90)">
    <defs>
      <g id="{id}-flat">{@render vine(true,1)}</g>
      <clipPath id="{id}-mid"><rect x="-24" y="-55" width="48" height="99"/></clipPath>
      <clipPath id="{id}-left"><rect x="-57" y="-55" width="33" height="99"/></clipPath>
      <clipPath id="{id}-right"><rect x="24" y="-55" width="33" height="99"/></clipPath>
      <clipPath id="{id}-unwound"><rect x="-62" y="-55" width="124" height={Math.max(0,y+55+15*(1-turn))}/></clipPath>
    </defs>
    {#if turn<1}<g clip-path="url(#{id}-unwound)">
      <use href="#{id}-flat" clip-path="url(#{id}-mid)"/>
      <g transform="translate(0 16) scale(.39 .49)">{@render filling()}</g>
      {#each [-1,1] as sign (sign)}{@const f=sign<0?left:right}{@const hinge=24*sign}
        <g transform="translate({hinge} 0) matrix({Math.cos(f*Math.PI)} {sign*.24*Math.sin(f*Math.PI)} 0 1 0 0) translate({-hinge} 0)" style:filter="brightness({1-.18*f})"><use href="#{id}-flat" clip-path="url(#{id}-{sign<0?'left':'right'})"/></g>
      {/each}
    </g>{/if}
    {#if turn>0}<g transform="translate(0 {y+1}) scale({.98-.06*turn} {Math.min(1,turn*6)})">{@render roll(0,ease(turn,.80,1))}<path d="M-16 0 Q-3 {-9+11*Math.sin(turn*3*Math.PI)} 13 1" fill="none" stroke="#c5bf82" stroke-width="1.3" opacity={1-turn}/></g>{/if}
  </g>
{/snippet}
{#if step===13 || step===15}{@render lining()}{:else if step===16}{@render squeeze()}{:else if step===17}{@render lay()}{:else if step===18}{@render folded()}{/if}
