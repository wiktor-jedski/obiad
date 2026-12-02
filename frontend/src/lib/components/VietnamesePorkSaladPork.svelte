<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import Griddle from './CurryKebabs.svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { thermometer, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { loin, slice, dressing, cuts, lined, inBowl } from './VietnamesePorkSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const fat='M-53 -9Q-41 -20 -17 -22Q1 -22 13 -21Q37 -23 58 -12Q43 -15 25 -15Q5 -15 -10 -16Q-29 -17 -53 -9Z';
  const belly=(x:number)=>-9-7*Math.sin(Math.PI*(x+53)/111);
  const left=(i:number)=>-81+163*i/14;
</script>

{#snippet rawBoard()}
  <g style="filter:hue-rotate(-30deg) saturate(.72)">{@render board()}</g>
{/snippet}
{#snippet roastTray(x:number,y:number,s:number,done:number)}
  <g transform="translate({x} {y}) scale({s})"><g transform="translate(-158 -113)">{@render tray()}</g><g transform="rotate(-3)">{@render loin(.87+.13*done,.43-.18*done)}</g></g>
{/snippet}
{#if step===12}
  {@const trim=ease(p,.11,.73)}{@const move=ease(p,.73,.92)}{@const edge=mix(-54,60,trim)}
  {@render rawBoard()}
  <g transform="translate(161 128) scale(1.1)">{@render loin(0)}
    <defs><path id="{id}-fat" d={fat} fill="#f2d9bf" stroke="#c59c88" stroke-width="1.3"/>
      <clipPath id="{id}-attached"><rect x={edge} y="-29" width={64-edge} height="32"/></clipPath>
      <clipPath id="{id}-lifted"><rect x="-58" y="-29" width={58+edge} height="32"/></clipPath>
    </defs>
    {#if trim<1}<use href="#{id}-fat" clip-path="url(#{id}-attached)"/>{/if}
    <g transform="translate({-17*move} {-16*move}) translate({edge} 0) skewY({12*trim*(1-move)}) translate({-edge} 0)"><use href="#{id}-fat" clip-path="url(#{id}-lifted)"/></g>
    <g opacity={1-ease(p,.77,.94)}><ChefKnife transform="translate({edge} {belly(edge)-19*(1-ease(p,0,.11))-24*move}) scale(-.58 .58) rotate(-5) translate(48 22)"/></g>
  </g>
{:else if step===13}
  {@const approach=ease(p,.025,.20)}{@const first=ease(p,.20,.43)}{@const turn=ease(p,.47,.61)}{@const second=ease(p,.64,.89)}
  {@const roll=Math.sin(Math.PI*turn)}{@const grip=ease(p,.42,.47)-ease(p,.61,.66)}{@const away=ease(p,.90,.98)}
  {@render rawBoard()}
  <g transform="translate(70 67) scale(.47 .44)">{@render bowl()}<ellipse rx="56" ry="10" fill="#dfc975" stroke="#b69b4c" stroke-width="1.3"/></g>
  <g transform="translate(161 {128-13*roll}) scale(1.1 {1.1*Math.max(.1,Math.abs(Math.cos(Math.PI*turn)))})">
    {@render loin(0,0,turn>.5)}
    <clipPath id="{id}-oil"><rect x={turn<=.5?-82:82-164*second} y="-26" width={164*(turn<=.5?first:second)} height="50"/></clipPath>
    <g clip-path="url(#{id}-oil)">{@render loin(0,1,turn>.5)}</g>
  </g>
  {#if grip>0}<g transform="translate(187 {126-13*roll-21*(1-grip)}) rotate(19) scale(.66)" opacity={grip}>{@render tongs(1-grip)}</g>{/if}
  {#if away<1}<g transform="translate({mix(70,87,approach)+147*(first-second)-7*away} {mix(63,125,approach)-6*Math.sin(Math.PI*(first+second))-12*Math.sin(Math.PI*approach)-27*roll-24*away}) rotate({-17+41*approach}) scale(.79)" opacity={1-away}>{@render brushHead()}</g>{/if}
{:else if step===14}
  {@const place=ease(p,.045,.23)}{@const time=3*part(p,.27,.93)}{@const which=Math.min(2,Math.floor(time))}{@const f=time-which}
  {@const turn=ease(f,.32,.72)}{@const jump=Math.sin(Math.PI*turn)}{@const grasp=ease(f,.12,.30)-ease(f,.77,.92)}
  {@const x=mix(92,146,place)}{@const y=mix(61,113,place)-13*Math.sin(Math.PI*place)-14*jump}
  <Griddle step={5} progress={1}/>
  <g transform="translate({x} {y}) rotate({-13+13*place+5*jump}) scale(.95 {.94*(1-.82*jump)})">{@render loin(Math.min(.88,.16*place+.24*(which+turn)),.88-.15*(which+turn),(which+Number(turn>.5))%2!==0)}</g>
  {#if place<1 || grasp>0}<g transform="translate({x+29} {y-6-21*(1-grasp)*place}) rotate(19) scale(.80)" opacity={place<1?1:Math.min(1,grasp*4)}>{@render tongs(place<1?0:1-grasp)}</g>{/if}
  {#if place>.9}{#each [-41,-14,21,49] as dx,i (dx)}{@const a=(p*4+i*.29)%1}<path d="M{146+dx} {130-2*a}q-3 -3 0 -7t.5 -6" stroke="#d7cec0" fill="none" stroke-width="1.4" opacity={(1-a)*.64*(1-jump)}/>{/each}{/if}
{:else if step===15}
  {@const insert=ease(p,.04,.26)}{@const shut=ease(p,.27,.38)-ease(p,.61,.71)}{@const take=ease(p,.71,.815)}
  {@const y=mix(164,117,insert)+30*take}{@const s=mix(.91,.67,insert)+.24*take}{@const browned=ease(p,.38,.64)}
  <KitchenOven heat={1} door={1-shut} setting="200°C" timing="10–12 min">
    {#if shut>0}{@render roastTray(159,y,s,browned)}{/if}
  </KitchenOven>
  {#if shut===0}{@render roastTray(159,y,s,browned)}{/if}
  {#if take>0}<g opacity={take*.8}>{@render steam(141,y-22,p)}</g>{/if}
  <g transform="translate(183 144) scale(.92) translate(-171 -134)">{@render thermometer(.68+.32*ease(p,.825,.99),'63°C')}</g>
{:else if step===16}
  {@const move=ease(p,.09,.38)}{@const wait=part(p,.39,.85)}{@const cool=1-ease(p,.45,.91)}
  {@render board()}
  <g transform="translate({139-42*ease(p,.31,.48)} {65-17*ease(p,.31,.48)}) scale(.66 .65) translate(-158 -113)" opacity={1-ease(p,.31,.48)}>{@render tray()}</g>
  <g transform="translate({mix(140,161,move)} {mix(65,118,move)-19*Math.sin(Math.PI*move)}) scale({mix(.65,1.1,move)})">{@render loin(1,.24)}
    <g opacity={cool}>{@render steam(2,-24,p)}</g>
    {#if p<.44}<g transform="translate(38 {-7-19*(1-ease(p,0,.095))-27*ease(p,.37,.44)}) scale(.79)" opacity={1-ease(p,.37,.44)}>{@render tongs(1-ease(p,0,.095)+ease(p,.37,.44))}<path d="m23 -30 16 -19q6 -7 8 -2l-15 21" fill="none" stroke="#538caa" stroke-width="5"/></g>{/if}
  </g>
  <g opacity={ease(p,.33,.41)}>{@render timer('≥3 min',wait)}</g>
{:else if step===17}
  {@const t=13*part(p,.03,.955)}{@const n=Math.min(12,Math.floor(t))}{@const f=t-n}
  <g transform="translate(0 -29) scale(1 1.18)">{@render board()}</g>
  {@const taken=t>=12.61?14:Math.floor(t+.39)}
  <defs><g id="{id}-roast">{@render loin(1,.23)}</g>
    <clipPath id="{id}-remainder"><rect x={left(taken)} y="-25" width={left(14)-left(taken)} height="51"/></clipPath>
  </defs>
  {#if taken<14}<g transform="translate(151 89)"><use href="#{id}-roast" clip-path="url(#{id}-remainder)"/></g>{/if}
  {#each cuts as i (i)}
    {@const cut=Math.min(i,12)+.61}{@const release=ease(t,cut,cut+.33)}{@const center=(left(i)+left(i+1))/2}{@const end=lined(i)}
    <clipPath id="{id}-slice{i}"><rect x={left(i)} y="-25" width={left(i+1)-left(i)} height="51"/></clipPath>
    {#if i<taken && release<1}<g transform="translate({151+(end.x-151-center)*release} {89+(end.y-89)*release})" opacity={1-release}><use href="#{id}-roast" clip-path="url(#{id}-slice{i})"/></g>{/if}
    {#if release>0}<g transform="translate({mix(151+center,end.x,release)} {mix(89,end.y,release)}) rotate({mix(83,(i%3-1)*6,release)}) scale({.73+.16*release} {1.06-.18*release})" opacity={release}>{@render slice(i)}</g>{/if}
  {/each}
  <g opacity={1-ease(p,.955,.99)}><ChefKnife transform="translate({151+mix(left(n+1),left(Math.min(n+2,13)),ease(f,.84,1))} {66+46*(part(f,.08,.61)-ease(f,.68,.84))}) rotate(-103) scale(.46) translate(48 22)"/></g>
{:else if step===18}
  {@const store=ease(p,.38,.48)}{@const pour=ease(p,.48,.68)}{@const level=1-.5*pour}
  {@const tip=ease(p,.02,.14)}{@const angleRad=27*tip*Math.PI/180}
  {@const toss=part(p,.69,.97)}{@const a=toss*Math.PI*4}{@const lift=Math.sin(toss*Math.PI)}
  <g transform="translate({138-39*store} {66+17*tip-21*store}) rotate({27*tip}) scale(.91 .89) translate(-67 0)" opacity={1-store}>{@render plate()}</g>
  <g transform="translate(166 137) scale(1.13 1.02)">{@render bowl()}{@render dressing(.48*pour,1)}</g>
  {#each cuts as i (i)}
    {@const leave=.145+.020*(6-i%7)+.032*Math.floor(i/7)}{@const slide=ease(p,leave-.075,leave)}{@const drop=ease(p,leave,leave+.09)}
    {@const ox=(-62+(i%7-3)*12)*(1-slide)}{@const oy=(-7+Math.floor(i/7)*11)*(1-slide)}{@const home=inBowl(i)}
    {@const dx=home.x*Math.cos(a)-home.y*3*Math.sin(a)}{@const dy=home.y*Math.cos(a)+home.x*.23*Math.sin(a)}
    <g transform="translate({mix(138+ox*Math.cos(angleRad)-oy*Math.sin(angleRad),166+dx,drop)} {mix(66+17*tip+ox*Math.sin(angleRad)+oy*Math.cos(angleRad),132+dy,drop*drop)-lift*4*(1+Math.sin(i+a))}) rotate({(-22+27*tip)*(1-drop)+10*Math.sin(i+a)*lift}) scale({mix(.67,1,drop)})">{@render slice(i,ease(p,.61+i*.012,.78+i*.011))}</g>
  {/each}
  {@const angle=27*(ease(p,.43,.50)-ease(p,.67,.75))}{@const position=ease(p,.39,.48)-ease(p,.71,.82)}
  <g transform="translate({mix(282,155,position)} {mix(62,87,position)}) rotate({angle}) scale(.56) translate(-67 0)">{@render bowl()}{@render dressing(level)}</g>
  {#if p>.48 && p<.70}{@const head=part(p,.48,.52)}{@const tail=part(p,.655,.70)}<path d="M155 87Q166 101 163 131" fill="none" stroke="#a87b44" stroke-width="4.7" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {#if toss>0 && toss<1}<g transform="translate({166+43*Math.sin(a)} {127+7*Math.cos(a)-20*(1-ease(toss,0,.12))-22*ease(toss,.88,1)}) scale(.86)" opacity={ease(toss,0,.10)-ease(toss,.89,1)}>{@render spoon()}</g>{/if}
{/if}
