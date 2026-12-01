<svelte:options namespace="svg" />
<script lang="ts">
  import Cooker from './BlackBeansHotpotCooker.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { oil } from './ChineseTomatoEggStirFryFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { pourCup } from './SweetAndSourChickenFood.svelte';
  import { thigh, joints, morsel, vegetables, sofrito, spice, spices, spiceSites, seasonedStock } from './PolloEnSalsaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const oilTime=$derived(part(p,.21,.97)*.3);
  const boardAngle=$derived(21*ease(p,.014,.112));
  const radians=$derived(boardAngle*Math.PI/180);
  const stir=$derived(part(p,.56,.94));
  const soft=$derived(ease(stir,0,1));
  const firstCup=$derived(part(p,0,.47));
  const secondCup=$derived(part(p,.50,.97));
  const stock=$derived((ease(firstCup,.34,.81)+ease(secondCup,.34,.81))/2);
  const rawPlate=[{x:44,y:49},{x:75,y:51},{x:41,y:61},{x:74,y:63}];
  const setTime=$derived(part(p,.035,.43)*4);
  const flipTime=$derived(part(p,.48,.74)*4);
  const nudgeTime=$derived(part(p,.755,.961)*4);
  const spiceOffsets=[-26,-13,0,13,26];
  function pose(i:number){
    const from=rawPlate[i],to=joints[i], age=setTime-i, f=flipTime-i, n=nudgeTime-i;
    const set=ease(age,.15,.78), flip=ease(f,.17,.72), lift=Math.sin(flip*Math.PI), nudge=ease(n,.16,.68);
    const x=mix(from.x,to.x,set)-4*lift+(i%2?3:-3)*(Math.sin(nudge*Math.PI));
    const y=mix(from.y,to.y,set)-22*Math.sin(Math.PI*set)-11*lift-3*Math.sin(nudge*Math.PI);
    return {x,y,a:mix(i*11-16,to.a,set)+6*lift,k:mix(.60,.88,set),ky:mix(.51,.68,set)*(1-.88*lift),brown:flip,edge:ease(age,.8,1)};
  }
  function jaws(){
    const place=p<.455, flipping=p<.753;
    const time=place?setTime:flipping?flipTime:nudgeTime;
    const i=Math.min(3,Math.floor(time)),f=time-i;
    const current=pose(i), next=pose(Math.min(3,i+1));
    const travel=ease(f,.81,1);
    const op=place?ease(p,0,.033)*(1-ease(p,.425,.455)):flipping?ease(p,.455,.48)*(1-ease(p,.738,.753)):ease(p,.753,.761)*(1-ease(p,.96,.985));
    return {x:mix(current.x,next.x,travel),y:mix(current.y,next.y,travel)-2-12*Math.sin(travel*Math.PI)-11*(1-ease(f,0,.15)),open:1-ease(f,.025,.15)+ease(f,.72,.81),op};
  }
</script>

{#snippet oilPool(amount:number)}<g transform="translate(1 -24)">{@render oil(amount)}</g>{/snippet}

{#if step===3}
  <Cooker display={p<.12?'OFF':'SAUTÉ 8:00'}>{@render oilPool(ease(oilTime,.047,.194))}</Cooker>
  {#if p<.21}
    {@const press=ease(p,.025,.12)-ease(p,.12,.205)}
    <rect x="134.5" y="147" width="11" height="5" rx="2.5" fill="#e1c98e" stroke="#958151" stroke-width="1" opacity={press}/>
    <rect x={134.5-3*press} y={147-2*press} width={11+6*press} height={5+4*press} rx="3" stroke="#d3bb7a" fill="none" stroke-width="1.1" opacity={press}/>
  {/if}
  {#if p>=.15}<g transform="translate(160 96) scale(.8) translate(-159 -120)" opacity={ease(p,.15,.21)*(1-ease(oilTime,.217,.25))}>{@render oilBottle(oilTime)}</g>{/if}
{:else if step===4}
  {@const leave=ease(p,.225,.295)}
  {@const garlicTime=part(p,.19,.31)}
  {@const seasonTime=part(p,.31,.555)}
  {@const tilt=ease(seasonTime,.04,.34)}
  {@const turn=2*stir}
  <Cooker display={'SAUTÉ '+Math.round(8-4*stir)+':00'}>
    {@render oilPool(1)}
    {#if p>=.31}{@render sofrito(turn,soft)}{/if}
  </Cooker>
  {#if leave<1}
    <g transform="translate({74-10*leave} {43-4*leave}) rotate({boardAngle}) scale(.39) translate(-160 -120)" opacity={1-leave}>{@render board()}</g>
  {/if}
  {#if p>=.19 && p<.31}
    <g transform="translate(185 60) rotate({-41*ease(garlicTime,.06,.24)}) scale(.74)" opacity={ease(garlicTime,0,.08)-ease(garlicTime,.82,.99)}>{@render spoon()}</g>
  {/if}
  {#if p<.31}
    {#each vegetables as v (v.i)}
      {@const garlic=v.kind==='garlic'}
      {@const slide=ease(p,.032+v.i*.0015,.09+v.i*.0015)}
      {@const fall=garlic?ease(garlicTime,.19+(v.i-60)*.08,.72+(v.i-60)*.08):part(p,.09+v.i*.0015,.153+v.i*.0015)}
      {@const xx=.39*(mix(v.x,284,slide)-160)}
      {@const yy=.39*(mix(v.y,139,slide)-120)}
      {@const sx=garlic?185+(v.i-61.5)*4:74+xx*Math.cos(radians)-yy*Math.sin(radians)}
      {@const sy=garlic?59:43+xx*Math.sin(radians)+yy*Math.cos(radians)}
      {#if !garlic || p>=.19}
        <g transform="translate({mix(sx,160+64*v.site.x,fall)} {mix(sy,96+12*v.site.y,fall*fall)}) rotate({v.site.angle*fall}) scale({mix(garlic?.52:.39*v.k,garlic?.46:.64,fall)} {mix(garlic?.52:.39*v.k,.65,fall)})" opacity={garlic?ease(garlicTime,0,.08):1}>{@render morsel(v.kind)}</g>
      {/if}
    {/each}
  {/if}
  {#if p>=.31 && p<.60}
    {@const exit=ease(seasonTime,.84,1)}
    <g transform="translate({218+32*exit} {44-25*exit}) rotate({-28*tilt}) scale(.47 .55)" opacity={1-exit}>{@render plate()}</g>
  {/if}
  {#if p>=.31 && stir<1}
    {#each spices as kind,i (kind)}
      {#each spiceSites as s (s.i)}
        {@const a=-28*tilt*Math.PI/180}
        {@const slide=ease(seasonTime,.065+i*.065,.30+i*.068+s.i*.004)}
        {@const fall=part(seasonTime,.30+i*.068+s.i*.004,.52+i*.068+s.i*.004)}
        {@const dx=mix(spiceOffsets[i]+s.x*4,-34,slide)}
        {@const dy=-1+s.y*2}
        {@const angle=2*Math.PI*turn}
        {@const lx=(i-2)*18+10*s.x}
        {@const ly=(-1)**i*3+3*s.y}
        {#if kind!=='achiote' || s.i<2}
          <g transform="translate({mix(218+dx*Math.cos(a)-dy*Math.sin(a),160+lx*Math.cos(angle)-ly*4*Math.sin(angle),fall)} {mix(44+dx*Math.sin(a)+dy*Math.cos(a),96+lx/4*Math.sin(angle)+ly*Math.cos(angle),fall*fall)}) rotate({s.angle+40*fall}) scale({kind==='achiote'?.9:.83})" opacity={1-ease(stir,.2,.9)}>{@render spice(kind,s.i)}</g>
        {/if}
      {/each}
    {/each}
  {/if}
  {#if p>.53 && p<.98}
    {@const angle=turn*2*Math.PI}
    {@const dip=ease(p,.53,.56)-ease(p,.94,.98)}
    <g opacity={dip}><WoodenSpoon x={160+39*Math.cos(angle)} y={95+8*Math.sin(angle)-27*(1-dip)} angle={33+17*Math.sin(angle)}/></g>
  {/if}
{:else if step===5}
  <Cooker display={'SAUTÉ '+ Math.round(4-2*ease(p,.30,.48)-2*ease(p,.74,.96))+':00'}>{@render sofrito(2,1)}</Cooker>
  {#if setTime<4}<g transform="translate(58 56) scale(.50 .7)" opacity={1-ease(setTime,3.8,4)}>{@render plate()}</g>{/if}
  {#each joints as joint,i (joint)}
    {@const m=pose(i)}
    <g transform="translate({m.x} {m.y}) rotate({m.a}) scale({m.k} {m.ky})">{@render thigh(m.brown,0,m.edge)}</g>
  {/each}
  {@const j=jaws()}
  {#if j.op>0}<g transform="translate({j.x} {j.y}) rotate(19) scale(.67)" opacity={j.op}>{@render tongs(j.open)}</g>{/if}
{:else if step===6}
  <Cooker display="END">
    {@render sofrito(2,1)}{@render seasonedStock(stock,0)}
    {#each joints as m (m)}<g transform="translate({m.x} {m.y+stock}) rotate({m.a}) scale(.88 {.68-.13*stock})">{@render thigh(1,0,1)}</g>{/each}
  </Cooker>
  {@const second=p>=.50}
  {@const cup=second?secondCup:firstCup}
  {@const targetX=second?184:132}
  <g opacity={second?ease(secondCup,0,.09):1}>
    {@render pourCup(cup,targetX+12,57,targetX,90,'#d7ad66',1,.84)}
  </g>
  {#if cup>.34 && cup<.85}
    {@const ripple=(part(cup,.34,.85)*3)%1}
    <ellipse cx={targetX} cy="90" rx={3+12*ripple} ry={1+3*ripple} fill="none" stroke="#f2cb8c" opacity={(1-ripple)*Math.sin(part(cup,.34,.85)*Math.PI)}/>
  {/if}
{/if}
