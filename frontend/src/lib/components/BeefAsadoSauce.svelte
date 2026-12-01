<svelte:options namespace="svg" />
<script lang="ts">
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { butter } from './PaprikaCreamPorkStewFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { spoon, board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { braiser, joint, mist, pan, sauce } from './BeefAsadoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
</script>

{#snippet beef(x:number,y:number,z:number,angle=0)}
  <g transform="translate({x} {y}) rotate({angle}) scale({z} {.88*z})">{@render joint(id,1,1,true)}</g>
{/snippet}

{#if step===15 || step===16}
  {@const pour=step===15}
  {@const liquid=pour?ease(p,.19,.68):1}
  {@const tilt=pour?ease(p,.045,.22)-ease(p,.69,.85):0}
  {@const hot=pour?ease(p,.68,.94):1}
  {@const transfer=pour?0:ease(p,.19,.58)}
  {@const frame=pour?0:ease(p,.59,.79)}
  {@const potX=123-121*frame}
  {@const potY=69-83*frame}
  {@const panX=mix(166,146,frame)}
  {@const panY=mix(135,120,frame)}
  {@const size=mix(.85,1,frame)}
  {@const tx=mix(80,panX,transfer)}
  {@const ty=mix(67,panY-9*size,transfer)-37*arc(transfer)}
  <g transform="translate({panX} {panY}) scale({size}) translate(-146 -120)">{@render burner(146,169,.60+.23*hot)}{@render pan(.375*(1-liquid),liquid,0,1,1,0,hot,p)}</g>
  {#if frame<1}<g transform="translate({potX} {potY}) rotate({31*tilt}) scale(.46) translate(-254 -93)" opacity={1-frame}>
    {@render braiser(1-liquid,sauce,0,p,true)}
    {#if pour}{@render beef(161+9*tilt,88,.73,-9*tilt)}{/if}
  </g>{/if}
  {#if pour}{@render stream(potX,potY,124,134,sauce,6,ease(p,.17,.23)-ease(p,.62,.70))}
  {:else}
    {@render beef(tx,ty,mix(.34,.80*size,transfer),-9*arc(transfer))}
    {#if p<.73}
      {@const grip=ease(p,.045,.19)}
      {@const away=ease(p,.58,.73)}
      <g transform="translate({tx+5+16*(1-grip)+21*away} {ty-4-25*(1-grip)-31*away}) scale({.59+.14*transfer})" opacity={1-away}>{@render tongs(1-grip+away)}</g>
    {/if}
    {#if frame>.4}<g opacity={ease(frame,.4,.85)}>{@render clock(263,49,'2 min',part(p,.71,.96))}</g>{/if}
  {/if}
  {@render mist(panX+36,panY-24,p,.66*hot)}
{:else if step===17}
  {@const fallTime=3*part(p,.035,.43)}
  {@const melted=ease(p,.46,.88)}
  {@const angle=4*Math.PI*part(p,.43,.90)}
  {@const dip=ease(p,.385,.46)-ease(p,.9,.98)}
  {@render burner(146,169,.56)}{@render pan(0,1,0,1,1,0,.60,p)}{@render beef(146,111,.80)}
  {#each [0,1,2] as i (i)}
    {@const f=part(fallTime-i)}
    {@const arrive=ease(f,.06,.36)}
    {@const tip=ease(f,.34,.51)}
    {@const out=ease(f,.61,.98)}
    {@const fall=part(f,.43,.7)}
    {@const dx=123+26*i}
    {@const bx=dx+18*(1-arrive)}
    {@const by=68+25*arrive}
    {#if fallTime>=i && f<1}<g transform="translate({bx+28*out} {by-22*out}) rotate({25*tip}) scale(.82)" opacity={1-out}>{@render spoon()}</g>{/if}
    {#if fallTime>=i && melted<1}
      {@const x=bx+8*melted*Math.sin(angle+i)}
      {@const y=mix(by-4,134+i%2*4,fall*fall)+2*melted*Math.cos(angle+i)}
      {#if melted>0}<ellipse cx={x} cy={y} rx={14*melted} ry={3.5*melted} fill="#deaa59" stroke="none" opacity={1-melted}/>{/if}
      <g transform="translate({x} {y}) rotate({6*i+angle*3}) scale({.57*(1-melted)})">{@render butter()}</g>
    {/if}
  {/each}
  {#if dip>0}<g opacity={Math.min(1,4*dip)}><WoodenSpoon x={146+34*Math.sin(angle)} y={134+5*Math.sin(2*angle)-44*(1-dip)} angle={22+9*Math.sin(angle)}/></g>{/if}
  {@render mist(200,88,p,.46)}
{:else if step===18 || step===19}
  {@const reduction=step===18?ease(p,.10,.9):1}
  {@render burner(146,169,.34)}{@render pan(0,1,reduction,1,1,0,.52,p)}
  <ellipse cx="146" cy="120" rx="93" ry="29" fill="none" stroke="#9f704d" stroke-width="1.7" stroke-dasharray="27 12 4 9" opacity={reduction*.80}/>
  {@render beef(146,111,.80)}{@render mist(204,93,p,step===18?.74:.38)}
  {#if step===19}<g transform="translate(-25 -24)">{@render thermometer(.679+.23*ease(p,.08,.72),'63°C')}</g>{/if}
{:else if step===20}
  {@const setup=ease(p,.025,.25)}
  {@const carry=ease(p,.33,.62)}
  {@const zoom=ease(p,.63,.83)}
  {@const px=mix(146,76,setup)-160*zoom}
  {@const py=mix(120,105,setup)-34*zoom}
  {@const pz=mix(1,.54,setup)}
  {@const bx=mix(406,225,setup)-67*zoom}
  {@const by=mix(126,127,setup)-11*zoom}
  {@const bz=mix(.60,1,zoom)}
  {@const x=mix(px,bx,carry)}
  {@const y=mix(py-9*pz,by,carry)-38*arc(carry)}
  {#if zoom<1}<g transform="translate({px} {py}) scale({pz}) translate(-146 -120)" opacity={1-zoom}>{@render burner(146,169,.34*(1-setup))}{@render pan(0,1,1,1,1,0,0,p)}</g>{/if}
  <g transform="translate({bx} {by}) scale({bz}) translate(-158 -116)">{@render board()}</g>
  {@render beef(x,y,mix(.8*pz,bz,carry),-7*arc(carry))}
  {#if p>.23 && p<.72}
    {@const grip=ease(p,.23,.33)}
    {@const release=ease(p,.62,.72)}
    <g transform="translate({x+8+13*(1-grip)+18*release} {y-5-27*(1-grip)-28*release}) scale(.64)" opacity={Math.min(1,3*grip)*(1-release)}>{@render tongs(1-grip+release)}</g>
  {/if}
  {#if carry>.94}<g opacity={ease(carry,.94,1)}>{@render clock(254,51,'3 min',part(p,.64,.965))}</g>{/if}
{/if}
