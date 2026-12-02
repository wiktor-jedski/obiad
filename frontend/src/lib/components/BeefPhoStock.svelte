<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner, measuringCup } from './CarbonaraFood.svelte';
  import { simmer } from './PrawnFennelBisqueFood.svelte';
  import { timer } from './PadThai.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { jet, swirl } from './LaksaKingPrawnNoodlesFood.svelte';
  import { bowl, ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { definitions, item, items, pot, seasoned, seasoning, stock, veg } from './BeefPhoFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const measures=['#c09052','#bb8344','#67432c','#67432c'];
  const dishes=[43,123,203];
  function local(x:number,y:number,angle:number,k:number){const a=angle*Math.PI/180;return [k*(x*Math.cos(a)-y*Math.sin(a)),k*(x*Math.sin(a)+y*Math.cos(a))];}
  const diluted='#cb9859';
</script>

{#snippet floating(aromas:boolean,spice:boolean)}
  {#each items as q (q.i)}{#if q.kind==='veg'?aromas:spice}
    <g transform="translate({.73*q.x} {.62*q.y}) rotate({q.a}) scale(.50 .43)">{@render item(id,q)}</g>
  {/if}{/each}
{/snippet}
{#snippet measuredJug(t:number,color:string,x:number,volume:string,initial:number)}
  {@const tilt=ease(t,.04,.22)-ease(t,.75,.93)}
  {@const level=initial*(1-ease(t,.22,.74))}
  <g transform="translate({x} 61) rotate({-64*tilt}) scale(.91) translate(27 25)">
    {@render measuringCup(level,color)}
    <rect x="-14" y="7" width="27" height="12" rx="2" fill="#ebead9" stroke="none"/>
    <text x="-.5" y="16" font-size="8.5" fill="#425658" stroke="none" text-anchor="middle" font-weight="bold">{volume}</text>
  </g>
  {@render jet(t,.19,.69,x,61,163,126,color,5.8)}
{/snippet}
{@render definitions(id)}
{#if step===1}
  {@const first=part(p,.035,.47)}
  {@const second=part(p,.50,.96)}
  {@const batch=ease(first,.26,.76)}
  {@const water=ease(second,.26,.76)}
  <g transform="translate(161 126) scale(1.16)">{@render pot(.65*batch+.35*water,`rgb(${198+6*water} ${138+14*water} ${73+16*water})`)}</g>
  {#if first<1}<g opacity={1-ease(first,.86,1)}>{@render measuredJug(first,stock,160,'1 L',1)}</g>{/if}
  {#if second>0}<g opacity={ease(second,0,.06)-ease(second,.86,1)}>{@render measuredJug(second,'#a4ced1',167,'500 ml',.50)}</g>{/if}
{:else if step===4 || step===5}
  {@const spices=step===5}
  {@const camera=ease(p,.50,.66)}
  {@const out=ease(p,.91,.985)}
  {@const tip=ease(p,.63,.77)-.8*out}
  {@const clock=part(p,.025,.51)}
  {@const bounce=Math.sin(Math.PI*clock*3)**2}
  {@const toss=Math.sin(Math.PI*clock*6)}
  {@const lipX=mix(247,157,camera)-46*out+4*toss}
  {@const lipY=mix(118,78,camera)-36*out-6*bounce}
  {@const panScale=mix(.92,.56,camera)}
  {@const angle=33*tip+4*toss}
  {@const toX=mix(402,215,camera)}
  {@const toY=127}
  <g transform="translate({146-110*camera} {165+15*camera}) scale({.94-.26*camera})" opacity={1-out}>{@render burner(0,0,(spices?.73:1)*(1-camera))}</g>
  <g transform="translate({toX} {toY}) scale(.96)">{@render pot(1,diluted)}{#if spices}{@render floating(true,false)}{/if}</g>
  <g transform="translate({lipX} {lipY}) rotate({angle}) scale({-panScale} {panScale}) translate(-49 -120)" opacity={1-out}><Skillet/></g>
  {#each spices?seasoning:veg as q,j (q.i)}
    {@const start=.651+.09*(1-q.x/69)/2+.008*(j%3)}
    {@const slide=ease(p,start,start+.087)}
    {@const fall=part(p,start+.087,start+.198)}
    {@const turn=spices?clock*24:part(p,.035+(j%3)*.020,.48+(j%3)*.008)*2}
    {@const flip=spices?1:Math.cos(Math.PI*turn)}
    {@const offset=local((q.x-97+3*toss)*(1-slide),(q.y-(spices?4:11)*bounce)*(1-slide),angle,panScale)}
    <g transform="translate({mix(lipX+offset[0],toX+.96*.73*q.x,fall)} {mix(lipY+offset[1],toY+.96*.62*q.y,fall*fall)}) rotate({q.a+angle*(1-fall)+(spices?8*toss:20*Math.sin(turn*Math.PI))}) scale({mix(panScale,.48,fall)} {mix(panScale*(spices?.90:flip),.413,fall)})" style:filter={spices?`brightness(${1-.20*clock})`:undefined}>
      {@render item(id,q,ease(turn,.43,1.56))}
    </g>
  {/each}
  {#if camera<1}<g opacity={1-camera}>{@render timer(spices?'2–3 min':'3–5 min',clock)}</g>{/if}
{:else if step===6 || step===16}
  {@const back=step===16}
  {@const hot=ease(p,.055,back?.82:.35)}
  {@const low=back?0:ease(p,.45,.61)}
  {@const heat=.24+.76*hot-.66*low}
  {@render burner(160,177,heat)}
  <g transform="translate(160 109) scale(1.22)">{@render pot(1,back?seasoned:diluted)}{#if !back}{@render floating(true,true)}{/if}</g>
  {@render simmer(p*(back?1.8:1.55),hot*(1-.79*low))}
  <g opacity={hot*(.95-.43*low)}>{@render steam(141,84,p)}{@render steam(180,81,p+.2)}</g>
  {#if !back && low>0}<g opacity={low}>{@render timer('30 min',part(p,.60,.97))}</g>{/if}
{:else if step===12}
  {@const angle=42*ease(p,.04,.23)-37*ease(p,.50,.65)}
  {@const exit=ease(p,.55,.69)}
  {@const lipX=149-90*exit}
  {@const lipY=64-44*exit}
  {@const drain=ease(p,.22,.53)}
  {@const discard=ease(p,.62,.77)}
  {@const empty=ease(p,.77,.89)}
  {@const lift=ease(p,.90,.98)}
  {@const sx=mix(205,109,discard)-38*lift}
  {@const sy=mix(101,94,discard)-25*Math.sin(Math.PI*discard)-44*lift}
  {@const sa=-61*empty+18*lift}
  {@const wasteX=56}
  <g transform="translate(207 149) scale(.86)">{@render pot(drain,diluted)}</g>
  {#if discard>0}<g transform="translate({wasteX} 145) scale(.60 .64)" opacity={discard}>{@render bowl()}<path d="M-24 -2q8 -6 15 -2t13 -3q5 3 2 6q-8 4 -14 0t-14 3Z" fill="#a27b48" stroke="#806338"/></g>{/if}
  {#if p<.61}{@render jet(p,.225,.505,200,129,203,149,diluted,3.8)}{@render jet(p,.239,.50,212,131,213,147,diluted,2.7)}{/if}
  <g transform="translate({sx} {sy}) rotate({sa}) scale(.80)" opacity={1-lift}>{@render sieve()}</g>
  {#if exit<1}<g transform="translate({lipX} {lipY}) rotate({angle}) scale(.81) translate(-61 0)" opacity={1-exit}>{@render pot(1-drain,diluted)}</g>{/if}
  {@render jet(p,.155,.48,lipX,lipY,199,101,diluted,6.7)}
  {#each items as q (q.i)}
    {@const start=.15+.114*(1-q.x/68)/2+.007*(q.i%3)}
    {@const slide=ease(p,start,start+.08)}
    {@const fall=part(p,start+.08,start+.225)}
    {@const prep=local((.73*q.x-61)*(1-slide),.62*q.y*(1-slide),angle,.81)}
    {@const t=ease(p,.774+.035*(q.x+66)/132,.855+.035*(q.x+66)/132)}
    {@const slideOut=ease(t,0,.42)}
    {@const drop=part(t,.42,1)}
    {@const caught=local(mix(q.x*.55,-54,slideOut),q.y*.38*(1-slideOut),sa,.80)}
    {@const xx=mix(sx+caught[0],wasteX+.42*q.x,drop)}
    {@const yy=mix(sy+caught[1],144+.28*q.y,drop*drop)}
    <g transform="translate({mix(lipX+prep[0],xx,fall)} {mix(lipY+prep[1],yy,fall*fall)}) rotate({q.a+angle*(1-fall)+sa*fall*(1-drop)}) scale(.41 .34)">{@render item(id,q)}</g>
  {/each}
{:else if step===13}
  {@const taste=part(p,.015,.235)}
  {@const dip=ease(taste,.03,.35)}
  {@const carry=ease(taste,.37,.93)}
  {@const seq=4*part(p,.260,.815)}
  {@const stir=part(p,.82,.97)}
  {@const ready=ease(p,.17,.265)}
  {@const leave=ease(p,.815,.92)}
  <g transform="translate(164 130) scale(1.10)">{@render pot(1,`rgb(${203-31*seq/4} ${152-39*seq/4} ${89-30*seq/4})`)}</g>
  {#if taste<1}<g transform="translate({164-75*carry} {97+31*dip-110*carry}) scale(.86)" opacity={1-ease(taste,.83,1)}>{@render spoon()}{#if dip>.88}<ellipse rx="10" ry="3.8" transform="rotate(-20)" fill={diluted} stroke="none"/>{/if}</g>{/if}
  {#each dishes as x,i (x)}
    <g transform="translate({x} {49-42*(1-ready+leave)})" opacity={ready*(1-leave)}>
      <g transform="scale(.45 .47)">{@render bowl()}</g>
      <ellipse rx="25" ry="5.1" fill={measures[i]} stroke="none"/>
      {#if i===0}<path d="M-15 0q1 -5 5 -4q3 -6 7 -4q5 -4 9 2q6 -1 9 6q-16 5 -30 0Z" fill="#d1a26a" stroke="#a8794f" stroke-width="1"/>
      {:else if i===1}<path d="M-12 12q5 -6 13 -4l5 4l5 -3v7l-5 -3q-10 7 -18 -1Z" fill="#eed8a8" stroke="#6e7162" stroke-width=".8"/><circle cx="-7" cy="11.5" r="1" fill="#75694d" stroke="none"/>
      {:else}<path d="M-9 16q-2 -9 4 -8q3 -5 8 -2l7 -1q-2 6 -6 7q-2 4 -7 4Z" fill="#9bb777" stroke="#617f57" stroke-width="1"/><path d="m-5 13 3 -2m4 -1 3 -2" fill="none" stroke="#e1d8a4" stroke-width="1.7"/>{/if}
    </g>
  {/each}
  {#each measures as color,i (i)}
    {@const u=part(seq-i)}
    {@const x=dishes[Math.min(i,2)]}
    {@const move=ease(u,.17,.53)}
    {@const drop=ease(u,.55,.76)}
    {@const fade=ease(u,.79,.98)}
    {@const sx=mix(x,153+i*5,move)}
    {@const sy=mix(49,87,move)-17*Math.sin(Math.PI*move)-15*(1-ease(u,0,.14)+fade)}
    {#if u>0 && u<1}
      <g transform="translate({sx} {sy}) rotate({39*drop}) scale({i===0?.55:.72})" opacity={1-fade}>{@render spoon()}{#if drop<1 && u>.13}<ellipse rx={(i===3?7.2:10)*(1-drop)} ry={i===0?4.6:3.3} fill={color} stroke="none"/>{/if}</g>
      {#if i===0}{#each [0,1,2,3,4,5,6] as j (j)}
        {@const fall=part(u,.55+j*.021,.70+j*.021)}
        {#if fall>0 && fall<1}<circle cx={sx+(j-3)*1.3*fall} cy={sy+(130-sy)*fall*fall} r="1.9" fill={color} stroke="#986c47" stroke-width=".55"/>{/if}
      {/each}{:else}{@render jet(u,.54,.72,sx+3,sy+2,153+i*5,129,color,i===3?2.7:4)}{/if}
    {/if}
  {/each}
  {#if stir>0}<g opacity={Math.sin(Math.PI*stir)}>{@render swirl(stir,stock,.8,164,130)}</g><g transform="translate({164+32*Math.sin(stir*4*Math.PI)} {130+5*Math.cos(stir*4*Math.PI)-27*(1-ease(stir,0,.12)+ease(stir,.85,1))}) scale(.78)" opacity={ease(stir,0,.10)-ease(stir,.85,1)}>{@render spoon()}</g>{/if}
{/if}
