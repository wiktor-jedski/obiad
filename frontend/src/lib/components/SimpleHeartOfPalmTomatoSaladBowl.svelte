<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ring, garnish } from './PotatoSaladFood.svelte';
  import { tomatoHalf } from './ChickenLiverWithChickpeasFood.svelte';
  import { palmRound } from './SimpleHeartOfPalmTomatoSaladPrep.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const groups = [18,12,20];
  const groupX = [52,160,268];
  const oil = '#d4ad4b';
  const vinegar = '#96583d';
  const portions = [vinegar,oil,oil,oil];
  const servingTurn = 1.18*Math.PI;
  // Use one set of pieces from the first deposit all the way to the plate.
  const big = sites(30), small = sites(20);
  const pieces = groups.flatMap((count,k)=>sites(count).map(s=>{
    const index = k===2?s.i:k===1?Math.floor(s.i/2)*5+(s.i%2?4:1):Math.floor(s.i/3)*5+[0,2,3][s.i%3];
    const v=(k===2?small:big)[index];
    const tx=k===2?-v.y:v.x, ty=k===2?v.x:v.y;
    const sx=tx*Math.cos(servingTurn)-ty*Math.sin(servingTurn), sy=tx*Math.sin(servingTurn)+ty*Math.cos(servingTurn);
    // Each scoop takes neighboring pieces from the spot where the spoon enters.
    const portion=(Math.abs(sx)-.48)**2+(sy-.18)**2<.35?(sx<0?0:1):-1;
    return {k, j:s.i, key:`${k}-${s.i}`, sx:s.x, sy:s.y, x:tx, y:ty, a:v.angle,
      portion};
  })).sort((a,b)=>a.y-b.y);
  const greens=pieces.filter(s=>s.k!==2 && s.j%4!==2);
  const bowlY=125;
  type Piece=typeof pieces[number];

  function seedY(s:Piece){return -1-12*(1-s.x*s.x-s.y*s.y)}
  function stage(k:number){return step===5?part(p,.015+.145*k,.225+.145*k):1}
  function tilt(k:number, t:number){return (k===2?-1:1)*(.59*(ease(t,.045,.22)-ease(t,.73,.96)))}
  function dishX(k:number,t:number){return mix(groupX[k],k===2?215:groupX[k]+18,ease(t,0,.19))+(k-1)*90*ease(t,.80,1)}
  function dishY(t:number){return 49-64*ease(t,.80,1)}
  const folding=$derived(step===5?part(p,.52,.95):step===9?part(p,.035,.43):0);
  const mixIn=$derived(step===5?ease(folding,.02,.95):1);
  const turn=$derived(step===9?servingTurn*ease(folding,.025,.97):0);
  const mise=$derived(step===9?ease(p,.42,.55):0);
  const bowlX=$derived(160-83*mise);
  const size=$derived(1-.362*mise);
  const plateX=$derived(414-188*mise);
  const service=$derived(step===9?part(p,.55,.967)*2:0);
  const drizzle=$derived(step===7?ease(p,.245,.755):step>7?1:0);
  const pourTilt=$derived(ease(p,.08,.23)-ease(p,.77,.91));
  const pourOut=$derived(ease(p,.82,1));
  const herbSweep=$derived(ease(p,.15,.78));

  function loc(s:Piece){
    const t=stage(s.k), angle=tilt(s.k,t), side=s.k===2?-1:1;
    const at=.20+.38*(s.j/(groups[s.k]-1));
    const slide=ease(t,at-.14,at), drop=part(t,at,at+.195);
    const lx=mix(s.sx*23,side*30,slide), ly=(s.sy*4-1)*(1-slide);
    const fromX=dishX(s.k,t)+lx*Math.cos(angle)-ly*Math.sin(angle);
    const fromY=dishY(t)+lx*Math.sin(angle)+ly*Math.cos(angle);
    const sx=s.x*Math.cos(turn)-s.y*Math.sin(turn), sy=s.x*Math.sin(turn)+s.y*Math.cos(turn);
    const wave=folding>0&&folding<1?Math.sin(4*Math.PI*folding):0;
    const hop=Math.max(0,wave*s.x)*Math.sin(Math.PI*folding);
    const x=mix([-46,42,0][s.k]+s.sx*32,86*sx,mixIn), y=mix(s.sy*9-6,seedY(s)+16*sy,mixIn)-24*hop;
    const held=s.portion<0?0:ease(service-s.portion,.13,.24)-ease(service-s.portion,.66,.85);
    const travel=s.portion<0?0:ease(service-s.portion,.22,.71);
    const src=bowlX+x*size, dst=plateX+sx*46;
    const sourceY=bowlY+y*size, destY=143+sy*12-6*(1-sx*sx);
    const scoopSide=s.portion===0?-1:1;
    const gripX=mix(bowlX,plateX,travel)+26*scoopSide;
    return {x:mix(fromX,mix(mix(src,dst,travel),gripX+(sx-.48*scoopSide)*25,held),drop),
      y:mix(fromY,mix(mix(sourceY,destY,travel),mix(bowlY-5,141,travel)+(sy-.18)*7,held)-47*Math.sin(travel*Math.PI),drop*drop),
      a:mix(s.a*.45+angle*57.3,s.a+turn*10+12*hop,drop), scale:mix(.48,mix(size,.91,travel),drop)};
  }
  // Source ramekin pivots around its lip; bits stop falling before it leaves.
  function herbAt(s:Piece){return .20+.48*(s.x*.5+.5)+.055*(s.j%3)/2}
  function herbLipX(t:number){return 86+142*ease(t,.15,.78)-8*(1-ease(t,0,.13))+49*ease(t,.82,1)}
  function herbLipY(t:number){return 58+5*Math.sin(Math.PI*4*ease(t,.15,.78))-32*ease(t,.82,1)}
  function herbAngle(t:number){return .65*(ease(t,.09,.22)-ease(t,.77,.9))}
</script>

{#snippet food(s:Piece, wet:number)}
  {#if s.k===0}{@render palmRound()}
  {:else if s.k===1}<g transform="scale({s.j%2?-.72:.72} .73)">{@render tomatoHalf()}</g>
  {:else}<g transform="scale(1.03)">{@render ring(s.j%10<3?0:1+s.j%2)}</g>{/if}
  {#if wet>0}<g opacity={wet*.88} fill="none" stroke-linecap="round">
    {#if s.k===2}<path d="M-3 -1.5 q1 -.9 2.4 -.8" stroke="#e9d483" stroke-width="1.2"/>
    {:else}<path d="M-6 -3.2 q3.5 -2.2 7.5 -1.2" stroke="#cba44c" stroke-width="2.3"/><path d="M-5 -3.6 q1.5 -.9 3.2 -.9" stroke="#fae9ad" stroke-width="1.3"/>{/if}</g>
  {/if}
{/snippet}

{#snippet vinaigrette(volume:number)}
  {#if volume>0}<g transform="scale({Math.sqrt(volume)})"><ellipse rx="63" ry="13.2" fill="#be944b" stroke="#9f7743" stroke-width="1.4"/><path d="M-50 -2 q14 -5 32 -5 M22 7 q11 -.4 20 -2.9" fill="none" stroke="#e9c779" stroke-width="1.9"/></g>{/if}
{/snippet}

{#snippet whiskDressing()}
  {@const t=part(p,.015,.52)*4}
  {@const whisk=part(p,.515,.98)}
  {@const blend=ease(whisk,.12,.87)}
  {@const amber=ease(t,.26,.62)}
  {@const gold=(ease(t,1.26,1.62)+ease(t,2.26,2.62)+ease(t,3.26,3.62))/3}
  <g transform="translate(160 122) scale(1.23 1.12)">
    {@render bowl()}
    <g opacity={1-blend}>
      {#if amber>0}<ellipse cx={-19*(1-gold)} rx={(31+27*gold)*Math.sqrt(amber)} ry={(7.6+4*gold)*Math.sqrt(amber)} fill={vinegar} stroke="#86513b" stroke-width="1.3"/>{/if}
      {#if gold>0}<path transform="translate({18-6*gold} 0) scale({Math.sqrt(gold)})" d="M-51 -4 C-30 -14 15 -13 38 -7 C64 0 42 8 21 9 C3 10 -1 4 -14 4 C-25 4 -39 7 -51 2 Q-56 -1 -51 -4Z" fill={oil} stroke="#ae8b42" stroke-width="1.3"/>{/if}
    </g>
    {#if blend>0}<g opacity={blend}>{@render vinaigrette(1)}</g>{/if}
    {#if whisk>0 && whisk<1}<g opacity={Math.sin(whisk*Math.PI)} fill="none" stroke="#f2d594" stroke-width="1.8"><path d="M-45 0 Q-30 {-7+4*Math.sin(whisk*25)} -3 -5 T44 0 M-12 6 Q17 11 34 3"/></g>{/if}
  </g>
  {#each portions as color,i (i)}
    {@const f=part(t-i)}
    {@const x=76+i*53}
    {@const tip=ease(f,.04,.30)-ease(f,.63,.90)}
    {@const level=1-ease(f,.23,.58)}
    {@const lipX=mix(x,i===0?132:166+(i-2)*8,ease(f,.01,.25))}
    {@const lipY=64+3*(i%2)-61*ease(f,.72,1)}
    {#if f<1}<g transform="translate({lipX} {lipY}) rotate({-43*tip}) scale(.70) translate(12 -3)" opacity={1-ease(f,.76,1)}>
      {@render spoon()}
      {#if level>0}<ellipse cx={-4*(1-level)} cy="-1.6" transform="rotate(-20)" rx={10.7*Math.sqrt(level)} ry={4.5*Math.sqrt(level)} fill={color} stroke="none"/>{/if}
    </g>{/if}
    {@const head=part(f,.21,.33)}
    {@const tail=part(f,.55,.68)}
    {#if head>tail}<path d="M{lipX} {lipY} q-3 15 -3 {122-lipY}" fill="none" stroke={color} stroke-width="3.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {/each}
  {@render beat(160,119,whisk)}
{/snippet}

{#snippet drizzleCup()}
  {@const x=91+134*drizzle-10*(1-ease(p,0,.14))+55*pourOut}
  {@const y=55+7*Math.sin(4*Math.PI*drizzle)-41*pourOut}
  {@const head=part(p,.19,.25)}
  {@const tail=part(p,.755,.82)}
  {#if pourOut<1}<g transform="translate({x} {y}) rotate({34*pourTilt}) scale(.47 .56) translate(-71 0)" opacity={1-pourOut}>{@render bowl()}
    <g transform="translate({(69-61*Math.sqrt(1-drizzle))*pourTilt} 0)">{@render vinaigrette(1-drizzle)}</g>
  </g>{/if}
  {#if head>tail}<path d="M{x} {y+1} Q{x+3} {y+14} {x} {116+4*Math.sin(drizzle*5*Math.PI)}" fill="none" stroke="#c29b4d" stroke-width="2.65" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
{/snippet}

{#snippet parsley()}
  {#if step===8 && p<1}<g transform="translate({herbLipX(p)} {herbLipY(p)}) rotate({57.3*herbAngle(p)+3*Math.sin(herbSweep*8*Math.PI)}) scale(.42 .49) translate(-71 0)" opacity={1-ease(p,.82,1)}>{@render bowl()}</g>{/if}
  {#each greens as s (s.key)}
    {@const dest=loc(s)}
    {@const at=herbAt(s)}
    {@const fall=step===8?part(p,at,at+.15):1}
    {@const slide=1-(step===8?ease(p,at-.11,at):1)}
    {@const seed=Math.min(p,at)}
    {@const lx=(-28+s.sx*18)*slide}
    {@const ly=(-1.5+s.sy*2.7)*slide}
    {@const a=herbAngle(seed)}
    {@const x=mix(herbLipX(seed)+lx*Math.cos(a)-ly*Math.sin(a),dest.x+(s.j%2?1:-1)*3*dest.scale,fall)}
    {@const y=mix(herbLipY(seed)+lx*Math.sin(a)+ly*Math.cos(a),dest.y-4*dest.scale,fall*fall)}
    <g transform="translate({x} {y}) rotate({s.a+61*fall+turn*12}) scale({mix(.38,.60*dest.scale,fall)})">{@render garnish(1)}<g transform="translate(6 1.2) rotate(47) scale(.72)">{@render garnish(1)}</g></g>
  {/each}
{/snippet}

{#snippet vegetables()}
  <g transform="translate({bowlX} {bowlY}) scale({1.52*size} {1.10*size})">{@render bowl()}</g>
  {#if mise>0}<g transform="translate({plateX} 146) scale(1.12 1.08)">{@render plate()}</g>{/if}
  {#if step===5}
    {#each groupX as gx,k (gx)}
      {@const t=stage(k)}
      {#if t<1}<g transform="translate({dishX(k,t)} {dishY(t)}) rotate({tilt(k,t)*57.3}) scale(.42 .48)">{@render bowl()}</g>{/if}
    {/each}
  {/if}
  {#if step===9 && service>0 && service<2}
    {@const batch=Math.min(1,Math.floor(service))}
    {@const f=service-batch}
    {@const carry=ease(f,.22,.71)}
    {@const reach=ease(f,0,.125)-ease(f,.83,1)}
    {@const x=mix(bowlX,plateX,carry)+(batch?26:-26)}
    {@const y=mix(bowlY-5,141,carry)-47*Math.sin(carry*Math.PI)-42*(1-reach)}
    <g transform="translate({x} {y+3}) rotate({-24*ease(f,.67,.85)}) scale(1.13)" opacity={reach}>{@render spoon()}</g>
  {/if}
  {#each pieces as s (s.key)}
    {@const pos=loc(s)}
    {@const wet=step===7?ease(drizzle,.03+.72*(s.x*.5+.5),.12+.72*(s.x*.5+.5)):Number(step>7)}
    <g transform="translate({pos.x} {pos.y}) rotate({pos.a*.58}) scale({pos.scale})">{@render food(s,wet)}</g>
  {/each}
  {#if step===7}{@render drizzleCup()}{/if}
  {#if step>=8}{@render parsley()}{/if}
  {#if folding>0 && folding<1}
    {@const reach=ease(folding,0,.105)-ease(folding,.86,1)}
    {@const wave=Math.sin(folding*4*Math.PI)}
    {#each [-1,1] as side (side)}
      <g transform="translate({160+side*(42+16*Math.cos(folding*4*Math.PI))} {120-14*Math.max(0,side*wave)-52*(1-reach)}) scale({side*.69} .69)" opacity={reach}>{@render tongs(.48+.42*side*wave)}</g>
    {/each}
  {/if}
{/snippet}

{#if step===6}{@render whiskDressing()}{:else}{@render vegetables()}{/if}
