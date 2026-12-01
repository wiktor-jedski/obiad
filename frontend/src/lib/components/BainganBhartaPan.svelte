<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { gravy, seasoning, ring } from './ChickenHandiFood.svelte';
  import { tipPose, feedPose, morsel } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { cilantro } from './BengaliChickenCurryWithPotatoesFood.svelte';
  import { rice } from './ChineseTomatoEggStirFryFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { arc, pulp, bharta, vapour } from './BainganBhartaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tau=Math.PI*2;
  const groups=[['onion',25,16],['garlic',13,16],['chilli',10,17],['tomato',28,18],['pulp',25,20]] as const;
  const veg=groups.flatMap(([kind,count,at],k)=>sites(count).map(s=>({ ...s,kind,at,key:kind+s.i,order:(s.i+.5)/count,
    x:s.x*Math.cos(k)-s.y*Math.sin(k),y:s.x*Math.sin(k)+s.y*Math.cos(k)}))).sort((a,b)=>a.y-b.y);
  const leaves=sites(17);
</script>

{#snippet cook()}
  {@const load=step===16?part(p,.19,.59):part(p,.005,.48)}
  {@const t=part(p,step===16?.57:.475,.955)}
  {@const move=ease(t,.06,.91)}
  {@const stir=tau*1.65*move}
  {@const contact=ease(t,0,.1)-ease(t,.90,1)}
  {@const tomato=step<18?0:step===18?ease(t,.075,.87):1}
  {@const powder=step<19?0:step===19?ease(t,.08,.91):1}
  {@const fold=step<20?0:step===20?ease(t,.07,.87):1}
  {@const oil=step===16?ease(p,.045,.18):1}
  {@const shimmer=step===16?ease(p,.15,.25):1}
  {@const oilSpread=step===16?move:1}
  {@const sx=146+54*Math.sin(stir)}
  {@const sy=119+12*Math.cos(stir)}
  {@const redOil=step===18?ease(t,.57,.97):Number(step>18)}
  {@render burner(146,175,step===16?.82*ease(p,0,.12):.82)}<Skillet/>
  {#if fold<1}<g opacity={1-fold}>
    <g transform="translate(146 120) scale({1+.44*oilSpread} {1+.98*oilSpread}) translate(-146 -120)" opacity={1-.58*oilSpread}>{@render fat(oil,0)}</g>
    <path d="M94 118q9 -5 19 -4m68 12q13 -1 16 -4" stroke="#fae4a0" fill="none" stroke-width="1.7" opacity={shimmer*(.4+.24*Math.sin(p*29))}/>
    <g transform="translate(146 120) scale(1.02 1.17)">{@render gravy(tomato,powder,0,0,redOil,stir*.62)}</g>
  </g>{/if}
  {#if fold>0}<g transform="translate(146 120) scale({.73+.27*fold} {.73+.27*fold})" opacity={fold}>{@render bharta(1,0,step===21?Math.sin(stir)*contact:.38*Math.sin(stir)*(1-fold))}</g>{/if}
  {#if [16,17,18,20].includes(step) && load<1}<g transform={tipPose(load,119,70,40,71)}>{@render bowl()}</g>{/if}
  {#if step===16}{@render oilBottle(Math.min(.31,p*1.45))}{/if}
  {#each veg as v (v.key)}
    {#if v.at<=step && fold<1}
      {@const active=v.at===step}
      {@const stage=active?load:1}
      {@const soft=step===16?ease(t,.07,.95):1}
      {@const swing=.48*Math.sin(stir-v.x*2)*contact*(.63+.37*Math.cos(stir+v.y*2))}
      {@const rx=v.x*Math.cos(swing)-v.y*Math.sin(swing)}
      {@const ry=v.x*Math.sin(swing)+v.y*Math.cos(swing)}
      {@const dx=146+77*rx}
      {@const dy=120+19.5*ry}
      {@const retreat=v.kind==='tomato'?1-.77*tomato:v.at<18?1-.69*tomato:1}
      {@const pose=active?feedPose(stage,119,70,40,v.x,v.y,v.order,dx,dy):`translate(${dx} ${dy})`}
      {@const landed=stage===1?1:ease(stage,.40+v.order*.36,.46+v.order*.36)}
      <g transform="{pose} rotate({v.angle*.64+13*Math.sin(stir)*contact}) scale({mix(.65,.94,landed)*(v.kind==='pulp'?1.04:1)} {mix(.70,.94,landed)*(v.kind==='tomato'?1-.47*tomato:1)})" opacity={retreat*(1-fold)}>
        {#if v.kind==='onion' || v.kind==='garlic'}{@render morsel(v.kind,v.i,soft)}
        {:else if v.kind==='chilli'}{@render ring(v.i)}
        {:else if v.kind==='tomato'}{@render chunk('tomato',v.i,tomato)}
        {:else}{@render pulp(v.i,fold)}{/if}
      </g>
    {/if}
  {/each}
  {#if step===19 || step===21}
    {@const kind=step===19?'chilli':'salt'}
    <g opacity={1-ease(t,.47,.95)}>{@render seasoning(kind,load,148,121,move,stir*.52)}</g>
  {/if}
  {#if step===22}
    {@const tilt=ease(p,.045,.16)}
    {@const leave=ease(p,.83,.97)}
    {@const lip=(q:number)=>90+113*part(q,.1,.76)}
    {#if leave<1}<g transform="translate({lip(p)+26*leave} {73-41*leave}) rotate({-41*tilt}) translate(25 0) scale(.355)" opacity={1-leave}>{@render bowl()}
      {#each leaves as l (l.i)}{#if p<=.13+.54*(l.x+1)/2+.05*l.y}<g transform="translate({l.x*41} {l.y*8}) scale(1.8)">{@render cilantro(l.i,0)}</g>{/if}{/each}
    </g>{/if}
    {#each leaves as l (l.i)}
      {@const at=.13+.54*(l.x+1)/2+.05*l.y}
      {@const fall=part(p,at,at+.15)}
      {#if fall>0}<g transform="translate({mix(lip(at),146+l.x*69,fall)} {mix(73,119+l.y*16,fall*fall)}) rotate({48*(1-fall)}) scale(.79)">{@render cilantro(l.i,0)}</g>{/if}
    {/each}
  {:else if contact>0}
    <g opacity={Math.min(1,contact*2)}><WoodenSpoon x={sx+13*(1-contact)} y={sy-45*(1-contact)} angle={22+17*Math.sin(stir)}/></g>
  {/if}
  {@render vapour(122,98,p,(step===16?ease(t,.35,.92):.70)*.55)}
  {#if (step===17 || step===21) && t>.05}<g opacity={ease(t,.05,.22)}>{@render clock(57,61,step===17?'1 min':'4–5 min',move)}</g>{/if}
{/snippet}
{#snippet serve()}
  {@const frame=ease(p,.015,.24)}
  {@const hero=ease(p,.77,.97)}
  {@const ps=mix(1,.51,frame)}
  {@const px=mix(146,67,frame)-94*hero}
  {@const py=mix(120,99,frame)}
  {@const plateX=mix(411,219,frame)-58*hero}
  {@const plateY=140-11*hero}
  {@const scale=.94+.43*hero}
  {@const time=2*part(p,.25,.76)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const lift=ease(f,.16,.68)}
  {@const unload=ease(f,.66,.82)}
  {@const back=n===0?ease(f,.83,1):0}
  {@const sourceX=px+4+n*3}
  {@const sourceY=py-2}
  {@const targetX=plateX+(18+14*n)*scale}
  {@const targetY=plateY+(2-4*n)*scale}
  {@const spoonX=mix(mix(sourceX,targetX,lift),sourceX,back)}
  {@const spoonY=mix(mix(sourceY,targetY,lift)-40*arc(lift),sourceY,back)-25*arc(back)}
  <g transform="translate({px} {py}) scale({ps}) translate(-146 -120)" opacity={1-hero}>
    <Skillet/><g transform="translate(146 120) scale({1-.10*ease(time,.15,.27)-.12*ease(time,1.15,1.27)})">{@render bharta(1,1)}</g>
  </g>
  <g transform="translate({plateX} {plateY}) scale({scale*1.05} {scale*1.22})">{@render plate()}</g>
  <g transform="translate({plateX-32*scale} {plateY-2*scale}) scale({.7*scale} {.78*scale})">{@render rice()}</g>
  {#each [0,1] as i (i)}
    {@const deposit=ease(time,i+.64,i+.85)}
    {#if deposit>0}<g transform="translate({plateX+(18+14*i)*scale} {plateY+(2-4*i)*scale}) scale({scale*.40*Math.sqrt(deposit)} {scale*.61*Math.sqrt(deposit)})">{@render bharta(1,1)}</g>{/if}
  {/each}
  {#if p>.215 && p<.82}
    {@const load=ease(f,.07,.24)*(1-unload)}
    {@const approach=1-ease(p,.215,.265)}
    {@const leave=ease(p,.755,.82)}
    <g transform="translate({spoonX+15*leave} {spoonY-23*approach-36*leave}) rotate({-24*unload})" opacity={ease(p,.215,.24)*(1-leave)}>
      {@render spoon()}
      {#if load>0}<g transform="translate(0 -3) scale({.17*load} {.26*load})">{@render bharta(1,1)}</g>{/if}
    </g>
  {/if}
  {#if hero>0}{@render vapour(plateX+26*scale,plateY-17,p,.42*hero)}{/if}
{/snippet}
{#if step===23}{@render serve()}{:else}{@render cook()}{/if}
