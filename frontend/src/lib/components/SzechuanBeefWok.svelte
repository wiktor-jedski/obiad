<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cupPour, stream, bubbles } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { slurryBowl } from './PoultryHeartGoulashFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { beef, veg, mince, measure, landed, beefSites, vegSites, minceSites, plateX, plateY, plateScale, plateSpot, bowlSpot, type Spot } from './SzechuanBeefFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const ox=143, oy=119, px=plateX-ox, py=plateY-oy, tau=2*Math.PI;
  type Source='raw'|'mince'|'veg'|'plate';
  const spoonfuls=[
    {from:0,to:.275,x:-42,y:-24,color:'#57341f',scale:.99,dry:false},
    {from:.275,to:.49,x:-12,y:-37,color:'#bb432d',scale:.62,dry:false},
    {from:.49,to:.68,x:18,y:-33,color:'#fff5da',scale:.73,dry:true},
  ];
  function feeder(kind:Source,t:number) {
    const stored=kind==='plate', size=stored?plateScale:kind==='mince'?.42:.72;
    const rim=stored?-67:71, enter=ease(t,.03,.24), leave=ease(t,.80,1);
    const x=stored?mix(px+rim*size,36,enter)+16*leave:mix(-67+rim*size,-29,enter)-4*leave;
    const y=stored?mix(py,-52,enter)-8*leave:mix(-56,-47,enter)-8*leave;
    const angle=(stored?-1:1)*36*(ease(t,.045,.30)-ease(t,.80,.98));
    return {size,rim,x,y,angle,alpha:1-leave};
  }
  function incoming(s:Spot,kind:Source,t:number,x:number,y:number) {
    if (t===1) return {x,y,angle:0,size:1};
    const src=feeder(kind,t), rad=src.angle*Math.PI/180;
    const begin=kind==='plate'?plateSpot(s):kind==='raw'?bowlSpot(s):{x:s.x*.7,y:s.y*.65-2};
    const delay=.036*(s.i%6), slide=ease(t,.12+delay,.37+delay), fall=part(t,.37+delay,.60+delay);
    const dx=(begin.x-src.rim)*(1-slide)*src.size, dy=begin.y*(1-slide)*src.size;
    return {x:mix(src.x+dx*Math.cos(rad)-dy*Math.sin(rad),x,fall), y:mix(src.y+dx*Math.sin(rad)+dy*Math.cos(rad),y,fall*fall), angle:src.angle*(1-fall), size:mix(src.size,1,fall)};
  }
  const returned=$derived(step===11?part(p,0,.43):1);
  const raw=$derived(step===5?part(p,0,.46):1);
  const spiceIn=$derived(step===7?part(p,.235,.63):1);
  const vegIn=$derived(step===8?part(p,0,.55):1);
  const wine=$derived(step===9?landed(part(p,0,.37)):Number(step>9));
  const water=$derived(step===9?ease(part(p,.37,.98),.22,.81):Number(step>9));
  const oyster=$derived(step===10?landed(part(p,0,.275)):Number(step>10));
  const chili=$derived(step===10?landed(part(p,.275,.49)):Number(step>10));
  const combined=$derived(step===10?ease(p,.66,.92):Number(step>10));
  const soy=$derived(step===11?landed(part(p,.43,.66)):Number(step>11));
  const slurry=$derived(step===13?ease(p,.16,.74):0);
  const frying=$derived(step===5?ease(p,.44,.91):1);
  const stir=$derived(step===5?part(p,.45,.96):step===7?part(p,.625,.97):step===10?part(p,.66,.98):step===13?part(p,.055,.925):0);
  const flips=$derived(step===8?part(p,.56,.96):step===11?part(p,.66,.97):0);
  const toss=$derived(Math.sin(flips*2*tau));
  const motion=$derived(Math.sin(stir*2*tau));
  const reach=$derived(ease(stir,0,.10)-ease(stir,.85,1));
  const oil=$derived(step===5?1-.56*frying:step===6?.44:step===7?.44+.49*landed(part(p,0,.24)):.93);
  const batches=[0,1,2].map(n=>{
    const set=beefSites.slice(n*4,n*4+4);
    return {n,x:set.reduce((v,s)=>v+s.x,0)/4,y:set.reduce((v,s)=>v+s.y,0)/4};
  });
  const sugar=[-8,-4,0,3,7,10];
</script>

{#snippet source(kind:Source,t:number)}
  {@const s=feeder(kind,t)}
  {#if t<1}<g transform="translate({s.x} {s.y}) rotate({s.angle}) scale({s.size}) translate({-s.rim} 0)" opacity={s.alpha}>
    {#if kind==='plate'}{@render plate()}{:else}{@render bowl()}{/if}
    {#if kind==='raw' && t<.75}<ellipse cx={48*ease(t,.10,.53)} rx={54*(1-ease(t,.32,.75))} ry={9*(1-ease(t,.32,.75))} fill="#c79c84" stroke="none"/>{/if}
  </g>{/if}
{/snippet}

{#snippet heldPlate()}
  <g transform="translate({px} {py}) scale({plateScale})">
    {@render plate()}
    {#each beefSites as s (s.i)}
      {@const at=plateSpot(s)}
      <g transform="translate({at.x} {at.y}) rotate({s.a}) scale(.89)">{@render beef(1,0)}</g>
    {/each}
  </g>
{/snippet}

{#snippet transfer()}
  {@const clock=3*part(p,.035,.965)}
  {@const index=Math.min(2,Math.floor(clock))}
  {@const b=batches[index]}
  {@const phase=clock-index}
  {@const lift=ease(phase,.25,.69)}
  {@const retract=ease(phase,.77,.99)}
  {@const touch=ease(phase,0,.16)}
  {@const bowlX=mix(b.x,px+b.x*.38,lift)+8*retract-12*(1-touch)}
  {@const bowlY=mix(b.y,py-6,lift)-29*Math.sin(Math.PI*lift)-23*(1-touch)-25*retract}
  <g transform="translate({px} {py}) scale({plateScale})">{@render plate()}</g>
  {#if p<.975}<g transform="translate({bowlX} {bowlY+2}) rotate({-24-20*lift}) scale(-.84 .84)" opacity={1-retract}>{@render slotted()}</g>{/if}
  {#each beefSites as s (s.i)}
    {@const group=batches[Math.floor(s.i/4)]}
    {@const t=clock-group.n}
    {@const load=ease(t,.05,.25)}
    {@const carry=ease(t,.25,.69)}
    {@const unhook=ease(t,.68,.89)}
    {@const target=plateSpot(s)}
    {@const x=mix(mix(s.x,group.x+.27*(s.x-group.x),load),px+.38*group.x+.27*(s.x-group.x),carry)}
    {@const y=mix(mix(s.y,group.y+.35*(s.y-group.y),load),py-6+.35*(s.y-group.y),carry)-29*Math.sin(carry*Math.PI)}
    <g transform="translate({mix(x,px+target.x*plateScale,unhook)} {mix(y,py+target.y*plateScale,unhook)}) rotate({s.a-10*Math.sin(Math.PI*carry)}) scale({mix(.89,.89*plateScale,carry)})">{@render beef(1,0)}</g>
  {/each}
{/snippet}

{#snippet liquid()}
  {@const amount=.25*wine+.75*water}
  {@const dark=combined*.77+.23*soy}
  {@const tint=`rgb(${181-67*dark-9*slurry} ${153-77*dark-10*slurry} ${101-53*dark-7*slurry})`}
  {#if amount>0}
    <ellipse cx={-34*(1-water)} rx={(75+10*water)*Math.sqrt(amount)} ry={(14+5*water)*Math.sqrt(amount)} fill={tint} stroke="#9b794b" stroke-width="1.3"/>
    <path d="M-67 3q7 6 25 7 m76 -23q17 1 32 7" fill="none" stroke={slurry?'#da9659':'#e0be82'} opacity={water*.8} stroke-width={1.3+1.1*slurry}/>
  {/if}
  {#if step===10 && combined<1}
    <ellipse cx="-40" cy="1" rx={13*oyster} ry={4.9*oyster} fill="#5b3924" opacity={1-combined} stroke="none"/>
    <ellipse cx="-12" cy="2" rx={8.6*chili} ry={3.5*chili} fill="#bd4e2e" opacity={1-combined} stroke="none"/>
  {/if}
  {#if step===11 && soy>0}<ellipse cx="-14" cy="3" rx={13*soy} ry={4.5*soy} fill="#583726" opacity={1-ease(p,.66,.90)} stroke="none"/>{/if}
  {#if step===13}
    {@const flow=ease(p,.16,.28)-ease(p,.68,.81)}
    <path d="M-28 1q-15 0 -18 3q-4 5 11 7q24 2 47 -5q13 -4 1 -7q-8 -2 -17 0" pathLength="1" stroke-dasharray="{ease(p,.16,.63)} 2" stroke="#e3cab0" fill="none" stroke-width={2.2+2.2*flow} opacity={flow*.82}/>
  {/if}
{/snippet}

{#snippet food()}
  {#if step>=7}
    {#each minceSites as s (s.i)}
      {@const at=incoming(s,'mince',spiceIn,s.x+5*motion*Math.sin(s.i),s.y+2*motion*Math.cos(s.i))}
      <g transform="translate({at.x} {at.y-(5+s.i%4)*Math.max(0,toss)}) rotate({s.a+at.angle}) scale({at.size})">{@render mince(s.i,step===7?ease(p,.59,.9):1)}</g>
    {/each}
  {/if}
  {#if step>=8}
    {#each vegSites as s (s.i)}
      {@const at=incoming(s,'veg',vegIn,s.x+7*motion*Math.sin(s.i),s.y+2*motion*Math.cos(s.i))}
      <g transform="translate({at.x+3*toss} {at.y-(7+s.i%5*2)*Math.max(0,toss)}) rotate({s.a+at.angle+11*motion+17*toss}) scale({at.size})">{@render veg(s.kind)}</g>
    {/each}
  {/if}
  {#if step===5 || step>=11}
    {#each beefSites as s (s.i)}
      {@const at=incoming(s,step===5?'raw':'plate',step===5?raw:returned,s.x+9*motion*Math.sin(s.i),s.y+2.6*motion*Math.cos(s.i))}
      {@const glazing=step>=11?(.42*soy+.58*slurry):0}
      <g transform="translate({at.x+2*toss} {at.y-(8+s.i%4*2)*Math.max(0,toss)}) rotate({s.a+at.angle+17*motion+17*toss}) scale({at.size*(step===5?mix(.83,.89,raw):.89)})">{@render beef(frying,1-frying,glazing)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet stirring()}
  {@const a=stir*tau*2}
  {@const x=8+43*Math.sin(a)}
  {@const y=9*Math.cos(a)-35*(1-reach)}
  {#if reach>0 || (step===13 && stir===1)}
    {#if step===13 && slurry>.2}
      <path d="M{x-3} {y+1} q-10 4 -24 1" fill="none" stroke="#744322" stroke-width={2.6*slurry} opacity={reach}/>
    {/if}
    <g opacity={step===13 ? Math.min(1,4*ease(stir,0,.1)) : Math.min(1,reach*3)}>
      <WoodenSpoon {x} {y} angle={27+14*Math.sin(a)}/>
      {#if step===13 && slurry>0}
        <g transform="translate({x} {y}) rotate({27+14*Math.sin(a)})" opacity={slurry}>
          <path d="M-7 -4q1 0 3 .6q5 1 11 -3q1 5 -3 8q-8 5 -11 -1Z" fill="#8e542d" stroke="#704326" stroke-width=".8"/>
          <path d="M-4 1q2 1 4 0" stroke="#e4ab68" fill="none" stroke-width="1.2"/>
        </g>
        {#if stir>.86}<path d="M{x-2} {y+4} q1 5 -1 9 q-2 2 -3 -.5" stroke="#a26639" fill="none" stroke-width="2.5" opacity={1-reach}/>{/if}
      {/if}
    </g>
  {/if}
{/snippet}

{#snippet addSeasonings()}
  {#if step===7 && p<.24}{@render measure(part(p,0,.24),-22,-24,-18,0,'#e1ba54',.99)}
  {:else if step===9}
    {#if p<.37}{@render measure(part(p,0,.37),-37,-24,-34,1,'#ba8348',.98)}
    {:else if p<.98}{@const cup=part(p,.37,.98)}<g opacity={ease(cup,0,.07)-ease(cup,.84,1)}>{@render cupPour(cup,-18,-49,-20,1,'#b3d4d3',1,.84)}</g>{/if}
  {:else if step===10}
    {#each spoonfuls as m (m.from)}
      {#if p>=m.from && p<m.to}{@render measure(part(p,m.from,m.to),m.x,m.y,m.x,2,m.color,m.scale,m.dry)}{/if}
    {/each}
    {#each sugar as dx,i (dx)}<path d="M{18+dx} {2+i%3} l1.5 -1 1.1 1.5 -1.5 .8Z" fill="#fff4d8" stroke="#c8b698" stroke-width=".5" opacity={landed(part(p,.49,.68))*(1-combined)}/>{/each}
  {:else if step===11 && p>=.43 && p<.66}{@render measure(part(p,.43,.66),-16,-24,-14,3,'#654028',.99)}
  {:else if step===13 && p<.87}
    {@const tip=ease(p,.03,.17)-ease(p,.72,.86)}
    {@const leave=ease(p,.73,.87)}
    {@render stream(-29,-48,-28,1,'#f1e7cf',3.3,ease(p,.15,.22)-ease(p,.69,.76))}
    <g transform="translate({-29-44*leave} {-48-30*leave}) rotate({40*tip}) scale(.57) translate(-71 0)" opacity={1-leave}>
      {@render slurryBowl(1-slurry,1,tip)}
    </g>
  {/if}
{/snippet}

{@render burner(step===6?.58:.78)}
<g transform="translate({ox} {oy})">
  {#if step>=7 && step<=10}{@render heldPlate()}{/if}
  <g transform="translate({5*toss} {-5*Math.abs(toss)}) rotate({-4.5*toss})">
    {@render wok(oil)}
    {#if step===6}{@render transfer()}
    {:else}
      {#if step>=9}{@render liquid()}{/if}
      {#if step===5}{@render source('raw',raw)}
      {:else if step===7 && p>=.235}{@render source('mince',spiceIn)}
      {:else if step===8}{@render source('veg',vegIn)}
      {:else if step===11}{@render source('plate',returned)}{/if}
      {#if step!==7 || p>=.235}{@render food()}{/if}
      {#if step===5 || step>=9}{@render bubbles(p,0,1,67,13,step===5?.52:.35)}{/if}
      <g opacity={step===5 ? .47*frying : .40}>{@render steam(43,-17,p)}</g>
      {@render addSeasonings()}
      {@render stirring()}
    {/if}
  </g>
</g>
