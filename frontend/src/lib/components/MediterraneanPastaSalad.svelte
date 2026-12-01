<svelte:options namespace="svg" />
<script lang="ts">
  import Water from './MediterraneanPastaSaladWater.svelte';
  import Prep from './MediterraneanPastaSaladPrep.svelte';
  import { batches, bite, dish, foodDefs, pieces, salad, stages, xAt, yAt, type Kind, type Piece } from './MediterraneanPastaSaladFood.svelte';
  import { bowl, ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { drips } from './KoshariFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tunaTin } from './TunaNicoiseFood.svelte';
  import { mill } from './IrishStewFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import Leftovers, { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const vegAndPasta:Kind[]=['pasta'];
  const toppings:Kind[]=['olive','cheese','tuna'];
  const drains=['cheese','tuna'] as const;
  const pepperTargets=batches.pasta.map(s=>[xAt(s),yAt(s)+5]);
  const source={pasta:{x:132,y:68,r:38},olive:{x:83,y:63,r:24},cheese:{x:161,y:55,r:27},tuna:{x:248,y:65,r:29}};
  type Source=keyof typeof source;
  const addTime=(k:Kind,t:number)=>k==='pasta'?part(t,.015,.52):part(t,.015+toppings.indexOf(k)*.155,.305+toppings.indexOf(k)*.155);
  const endGroup=(s:Piece)=>s.u<-.28?0:s.u<.28?1:2;
</script>

<!-- Measure into the spoon first. The moving lip then lays down a ribbon over the food. -->
{#snippet dressing(t:number,x:number,dir:number)}
  {@const tilt=ease(t,.41,.58)-ease(t,.78,.92)}
  {@const sweep=ease(t,.47,.77)}
  {@const leave=ease(t,.81,.99)}
  {@const sx=x+dir*39*sweep+dir*24*leave}
  {@const sy=75+6*tilt-31*leave}
  {@const full=ease(t,.07,.29)-ease(t,.50,.77)}
  {#if t<1}
    <g transform="translate({sx} {sy}) rotate({dir*35*tilt}) scale(-.87 .87)" opacity={1-leave}>
      {@render spoon()}<ellipse rx={10.7*Math.sqrt(full)} ry={4.6*Math.sqrt(full)} transform="rotate(-20)" fill="#d5b04c" stroke="none" />
    </g>
    {#if t<.44}<g transform="translate({x-.67*159} {75-.67*120}) scale(.67)">{@render oilBottle(.30*part(t,0,.44))}</g>{/if}
    {@render stream(`M${sx+dir*9} ${sy+5} Q${sx+dir*10} 99 ${sx+dir*6} 121`,.48,.81,t,'#d7b244',3.3)}
  {/if}
{/snippet}

{#snippet carrier(k:Source,t:number)}
  {@const v=source[k]}
  {@const base=k==='pasta'||k==='cheese'||k==='tuna'?60:85}
  {#if t<1}<g transform={tipPose(t,v.x,v.y,v.r,base)} opacity={1-ease(t,.81,1)}>
    {#if k==='pasta'}{@render colander()}{:else if k==='olive'}{@render plate()}{:else}{@render sieve()}{/if}
  </g>{/if}
{/snippet}

{#snippet toss(stage:number)}
  {@const adding=stage===2?vegAndPasta:stage===3?toppings:[]}
  {@const dress=part(p,.015,.51)}
  {@const turn=part(p,stage===3?.61:.51,.955)}
  {@const folded=ease(turn,.04,.90)}
  {@const angle=4*Math.PI*turn}
  {@const toolX=160-51*Math.cos(angle)}
  {@const reach=ease(turn,0,.12)-ease(turn,.87,1)}
  {@const oil=stage===1?ease(dress,.52,.78):1}
  {@render dish()}
  {#if oil>0}<ellipse cx={155+5*folded} cy="123" rx={oil*(23+50*folded)} ry={oil*(4+7*folded)} fill="#cead53" fill-opacity=".58" stroke="none" />{/if}
  {#each adding as kind (kind)}{@render carrier(kind as Source,addTime(kind,p))}{/each}
  {#each pieces as s (s.key)}
    {#if stages[stage].includes(s.kind)}
      {@const incoming=adding.includes(s.kind)}
      {@const t=incoming?addTime(s.kind,p):1}
      {@const v=incoming?source[s.kind as Source]:null}
      {@const group=v?mix(v.x*.61+59,160,folded):160}
      {@const gx=group+s.u*(v?mix(25,79,folded):79)}
      {@const gy=v?mix(122+7*s.v,yAt(s),folded):yAt(s)}
      {@const lift=reach*Math.max(0,1-Math.abs(toolX-gx)/48)*Math.max(0,Math.sin(angle))}
      {@const wave=Math.sin(angle)*reach}
      {@const tx=gx+7*wave+4*s.u*lift}
      {@const ty=gy-(stage===3?10:17)*lift+1.9*s.u*wave}
      {@const fall=v?part(t,.24+.36*s.order,.43+.36*s.order):1}
      {@const gloss=stage===1?oil*Math.max(folded,1-Math.min(1,Math.abs(gx-159)/45)):(s.kind==='basil'||s.kind==='tomato'?1:.27*folded)}
      <g transform="{v?feedPose(t,v.x,v.y,v.r,s.x,s.y,s.order,tx,ty):`translate(${tx} ${ty})`} rotate({s.angle+lift*21+31*(1-fall)*ease(t,.04,.24)}) scale({mix(.62,1,fall)})">{@render bite(id,s,gloss)}</g>
    {/if}
  {/each}
  {#if stage===1 && dress<1}{@render dressing(dress,135,1)}{/if}
  {#if reach>0}<g transform="translate({toolX} {121+6*Math.cos(angle)-48*(1-reach)-(stage===3?10:17)*Math.max(0,Math.sin(angle))*reach}) scale(.93)" opacity={reach}>{@render tongs(.60+.36*Math.cos(angle))}</g>{/if}
{/snippet}

{#snippet drainToppings()}
  {@render basin()}
  {#each drains as k,j (k)}
    {@const cx=j?226:92}
    {@const lip=cx-13}
    {@const t=part(p,j?.16:.025,j?.93:.79)}
    {@const empty=ease(t,.22,.73)}
    {@render drips(cx,146,p,ease(t,.25,.37)-ease(t,.78,1))}
    <g transform="translate({cx} 119) scale({j?.65:-.65} .71)">{@render sieve()}</g>
    {#if t<1}<g transform={tipPose(t,lip,63,26,j?19:71)} opacity={1-ease(t,.81,1)}>
      {#if j}{@render tunaTin(1-empty)}{:else}{@render bowl()}<ellipse rx={60*Math.sqrt(1-empty)} ry={14*Math.sqrt(1-empty)} fill="#d7e1d1" stroke="none"/>{/if}
    </g>{/if}
    {@render stream(`M${lip} 63 Q${lip+12} 83 ${cx} 117`,.20,.78,t,j?'#c3b38b':'#bccdcb',4.5)}
    {#each batches[k] as s (s.i)}
      {@const fall=part(t,.24+.36*s.order,.43+.36*s.order)}
      <g transform="{feedPose(t,lip,63,26,s.x,s.y,s.order,cx+28*s.x,116+5*s.y)} rotate({s.angle}) scale({mix(.48,.81,fall)})">{@render bite(id,s)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet chill()}
  {@const slide=ease(p,.07,.60)}
  {@render fridge()}
  <g transform="translate({mix(83,216,slide)} {mix(132,117,slide)-12*Math.sin(slide*Math.PI)}) scale({mix(.81,.39,slide)}) translate(-160 -125)">
    {@render dish()}{@render salad(id,3,.54)}
  </g>
  <g transform="translate(13 1)" opacity={ease(p,.54,.67)}>{@render timer('≥30 min',part(p,.62,.97))}</g>
{/snippet}

{#snippet pepper()}
  {@render dish()}{@render salad(id,3,.54)}
  {@render mill(mix(.075,1,part(p,.01,.98)),151,74,122,66,pepperTargets)}
{/snippet}

{#snippet serve()}
  {@const first=part(p,0,.185)}
  {@const second=part(p,.185,.375)}
  {@const oil=ease(first,.52,.78)+ease(second,.52,.78)}
  {@const setup=ease(p,.385,.50)}
  {@const retire=ease(p,.924,.99)}
  {@const bx=160-74*setup-196*retire}
  {@const by=125-53*setup-33*retire}
  {@const size=1-.39*setup}
  {@const px=203-43*retire}
  {@const py=143-10*retire}
  {@const scoop=3*part(p,.51,.91)}
  {@const cur=Math.min(2,Math.floor(scoop))}
  {@const f=scoop-cur}
  <g transform="translate({px} {py+102*(1-setup)}) scale(1.22 1.48)">{@render plate()}</g>
  <g transform="translate({bx} {by}) scale({size}) translate(-160 -125)">{@render dish()}
    <ellipse cx="159" cy="122" rx="71" ry="13" fill="#ceaf5a" fill-opacity={.42+.04*oil} stroke="none" />
  </g>
  {#if scoop>0 && scoop<3}
    {@const travel=ease(f,.16,.68)}
    {@const away=ease(f,.76,.98)}
    {@const ox=(cur-1)*41}
    <g transform="translate({mix(bx+ox*size,px+ox,travel)+55*away} {mix(by-2,py-2,travel)-25*Math.sin(Math.PI*travel)-24*away}) rotate({-17+travel*31}) scale(1.19)" opacity={ease(f,0,.10)*(1-away)}>{@render spoon()}</g>
  {/if}
  {#each pieces as s (s.key)}
    {@const served=s.i%2===0}
    {@const batch=endGroup(s)}
    {@const travel=served?ease(scoop-batch,.16,.68):0}
    {@const settle=served?ease(scoop-batch,.66,.84):0}
    {@const squeeze=served?ease(scoop-batch,.03,.17)*(1-settle):0}
    {@const ox=mix(79*s.u,41*(batch-1)+s.u*7,squeeze)}
    {@const oy=mix(yAt(s)-125,-4+s.v*4,squeeze)}
    {@const added=(s.u<.17?ease(first,.52,.78):ease(second,.52,.78))}
    <g transform="translate({mix(bx+ox*size,px+ox,travel)} {mix(by+oy*size,py+oy*1.35,travel)-25*Math.sin(Math.PI*travel)}) rotate({s.angle+8*Math.sin(Math.PI*travel)}) scale({mix(size,1,travel)})">{@render bite(id,s,.45+.55*added,1)}</g>
  {/each}
  {#if first<1}{@render dressing(first,126,1)}{:else if second<1}{@render dressing(second,200,-1)}{/if}
{/snippet}

{#snippet remaining()}<g transform="scale(.60 .64) translate(-160 -122)">{@render salad(id,3,1,1)}</g>{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1 || step===2 || step===3 || step===8 || step===9}<Water {step} progress={p}/>
  {:else if step>=4 && step<=6}<Prep {step} progress={p}/>
  {:else}
    {@render foodDefs(id)}
    {#if step===7}{@render toss(1)}{:else if step===10}{@render toss(2)}{:else if step===11}{@render drainToppings()}
    {:else if step===12}{@render toss(3)}{:else if step===13}{@render chill()}{:else if step===14}{@render pepper()}
    {:else if step===15}{@render serve()}{:else if step===16}<Leftovers step={6} progress={p} leftovers={remaining}/>{/if}
  {/if}
</g>
