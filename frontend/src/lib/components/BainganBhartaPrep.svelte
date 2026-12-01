<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, shower, towel } from './RatatouilleFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { aubergine, bharta, slip, pockets, arc, blades, vapour } from './BainganBhartaFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const beads=[[-32,-4],[-14,-9],[0,-3],[16,-8],[27,3],[38,-7],[45,3]];
  const cloves=[[75,105],[86,128],[72,147],[53,122],[58,137],[53,101]];
  const S=1.48;
  const strips=[[-24,-6,-53],[-6,4,-51],[4,24,-28]];
  const mashZones=[-66,-26,0,26,66];
  const mashEdge='M0 -28 Q-5 -14 0 -7 T0 5 T0 18 L0 28';
</script>

{#snippet rinse()}
  {@const carry=ease(p,.34,.57)}
  {@const wet=ease(p,.05,.22)-ease(p,.63,.88)}
  {@const flow=ease(p,.02,.08)-ease(p,.29,.35)}
  {@const x=mix(99+15*Math.sin(2*Math.PI*part(p,.02,.35)),217,carry)}
  {@const y=117-16*arc(carry)}
  {@const pat=2*part(p,.57,.91)}
  <g transform="translate(-18 34) scale(.71 .72)">{@render basin()}</g>
  <g transform="translate(132 57) scale(.61 .63)">{@render board()}</g>
  <g transform="translate({x} {y}) rotate({-5-7*arc(carry)}) scale(1.13)">{@render aubergine(id,0)}
    <g fill="#d5eff1" stroke="#75aeb8" stroke-width=".8" opacity={wet}>{#each beads as b,i (b)}<ellipse cx={b[0]} cy={b[1]+1.6*Math.sin(p*29+i)*flow} rx="1.7" ry="2.3"/>{/each}</g>
  </g>
  {@render shower(106,45,46,flow)}
  {#each [-20,0,16] as dx,i (dx)}<ellipse cx={x+dx} cy={131+14*((p*6+i*.35)%1)} rx="1.4" ry="2.8" fill="#8ac0cb" stroke="none" opacity={flow}/>{/each}
  <g transform="translate({mix(251,218,ease(p,.47,.59))+27*ease(p,.9,.99)} {75+31*Math.pow(Math.sin(Math.PI*pat),2)-11*ease(p,.9,.99)}) rotate({-9+5*Math.sin(Math.PI*pat)}) scale(.79)">{@render towel(ease(p,.61,.86))}</g>
{/snippet}
{#snippet oilSkin()}
  {@const dip=ease(p,.01,.095)-ease(p,.105,.17)}
  {@const go=ease(p,.12,.27)}
  {@const stroke=part(p,.27,.87)}
  {@const bx=go<1?mix(64,111,go):111+123*(1-Math.cos(stroke*3*Math.PI))/2}
  {@const by=mix(67+17*dip,116,go)-13*arc(go)+5*Math.sin(stroke*Math.PI*2)-30*ease(p,.87,.98)}
  {@render board()}
  <g transform="translate(64 89) scale(.35)">{@render bowl()}<ellipse rx="63" ry="13" fill="#dab759" stroke="#b69145"/></g>
  <g transform="translate(173 122) rotate({-4+4*Math.sin(stroke*Math.PI*2)}) scale(1.39)">
    {@render aubergine(id,0)}
    <clipPath id="{id}-shine"><rect x="-54" y="-24" width={110*ease(stroke,0,.32)} height="50"/></clipPath>
    <g clip-path="url(#{id}-shine)">{@render aubergine(id,0,ease(stroke,0,.16))}</g>
  </g>
  <g transform="translate({bx} {by}) rotate({18-15*Math.sin(stroke*Math.PI*3)}) scale(.84)" opacity={1-ease(p,.91,.995)}>{@render brushHead()}</g>
{/snippet}
{#snippet stuff()}
  {@const t=pockets.length*part(p,.018,.96)}
  {@const n=Math.min(pockets.length-1,Math.floor(t))}
  {@const f=t-n}
  {@render board()}
  <g transform="translate(191 123) scale({S})">{@render aubergine(id,0,1)}
    {#each pockets as xy,i (xy)}{@render slip(xy[0],xy[1],ease(t,i+.15,i+.26),ease(t,i+.76,i+.88))}{/each}
  </g>
  {#each cloves as start,i (start)}
    {@const xy=pockets[i%pockets.length]}
    {@const travel=i<pockets.length?ease(t,i+.45,i+.75):0}
    {@const tuck=i<pockets.length?ease(t,i+.75,i+.87):0}
    {@const cx=mix(start[0],191+S*xy[0],travel)}
    {@const cy=mix(start[1],123+S*xy[1]-4,travel)-28*arc(travel)+4*tuck}
    <!-- The lip of the slit hides the clove as it is pushed below the skin. -->
    <g transform="translate({cx} {cy}) rotate({-42-20*travel})">
      <clipPath id="{id}-tuck-{i}"><rect x="-10" y="-10" width="20" height={20*(1-tuck)}/></clipPath>
      <g clip-path="url(#{id}-tuck-{i})"><g transform="scale(.25)">{@render whole('garlic')}</g></g>
    </g>
  {/each}
  {#if f<.40}
    {@const press=ease(f,.02,.16)-ease(f,.27,.38)}
    <g opacity={1-ease(f,.32,.40)}><ChefKnife transform={blades(191+S*pockets[n][0]+11*ease(f,.16,.27),123+S*pockets[n][1]-22*(1-press)-5*ease(f,.16,.27),-48,.62)}/></g>
  {:else}
    {@const travel=ease(f,.45,.75)}
    {@const release=ease(f,.85,1)}
    <g transform="translate({mix(cloves[n][0],191+S*pockets[n][0],travel)+9*release} {mix(cloves[n][1],119+S*pockets[n][1],travel)-28*arc(travel)+4*ease(f,.75,.87)-28*release}) scale(.63)" opacity={ease(f,.40,.45)-ease(f,.91,1)}>{@render tongs(1-ease(f,.40,.45)+release)}</g>
  {/if}
{/snippet}
{#snippet roast(check:boolean)}
  {@const t=check?3:3*part(p,.06,.94)}
  {@const phase=t-Math.min(2,Math.floor(t))}
  {@const roll=check?0:arc(ease(phase,.25,.71))}
  {@const rotation=check?0:2*Math.PI/3*(t-phase+ease(phase,.25,.71))}
  {@const heat=check?1:ease(t,.06,2.88)}
  {@const fy=117-9*roll}
  {@render burner(151,153,1.30+.09*Math.sin(p*34))}
  <path d="M62 145l26 -14 28 8m64 -2 32 -9 27 12" stroke="#4e5452" stroke-width="5.5" fill="none"/>
  <g transform="translate(152 {fy}) rotate({-4-10*roll}) scale(1.58 {1.38-.2*roll}) skewX({14*roll})">{@render aubergine(id,heat,1,true,rotation)}</g>
  {#if !check}
    {@const grip=ease(phase,.025,.21)-ease(phase,.72,.92)}
    <g transform="translate({129+19*(1-grip)} {fy-8-28*(1-grip)}) rotate({-12-11*roll}) scale(.94)">{@render tongs(.15+1.05*(1-grip))}</g>
    {@render clock(57,53,'2–3 min',part(phase,0,.76))}
  {:else}
    {@const contact=ease(p,.04,.24)}
    {@const push=ease(p,.25,.71)}
    {@const x=202-16*push+9*(1-contact)}
    {@const y=92+25*push-15*(1-contact)}
    {@render vapour(143,91,p,.42)}
    <!-- The blade disappears behind the front wall of the thick end, not through the fruit. -->
    <clipPath id="{id}-probe"><path d="M0 0H320V200H251V103Q228 87 197 91Q161 95 150 113V200H0Z"/></clipPath>
    <g clip-path="url(#{id}-probe)"><ChefKnife transform={blades(x,y,-40,.73)}/></g>
  {/if}
{/snippet}
{#snippet cool()}
  {@const dip=ease(p,.08,.56)}
  {@const x=mix(116,161,dip)}
  {@const y=mix(70,125,dip)}
  {@const letGo=ease(p,.54,.73)}
  <g transform="translate(160 124) scale(1.42 1.15)">{@render bowl()}<ellipse rx="64" ry="14" fill="#a2cacf" stroke="#81aeb4" stroke-width="1"/></g>
  <clipPath id="{id}-inner"><path d="M0 0H320V124H251A91 16.3 0 0 1 69 124H0Z"/></clipPath>
  <g clip-path="url(#{id}-inner)"><g transform="translate({x} {y}) rotate({-12+16*dip}) scale(1.24 1.12)">{@render aubergine(id,1,0,true)}</g></g>
  <clipPath id="{id}-water"><ellipse cx="160" cy="124" rx="91" ry="16.3"/></clipPath>
  <g clip-path="url(#{id}-water)" opacity={ease(dip,.62,.94)}><path d="M62 123q24 -2 48 1t55 0t45 -1t54 -2v25H62Z" fill="#b5e3e1" fill-opacity=".62" stroke="none"/><path d="M91 125q12 3 21 0m20 6q14 2 28 -1m29 -5q14 2 24 -1" stroke="#e1f3eb" fill="none" stroke-width="1.45"/>
    {#each [0,1,2] as i (i)}{@const r=part(p,.36+i*.1,.65+i*.1)}<ellipse cx="165" cy="124" rx={14+79*r} ry={3+13*r} opacity={arc(r)} stroke="#e7f6ed" fill="none"/>{/each}
  </g>
  {@render vapour(x+12,y-17,p,.73*(1-ease(p,.45,.95)))}
  <g transform="translate({x-27+24*letGo} {y-8-38*letGo}) scale(.90)" opacity={1-ease(p,.63,.76)}>{@render tongs(.24+.87*letGo)}</g>
{/snippet}
{#snippet peel()}
  {@const t=3*part(p,.03,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@render board()}
  <g transform="translate(130 125) scale(1.51 1.29)">
    <use href="#{id}-flesh"/>
    {#each strips as band,i (band)}
      {@const edge=mix(-56,57,ease(t,i+.14,i+.67))}
      {#if edge<57}<clipPath id="{id}-skin-{i}"><rect x={edge} y={band[0]} width={58-edge} height={band[1]-band[0]}/></clipPath><use href="#{id}-burnt" clip-path="url(#{id}-skin-{i})"/>{/if}
    {/each}
  </g>
  {#each strips as band,i (band)}
    {@const pull=ease(t,i+.14,i+.67)}
    {@const trash=ease(t,i+.67,i+.86)}
    {@const x=mix(130+1.51*mix(band[2],56,pull),248,trash)}
    {@const y=mix(125+.63*(band[0]+band[1])-18*pull,121+i*11,trash)}
    {#if pull>0}<g transform="translate({x} {y}) scale({pull} {pull}) rotate({20*trash})"><path d="M0 0 Q-10 -1 -15 -9 Q-26 -21 -33 -11 Q-38 -3 -46 -6 Q-37 1 -31 -7 Q-27 -12 -18 1 Q-12 9 -3 8Z" fill="#514039" stroke="#423630" stroke-width="1.25"/><path d="M-36 -6 q8 -13 18 2 t15 7" fill="none" stroke="#987e60" stroke-width="1.1"/></g>{/if}
  {/each}
  {@const pull=ease(f,.14,.67)}
  {@const trash=ease(f,.67,.86)}
  {@const band=strips[n]}
  {@const x=mix(130+1.51*mix(band[2],56,pull),248,trash)}
  {@const y=mix(125+.63*(band[0]+band[1])-18*pull,121+n*11,trash)}
  <g transform="translate({x} {y-19*(1-ease(f,0,.14))-22*ease(f,.86,1)}) scale(.75)" opacity={1-ease(f,.9,1)}>{@render tongs(1-ease(f,0,.14)+ease(f,.86,1))}</g>
{/snippet}
{#snippet mash()}
  {@const t=4*part(p,.03,.94)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.40)-ease(f,.59,.84)}
  {@const edge=mix(mashZones[n],mashZones[n+1],ease(f,.35,.60))}
  {@const center=(mashZones[n]+mashZones[n+1])/2}
  {@const next=n===3?center:(mashZones[n+1]+mashZones[n+2])/2}
  {@render board()}
  <g transform="translate(151 125) scale(1.51 1.29)">
    <clipPath id="{id}-whole-pulp"><path transform="translate({edge} 0)" d="{mashEdge}h150v-56Z"/></clipPath>
    <clipPath id="{id}-crushed"><path transform="translate({edge} 0)" d="{mashEdge}h-150v-56Z"/></clipPath>
    <use href="#{id}-flesh" clip-path="url(#{id}-whole-pulp)"/>
    <g clip-path="url(#{id}-crushed)"><g transform="translate(1 5) scale(.71 .63)">{@render bharta(0)}</g></g>
  </g>
  <g transform="translate({151+1.51*mix(center,next,ease(f,.83,1))} {89+37*down}) rotate({4-4*down}) scale(1.1)" opacity={1-ease(p,.94,.995)}>{@render masher()}</g>
{/snippet}

{#if step===1}{@render rinse()}{:else if step===2}{@render oilSkin()}{:else if step===3}{@render stuff()}{:else if step===4 || step===5}{@render roast(step===5)}{:else if step===6}{@render cool()}{:else if step===12}{@render peel()}{:else if step===13}{@render mash()}{/if}
