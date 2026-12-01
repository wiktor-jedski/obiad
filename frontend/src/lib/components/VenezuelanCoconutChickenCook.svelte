<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import Jar from './VenezuelanCoconutChickenJar.svelte';
  import { pan,onion,chicken,gravy,leaf,pieces,groups,leaves,large,pitcherLiquid,sauce,rich,oil,arc } from './VenezuelanCoconutChickenFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { steam,thermometer } from './ChickenCouscousTools.svelte';
  import { bubbles,stream } from './OssobucoFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { ease,part,mix } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dishLeaf=[[-21,-5],[10,-7],[-9,7],[21,5]];
  const dest=[[-23,-4],[7,-9],[25,3],[-8,10]];
  const shot=(t:number)=>({angle:26*ease(t,.02,.22),leave:ease(t,.83,1)});
  function drop(t:number,i:number,x:number,y:number){
    const hit=.24+i*.024, slide=ease(t,hit-.13,hit),fall=part(t,hit,hit+.21);
    const a=26*ease(t,.02,.22)*Math.PI/180;
    const dx=(-40+(x-146)*.53)*(1-slide), dy=(y-120)*.72*(1-slide);
    return {x:mix(137+dx*Math.cos(a)-dy*Math.sin(a),x,fall),y:mix(63+dx*Math.sin(a)+dy*Math.cos(a),y,fall*fall),fall};
  }
</script>

{#snippet oilHeat()}
  {@const t=part(p,.035,.61)}
  {@const tip=ease(t,.08,.28)-ease(t,.75,.93)}
  {@const used=ease(t,.24,.75)}
  {@const out=ease(t,.78,1)}
  {@const heat=ease(p,.23,.74)}
  {@const lipY=33+33*tip}
  {@render pan(used,.6*heat,p,heat)}
  {#if out<1}<g transform="translate({159+68*out} {lipY-10*out}) rotate({-72*tip}) scale(.97) translate(27 25)" opacity={1-out}>{@render measuringCup((1-used)/3,oil)}</g>{/if}
  {@render stream(159,lipY,159,120,'#efcd71',4.2,ease(t,.21,.29)-ease(t,.70,.78))}
{/snippet}
{#snippet ingredientPlate(t:number)}
  {@const pose=shot(t)}
  {#if pose.leave<1}<g transform="translate({137-137*pose.leave} {63-28*pose.leave}) rotate({pose.angle}) scale(.78 .95) translate(-59 0)" opacity={1-pose.leave}>{@render plate()}</g>{/if}
{/snippet}
{#snippet saute()}
  {@const meat=step===9}
  {@const add=part(p,0,.33)}
  {@const stir=part(p,.33,.92)}
  {@const wave=Math.sin(stir*4*Math.PI)}
  {@const soft=ease(p,.40,.96)}
  {@const clock=4*part(p,.37,.93)}
  {@const k=Math.min(3,Math.floor(clock))}
  {@const f=clock-k}
  {@const up=arc(ease(f,.22,.71))}
  {@const back=ease(f,.77,1)}
  {@const sx=mix(groups[k][0],groups[Math.min(k+1,3)][0],back)}
  {@const sy=mix(groups[k][1],groups[Math.min(k+1,3)][1],back)}
  {@render pan(1,.57,p)}
  {@render ingredientPlate(add)}
  {#if meat && p>.31 && p<.975}
    {@const enter=ease(p,.31,.39)}
    {@const exit=ease(p,.92,.975)}
    <g transform="translate({sx+9+33*(1-enter)+8*up} {sy+3-29*(1-enter)-16*up-26*arc(back)-28*exit}) rotate({-7-28*up}) scale(1.05)" opacity={enter*(1-exit)}>{@render spatula()}</g>
  {/if}
  {#each pieces as s (s.i)}
    {@const pos=drop(add,s.i,s.x,s.y)}
    {@const turn=ease(clock,s.g+.22,s.g+.71)}
    {@const lift=arc(turn)}
    {@const browning=.22*ease(p,.31,.60)+.78*turn}
    {@const dx=meat?8*lift:8*wave*Math.cos(s.g+1)}
    {@const dy=meat?-16*lift:4*wave*Math.sin(s.j+.4)}
    <g transform="translate({pos.x+dx} {pos.y+dy}) rotate({s.a+(meat?145*turn:wave*24)}) scale({mix(.78,meat?1:.78,pos.fall)} {mix(.78,meat?1-.56*lift:.78,pos.fall)})">
      {#if meat}{@render chicken(s.i,browning)}{:else}{@render onion(soft)}{/if}
    </g>
  {/each}
  {#if !meat && p>.29 && p<.98}
    {@const enter=ease(p,.29,.39)}
    {@const out=ease(p,.91,.98)}
    <g opacity={enter*(1-out)}><WoodenSpoon x={146+55*wave+28*(1-enter+out)} y={117+13*Math.cos(stir*4*Math.PI)-39*(1-enter+out)} angle={22+wave*18}/></g>
  {/if}
  {#if meat && p>.23}<g opacity={ease(p,.23,.36)}>{@render timer('3 min',part(p,.31,.95))}</g>{/if}
  {#if soft>0}<g opacity={.6*soft}>{@render steam(141,84,p)}</g>{/if}
{/snippet}
{#snippet settled(coverage:number)}
  {#each pieces as s (s.i)}<g transform="translate({s.x} {s.y}) rotate({s.a+145})">{@render chicken(s.i,1,coverage)}</g>{/each}
{/snippet}
{#snippet addSauce()}
  {@const t=part(p,0,.61)}
  {@const pour=ease(t,.26,.76)}
  {@const tilt=-55*ease(t,.03,.24)-30*pour+85*ease(t,.79,1)}
  {@const exit=ease(t,.79,1)}
  {@const x=148+67*exit}
  {@const y=18-tilt*.73+5*exit}
  {@const add=part(p,.59,.98)}
  {@const arrive=ease(add,0,.20)}
  {@const leave=ease(add,.78,.99)}
  {@const a=-28*ease(add,.17,.35)}
  {@render pan(1,.57,p)}{@render gravy(pour,0)}{@render settled(pour)}
  <g transform="translate({x} {y}) rotate({tilt}) scale(.72) translate(40 45)" opacity={1-exit}><Jar motor={false}>{@render pitcherLiquid(.95*(1-pour),tilt)}</Jar></g>
  {@render stream(x,y,148,119,sauce,8,ease(t,.22,.31)-ease(t,.72,.81))}
  {#if p>=.59}
    <g transform="translate({185+165*(1-arrive+leave)} 60) rotate({a}) scale(.68 .95) translate(65 0)" opacity={1-leave}>{@render plate()}</g>
    {#each leaves as spot,i (spot)}
      {@const slide=ease(add,.22+i*.09,.36+i*.09)}
      {@const fall=part(add,.36+i*.09,.56+i*.09)}
      {@const dx=(44+dishLeaf[i][0])*(1-slide)}
      {@const dy=dishLeaf[i][1]*(1-slide)}
      {@const theta=a*Math.PI/180}
      <g transform="translate({mix(185+165*(1-arrive)+dx*Math.cos(theta)-dy*Math.sin(theta),spot[0],fall)} {mix(60+dy*Math.cos(theta)+dx*Math.sin(theta),spot[1],fall*fall)}) rotate({-20*arc(fall)})">{@render leaf(i)}</g>
    {/each}
  {/if}
{/snippet}
{#snippet simmer()}
  {@const reduce=ease(p,.10,.81)}
  {@render pan(1,.32,p)}{@render gravy(1,reduce)}{@render settled(1)}
  {#each leaves as xy,i (xy)}<g transform="translate({xy[0]+.9*Math.sin(p*15+i)*arc(p)} {xy[1]})">{@render leaf(i)}</g>{/each}
  {@render bubbles(p,146,120,87,22,.58+.28*reduce)}
  <g opacity={.58+.35*reduce}>{@render steam(135,85,p)}</g>
  {@render timer('15–20 min',part(p,.03,.83))}
  <g transform="translate({large.x-171} {large.y-134})">{@render thermometer(p,'74°C')}</g>
{/snippet}
{#snippet removeLeaves()}
  {@const time=4*part(p,.035,.96)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const reach=ease(f,.23,.71)}
  {@const reopen=ease(f,.71,.83)}
  {@const returnTo=ease(f,.82,1)}
  {@const next=Math.min(3,k+1)}
  {@const x=mix(leaves[k][0],67+dishLeaf[k][0],reach)}
  {@const y=mix(leaves[k][1],62+dishLeaf[k][1],reach)-28*arc(reach)}
  {@render pan(1,.29,p)}{@render gravy(1,1)}{@render settled(1)}
  <g transform="translate(67 62) scale(.76 .99)">{@render plate()}</g>
  {#each leaves as xy,i (xy)}
    {@const move=ease(time,i+.23,i+.71)}
    <g transform="translate({mix(xy[0],67+dishLeaf[i][0],move)} {mix(xy[1],62+dishLeaf[i][1],move)-28*arc(move)})">{@render leaf(i)}</g>
  {/each}
  <g transform="translate({mix(x,leaves[next][0],returnTo)} {mix(y,leaves[next][1]-22,returnTo)-22*(1-ease(f,0,.14))*(1-reach)-19*arc(returnTo)-32*ease(p,.955,1)}) scale(.78)" opacity={1-ease(p,.955,1)}>{@render tongs(1-ease(f,.14,.23)+reopen)}</g>
{/snippet}

{#snippet serve()}
  {@const set=ease(p,0,.13)}
  {@const close=ease(p,.90,.995)}
  {@const scale=mix(1,.61,set)}
  {@const cx=mix(146,69,set)-180*close}
  {@const cy=mix(120,111,set)}
  {@const px=mix(234,160,close)+170*(1-set)}
  {@const py=mix(140,126,close)}
  {@const ps=mix(.96,1.73,close)}
  {@const time=4*part(p,.135,.903)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const move=ease(f,.23,.65)}
  {@const tip=ease(f,.64,.82)}
  {@const back=ease(f,.83,1)}
  {@const next=groups[Math.min(3,k+1)]}
  {@const sx=cx+(groups[k][0]-146)*scale}
  {@const sy=cy+(groups[k][1]-120)*scale}
  {@const tx=px+dest[k][0]*ps}
  {@const ty=py+(dest[k][1]-4)*ps}
  {@const x=mix(sx,tx,move)}
  {@const y=mix(sy,ty-22,move)-29*arc(move)}
  {#if close<1}<g transform="translate({cx} {cy}) scale({scale}) translate(-146 -120)">
    {@render pan(0,0,p)}{@render gravy(1-(k+ease(f,.15,.25))*.237,1)}
    {#each pieces as s (s.i)}{#if s.g>k || (s.g===k && f<=.23)}<g transform="translate({s.x} {s.y}) rotate({s.a+145})">{@render chicken(s.i,1,1)}</g>{/if}{/each}
  </g>{/if}
  <g transform="translate({px} {py}) scale({ps})">
    <g transform="scale(1.2 1.3)">{@render plate()}</g>
    <g transform="translate(0 -5)">{@render riceMound(55,19,1)}</g>
    {#each dest as d,i (d)}
      {@const spread=ease(time,i+.67,i+.86)}
      {#if spread>0}<g transform="translate({d[0]} {d[1]-4}) scale({Math.sqrt(spread)})">
        <path d="M-19 0 Q-21 -6 -11 -7 Q-5 -12 5 -9 Q22 -9 22 -2 Q26 6 13 8 Q3 10 -6 8 Q-20 8 -19 0Z" fill={rich} stroke="none"/>
        <path d="M-16 0q1 -3 8 -4m14 10q5 1 11 -2" fill="none" stroke="#f1b981" stroke-width="1.3"/>
      </g>{/if}
    {/each}
    {#each pieces as s (s.i)}{#if s.g<k || (s.g===k && f>=.83)}
      <g transform="translate({dest[s.g][0]+s.dx*.77} {dest[s.g][1]-5+s.dy*.73}) rotate({s.a+145}) scale(.70)">{@render chicken(s.i,1,1)}</g>
    {/if}{/each}
  </g>
  {#if p>=.10 && p<.925}
    {@const out=ease(p,.89,.925)}
    {@const load=ease(f,.12,.23)*(1-tip)}
    <g transform="translate({mix(x,cx+(next[0]-146)*scale,back)} {mix(y,cy+(next[1]-120)*scale-16,back)-16*(1-ease(f,0,.12))*(1-move)-37*out}) rotate({38*tip*(1-back)}) scale(1.16) translate(11 1)" opacity={ease(p,.10,.14)*(1-out)}><KitchenLadle full={load} liquid={rich}/></g>
    {@render stream(x+5,y+2,tx,ty,rich,4.7,ease(f,.64,.69)-ease(f,.78,.85))}
  {/if}
  {#if f>.23 && f<.83}
    {#each pieces.filter(s=>s.g===k) as s (s.i)}
      {@const fall=part(f,.66,.83)}
      <g transform="translate({mix(x+s.dx*.60,tx+s.dx*.77*ps,fall)} {mix(y+s.dy*.56,ty+(s.dy*.73-1)*ps,fall*fall)}) rotate({s.a+145}) scale({mix(scale,.7*ps,fall)})">{@render chicken(s.i,1,1)}</g>
    {/each}
  {/if}
{/snippet}

{#if step===5}{@render oilHeat()}
{:else if step===6 || step===9}{@render saute()}
{:else if step===10}{@render addSauce()}
{:else if step===11}{@render simmer()}
{:else if step===12}{@render removeLeaves()}
{:else if step===13}{@render serve()}{/if}
