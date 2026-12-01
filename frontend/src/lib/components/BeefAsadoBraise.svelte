<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, fork } from './CarbonaraFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { cupPour, stream, paste, lid } from './OssobucoFood.svelte';
  import { stockCube } from './CreamyCornSoupRecipeFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { braiser, joint, mist, seasoning, marinade, sauce } from './BeefAsadoFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
</script>

{#snippet meat(cooked:number,turned=false)}
  <g transform="translate(161 88) scale(.73 .61)">{@render joint(id,1,cooked,turned)}</g>
{/snippet}

{#if step===4}
  {@const tilt=ease(p,.02,.17)}
  {@const slide=ease(p,.09,.19)}
  {@const drop=ease(p,.19,.33)}
  {@const drain=ease(p,.16,.40)}
  {@const gone=ease(p,.40,.48)}
  {@const pours=3*part(p,.40,.84)}
  {@const cup=Math.min(2,Math.floor(pours))}
  {@const f=pours-cup}
  {@const water=(cup+part(f,.24,.8))/3}
  {@const heat=ease(p,.82,.96)}
  {@const frame=ease(p,.84,.97)}
  {@const z=mix(.82,1,frame)}
  {@const x=mix(175,160,frame)}
  {@const y=mix(108,93,frame)}
  <g transform="translate({x} {y}) scale({z}) translate(-160 -93)">{@render burner(160,177,.28+.66*heat)}{@render braiser(.52*drain+.48*water,water>.55?'#a16a4a':marinade,heat,p)}</g>
  {#if gone<1}<g transform="translate({113-52*gone} {67-45*gone}) rotate({29*tilt}) scale(.69) translate(-67 0)" opacity={1-gone}>
    {@render bowl()}<g transform="translate({63*drain} 0) scale({1-drain})"><ellipse rx="63" ry="13" fill={marinade} stroke="none"/>{@render seasoning(1,0,.9)}</g>
  </g>{/if}
  <g transform="translate({mix(mix(67+6*tilt,116,slide),x+z,drop)} {mix(mix(62-20*tilt,64,slide),y-5*z,drop*drop)}) rotate({15*slide*(1-drop)}) scale({mix(.49,.73*z,drop)} {mix(.45,.61*z,drop)})">{@render joint(id,1,.08*heat)}</g>
  {@render stream(114,67,151,108,marinade,7,ease(p,.145,.20)-ease(p,.35,.40))}
  {#if pours>0 && pours<3}<g opacity={Math.min(1,10*f,10*(1-f))}>{@render cupPour(f,207,50,201,101,'#a8cfd0',1,.84)}</g>{/if}
  {@render mist(x,y-20,p,.8*heat)}
{:else if step===5 || step===8}
  {@const cube=step===5}
  {@const doses=cube?1:2}
  {@const loadEnd=cube?.39:.49}
  {@const doseTime=doses*part(p,.015,loadEnd)}
  {@const mixIn=ease(p,loadEnd-.015,.865)}
  {@const phase=mixIn*4*Math.PI}
  {@const sx=157+44*Math.sin(phase)}
  {@const sy=105+5*Math.sin(2*phase)}
  {@render burner(160,177,cube?.9:.38)}{@render braiser(1,cube?'#a16a4a':sauce,cube?.92:.46,p)}
  {@render meat(cube?.09:1,!cube)}
  {#each (cube?[0]:[0,1]) as i (i)}
    {@const t=part(doseTime-i)}
    {@const dip=ease(t,.06,.41)}
    {@const tipped=ease(t,.4,.55)}
    {@const away=ease(t,.6,.98)}
    {@const fall=ease(t,.47,.69)}
    {@const tx=151+i*24}
    {@const x=mix(tx+40,tx,dip)}
    {@const y=mix(55,81,dip)}
    {#if t>0 && t<1 || i===0 && doseTime===0}<g transform="translate({x+32*away} {y-24*away}) rotate({31*tipped}) scale(.88)" opacity={1-away}>{@render spoon()}</g>{/if}
    {#if doseTime>=i && mixIn<1}
      {@const dissolve=ease(mixIn,.02,.86)}
      <g transform="translate({x+(sx-157)*.69*mixIn} {mix(y-3,104+i*3,fall)+3*Math.sin(phase)*mixIn}) rotate({-10+16*fall+phase*6}) scale({(cube?1.32:.67)*(1-dissolve)})">
        {#if cube}{@render stockCube()}{:else}{@render paste()}{/if}
      </g>
    {/if}
  {/each}
  {#if mixIn>0 && mixIn<1}<g transform="translate(158 106)" opacity={Math.sin(Math.PI*mixIn)}>
    <path d="M-30 -2q14 -6 33 -3t26 1m-47 8q18 4 41 -1" stroke={cube?'#d4a869':'#d46238'} stroke-width={2.2+mixIn} fill="none"/>
  </g>{/if}
  {#if p>loadEnd-.03 && p<.97}
    {@const touch=ease(p,loadEnd-.03,loadEnd+.045)-ease(p,.865,.97)}
    <g opacity={Math.min(1,4*touch)}><WoodenSpoon x={sx+20*(1-touch)} y={sy-44*(1-touch)} angle={22+8*Math.sin(phase)}/></g>
  {/if}
  {@render mist(112,74,p,cube?.7:.45)}
{:else if step===6}
  {@const close=ease(p,.075,.36)}
  {@const low=ease(p,.22,.46)}
  {@render burner(160,177,.9-.56*low)}{@render braiser(1,'#986344',.95-.52*low,p)}{@render meat(.12)}
  <g transform="translate({160-48*(1-close)} {93-44*(1-close)})" opacity={ease(p,.015,.075)}>{@render lid()}</g>
  {@render mist(94,71,p,.54*close)}{@render mist(217,70,p,.42*close)}
  {#if close>.8}<g opacity={ease(close,.8,1)}>{@render clock(263,38,'40 min',part(p,.36,.95))}</g>{/if}
{:else if step===7}
  {@const open=ease(p,.025,.27)}
  {@const grasp=ease(p,.24,.38)}
  {@const turn=ease(p,.39,.75)}
  {@const up=arc(turn)}
  {@const retract=ease(p,.77,.94)}
  {@render burner(160,177,.34)}{@render braiser(1,'#986344',.46,p)}
  <g transform="translate(161 {88-25*up}) rotate({-7*up}) scale(.73 {.61*(.19+.81*Math.abs(Math.cos(Math.PI*turn)))})">{@render joint(id,1,.92,turn>.5)}</g>
  {#if open<1}<g transform="translate({160-48*open} {93-44*open})" opacity={1-open}>{@render lid()}</g>{/if}
  {#if grasp>0 && retract<1}<g transform="translate({165+26*(1-grasp)+25*retract} {80-45*(1-grasp)-25*up-35*retract}) rotate({18*up}) scale(.96)" opacity={Math.min(1,4*grasp)*(1-retract)}>{@render tongs(1-grasp+retract)}</g>{/if}
  {@render mist(100,77,p,.55*open)}
{:else if step===9}
  {@const zoom=ease(p,.54,.73)}
  {@const move=ease(p,.68,.91)}
  {@const z=mix(1,.62,zoom)}
  {@const bx=mix(160,85,zoom)}
  {@const x=bx+142*move}
  {@const y=mix(93,117,zoom)-12*arc(move)}
  {@const insert=ease(p,.14,.36)-ease(p,.45,.59)}
  <g transform="translate({bx} {mix(93,117,zoom)}) scale({z}) translate(-160 -93)">{@render burner(160,177,.34*(1-move))}</g>
  <g transform="translate({x} {y}) scale({z}) translate(-160 -93)">
    {@render braiser(1,sauce,.46*(1-move),p)}{@render meat(1,true)}{@render mist(207,71,p,.65-.38*move)}
    {#if p<.6}<g transform="translate({164+11*(1-insert)} {89-21*(1-insert)}) rotate(-8)" opacity={ease(p,.02,.14)-ease(p,.48,.60)}>{@render fork()}</g>{/if}
  </g>
{/if}
