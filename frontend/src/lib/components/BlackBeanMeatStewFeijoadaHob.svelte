<svelte:options namespace="svg" />
<script lang="ts">
  import { pan, contents, strips, rasher, cuts, meat, beans, bean, aromatics, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { sieve, spoon, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { bubbles, bay, lid } from './OssobucoFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const cx=131, cy=101, px=256, py=142;
  const plateBacon = [[-23,-4],[-5,-6],[13,-4],[-17,2],[4,2]];
  const plateMeat = [[-20,-6],[-8,4],[12,-5],[26,1],[-28,4],[6,4],[21,5]];
  const lift = (t:number) => 38*Math.sin(Math.PI*t);
  const batch = (index:number) => index<2?0:index<4?1:2;
  const inBatch = (index:number) => index-(index<2?0:index<4?2:4);
  const baconTransfer = (t:number,i:number) => ease(t,i+.26,i+.71);
  function baconX(t:number,i:number){ return mix(cx+strips[i][0],px+plateBacon[i][0],baconTransfer(t,i)); }
  function baconY(t:number,i:number){ const move=baconTransfer(t,i); return mix(cy+strips[i][1],py+plateBacon[i][1],move)-lift(move); }
</script>

{#snippet base(heat:number, color:string)}
  {@render burner(cx,172,heat)}{@render pan(cx,cy,color)}
{/snippet}
{#snippet grease(amount:number)}<g transform="translate({cx} {cy}) scale(.98 .88) translate(-146 -120)">{@render fat(amount,1)}</g>{/snippet}
{#snippet dish(x:number,y:number,scale:number,angle=0)}<g transform="translate({x} {y}) rotate({angle}) scale({scale})">{@render plate()}</g>{/snippet}
{#snippet liftBacon()}
  {@const t=part(p,.035,.94)*strips.length}
  {@const n=Math.min(4,Math.floor(t))}
  {@const stroke=t-n}
  {@const travel=ease(stroke,.76,1)}
  {@const next=Math.min(4,n+1)}
  {@render base(.45,'#87674e')}{@render grease(.93)}
  {@render dish(px,py,.66)}
  {#each strips as s,i (s)}
    <g transform="translate({baconX(t,i)} {baconY(t,i)}) rotate({i*11-14-18*baconTransfer(t,i)}) scale({1-.26*baconTransfer(t,i)})">{@render rasher(1)}</g>
  {/each}
  <g transform="translate({mix(baconX(t,n),cx+strips[next][0],next===n?0:travel)+42*ease(p,.92,1)} {mix(baconY(t,n),cy+strips[next][1],next===n?0:travel)-19*(1-ease(stroke,0,.24))-24*Math.sin(travel*Math.PI)-42*ease(p,.92,1)}) scale(.77)" opacity={1-ease(p,.94,1)}>{@render tongs(1-ease(stroke,.09,.26)+ease(stroke,.70,.79))}</g>
{/snippet}
{#snippet crisp()}
  {@const tip=ease(p,.07,.19)-ease(p,.38,.48)}
  {@const exit=ease(p,.38,.55)}
  {@const crisp=ease(p,.41,.88)}
  {@render base(.78*ease(p,.015,.15),'#87674e')}{@render grease(.93*crisp)}
  {#if exit<1}{@render dish(61-130*exit,55-18*exit,.53,tip*26)}{/if}
  {#each strips as s,i (s)}
    {@const move=ease(p,.14+.022*i,.30+.022*i)}
    <g transform="translate({mix(60+plateBacon[i][0],cx+s[0],move)} {mix(53+plateBacon[i][1],cy+s[1],move)-9*Math.sin(Math.PI*move)}) rotate({mix(11,i*11-14,move)}) scale({mix(.78,1,move)})">{@render rasher(crisp)}</g>
  {/each}
  <g opacity={crisp*.9}>{@render bubbles(p,cx,cy+1,60,11,.8)}{@render steam(cx,81,p)}</g>
{/snippet}
{#snippet seasoned(t:number,x:number,y:number,pepper:boolean)}
  {#if t>0 && t<1}
    {@render salt(x,y,t,pepper)}
    {#each [0,1,2,3,4,5,6,7,8,9] as i (i)}
      {@const f=part(t,.09+.052*i,.33+.052*i)}
      {#if f>0 && f<1}<circle cx={x+Math.sin(i*2.6)*(2+14*f)} cy={y+4+(cy-y-4)*f*f} r="1.25" fill={pepper?'#4c3a2c':'#f3edda'} stroke={pepper?'#69503f':'#a3987a'} stroke-width=".45" />{/if}
    {/each}
  {/if}
{/snippet}
{#snippet brownBatches()}
  {@const t=part(p,.02,.97)*3}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const tip=ease(f,.04,.16)-ease(f,.32,.40)}
  {@const plateExit=ease(f,.30,.44)}
  {@render base(.76,'#87674e')}{@render grease(.93-.70*ease(p))}
  {@render dish(px,py,.66)}
  {#each plateBacon as s,i (s)}<g transform="translate({px+s[0]} {py+s[1]}) rotate({i*11-32}) scale(.74)">{@render rasher(1)}</g>{/each}
  {#if f<.44}{@render dish(63-126*plateExit,54-15*plateExit,.55,tip*26)}{/if}
  {#if f>.63 && f<.98}
    {@const reach=ease(f,.63,.74)-ease(f,.93,.98)}
    {@const carry=ease(f,.755,.90)}
    <g transform="translate({mix(cx,px,carry)} {mix(cy+2,py+1,carry)-lift(carry)-29*(1-reach)}) rotate({-17*ease(f,.90,.94)}) scale(-1.36 1.36)" opacity={reach}>{@render spoon()}</g>
  {/if}
  {#each cuts as c,i (c)}
    {@const group=batch(i)}
    {#if group<=n}
      {@const local=part(t,group,group+1)}
      {@const j=inBatch(i)}
      {@const add=ease(local,.11+j*.027,.26+j*.027)}
      {@const cooked=ease(local,.36,.71)}
      {@const gather=ease(local,.675,.755)}
      {@const out=ease(local,.755,.90)}
      {@const land=ease(local,.895,.955)}
      {@const site=group<2?[-32,30][j]:[-43,0,44][j]}
      {@const sx=mix(52+j*16,cx+mix(site,site*.21,gather),add)}
      {@const sy=mix(51+j*3,cy+(j%2?4:-3)*(1-gather),add)}
      <g transform="translate({mix(sx,px+mix(site*.21,plateMeat[i][0],land),out)} {mix(sy,py+plateMeat[i][1]*land,out)-lift(out)}) rotate({mix(c.a,-18+i*9,out)}) scale({mix(.93,.64,out)})">{@render meat(c.kind,cooked)}</g>
    {/if}
  {/each}
  {@render seasoned(part(f,.32,.64),112,49,false)}{@render seasoned(part(f,.36,.68),151,48,true)}
  <g opacity={ease(f,.33,.5)-ease(f,.72,.92)}>{@render steam(cx+19,83,p)}</g>
{/snippet}
{#snippet onionBed(add:number,soft:number,swirl=0)}
  {#each aromatics as s (s.i)}
    {@const f = ease(add,.04+.42*s.i/aromatics.length,.51+.42*s.i/aromatics.length)}
    {@const a = Math.PI*2*swirl}
    {@const dx=70*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const dy=14*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform="translate({mix(76+s.x*30,cx+dx,f)} {mix(53+s.y*4,cy+dy,f*f)}) rotate({s.angle+swirl*140}) scale({(s.i%4===0?.48:.78)*(1-.18*soft)} {(s.i%4===0?.41:.72)*(1-.33*soft)})">
      {@render onionDie()}
      {#if soft>0}<path d="M-4 -2 L0 -5 L5 -3 V3 L1 5 L-4 3Z" fill="#d4a467" opacity={soft*.66} stroke="none" />{/if}
    </g>
  {/each}
{/snippet}
{#snippet fryOnions()}
  {@const add=part(p,.18,.44)}
  {@const exit=ease(add,.72,1)}
  {@const soft=ease(p,.53,.9)}
  {@const stir=ease(p,.54,.88)}
  {@render base(.52,'#87674e')}{@render grease(.23+.65*ease(p,.05,.16))}
  {#if exit<1}{@render dish(76-128*exit,53-22*exit,.55,30*(ease(add,.05,.35)-ease(add,.72,.97)))}{/if}
  {@render onionBed(add,soft,stir)}
  <g transform="translate(-21 -18)">{@render oilBottle(p*1.6)}</g>
  {@render seasoned(part(p,.37,.60),123,50,false)}{@render seasoned(part(p,.39,.62),158,50,true)}
  {@const pinch=part(p,.34,.54)}
  {#if pinch>0 && pinch<1}<g transform="translate({99+29*pinch} {58-18*ease(pinch,.78,1)}) rotate({32*ease(pinch,.16,.51)}) scale(.6)" opacity={1-ease(pinch,.80,1)}>{@render spoon()}</g>{/if}
  {#each [0,1,2,3,4,5,6,7,8,9,10] as i (i)}
    {@const f=ease(pinch,.22+.026*i,.60+.026*i)}
    {#if pinch>0}<path transform="translate({mix(104+6*Math.cos(i),cx+48*Math.cos(i*2.4+stir*6),f)} {mix(56,cy+11*Math.sin(i*2.4+stir*6),f*f)}) rotate({i*57})" d="M-1.6 -1 l3 .3 -.4 2 -2 -.4Z" fill="#b84b38" stroke="#893b2d" stroke-width=".7" />{/if}
  {/each}
  {#if p>.52 && p<.95}<g opacity={ease(p,.52,.56)-ease(p,.89,.95)}><WoodenSpoon x={cx+54*Math.sin(stir*2*Math.PI)} y={cy+8*Math.cos(stir*2*Math.PI)-23*(1-ease(p,.52,.58))} angle={26+11*Math.cos(stir*2*Math.PI)} /></g>{/if}
  {@render dish(px,py,.66)}
  {#each plateBacon as s,i (s)}<g transform="translate({px+s[0]} {py+s[1]}) rotate({i*11-32}) scale(.74)">{@render rasher(1)}</g>{/each}
  {#each cuts as c,i (c)}<g transform="translate({px+plateMeat[i][0]} {py+plateMeat[i][1]}) rotate({-18+i*9}) scale(.64)">{@render meat(c.kind,1)}</g>{/each}
  {#if soft>0}<g opacity={soft}>{@render clock(255,87,'8 min',soft)}{@render steam(cx+17,80,p)}</g>{/if}
{/snippet}
{#snippet vinegar(t:number,side:number)}
  {@const enter=ease(t,.02,.24)-ease(t,.78,1)}
  {@const tip=ease(t,.23,.43)-ease(t,.70,.85)}
  {@const flow=ease(t,.36,.42)-ease(t,.66,.72)}
  {#if t>0 && t<1}
    <g transform="translate({cx+24*side+38*(1-enter)} {58-28*(1-enter)}) rotate({-24*tip}) scale(.69)">{@render spoon()}
      <ellipse rx={10*(1-ease(t,.36,.70))} ry="3.4" fill="#e6d69d" stroke="none" /></g>
    {#if flow>0}<path d="M{cx+24*side-7} 60 q-4 7 -3 40" fill="none" stroke="#dfcf9e" stroke-width={3.3*flow} />{/if}
  {/if}
{/snippet}
{#snippet assemble()}
  {@const liftDish=ease(p,.02,.10)}
  {@const exit=ease(p,.29,.39)}
  {@const dishX=mix(px,201,liftDish)+143*exit}
  {@const dishY=mix(py,57,liftDish)-20*exit}
  {@const tilt=-29*(ease(p,.075,.15)-ease(p,.29,.38))}
  {@const cos=Math.cos(tilt*Math.PI/180)}
  {@const sin=Math.sin(tilt*Math.PI/180)}
  {@render base(.40,'#967f59')}{@render onionBed(1,1)}
  {#if exit<1}{@render dish(dishX,dishY,.66,tilt)}{/if}
  {#each plateBacon as s,i (s)}
    {@const f=ease(p,.115+.009*i,.20+.009*i)}
    <g transform="translate({mix(dishX+s[0]*cos-s[1]*sin,cx+strips[i][0],f)} {mix(dishY+s[0]*sin+s[1]*cos,cy+strips[i][1],f*f)}) rotate({mix(tilt+i*6,i*11-14,f)}) scale(.73)">{@render rasher(1)}</g>
  {/each}
  {#each cuts as c,i (c)}
    {@const s=plateMeat[i]}
    {@const f=ease(p,.14+.011*i,.235+.011*i)}
    <g transform="translate({mix(dishX+s[0]*cos-s[1]*sin,cx+c.x,f)} {mix(dishY+s[0]*sin+s[1]*cos,cy+c.y,f*f)}) rotate({mix(tilt-18+i*9,c.a,f)}) scale({mix(.64,.79,f)})">{@render meat(c.kind,1)}</g>
  {/each}
  {@const enter=ease(p,.31,.39)}
  {@const away=ease(p,.57,.64)}
  {@const sx=81-154*(1-enter)-154*away}
  {@const sy=58-9*(1-enter)-10*away}
  {@const tiltS=36*(ease(p,.37,.45)-ease(p,.56,.63))}
  {#if p<.64}<g transform="translate({sx} {sy}) rotate({tiltS}) scale(-.64 .64)">{@render sieve()}</g>{/if}
  {#each beans as b (b.i)}
    {@const f=ease(p,.405+.079*b.i/beans.length,.485+.079*b.i/beans.length)}
    {@const slide=ease(p,.38+.079*b.i/beans.length,.405+.079*b.i/beans.length)}
    {@const dx=mix(b.x*32,36,slide)}
    <g transform="translate({mix(sx+dx*Math.cos(tiltS*Math.PI/180),cx+74*b.x,f)} {mix(sy+dx*Math.sin(tiltS*Math.PI/180)+b.y*4*(1-slide),cy+15*b.y,f*f)}) rotate({b.angle}) scale(.72)">{@render bean(b.i)}</g>
  {/each}
  {#each [-1,1] as side,i (side)}
    {@const fall=ease(p,.587+i*.05,.70+i*.05)}
    <g transform="translate({cx+side*(45-21*fall)} {mix(-19,cy-6+side*2,fall*fall)}) rotate({side*(68-50*fall)}) scale(.82)">{@render bay()}</g>
  {/each}
  {@render vinegar(part(p,.73,.855),-1)}{@render vinegar(part(p,.855,.985),1)}
{/snippet}
{#snippet cook()}
  {@const water=step===11 ? ease(p,.20,.74) : 1}
  {@const boil=step===12 ? ease(p,.10,.46)-ease(p,.60,.86) : 0}
  {@const heat=step===12 ? .38+.74*(ease(p,0,.25)-ease(p,.61,.8)) : .37}
  {@const reduced=step===13 ? ease(p,.62,.94) : 0}
  {@render base(heat,'#7c6151')}
  <g transform="translate({cx} {cy+2*reduced}) scale({1-.07*reduced} {1-.10*reduced})">{@render contents(water,reduced)}</g>
  {#if step===11}
    {@render pourWater(p,151,cy)}
  {:else}
    {@const bubblesUp=step===13 ? .38 : .38*ease(p,.09,.84)+boil*.65}
    {@render bubbles(p*(1+boil),cx,cy,71,14,bubblesUp)}
    {#if boil>.035}<g transform="translate({cx} {cy}) scale(1.48 1.32)">{@render bubbles(p*1.6+.3,0,0,40,8,boil)}</g>{/if}
    <g opacity={bubblesUp}>{@render steam(cx+29,79,p)}{@render steam(cx-32,81,p+.2)}</g>
  {/if}
  {#if step===13}
    {@const closed=ease(p,.04,.24)-ease(p,.53,.69)}
    {#if closed>0}<g transform="translate({cx+58*(1-closed)} {cy-49*(1-closed)}) rotate({10*(1-closed)}) scale(.85 .92)" opacity={ease(closed,0,.22)}>{@render lid()}</g>{/if}
    {@render clock(253,149,'2 h',ease(p,.20,.95))}
  {/if}
{/snippet}

{#if step===6}{@render crisp()}
{:else if step===7}{@render liftBacon()}
{:else if step===8}{@render brownBatches()}
{:else if step===9}{@render fryOnions()}
{:else if step===10}{@render assemble()}
{:else if step>=11 && step<=13}{@render cook()}{/if}
