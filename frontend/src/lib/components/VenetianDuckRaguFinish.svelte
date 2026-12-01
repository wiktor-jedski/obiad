<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { spoon, ease, part, mix, sieve } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { crumb } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { pan, platter, spread, solids, fibers, sauce, herbs, tube, tubes, shred } from './VenetianDuckRaguFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const milk='#fff2d6', water='#d1d6b7';
  const pieces=spread.flatMap(([x,y,a],i)=>fibers.map(h=>({x:x*.72+h.x*13,y:y*.53+h.y*4,a:a+h.angle*.43,i:i*8+h.i})));
  const batches=tubes.map(s=>(s.x<0?0:1)+(s.y<0?0:2));
  const groups=batches.reduce((a,b,i)=>{a[b].push(tubes[i]);return a;},[[],[],[],[]] as (typeof tubes)[]).map(g=>({x:g.reduce((v,s)=>v+s.x,0)/g.length,y:g.reduce((v,s)=>v+s.y,0)/g.length}));
  const rasps=[0,1,2];
</script>

{#snippet milkMeasure(t:number,dx:number)}
  {@const reach=ease(t,0,.20)}
  {@const tip=ease(t,.20,.43)-ease(t,.78,.96)}
  {@const empty=ease(t,.39,.76)}
  {@const out=ease(t,.80,1)}
  {@const x=160+dx+30*(1-reach)+30*out}
  {@const y=65-18*(1-reach)-17*out}
  <g opacity={reach-out}>
    {@render stream(x-8,y+1,x-10,102,milk,3.8,ease(t,.37,.45)-ease(t,.72,.81))}
    <g transform="translate({x} {y}) rotate({-37*tip}) scale(.87)">{@render spoon()}
      {#if empty<1}<ellipse cy="-1" rx={11*Math.sqrt(1-empty)} ry={5*Math.sqrt(1-empty)} transform="rotate(-20)" fill={milk} stroke="#d6c6a9" stroke-width=".8"/>{/if}
    </g>
  </g>
{/snippet}
{#snippet meat(i:number)}<g transform="scale(.72)">{@render shred(i)}</g>{/snippet}
{#snippet ragu(t:number,level:number)}
  {@render sauce(level,1,1)}{@render herbs(1)}
  {#each pieces as b (b.i)}<g transform="translate({solids[b.i].x*77+2*Math.sin(t*12+b.i)*Math.sin(t*Math.PI)} {solids[b.i].y*16}) rotate({solids[b.i].angle})">{@render meat(b.i)}</g>{/each}
{/snippet}
{#snippet bite(i:number, coat:number)}
  {@render tube(1,coat)}
  {#if coat>0}<g opacity={coat} transform="translate(-3 -2) rotate(-17) scale(.57 .51)">{@render shred(i)}</g>
    <path d="M-7 2q2 -.8 4 .3m6 -5 1.8 -.5" stroke="#b74e33" opacity={coat} stroke-width="1.8" fill="none"/>{/if}
{/snippet}
{#if step===16}
  {@const feed=part(p,.015,.32)}
  {@const tilt=ease(feed,.05,.22)}
  {@const exit=ease(feed,.76,1)}
  {@const m1=part(p,.32,.49)}
  {@const m2=part(p,.49,.66)}
  {@const stir=part(p,.63,.83)}
  {@const a=stir*2*Math.PI}
  {@const simmer=part(p,.73,.975)}
  <g transform="translate(160 101)">{@render pan(.21)}{@render sauce(.96-.12*simmer,1,ease(stir,0,1))}{@render herbs(1)}</g>
  {#if exit<1}<g transform="translate({111-90*exit} {50-30*exit}) rotate({16*tilt})" opacity={1-exit}>{@render platter(.95,.94)}</g>{/if}
  {#each pieces as b (b.i)}
    {@const move=ease(feed,.13+.013*b.i,.37+.017*b.i)}
    {@const s=solids[b.i]}
    <g transform="translate({mix(111+b.x,160+s.x*77+7*Math.sin(a),move)} {mix(49+b.y+b.x*.24*tilt,101+s.y*16+1.5*Math.sin(a),move*move)}) rotate({mix(b.a,s.angle,move)})">{@render meat(b.i)}</g>
  {/each}
  {#each [m1,m2] as dose,i}
    {@const entered=ease(dose,.44,.77)}
    {#if entered>0}<path d="M0 0q7 -2 14 .2t17 -.3" transform="translate({144+i*17+10*stir} {101+i*5}) scale({entered} {1+.9*stir})" stroke={milk} stroke-width={3.6-2*stir} opacity={1-ease(stir,.08,.92)} fill="none"/>{/if}
    {#if dose>0 && dose<1}{@render milkMeasure(dose,(i?16:-7))}{/if}
  {/each}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.1)-ease(stir,.88,1)}><WoodenSpoon x={160+49*Math.sin(a)} y={101+9*Math.cos(a)-19*(1-ease(stir,0,.1))} angle={19-12*Math.sin(a)}/></g>{/if}
  {@render bubbles(p,160,103,79,16,.22+.52*simmer)}<g opacity={.39+.6*simmer}>{@render steam(201,82,p)}</g>
  {#if simmer>0}<g transform="scale(.84)" opacity={ease(simmer,0,.18)}>{@render timer('10–15 min',simmer)}</g>{/if}
{:else if step===19}
  {@const feed=part(p,.01,.34)}
  {@const tilt=ease(feed,.09,.38)}
  {@const exit=ease(feed,.75,1)}
  {@const stir=part(p,.33,.95)}
  {@const a=stir*4*Math.PI}
  {@const reach=ease(p,.51,.63)-ease(p,.74,.85)}
  {@const pour=ease(p,.625,.661)-ease(p,.711,.746)}
  {@const added=ease(p,.65,.725)}
  {@const cupX=mix(38,113,reach)}
  {@const cupY=mix(148,68,reach)}
  <g transform="translate(160 108)">{@render pan(.28)}{@render ragu(stir,.84-.28*ease(stir,.05,.48)+.28*added)}</g>
  {#if exit<1}<g transform="translate({104-95*exit} {55-42*exit}) rotate({31*tilt}) scale(.86 .78)" opacity={1-exit}>{@render sieve()}</g>{/if}
  {#each tubes as s,j (s.i)}
    {@const fall=ease(feed,.12+j*.026,.37+j*.028)}
    {@const slide=ease(feed,.07+j*.021,.13+j*.026)}
    {@const flip=Math.max(0,Math.sin(a+s.i*.17))*Math.sin(stir*Math.PI)}
    {@const coated=ease(stir,.02+.008*j,.33+.010*j)}
    <g transform="translate({mix(104+mix(36*s.x,47,slide),160+72*s.x+10*flip,fall)} {mix(54+5*s.y+(11+10*s.x)*tilt,106+15*s.y-14*flip,fall*fall)}) rotate({s.angle*.76+28*tilt*(1-fall)+21*flip}) scale({mix(.62,.85,fall)})">{@render bite(s.i,coated)}</g>
  {/each}
  {#if stir>0 && stir<1}<g opacity={ease(stir,0,.09)-ease(stir,.90,1)}><WoodenSpoon x={160+54*Math.sin(a)} y={108+10*Math.cos(a)-12*Math.max(0,Math.sin(a))} angle={27-16*Math.sin(a)}/></g>{/if}
  {@render stream(cupX,cupY,118,110,water,3.2,pour)}
  <g transform="translate({cupX} {cupY}) rotate({-56*pour}) scale(.68) translate(27 25)">{@render measuringCup(1-.27*added,water)}</g>
  <g transform="scale(.84)" opacity={ease(stir,0,.18)}>{@render timer('1 min',stir)}</g>
{:else if step===20}
  {@const t=4*part(p,.02,.57)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const zoom=ease(p,.565,.69)}
  {@const cx=100-249*zoom}
  {@const cy=115}
  {@const px=mix(234,160,zoom)}
  {@const py=mix(135,130,zoom)}
  {@const ps=mix(.75,1.32,zoom)}
  {@const garnish=part(p,.695,.976)}
  {@const rasp=3*garnish}
  {@const stroke=rasp-Math.min(2,Math.floor(rasp))}
  {@const down=ease(stroke,.06,.58)-ease(stroke,.68,.96)}
  <g transform="translate({cx} {cy}) scale(.69)">{@render pan(-1)}{@render ragu(0,.84-.63*part(t,0,4))}</g>
  <g transform="translate({px} {py}) scale({ps})">{@render platter(1.44,1.65)}
    {#each groups as g,j (g)}
      {@const lay=ease(t-j,.69,.84)}
      {#if lay>0}<g transform="translate({g.x*62} {g.y*18}) scale({lay*.37} {lay*.52})">{@render sauce(1,1,1)}</g>{/if}
    {/each}
  </g>
  {#each groups as g,j (g)}
    {@const jf=t-j}
    {@const gather=ease(jf,.10,.27)}
    {@const carry=ease(jf,.26,.70)}
    {@const spill=ease(jf,.70,.84)}
    {@const sx=mix(cx+.69*72*g.x,px+ps*62*g.x,carry)}
    {@const sy=mix(cy+.69*15*g.y,py+ps*18*g.y-4,carry)-39*Math.sin(carry*Math.PI)}
    {#if j===k && p<.58}<g transform="translate({sx} {sy+8-12*(1-gather)}) rotate({17*spill}) scale(.86) translate(11 0)" opacity={ease(jf,0,.1)-ease(jf,.82,1)}><KitchenLadle full={gather*(1-spill)} liquid="#a45234"/></g>{/if}
    {#each tubes as s,i (s.i)}{#if batches[i]===j}
      {@const x=mix(mix(cx+.69*72*s.x,sx+(s.x-g.x)*13,gather),px+ps*67*s.x,spill)}
      {@const y=mix(mix(cy+.69*15*s.y,sy+(s.y-g.y)*5,gather),py+ps*(18*s.y-2),spill*spill)}
      <g transform="translate({x} {y}) rotate({s.angle*.76+17*Math.sin(carry*Math.PI)}) scale({mix(.59,ps*.83,carry)})">{@render bite(s.i,1)}</g>
    {/if}{/each}
  {/each}
  {#if garnish>0}
    {#each rasps as r (r)}
      {#each solids.slice(0,9) as s (s.i)}
        {@const drop=ease(rasp-r,.27+s.i*.04,.53+s.i*.045)}
        {#if drop>0}<g transform="translate({mix(143+r*14+s.x*6,px+65*solids[9*r+s.i].x,drop)} {mix(77,py-4+20*solids[9*r+s.i].y,drop*drop)}) rotate({s.angle*2}) scale(.77)">{@render crumb('cheese',s.i+r)}</g>{/if}
      {/each}
    {/each}
    {#if garnish<1}
      {@const active=Math.min(2,Math.floor(rasp))}
      {@const gx=143+active*14}
      <g opacity={ease(garnish,0,.07)-ease(garnish,.87,1)}>
        <g transform="translate({gx} 77) scale(.41) translate(-162 -145)"><BoxGrater/></g>
        <g transform="translate({gx+6-5*down} {44+21*down}) rotate(-8) scale({.73-.21*garnish})"><path d="M-27 4l35 -13 3 12 -23 10Z" fill="#dec28a" stroke="#ac8c56"/><path d="M-27 4l11 -17 24 4 -20 16Z" fill="#f5dda1" stroke="#b89964"/><path d="M-13 12l24 -9" stroke="#b89158" stroke-width="2.4"/><path d="M-15 -6l4 -.6m8 2 3 -.5" stroke="#c6a567" stroke-width="1.2"/></g>
      </g>
    {/if}
  {/if}
{/if}
