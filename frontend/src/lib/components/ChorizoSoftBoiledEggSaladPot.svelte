<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bubbles, steam } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { inPot, boiled } from './ChorizoSoftBoiledEggSaladFood.svelte';
  import type { Boiled } from './ChorizoSoftBoiledEggSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const potatoes=inPot.filter(v=>v.kind==='potato');
  const beans=inPot.filter(v=>v.kind==='bean');
  const eggs=inPot.filter(v=>v.kind==='egg');
  const potX=163,potY=108,scale=1.22;
  const shells=[[38,122],[53,116],[67,124],[83,118]];
  const colX=211,colY=123;
  const water='#a1c4c6';
  const drainOrder=[...potatoes,...eggs,...beans].map((v,i)=>({v,order:(i*7%inPot.length)/(inPot.length-1)}));
  // Keep the eggs at the back and the vegetables visible at the front of the basket.
  const basketX=(v:Boiled)=>v.kind==='egg'?v.x*1.1:v.kind==='bean'?23+v.x*.45:-23+v.x*.50;
  const basketY=(v:Boiled)=>v.kind==='egg'?-10+v.y*.3:1+v.y*.63;
</script>
{#snippet item(v:Boiled,x:number,y:number,a:number,size:number,cook=1)}
  <g transform="translate({x} {y}) rotate({a}) scale({size})">{@render boiled(v,cook)}</g>
{/snippet}
{#snippet waterSurface(heat:number)}
  <g transform="translate({potX} {potY}) scale({scale}) translate(-160 -112)">
    <ellipse cx="160" cy="112" rx="60" ry="15.1" fill={water} opacity=".38" stroke="none"/>
    <path d="M111 116 q9 4.5 22 5 m37 2 q13 0 25 -4" stroke="#d7eae3" fill="none" stroke-width="1.6"/>
    {@render bubbles(p,heat)}<g transform="translate(161 90)">{@render steam(p,heat)}</g>
  </g>
{/snippet}
{#snippet bathFood(v:Boiled)}
  {@render item(v,potX+v.x*scale,potY+v.y*scale+.54*Math.sin(26*p+v.i),v.a,scale)}
{/snippet}
{#snippet runoff(x:number,y:number,amount:number)}
  {#if amount>0}<g fill="#99c6cc" stroke="none" opacity={amount}>{#each [-25,-12,-3,9,23] as dx,i (dx)}
    {@const f=(p*6+i*.21)%1}
    <path d="M0 -3.2 Q-3.1 .7 -.9 2.4 Q2.8 4 1.6 .1Z" transform="translate({x+dx} {y+14*f})" opacity={1-.58*f}/>
  {/each}</g>{/if}
{/snippet}
{#snippet basket(x:number,y:number,s:number)}<g transform="translate({x} {y}) scale({s})">{@render colander()}</g>{/snippet}

{#if step>=5 && step<=7}
  {@const load=step===5 ? part(p,.19,.77) : part(p,.13,.74)}
  {@const rim=39}
  <g transform="translate({potX} {potY}) scale({scale}) translate(-160 -112)">{@render burner(160,172,.91)}<SoupVessel fill={water}/></g>
  {#if step>=6}{#each potatoes as v (v.i)}{@render bathFood(v)}{/each}{/if}
  {#if step===7}{#each eggs as v (v.i)}{@render bathFood(v)}{/each}{/if}
  {#if step===5 || step===7}
    {@const batch=step===5?potatoes:beans}
    <g transform={tipPose(load,110,66,rim,86)}>{@render plate()}</g>
    {#each batch as v (v.i)}
      {@const order=v.i/(batch.length-1)}
      {@const drop=ease(load,.24+.36*order,.43+.36*order)}
      <g transform={feedPose(load,110,66,rim,v.x/49,v.y/9,order,potX+scale*v.x,potY+scale*v.y)}>
        <g transform="translate(0 {.54*drop*Math.sin(26*p+v.i)}) rotate({v.a+22*(1-drop)*ease(load,.04,.24)}) scale({mix(.86,scale,drop)})">{@render boiled(v,step===7?ease(p,.57,.97):1)}</g>
      </g>
    {/each}
    {#if step===5}{@render season(part(p,0,.24),182,potY)}{/if}
  {:else}
    {@const t=4*part(p,.12,.92)}
    {@const k=Math.min(3,Math.floor(t))}
    {@const f=t-k}
    {@const lift=ease(f,.06,.57)}
    {@const back=ease(f,.63,1)}
    {@const nx=Math.min(3,k+1)}
    {@const leave=ease(p,.88,1)}
    <g transform="translate({61-119*leave} 124) scale(.43 .65)">{@render plate()}</g>
    <g transform="translate({mix(mix(shells[k][0],potX+scale*eggs[k].x,lift),shells[nx][0],back*(k<3?1:0))+38*leave} {mix(mix(shells[k][1]+5,potY+scale*eggs[k].y+7,lift)-41*Math.sin(Math.PI*lift),shells[nx][1]+5,back*(k<3?1:0))-26*Math.sin(Math.PI*back)-42*leave}) scale(.67)" opacity={1-leave}>{@render slotted()}</g>
    {#each eggs as v (v.i)}
      {@const fly=ease(t-v.i,.06,.57)}
      {@render item(v,mix(shells[v.i][0],potX+v.x*scale,fly),mix(shells[v.i][1]-1,potY+scale*v.y,fly)-41*Math.sin(Math.PI*fly)+.54*fly*Math.sin(26*p+v.i),v.a,mix(.92,scale,fly))}
    {/each}
  {/if}
  {@render waterSurface(.9)}
  {@render clock(263,48,step===5?'12 min':step===6?'6 min':`${10+Math.round(2*ease(p,.64,.99))} min`,step===5?part(p,0,1)*.5:step===6?.5:.83+.17*ease(p,.64,.99))}
{:else if step===8}
  {@const setup=ease(p,0,.24)}
  {@const pour=part(p,.24,.89)}
  {@const rim=51}
  {@const lipX=149}
  {@const lipY=76}
  {@const sx=mix(potX,lipX-rim,setup)}
  {@const sy=mix(potY,lipY,setup)}
  {@const s=mix(scale,rim/61,setup)}
  {@const level=1-ease(pour,.21,.76)}
  {@const flow=ease(pour,.17,.27)-ease(pour,.73,.81)}
  <g opacity={setup}>{@render basin()}{@render basket(colX,colY,1.04)}</g>
  {#if setup<1}<g opacity={1-setup} transform="translate({potX} {potY}) scale({scale}) translate(-160 -112)">{@render burner(160,172,.91*(1-setup))}</g>{/if}
  {@render stream(lipX,lipY,200,colY,water,7.5,flow)}
  <g opacity={1-ease(pour,.81,1)} transform={pour===0?`translate(${sx} ${sy}) scale(${s}) translate(-160 -112)`:tipPose(pour,lipX,lipY,rim,61)+' translate(-160 -112)'}><SoupVessel fill="#888f8c"/>
    {#if level>0}<ellipse cx={160+61*(1-level)} cy="112" rx={61*level} ry={15.3*Math.sqrt(level)} fill={water} stroke="none"/>{/if}
  </g>
  {#each drainOrder as {v,order} (v)}
    {@const fly=ease(pour,.24+.36*order,.43+.36*order)}
    <g transform={setup===1?feedPose(pour,lipX,lipY,rim,v.x/(61*.76),v.y/(61*.22),order,colX+basketX(v),colY+basketY(v)):`translate(${sx+v.x*s} ${sy+v.y*s})`}>
      <g transform="rotate({v.a+(v.i%2?14:-14)*fly}) scale({mix(s,1.05,fly)})">{@render boiled(v)}</g>
    </g>
  {/each}
  {#if setup<1}<g opacity={1-setup}>{@render waterSurface(.9*(1-setup))}</g>{/if}
  <g transform="translate({colX} {colY-21})">{@render steam(p,.6*ease(pour,.21,.72))}</g>
  {@render runoff(colX,colY+46,Math.max(flow,.63*(ease(p,.58,.75)-ease(p,.92,1))))}
{:else if step===9}
  {@const setup=ease(p,0,.15)}
  {@const t=4*part(p,.16,.68)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const fly=ease(f,.06,.60)}
  {@const back=ease(f,.68,1)}
  {@const nx=Math.min(3,k+1)}
  {@const fromX=mix(colX,86,setup)}
  {@const flow=ease(p,.20,.27)-ease(p,.93,1)}
  {@const toX=224+173*(1-setup)+Math.sin(Math.PI*2*part(p,.68,.96))*29}
  {@const toY=120}
  {@render basin()}{@render basket(fromX,colY,1.04)}{@render basket(toX,toY,.80)}
  {#each inPot as v (v)}
    {#if v.kind!=='egg'}{@render item(v,fromX+basketX(v),colY+basketY(v),v.a+(v.i%2?14:-14),1.05)}{/if}
  {/each}
  {#if p<.715}<g opacity={setup*(1-ease(p,.665,.715))} transform="translate({mix(mix(fromX+basketX(eggs[k]),toX+eggs[k].x*.81,fly),fromX+basketX(eggs[nx]),back)} {mix(mix(colY+basketY(eggs[k])+5,toY+eggs[k].y*.66,fly)-40*Math.sin(Math.PI*fly),colY+basketY(eggs[nx])+5,back)-28*Math.sin(Math.PI*back)}) scale(.69)">{@render slotted()}</g>{/if}
  {#each eggs as v (v.i)}
    {@const travel=ease(t-v.i,.06,.60)}
    {@render item(v,mix(fromX+basketX(v),toX+v.x*.81,travel),mix(colY+basketY(v),toY+v.y*.66-5,travel)-40*Math.sin(Math.PI*travel),v.a+(v.i%2?14:-14)*(1-travel),1.05)}
  {/each}
  <g opacity={setup}>{@render shower(229,40,64,flow)}</g>
  {@render runoff(toX,toY+38,flow)}
  <g transform="translate({fromX} {colY-18})">{@render steam(p,.55*(1-ease(p,.34,.92)))}</g>
{/if}
