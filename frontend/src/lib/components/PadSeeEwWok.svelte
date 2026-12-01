<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { bowl as prepBowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { definitions } from './GyrosWithPastaAndVegetablesFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { shells, eggContents } from './CrackedEgg.svelte';
  import { world, slide, type Pose } from './ChineseTomatoEggStirFryFood.svelte';
  import GarlicPress from './PaprikaCreamPorkStewPrep.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { bite, fry, eggs, leaves, nests, meal, folded, type Bit } from './PadSeeEwFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const base={x:144,y:114,k:1,a:0};
  const pose=(s:Pose)=>`translate(${s.x} ${s.y}) rotate(${s.a}) scale(${s.k})`;
  function dish(t:number,r:number,k:number,x:number,y:number):Pose {
    const a=36*ease(t,.15,.39)*(1-ease(t,.83,.98));
    const rads=a*Math.PI/180;
    return {x:x-r*k*Math.cos(rads)-210*(1-ease(t,0,.17))-210*ease(t,.83,1),y:y-r*k*Math.sin(rads)-17*ease(t,.83,1),k,a};
  }
  function feed(t:number,s:Pose,r:number,b:Bit,order:number,x:number,y:number,sx:number,sy:number) {
    const at=.30+.24*order;
    const f=part(t,at,at+.27);
    const lip=world(s,r,0);
    const pos=slide(f,world(s,sx,sy),lip,{x,y});
    return {...pos,k:mix(s.k,1,f),a:b.angle+s.a*(1-f)};
  }
  function orbit(x:number,y:number,t:number){
    const a=t*Math.PI*2;
    return {x:x*Math.cos(a)-3.5*y*Math.sin(a),y:y*Math.cos(a)+x*Math.sin(a)/3.5};
  }
  function aside(b:Bit,t:number){return {x:mix(b.x,-44+b.x*.42,t),y:mix(b.y,b.y*.88,t)};}
</script>

{#snippet garlic(t:number,scatter=0)}
  {#each [0,1] as i (i)}
    {@const amount=ease(t*2-i,.64,.84)}
    {#if amount>0}<g transform="translate({(i?6:-5)+(i?12:-16)*scatter} {i?2:-2}) scale({.59*amount*(1-.35*scatter)} {.57*amount})">{@render garlicMash()}</g>{/if}
  {/each}
{/snippet}

{#snippet fond(amount:number)}
  {#if amount>0}<path opacity={amount} d="M14 4 l4 -.5 m19 -9 5 1 m-13 12 3 -.5 m-38 -1 4 -1 M-22 -8 l4 -.5" stroke="#99724a" fill="none" stroke-width="2"/>{/if}
{/snippet}

{#snippet mince()}
  <g transform="translate(136 104)">{@render wok(.91)}{@render garlic(p)}</g>
  <!-- Keep the approved two-clove press, replacing the receiving bowl with the oiled wok. -->
  <clipPath id="{id}-press"><rect width="320" height="122"/></clipPath>
  <g transform="translate(136 104) scale(.80) translate(-145 -123)"><g clip-path="url(#{id}-press)"><GarlicPress step={8} progress={p}/></g></g>
  {#each [0,1] as pass (pass)}
    {#each [-9,-3,3,8] as dx,i (dx)}
      {@const fall=part(p*2-pass,.62+i*.015,.76+i*.015)}
      {#if fall>0 && fall<1}<path d="M{136+dx+pass*2} {100+5*fall*fall} l1 1" stroke="#eddaa7" stroke-width="2.6"/>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet stirFry()}
  {@const set=ease(p,.02,.15)}
  {@const hot=ease(p,.09,.22)}
  {@const load=part(p,.12,.43)}
  {@const dishPose=dish(load,71,.77,136,68)}
  {@const turn=ease(p,.405,.765)}
  {@const cook=ease(p,.41,.81)}
  {@const tool=ease(p,.38,.43)-ease(p,.74,.81)}
  {@const cx=mix(136,144,set)}
  {@const cy=mix(104,114,set)-5*Math.sin(set*Math.PI)}
  {@render burner(hot)}
  <g transform="translate({cx} {cy})">{@render wok(.91-.23*cook)}{@render garlic(1,turn)}</g>
  {#if load<1}<g transform={pose(dishPose)}>{@render prepBowl()}</g>{/if}
  {#each fry as b,j (b.key)}
    {@const spot=orbit(b.x,b.y,turn)}
    {@const loc=feed(load,dishPose,71,b,j/(fry.length-1),cx+spot.x,cy+spot.y,b.x*.80,b.y*.87)}
    <g transform="translate({loc.x} {loc.y}) rotate({loc.a+14*Math.sin(turn*Math.PI*2)}) scale({loc.k})">{@render bite(b,id,cook)}</g>
  {/each}
  {#if tool>0}
    {@const s=orbit(42,0,turn)}
    <g opacity={tool} transform="translate({cx+s.x+5} {cy+s.y-3-24*(1-tool)}) rotate({-17+10*Math.sin(turn*6.28)}) scale(.65)">{@render spatula()}</g>
  {/if}
  <g opacity={hot*(1-cook)} fill="none" stroke="#f2d794" stroke-width="1.3"><path d="M92 116 q3 -1 6 -1 m78 -7 q4 0 7 1"/><ellipse cx={117+2*Math.sin(p*32)} cy="109" rx="1.9" ry="1.1"/></g>
  <!-- The probe tip settles into strip 2, at the same spot in the pan as the next step. -->
  <g transform="translate(5 -15)">{@render thermometer(part(p,.43,.965),'74°C')}</g>
{/snippet}

{#snippet scramble()}
  {@const clear=ease(p,.045,.243)}
  {@const push=ease(p,.008,.055)-ease(p,.231,.285)}
  {@const crack=part(p,.255,.60)}
  {@const fall=ease(crack,.30,.71)}
  {@const work=part(p,.594,.942)*2}
  {@const sweep=Math.min(1,Math.floor(work))}
  {@const stroke=work-sweep}
  {@render burner(1)}
  <g transform={pose(base)}>
    {@render wok(.68)}
    <g transform="translate({-40*clear} 0)">{@render garlic(1,1)}</g>
    {@render fond(ease(work,.7,1.9))}
    {#each fry as b (b.key)}
      {@const loc=aside(b,clear)}
      <g transform="translate({loc.x} {loc.y}) rotate({b.angle})">{@render bite(b,id)}</g>
    {/each}
    {#if push>0}<g opacity={push} transform="translate({mix(75,-15,clear)} {-2-20*(1-push)}) rotate(-16) scale(.71)">{@render spatula()}</g>{/if}
    {#if crack>.29 && work<2}
      <g transform="translate(32 {mix(-49,0,fall*fall)}) scale({mix(.30,1.14,fall)} {mix(.85,.96,fall)+.43*Math.sin(fall*Math.PI)})">
        {#each [-1,1] as row,j (row)}
          {@const front=mix(-25,27,ease(work-j,.13,.77))}
          {#if front<27}<clipPath id="{id}-egg{j}"><rect x={front} y={row<0?-17:0} width={28-front} height="17"/></clipPath><g clip-path="url(#{id}-egg{j})">{@render eggContents()}</g>{/if}
        {/each}
      </g>
    {/if}
    {#each eggs as b (b.key)}
      {@const row=b.y<0?0:1}
      {@const blade=mix(3,63,ease(work-row,.13,.77))}
      {@const fold=ease(blade,b.x-6,b.x+7)}
      {#if fold>0}<g transform="translate({b.x-5*(1-fold)} {b.y-3*Math.sin(fold*Math.PI)}) rotate({b.angle*fold}) scale({fold})">{@render bite(b,id)}</g>{/if}
    {/each}
    {#if p>.558 && p<.982}
      {@const dig=ease(stroke,.025,.13)-ease(stroke,.76,.98)}
      {@const x=3+60*(ease(stroke,.13,.77)-ease(stroke,.79,1))}
      <g opacity={ease(p,.558,.606)-ease(p,.937,.982)} transform="translate({x+6} {(sweep?5:-5)-3-17*(1-dig)}) rotate(-24) scale(.60)">{@render spatula()}</g>
    {/if}
  </g>
  {#if p>.212 && crack<1}<g transform="translate(-3 {-24*(1-ease(p,.212,.27))})" opacity={ease(p,.212,.27)}>{@render shells(crack)}</g>{/if}
{/snippet}

{#snippet finishWok()}
  {@const nl=part(p,.015,.265)}
  {@const gl=part(p,.25,.49)}
  {@const pour=part(p,.465,.705)}
  {@const noodleDish=dish(nl,55,.69,135,68)}
  {@const leafDish=dish(gl,29,1.08,159,67)}
  {@const sauceDish=dish(pour,29,1.08,164,64)}
  {@const emptied=ease(pour,.34,.71)}
  {@const head=part(pour,.33,.46)}
  {@const tail=part(pour,.69,.82)}
  {@const sauceHit=ease(pour,.46,.74)}
  {@const t=part(p,.685,.974)*2}
  {@const rock=Math.sin(t*Math.PI*2)}
  {@const lift=Math.sin(t*Math.PI)**2}
  {@const soften=ease(t,.09,1.89)}
  {@const center={x:144-7*rock,y:114-7*lift,k:1,a:-7*rock}}
  {@render burner(1)}
  <g transform={pose(center)}>{@render wok(.68)}{@render fond(1)}<g transform="translate({-40*(1-soften)} 0)">{@render garlic(1,1)}</g></g>
  {#if nl<1}<g transform={pose(noodleDish)}><g transform="scale(-1 1)">{@render sieve()}</g></g>{/if}
  {#if gl>0 && gl<1}<g transform={pose(leafDish)}>{@render bowl()}</g>{/if}
  {#if pour>0 && pour<1}<g transform={pose(sauceDish)}>{@render bowl('#4e3025',1-emptied)}</g>{/if}
  {#each meal as b (b.key)}
    {@const end=folded(b)}
    {@const old=b.kind==='egg'?{x:b.x,y:b.y}:aside(b,1)}
    {@const adding=b.kind==='leaf'||b.kind==='noodle'}
    {@const dx=mix(adding?b.x:old.x,end.x,soften)+(b.i%2?7:-6)*lift}
    {@const dy=mix(adding?b.y:old.y,end.y,soften)-(12+(b.i%3)*3.1)*lift}
    {@const target=world(center,dx,dy)}
    {@const loc=b.kind==='noodle'?feed(nl,noodleDish,55,b,b.i/(nests.length-1),target.x,target.y,b.x*.63,b.y*.63):b.kind==='leaf'?feed(gl,leafDish,29,b,b.i/(leaves.length-1),target.x,target.y,b.x*.31,b.y*.45):{x:target.x,y:target.y,k:1,a:b.angle}}
    {#if b.kind!=='leaf'||gl>0}
      {@const coating=b.kind==='noodle'?Math.min(1,(b.i===1?.59:.10)*sauceHit+soften):0}
      <g transform="translate({loc.x} {loc.y}) rotate({loc.a+center.a+(b.i%2?12:-11)*lift}) scale({loc.k})">{@render bite(b,id,b.kind==='leaf'?soften:1,coating)}</g>
    {/if}
  {/each}
  {#if head>tail}<path d="M164 64 Q169 82 158 111" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#553124" stroke-width="4.7"/>{/if}
{/snippet}

{#snippet serve()}
  {@const lift=ease(p,.032,.31)}
  {@const exit=ease(p,.75,.93)}
  {@const table={x:mix(-108,152,lift)+6*exit,y:mix(174,151,lift)-16*exit,k:1.04+.16*exit,a:0}}
  {@const pan={x:144+61*lift,y:114-33*lift-6*exit,k:1-.23*lift,a:-22*lift}}
  {@const lip=world(pan,-92,0)}
  <g opacity={1-ease(p,.07,.29)}>{@render burner(1-lift)}</g>
  <g transform={pose(table)}>{@render plate()}</g>
  {#if exit<1}<g transform={pose(pan)} opacity={1-exit}>{@render wok(.68*(1-ease(p,.35,.72)))}{@render fond(1)}<g opacity={1-ease(p,.32,.49)}>{@render garlic(1,1)}</g></g>{/if}
  {#each meal as b,j (b.key)}
    {@const s=folded(b)}
    {@const start=.286+.165*(s.x+65)/130+.018*(j%3)}
    {@const f=part(p,start,start+.274)}
    {@const from=world(pan,s.x,s.y)}
    {@const to=world(table,s.x*.89,s.y*.90-2)}
    {@const pos=slide(f,from,{x:lip.x+.15*s.y,y:lip.y+.45*s.y},to)}
    <g transform="translate({pos.x} {pos.y}) rotate({b.angle+pan.a*(1-f)-10*Math.sin(Math.PI*f)}) scale({mix(pan.k,table.k*.94,f)})">{@render bite(b,id,1,1)}</g>
  {/each}
  <g opacity={ease(p,.67,.91)}>{@render steam(table.x,table.y-20,p)}</g>
{/snippet}

{@render definitions(id)}
{#if step===5}{@render mince()}
{:else if step===6}{@render stirFry()}
{:else if step===7}{@render scramble()}
{:else if step===8}{@render finishWok()}
{:else if step===9}{@render serve()}{/if}
