<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { timer } from './PadThai.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { steam } from './PierogiFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const onions=sites(36), grains=sites(20), clusters=[[-36,-5],[30,-5],[0,8]];
  const arc=(t:number)=>Math.sin(Math.PI*t);
  function spot(i:number,jam:number,angle=0){
    const s=onions[i],a=angle*Math.PI/180,u=s.x*Math.cos(a)-s.y*Math.sin(a),v=s.y*Math.cos(a)+s.x*Math.sin(a), c=clusters[i%3];
    return [146+mix(69*u,c[0]+22*u,jam),120+mix(19*v,c[1]+6*v,jam)];
  }
</script>

{#snippet broth(amount:number,jam:number)}
  {#if amount>0}<g transform="translate(146 120) scale({amount*(1-.18*jam)} {amount*(1-.10*jam)})"><path d="M-76 0 Q-75 -10 -40 -14 Q-11 -22 18 -15 Q50 -19 68 -9 Q86 -2 73 7 Q51 18 15 15 Q-10 21 -34 15 Q-71 14 -76 0Z" fill="#845133" stroke="#aa723c" stroke-width="1.3" fill-opacity={.69+.25*jam}/><path d="M-49 8 q14 5 31 2 m21 -20 q16 -3 26 0 m9 13 12 -3" fill="none" stroke="#d7a262" stroke-width="1.8"/></g>{/if}
{/snippet}
{#snippet cook()}
  {@const first=step===10}
  {@const hot=first?ease(p,.12,.28):1}
  {@const load=first?part(p,.24,.49):1}
  {@const soft=first?ease(p,.49,.93):1}
  {@const brown=first?.66*soft:.66+.34*ease(p,.67,.95)}
  {@const stir=first?part(p,.49,.91):part(p,.38,.91)}
  {@const orbit=360*stir}
  {@const jam=first?0:ease(p,.69,.94)}
  {@const liquid=first?0:ease(p,.35,.47)}
  {@const sx=118-87*ease(load,.80,1)}
  {@const sy=69-52*ease(load,.80,1)}
  {@const angle=44*ease(load,0,.24)}
  {@const a=angle*Math.PI/180}
  {@render burner(146,174,.91*hot)}<Skillet/>
  <g transform="translate(146 120) scale(.91 1.15)" opacity={(1-.72*soft)*(1-liquid)}>{@render oil(first?ease(p,.043,.14):1)}</g>
  {@render broth(liquid,jam)}
  {#if first && load<1}<g transform="translate({sx} {sy}) rotate({angle}) scale(.59) translate(-70 0)" opacity={ease(p,.216,.247)-ease(load,.80,1)}>{@render bowl()}</g>{/if}
  {#each onions as s (s.i)}
    {@const at=.18+s.i*.0135}
    {@const slide=ease(load,at-.14,at)}
    {@const fall=part(load,at,at+.18)}
    {@const u=.59*(48*s.x-70)*(1-slide)}
    {@const v=.59*8*s.y*(1-slide)}
    {@const dest=spot(s.i,jam,orbit)}
    <g transform="translate({mix(sx+u*Math.cos(a)-v*Math.sin(a),dest[0],fall)} {mix(sy+u*Math.sin(a)+v*Math.cos(a),dest[1],fall*fall)}) rotate({s.angle*.67+angle*(1-fall)+15*Math.sin(orbit*Math.PI/180)}) scale({mix(.62,.85,fall)})" opacity={first?ease(p,.216,.247):1}>{@render onion(s.i,soft,brown)}</g>
  {/each}
  {#if first}{@render oilBottle(.32*part(p,0,.24))}
  {:else}
    <!-- A level spoon of sugar, a dark spoonful of concentrated stock and then water. -->
    {#each [0,1] as i (i)}
      {@const t=part(p,i?.17:.01,i?.39:.18)}
      {@const tip=ease(t,.17,.48)-ease(t,.75,.98)}
      {@const y=i?71:67}
      {@const x=i?160:129}
      {#if t>0 && t<1}<g transform="translate({x} {y}) rotate({-37*tip}) scale(.76)" opacity={ease(t,0,.13)-ease(t,.81,1)}>{@render spoon()}
        <path d="M-12 0Q-10 -5 -5 -5Q0 -11 8 -7Q13 -6 11 -2Q3 3 -8 3Z" fill={i?'#613d28':'#fcf3dc'} stroke={i?'#4c3227':'#bdad90'} stroke-width="1" opacity={1-ease(t,.33,.62)}/>
      </g>{/if}
      {#if i===0 && t>0 && stir<.3}{#each grains as g (g.i)}
        {@const drop=part(t,.28+g.i*.016,.48+g.i*.016)}
        {#if drop>0}<circle cx={x+g.x*(4+22*drop)} cy={mix(y+2,118+5*g.y,drop*drop)} r="1.3" fill="#fff7de" stroke="#bca681" stroke-width=".45" opacity={1-ease(stir,0,.3)}/>{/if}
      {/each}{:else if i===1 && t>.33 && stir<.42}
        {@const d=part(t,.33,.56)}
        <path d="M-8 0 Q-9 -5 -2 -5 Q6 -7 8 -1 Q10 4 2 5 Q-6 7 -8 0Z" transform="translate({x-6*d} {mix(y,118,d*d)}) scale({.59+.68*d})" fill="#5d3925" stroke="#503426" opacity={1-ease(stir,0,.42)}/>
      {/if}
    {/each}
    {#if p>=.33 && p<.53}<g opacity={ease(p,.33,.36)-ease(p,.49,.53)}>{@render cupPour(part(p,.339,.508),188,69,166,118,'#acced0',.46,.63)}</g>{/if}
    {#if p>=.44 && p<.62}<g opacity={ease(p,.44,.46)-ease(p,.59,.62)}>{@render seasoning(part(p,.45,.60),'salt',133,119,30)}</g>{/if}
    {#if p>=.54 && p<.715}<g opacity={ease(p,.54,.56)-ease(p,.68,.715)}>{@render seasoning(part(p,.55,.69),'pepper',168,117,29)}</g>{/if}
  {/if}
  {#if stir>0 && stir<1}
    {@const pass=stir*2}
    {@const f=pass%1}
    {@const touch=ease(f,.04,.16)-ease(f,.72,.92)}
    <g opacity={ease(f,0,.08)-ease(f,.83,1)}><WoodenSpoon x={146+53*Math.cos(2*Math.PI*f)} y={117+13*Math.sin(2*Math.PI*f)-21*(1-touch)} angle={22+26*Math.cos(2*Math.PI*f)}/></g>
  {/if}
  <g transform="translate(148 99)">{@render steam(p,.53*soft)}</g>
  {#if (first && p>.48)||(!first && p>.68)}<g opacity={ease(p,first?.48:.68,first?.54:.74)}>{@render timer(first?'8–10 min':'2–3 min',part(p,first?.49:.69,.95))}</g>{/if}
{/snippet}

{#snippet remove()}
  {@const set=ease(p,.065,.22)}
  {@const px=mix(146,107,set)}
  {@const py=mix(120,126,set)}
  {@const sz=mix(1,.70,set)}
  {@const bx=243+120*(1-set)}
  {@const by=133}
  {@const run=3*part(p,.22,.955)}
  {#snippet scenePan()}
    {@render burner(146,174,.92*(1-ease(p,.01,.095)))}<Skillet/>
    {@render broth(1-ease(run,0,3),.98)}
    <g transform="translate(146 120)" opacity={ease(run,0,3)}><path d="M-49 3q18 5 32 1 m23 -10q17 -2 28 2 m-43 13q20 3 35 -2" fill="none" stroke="#a37b4c" stroke-width="2.3"/></g>
  {/snippet}
  <g transform="translate({px} {py}) scale({sz}) translate(-146 -120)">{@render scenePan()}</g>
  <g transform="translate({bx} {by}) scale(.61 .63)">{@render bowl()}</g>
  {#each clusters as c,j (c)}
    {@const f=part(run-j)}
    {@const carry=ease(f,.21,.69)}
    {@const back=ease(f,.81,.99)}
    {@const x=mix(px+sz*c[0],bx+(j-1)*11,carry)}
    {@const y=mix(py+sz*c[1],by-2,carry)-37*arc(carry)}
    {#if f>0 && f<1}<g transform="translate({x+18*back} {y+1-22*(1-ease(f,.02,.15))-24*back}) rotate({-27*ease(f,.67,.81)}) scale(.90)" opacity={ease(f,0,.1)-ease(f,.81,.98)}>{@render spoon()}</g>{/if}
    {#each onions as s (s.i)}{#if s.i%3===j}
      {@const pos=spot(s.i,1)}
      {@const scoop=ease(f,.09,.21)}
      {@const release=ease(f,.69,.82)}
      <g transform="translate({x+mix((pos[0]-146-c[0])*sz,8*s.x,scoop)+8*s.x*release} {y+mix((pos[1]-120-c[1])*sz,s.y*2,scoop)-2*scoop+release*s.y*2}) rotate({s.angle*.67}) scale({mix(.85*sz,.58,scoop)})">{@render onion(s.i,1,1)}</g>
    {/if}{/each}
  {/each}
{/snippet}

{#snippet washPan()}
  {@const jet=ease(p,.04,.13)-ease(p,.78,.87)}
  {@const tilt=ease(p,.48,.68)-ease(p,.82,.98)}
  {@const wiped=ease(p,.18,.72)}
  {@const sweep=part(p,.16,.56)}
  {@render basin()}
  <g transform="translate(148 {118-16*tilt}) rotate({-22*tilt}) scale(.87) translate(-146 -120)">
    <Skillet/>
    <g transform="translate(146 120)" opacity={1-wiped}><path d="M-52 -3q18 6 36 2 t45 -1 q15 1 19 6 M-35 11q20 4 35 0 m-20 -17q27 -5 43 -2" fill="none" stroke="#aa8052" stroke-width="3.5"/></g>
    <ellipse cx={145-42*tilt} cy="121" rx={67*jet*(1-.53*tilt)} ry={17*jet*(1-.3*tilt)} fill="#a8d7dc" fill-opacity=".37" stroke="#b0d7d7" stroke-width="1.1"/>
    {#if p>.12 && p<.60}<g transform="translate({144-35*Math.cos(sweep*3*Math.PI)} {117+5*Math.sin(sweep*3*Math.PI)-24*(1-ease(p,.12,.18))-28*ease(p,.54,.60)}) scale(.46 .53)" opacity={ease(p,.12,.17)-ease(p,.54,.60)}>{@render towel(.86)}</g>{/if}
  </g>
  {@render shower(149,39,68,jet)}
  {#if tilt>0}<path d="M{148-80*Math.cos(tilt*.38)} {118-16*tilt+80*Math.sin(tilt*.38)}q-10 9 -15 30" fill="none" stroke="#a0cdd3" stroke-width={5.5*tilt} opacity={jet}/>{/if}
{/snippet}
{#if step===10 || step===11}{@render cook()}{:else if step===12}{@render remove()}{:else if step===13}{@render washPan()}{/if}
