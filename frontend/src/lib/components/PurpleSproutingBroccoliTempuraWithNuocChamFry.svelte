<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oilPot } from './ChickenKaraageFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { breadCube } from './TiroleanDumplingsFood.svelte';
  import { paper } from './ExtraCrispyChickenWingsFood.svelte';
  import { sections, piece, dip, batter } from './PurpleSproutingBroccoliTempuraWithNuocChamFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const spears=[
    {x:246,y:110,a:4,ox:-6,oy:-5,oa:-2,dx:247,dy:109,sx:-17,sy:-14,sa:-10},
    {x:230,y:130,a:9,ox:-32,oy:3,oa:3,dx:230,dy:130,sx:-28,sy:6,sa:-7},
    {x:251,y:151,a:-3,ox:23,oy:3,oa:-3,dx:250,dy:149,sx:22,sy:13,sa:10}
  ];
  const foam=[[-29,-2],[-21,3],[-13,-3],[-3,3],[6,-4],[14,4],[22,-5],[30,-3],[32,4],[25,7]];
  const pick=(f:number)=>ease(f,0,.115)-ease(f,.88,1);
  const stationX=99, stationScale=.66;
</script>

{#snippet pan(x:number,y:number,k:number,level:number,heat:number)}
  <g transform="translate({x} {y}) scale({k}) translate(-160 -100)">{@render oilPot(id,level,heat,p)}</g>
{/snippet}
{#snippet tray(x:number,lined:boolean)}
  <g transform="translate({x} 131) scale(.79 1.74)">{@render plate()}</g>
  {#if lined}<g transform="translate({x} 133) rotate(-4) scale(1.02 1.70)">{@render paper()}</g><g transform="translate({x} 131) scale(1.04 1.70)">{@render paper()}</g>{/if}
{/snippet}
{#snippet goldenOil(x:number,y:number,scale:number,intensity:number)}
  {#if intensity>0}<g transform="translate({x} {y}) scale({scale})" opacity={intensity} fill="#f8e6ab" stroke="#fff4cc" stroke-width="1.1">
    {#each foam as q,j (q)}
      {@const beat=(p*7+j*.39)%1}
      <ellipse cx={q[0]+beat*(j%2?1.7:-1.7)} cy={q[1]-1.7*beat} rx={1.2+1.9*beat} ry={.7+1.2*beat} opacity={Math.sin(beat*Math.PI)}/>
    {/each}
  </g>{/if}
{/snippet}
{#snippet grip(x:number,y:number,hold:number,k=.72)}
  {#if hold>0}<g transform="translate({x} {y-12*(1-hold)}) rotate(-13) scale({k})" opacity={Math.min(1,hold*4)}>{@render tongs(1-hold)}</g>{/if}
{/snippet}
{#snippet drip(x:number,y:number,t:number,c:string)}
  {#each [-7,6,0] as q,i (q)}
    {@const d=part(t,i*.22,i*.22+.48)}
    {#if d>0 && d<1}<path transform="translate({x+q} {y+4+17*d*d}) scale({1-.26*d})" d="M0 -2.7Q3 1 1.6 2.4Q.2 4 -1.3 2.9Q-3 1.7 0 -2.7Z" fill={c} stroke="none" opacity={1-d*.8}/>{/if}
  {/each}
{/snippet}
{#snippet stain(x:number,y:number,t:number)}
  {#if t>0}<g transform="translate({x} {y}) scale({Math.sqrt(t)})" fill="#d5c193" stroke="none" opacity=".8"><path d="M-23 0q1 -4 7 -3q6 -3 13 -.5q7 -3 13 -.7q11 -5 16 .3q4 4 -5 6q-8 3 -14 0q-12 3 -19 .4q-9 .7 -11 -2.5Z"/><ellipse cx="25" cy="7" rx="3.4" ry="1.8"/></g>{/if}
{/snippet}

{#if step===6}
  {@const fill=part(p,.027,.325)*.3}
  {@const level=ease(fill,.057,.198)}
  {@const heat=ease(p,.33,.51)}
  {@const readout=Math.round(mix(23,180,ease(p,.38,.57)))}
  {@const test=part(p,.565,.965)}
  {@const lower=ease(test,.01,.25)}
  {@const remove=ease(test,.78,.96)}
  {@const elapsed=part(test,.25,.74)}
  {@const x=143-35*(1-lower)-55*remove}
  {@const y=108-47*(1-lower)-47*remove}
  {@render pan(160,105,.92,level,heat)}
  {#if p<.328}<g transform="translate(0 -14)">{@render oilBottle(fill)}</g>{/if}
  <!-- Section view keeps the actual oil level and the one-third limit visible together. -->
  <g transform="translate(64 42)" opacity={1-ease(p,.53,.58)}>
    <path d="M-30 -16l4 32q1 4 6 4h39q6 0 7 -5l4 -31" fill="#655f55" stroke="#e1d7bc" stroke-width="2.3"/>
    {#if level>0}<path d="M{-22-1.6*level} {17-10*level}h{44+3.2*level}l-1.8 {10*level}q0 1.6 -4 1.6h-36q-3 .1 -3.8 -1.6Z" fill="#ddbc62" stroke="none"/>{/if}
    <path d="M-29 7h60" stroke="#fff0c1" stroke-dasharray="3 3" stroke-width="1.3"/><text x="33" y="10.5" fill="#e9ddc9" stroke="none" font-size="13" font-family="sans-serif">⅓</text>
  </g>
  {#if p>.33}<g transform="translate(5 -29)">{@render thermometer(.68+.22*ease(p,.33,.415),`${readout}°C`)}</g>{/if}
  {#if p>.565}<g opacity={ease(test,0,.045)}>
    <g transform="translate({x} {y}) rotate({-14*(1-lower)+6*elapsed}) scale(1.5)" style:filter={`sepia(${.6*elapsed}) saturate(${1+elapsed*.92}) brightness(${1-.31*elapsed})`}>{@render breadCube(1,.4*elapsed)}</g>
    {@render goldenOil(x,y,.37,(lower-remove)*ease(test,.24,.31))}
    {@render grip(x,y,(1-ease(test,.25,.32))+ease(test,.73,.78),.72)}
  </g>{/if}
  {#if test>.20}<g opacity={ease(test,.2,.26)}>{@render timer('20 s',elapsed)}</g>{/if}
{:else if step===8}
  {@const run=3*part(p,.025,.97)}
  {@render sections(id)}
  <g transform="translate(98 122) scale(1.18 .99)">{@render batter(1,1,1,1,1,1)}</g>
  {@render tray(245,false)}
  <defs><clipPath id="{id}-bath"><path d="M0 -115H320V120H170Q100 128 25 120H0Z"/></clipPath></defs>
  {#each spears as s,i (s)}
    {@const t=part(run-i)}
    {@const carry=ease(t,.11,.34)-ease(t,.71,.88)}
    {@const lower=ease(t,.35,.48)-ease(t,.57,.70)}
    {@const x=mix(s.x,96,carry)}
    {@const y=mix(s.y,79,carry)+70*lower-12*Math.sin(Math.PI*carry)}
    {@const submerged=lower>.35 && carry>.99}
    {@const coat=ease(lower,.84,1)*(t<.53?1:0)+(t>=.53?1:0)}
    <g clip-path={submerged?`url(#${id}-bath)`:undefined}>
      <g transform="translate({x} {y}) rotate({s.a*(1-carry)+7*carry}) scale(.83)">{@render piece(id,i,coat)}</g>
      {@render grip(x-7,y+(i===1?-1:1),pick(t))}
    </g>
    {#if lower>.51}<g transform="translate(100 123)" opacity={ease(lower,.51,.76)} stroke="#fff3d4" fill="none"><path d="M-43 0q8 4 16 3m39 1q17 2 28 -3" stroke-width="2"/></g>{/if}
    {#if t>.59 && t<.742}{@render drip(x+23,Math.min(119,y+5),part(t,.59,.742),'#e9dcb5')}{/if}
  {/each}
{:else if step===9 || step===10}
  {@const frying=step===9}
  {@const run=3*part(p,frying?.035:.12,frying?.62:.87)}
  {@const gone=frying?ease(p,.65,.82):1-ease(p,.015,.15)}
  {@const panX=mix(stationX,160,gone)}
  {@const panScale=mix(stationScale,.92,gone)}
  {@render sections(id)}{@render pan(panX,112,panScale,1,frying?1:1-ease(run,2.88,3))}
  {@render tray(245+157*gone,!frying)}
  {#if !frying}{#each spears as s,i (s)}{@render stain(s.dx,s.dy+2,ease(run-i,.87,1)*(.73+.27*ease(p,.87,.96)))}{/each}{/if}
  {#each spears as s,i (s)}
    {@const t=part(run-i)}
    {@const move=ease(t,.11,.88)}
    {@const inOil=frying?move:1-move}
    {@const oilX=panX+s.ox*panScale}
    {@const oilY=112+s.oy*panScale}
    {@const x=mix(frying?s.x:s.dx,oilX,inOil)}
    {@const y=mix(frying?s.y:s.dy,oilY,inOil)-40*Math.sin(Math.PI*move)}
    {@const a=mix(s.a,s.oa,inOil)-10*Math.sin(Math.PI*move)}
    {@const k=mix(.83,.97*panScale,inOil)}
    {@const gold=frying?ease(p,.235+i*.194,.78+i*.079):1}
    <g transform="translate({x} {y}) rotate({a}) scale({k} {k*(1-.38*inOil)})">{@render piece(id,i,1,gold)}</g>
    {@render goldenOil(oilX,oilY,panScale,ease(inOil,.94,1)*(1-.45*gold))}
    {@render grip(x-6,y,pick(t))}
    {#if !frying && t>.14 && t<.64}{@render drip(x+10,y+5,part(t,.14,.64),'#d0a345')}{/if}
  {/each}
  {#if frying && p>.62}<g opacity={ease(p,.62,.68)}>{@render timer('2–3 min',part(p,.62,.95))}</g>{/if}
{:else if step===11}
  {@const slide=ease(p,0,.18)}
  {@const place=3*part(p,.185,.66)}
  {@const center=ease(p,.685,.87)}
  {@const px=mix(85,123,center)-195*(1-slide)}
  {@const pk=mix(.96,1.30,center)}
  {@const py=129}
  {@const dipDown=ease(p,.902,.941)-ease(p,.952,.993)}
  {@const take=ease(p,.853,.908)}
  {@render sections(id)}
  {#if slide<1}{@render pan(stationX-232*slide,112,stationScale,1,0)}{/if}
  {@render tray(245+160*center,true)}
  {#each spears as s (s)}{@render stain(s.dx+160*center,s.dy+2,1)}{/each}
  <g transform="translate({px} {py}) scale({pk} {pk*1.67})">{@render plate()}</g>
  <g transform="translate({261+134*(1-center)} 120) scale(.61)">{@render dip(.98,.83,1,1)}</g>
  {#each spears as s,i (s)}
    {@const t=part(place-i)}
    {@const move=ease(t,.10,.88)}
    {@const diner=i===2?take:0}
    {@const k=mix(.83,pk*.98,move)}
    {@const x=mix(mix(s.dx,px+s.sx*pk,move),210,diner)}
    {@const y=mix(mix(s.dy,py+s.sy*pk,move)-32*Math.sin(Math.PI*move),86+14*dipDown,diner)-12*Math.sin(Math.PI*diner)}
    {@const a=mix(mix(s.a,s.sa,move),14+6*dipDown,diner)}
    <g transform="translate({x} {y}) rotate({a}) scale({k})">
      {@render piece(id,i,1,1)}
      {#if i===2 && p>.926}<g transform="translate(46 5)" fill="#ac733a" opacity={.88*ease(p,.926,.946)}><path d="M-6 2q2 -2 5 -1 4 -3 8 -1l2 2 -1 2 -1 2 -3 .3 -1.4 1.5 -4 -.2 -1 -2.3 -2 -.4Z" stroke="none"/></g>{/if}
    </g>
    {@render grip(x-6,y,pick(t)+(i===2?ease(p,.826,.85):0),.78)}
  {/each}
{/if}
