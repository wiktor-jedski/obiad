<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { core, pepperHalf, spoon } from './StuffedPepperFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { pepperBack } from './KaftejiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const sides=[-1,1];
  const traySpots=[[106,107],[205,116]];
</script>

{#snippet loadedTray(char:number)}
  {@render tray()}
  {#each traySpots as [x,y],i (x)}<g transform="translate({x} {y}) rotate({i?6:-7}) scale(.88 .78)">{@render pepperBack(char,false,1-.75*char)}</g>{/each}
{/snippet}

{#if step===6}
  {@const cut=ease(p,.08,.32)}
  {@const open=ease(p,.32,.49)}
  {@const blade=52-103*cut}
  {@render board()}
  <g transform="translate(258 69) scale(.51 .64)">{@render plate()}</g>
  <g transform="translate(134 117)">
    <defs><g id="{id}-whole">{@render whole('pepper')}</g></defs>
    {#each sides as sign,i (sign)}
      {@const x=sign*38*open}
      {@const y=sign*20*open}
      <clipPath id="{id}-half{i}"><rect x="-52" y={i?0:-34} width="108" height="34"/></clipPath>
      <g transform="translate({x} {y})">
        {#if open<1}<g transform="scale(1 {1-open})" clip-path="url(#{id}-half{i})"><use href="#{id}-whole"/></g>{/if}
        {#if open>0}<g transform="scale(.89 {.72*open})">{@render pepperHalf(id)}</g>{/if}
      </g>
      {#if open>0}
        {@const f=part(p,.50+i*.21,.707+i*.21)}
        {@const carry=ease(f,.21,.78)}
        {@const px=mix(x,117+10*i,carry)}
        {@const py=mix(y,-52+6*i,carry)-22*Math.sin(Math.PI*carry)}
        {#if f>0 && f<1}<g transform="translate({px-11} {py+4-27*(1-ease(f,0,.2)+ease(f,.8,1))}) scale(.63)" opacity={1-ease(f,.78,1)}>{@render spoon()}</g>{/if}
        <g transform="translate({px} {py}) rotate({12*carry}) scale({mix(.78,.45,carry)} {open*mix(.71,.43,carry)})">
          <clipPath id="{id}-pith{i}"><rect x={i?-38:-63} y="-17" width="75" height="34"/></clipPath><g clip-path="url(#{id}-pith{i})">{@render core()}</g>
        </g>
      {/if}
    {/each}
    {#if cut>0 && open<1}<path d="M49 0H{Math.max(-41,blade)}" stroke="#c6d18b" opacity={1-open}/>{/if}
    {#if p<.42}<g opacity={1-ease(p,.32,.42)}><ChefKnife transform="translate({blade} {-24*(1-ease(p,.015,.08))-32*open}) scale(.70) translate(48 22)"/></g>{/if}
  </g>
{:else if step===7}
  <g transform="translate(80 128) scale(.54 .82) translate(-158 -119)">{@render board()}</g>
  <g transform="translate(230 125) scale(.63 .77) translate(-158 -111)">{@render tray()}</g>
  <g transform="translate(70 59) scale(.33 .42)">{@render bowl()}<ellipse rx="62" ry="13" fill="#cdaf54" stroke="#ab9143"/></g>
  {#each sides as sign,i (sign)}
    {@const brush=part(p,.02+i*.22,.24+i*.22)}
    {@const rub=ease(brush,.48,.87)}
    {@const f=part(p,.47+i*.245,.71+i*.245)}
    {@const move=ease(f,.15,.78)}
    {@const flip=ease(f,.32,.68)}
    {@const sx=81+sign*7}
    {@const sy=125+sign*17}
    {@const x=mix(sx,230+(traySpots[i][0]-158)*.63,move)}
    {@const y=mix(sy,125+(traySpots[i][1]-111)*.77,move)-36*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({(i?6:-7)*move}) scale(.6 {Math.abs(Math.cos(Math.PI*flip))*.56})">
      {#if flip<.5}{@render pepperHalf(id)}<path d="M-30 -3q13 -9 36 -7m-24 17q16 -5 34 -5" fill="none" stroke="#e9d680" stroke-width="3" opacity={.88*rub}/>
      {:else}{@render pepperBack(0,false,1)}{/if}
    </g>
    {#if brush>0 && brush<1}
      {@const travel=ease(brush,.14,.49)}
      <g transform="translate({mix(70,sx-17+35*rub,travel)} {mix(59-11*(1-ease(brush,0,.14)),sy-2+2*Math.sin(rub*6),travel)-23*Math.sin(travel*Math.PI)-20*ease(brush,.87,1)}) rotate({22-15*rub}) scale(.67) translate(0 -5)" opacity={1-ease(brush,.88,1)}>{@render brushHead()}<path d="M-9 4q8 2 17 0" stroke="#d5b755" stroke-width="2.4" fill="none"/></g>
    {/if}
    {#if f>0 && f<1}<g transform="translate({x+1} {y-24*(1-ease(f,0,.15)+ease(f,.8,1))}) scale(.64)" opacity={1-ease(f,.8,1)}>{@render tongs(1-ease(f,.04,.16)+ease(f,.78,.85))}</g>{/if}
  {/each}
{:else if step===8}
  {@const insert=ease(p,.07,.29)}
  {@const char=ease(p,.37,.73)}
  {@const pull=ease(p,.81,.975)}
  {@const depth=insert-pull}
  {@const door=1-ease(p,.29,.38)+ease(p,.71,.81)}
  <KitchenOven {door} heat={1} setting="Grill">
    {#if depth===1}<g transform="translate(160 103) scale(.71 .34) translate(-158 -111)">{@render loadedTray(char)}</g>{/if}
  </KitchenOven>
  {#if depth<1}<g transform="translate(160 {mix(157,103,depth)}) scale({mix(.88,.71,depth)} {mix(.79,.34,depth)}) translate(-158 -111)">{@render loadedTray(char)}</g>{/if}
{:else if step===9}
  {@const closed=ease(p,.55,.72)}
  <g transform="translate(77 118) scale(.58 .73) translate(-158 -111)">{@render tray()}</g>
  <g transform="translate(223 125) scale(.95 .91)">{@render bowl()}</g>
  {#each traySpots as [sx,sy],i (sx)}
    {@const f=part(p,.02+i*.25,.27+i*.25)}
    {@const fly=ease(f,.14,.81)}
    {@const x=mix(77+(sx-158)*.58,200+i*45,fly)}
    {@const y=mix(118+(sy-111)*.73,123+i*4,fly)-41*Math.sin(Math.PI*fly)}
    <g transform="translate({x} {y}) rotate({i?7:-9}) scale(.53 .46)">{@render pepperBack(1,false,.2)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-22*(1-ease(f,.01,.14)+ease(f,.82,1))}) scale(.62)" opacity={1-ease(f,.83,1)}>{@render tongs(1-ease(f,.045,.15)+ease(f,.8,.86))}</g>{/if}
    {#if closed<1}<g opacity={.65*(1-closed)}>{@render steam(x,y-8,p+i*.27)}</g>{/if}
  {/each}
  <g transform="translate(223 125) scale(.704 .57) translate(-146 -120)">{@render cover(1-closed,ease(p,.73,.96))}</g>
  {#if closed>.8}<g opacity={closed}>{@render clock(78,57,'15 min',part(p,.72,.95))}</g>{/if}
{:else if step===14}
  {@const uncover=ease(p,.015,.14)}
  <g transform="translate(66 116) scale(.66 .79)">{@render bowl()}</g>
  <g transform="translate(205 129) scale(.72 .94) translate(-158 -119)">{@render board()}</g>
  {#each sides as sign,i (sign)}
    {@const move=part(p,.13+i*.14,.27+i*.14)}
    {@const take=ease(move,.14,.83)}
    {@const x=mix(66+sign*14,183+45*i,take)}
    {@const y=mix(116+sign*2,106+35*i,take)-31*Math.sin(Math.PI*take)}
    {@const f=part(p,.424+i*.263,.684+i*.263)}
    {@const peel=ease(f,.13,.77)}
    {@const drop=ease(f,.77,.96)}
    {@const edge=-49+98*peel}
    {@const px=mix(edge,i?-64:-44,drop)}
    {@const py=mix(-4-11*peel,i?34:60,drop)-34*Math.sin(Math.PI*drop)}
    <g transform="translate({x} {y}) rotate({i?5:-7}) scale({mix(.38,.72,take)} {mix(.34,.61,take)})">
      {@render pepperBack(0,true)}
      {#if peel<1}<clipPath id="{id}-skin{i}"><rect x={edge} y="-31" width={99*(1-peel)} height="58"/></clipPath><g clip-path="url(#{id}-skin{i})">{@render pepperBack(1,false,.2)}</g>{/if}
      {#if peel>0}<g transform="translate({px} {py}) rotate({-14+24*drop}) scale({peel})">
        <path d="M0 0 Q-6 -5 -8 -17 Q-12 -27 -22 -21 Q-35 -13 -24 -8 Q-18 -5 -22 -1 Q-29 5 -34 -2 Q-32 13 -21 8 Q-12 3 -14 -7 Q-16 -14 -11 -17 Q-11 -8 -7 -2Z" fill="#646639" stroke="#4e4b2f" stroke-width="1.3"/><path d="M-26 -13q5 -9 11 -7m-13 25 6 -1" stroke="#353426" stroke-width="3" fill="none"/>
      </g>{/if}
      {#if f>0 && f<1}<g transform="translate({px} {py-17*(1-ease(f,0,.14)+ease(f,.93,1))}) scale(.85)" opacity={1-ease(f,.94,1)}>{@render tongs(1-ease(f,.04,.13)+ease(f,.91,.96))}</g>{/if}
    </g>
    {#if move>0 && move<1}<g transform="translate({x} {y-15*(1-ease(move,0,.14)+ease(move,.83,1))}) scale(.54)" opacity={1-ease(move,.83,1)}>{@render tongs(1-ease(move,.04,.14)+ease(move,.81,.91))}</g>{/if}
  {/each}
  <g transform="translate(66 116) scale(.49 .44) translate(-146 -120)">{@render cover(uncover,1-uncover)}</g>
{/if}
