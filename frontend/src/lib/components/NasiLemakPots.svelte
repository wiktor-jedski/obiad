<svelte:options namespace="svg" />
<script lang="ts">
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { riceMound,paste as gingerPaste } from './LambBiryaniFood.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { cover,steam } from './ChickenCouscousTools.svelte';
  import { bay,bubbles,cupPour,stream } from './OssobucoFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import RicePrep from './LambPilafPlovPrep.svelte';
  import { sprinkle,rangeClock } from './KoshariFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { gingerDisc } from './NasiLemakFood.svelte';
  import { feedPose,tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const seasonings=[[-.62,-.3],[-.2,.3],[.03,-.21],[.5,.4],[.63,-.35],[-.55,.60],[.22,.07]];
  const eggs=[[-36,-2,-35],[-13,3,23],[11,-4,-27],[36,3,32]];
  const waterCups=[{start:.19,x:181},{start:.30,x:222}];
</script>

{#snippet lid(open:number,fog:number)}
  <g transform="scale(.675 .65) translate(-146 -120)">{@render cover(open,fog)}</g>
{/snippet}
{#snippet rice()}
  {@const milk=step===3?ease(p,.07,.19):1}
  {@const water=step===3?(ease(p,.22,.29)+ease(p,.33,.40))/2:1}
  {@const tipped=step===3?part(p,.40,.65):1}
  {@const stir=step===3?part(p,.69,.97):1}
  {@const wave=Math.sin(stir*4*Math.PI)}
  {@const close=step===4?ease(p,.04,.37):Number(step===5)}
  {@const gentle=step===5?ease(p,.035,.29):0}
  {@const cooked=step===5?ease(p,.26,.95):0}
  {@const boil=step===4?ease(p,.36,.91):step===5?1-.76*gentle:0}
  {@render burner(146,177,.66-.41*gentle)}
  <g transform="translate(146 111) scale(1.17)">
    {@render saucepan(id,0,'')}
    {@render riceMound(51,10+2*cooked,cooked,0,.69*wave)}
    <ellipse rx={59*Math.sqrt((milk+water)/2)} ry={14.5*Math.sqrt((milk+water)/2)} fill="#faf1d8" stroke="none" opacity={(milk*.84+water*.1)*(1-cooked)}/>
  </g>
  {#if step===3 && p<.23}
    {@const tilt=ease(p,.005,.075)-ease(p,.18,.23)}
    <g transform="translate(157 52) rotate({-98*tilt}) scale(.89) translate(18 0)" opacity={1-ease(p,.19,.23)}>{@render tin('coconut',1-milk)}</g>
    {@render stream(157,52,146,110,'#f8ead2',6,ease(p,.06,.084)-ease(p,.173,.20))}
  {/if}
  {#if step===3}
    {#each waterCups as cup (cup.x)}
      {@const pour=part(p,cup.start,cup.start+.13)}
      {#if pour<1 && p>.17}
        <g opacity={ease(p,.17,.19)*(1-ease(pour,.84,1))}>
          {@render cupPour(pour,cup.x,50,157,111,'#a4ced3',1,.67)}
        </g>
      {/if}
    {/each}
  {/if}
  {#if step===3 && p>.375 && p<.65}<g transform={tipPose(tipped,135,81,33,71)} opacity={ease(p,.375,.403)}>{@render bowl()}</g>{/if}
  {#if step!==3 || p>.375}
    <g opacity={step===3?ease(p,.375,.403):1}>
      {#each seasonings as pos,i (pos)}
        <g transform={feedPose(tipped,135,81,33,pos[0],pos[1],i/6,146+pos[0]*59+wave*Math.sin(i+1)*10,110+pos[1]*14+wave*Math.cos(i)*3)}>
          {#if i===6}<g transform="rotate({-18+wave*26}) scale(.88)">{@render bay()}</g>
          {:else if i===5}<g transform="scale({.42*(1-.82*stir)} {.37*(1-.82*stir)})">{@render gingerPaste(true)}</g>
          {:else}<g transform="rotate({72+12*i+wave*19}) scale(.43 .52)">{@render gingerDisc()}</g>{/if}
        </g>
      {/each}
    </g>
  {/if}
  {#if step===3 && p>=.60 && p<.77}<g opacity={ease(p,.60,.62)-ease(p,.74,.77)}>{@render sprinkle(part(p,.61,.765),181,115,'#fff9e6',.79)}</g>{/if}
  {#if step===3 && stir>0 && stir<1}
    {@const contact=ease(stir,0,.13)-ease(stir,.85,1)}
    <g opacity={contact}><WoodenSpoon x={146+37*wave} y={109+7*Math.cos(stir*4*Math.PI)-24*(1-contact)} angle={23-12*wave}/></g>
  {/if}
  {@render bubbles(p,146,111,55,12,boil*(1-.9*cooked))}
  <g transform="translate(146 111) scale(1.17)">{@render lid(1-close,boil*.8+cooked*.15)}</g>
  <g opacity={boil*.84}>{@render steam(217,107,p)}</g>
  {#if step===5}<g opacity={gentle}>{@render rangeClock(251,45,'20–30 min',part(p,.26,.95))}</g>{/if}
{/snippet}
{#snippet eggPan()}
  {@const water=step===6?ease(p,.15,.46):1}
  {@const cooling=step===8}
  {@const setup=cooling?ease(p,.10,.25):0}
  {@const hot=step===6?ease(p,.48,.92):cooling?.12*(1-setup):1-ease(p,.08,.42)*.88}
  {@const move=step===7?ease(p,.015,.29):Number(cooling)}
  {@const close=step===7?ease(p,.27,.49):cooling?1-ease(p,0,.13):0}
  {@const x=125+59*move+25*setup}
  {@const y=111-14*Math.sin(Math.PI*move)}
  {@const scale=1.18-.22*move-.17*setup}
  {@const t=cooling?4*part(p,.25,.90):0}
  <g transform="translate({125-61*move} {179-6*move}) scale({1-.32*move})" opacity={1-setup}>
    {@render burner(0,0,step===6?.79*ease(p,.28,.59):cooling?0:.79*(1-ease(p,0,.15)))}
  </g>
  <g transform="translate({x} {y}) scale({scale})">
    {@render saucepan(id,0,'')}
    {#each eggs as e,i (e)}{#if t<=i+.10}<g transform="translate({e[0]} {e[1]+.55*hot*Math.sin(32*p+i)}) rotate({e[2]}) scale(.55)">{@render egg(true)}</g>{/if}{/each}
    <ellipse rx={59*Math.sqrt(water)} ry={14.8*Math.sqrt(water)} fill="#a3cfd5" opacity=".59" stroke="none"/>
    {@render bubbles(p,0,0,49,10,hot)}
    {@render lid(1-close,.45*close)}
  </g>
  {#if step===6 && p<.55}<g opacity={1-ease(p,.48,.55)}>{@render cupPour(part(p,0,.56),164,54,139,112,'#a7d2d7',1,.96)}</g>{/if}
  <g opacity={hot}>{@render steam(x+(close?66:2),94,p)}</g>
  {#if step===7}<g opacity={close}>{@render rangeClock(237,46,'10–12 min',part(p,.49,.95))}</g>{/if}
  {#if cooling && setup>0}
    {@const k=Math.min(3,Math.floor(t))}
    {@const f=t-k}
    {@const carry=ease(f,.10,.58)}
    {@const back=k<3?ease(f,.72,1):0}
    {@const next=eggs[Math.min(3,k+1)]}
    {@const sx=mix(x+scale*eggs[k][0],83+eggs[k][0],carry)}
    {@const sy=mix(y+scale*eggs[k][1]+5,130+eggs[k][1],carry)-40*Math.sin(Math.PI*carry)}
    <g transform="translate(83 135)" opacity={setup}>
      {@render bowl()}<ellipse rx="63" ry="13.5" fill="#9ccfd5" stroke="none"/>
    </g>
    <g transform="translate({mix(sx,x+scale*next[0],back)} {mix(sy,y+scale*next[1]+5,back)-26*Math.sin(Math.PI*back)-20*(1-setup+ease(p,.90,.96))}) rotate({-17*ease(f,.58,.72)*(1-back)}) scale(.67)" opacity={setup*(1-ease(p,.90,.96))}>{@render slotted()}</g>
    {#each eggs as e,i (e)}
      {#if t>i+.10}
        {@const lift=ease(t-i,.10,.58)}
        {@const drop=ease(t-i,.58,.72)}
        <g transform="translate({mix(x+scale*e[0],83+e[0],lift)} {mix(y+scale*e[1],125+e[1],lift)-40*Math.sin(Math.PI*lift)+10*drop}) rotate({e[2]+10*drop}) scale({.55*mix(scale,1,lift)})">{@render egg(true)}</g>
        {#if drop>0 && drop<1}<ellipse cx={83+e[0]} cy={135+e[1]} rx={9+8*drop} ry={2+2*drop} fill="none" stroke="#e4f3ec" opacity={1-drop}/>{/if}
      {/if}
    {/each}
    <ellipse cx="83" cy="135" rx="63" ry="13.5" fill="#a8d7dc" opacity={.35*setup} stroke="none"/>
    <path d="M29 135q11 6 24 6m42 -14q15 0 23 3" fill="none" stroke="#e1f1ea" opacity={setup}/>
  {/if}
{/snippet}
{#if step===1}<RicePrep step={12} progress={p}/>{:else if step<=5}{@render rice()}{:else}{@render eggPan()}{/if}
