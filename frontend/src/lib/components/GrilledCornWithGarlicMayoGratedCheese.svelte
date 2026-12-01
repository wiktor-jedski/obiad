<svelte:options namespace="svg" />

<script lang="ts">
  import FalafelPitaPrep from './FalafelPitaPrep.svelte';
  import Prep from './GrilledCornWithGarlicMayoGratedCheesePrep.svelte';
  import Cook from './GrilledCornWithGarlicMayoGratedCheeseCook.svelte';
  import { cornDefs, ear, ears, platter, mayonnaise, crumb, bits, type Topping } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import PadThaiBite from './PadThaiBite.svelte';

  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const a=-8*Math.PI/180, cos=Math.cos(a), sin=Math.sin(a);
  function point(i:number,x:number,y:number){
    return [160+ears[i][0]+.81*(x*cos-y*sin),125+ears[i][1]+.81*(x*sin+y*cos)];
  }
  // Interpolate the return trip too: the shaker, brush and dishes actually travel
  // from the tip of one ear to the butt of the next before their next pass.
  function sweep(t:number){
    const n=Math.min(5,Math.floor(t)), f=t-n, stroke=ease(f,.04,.76);
    const start=point(n,-49+98*stroke,-2), next=point(Math.min(5,n+1),-49,-2);
    const across=n<5?ease(f,.77,1):0;
    return [mix(start[0],next[0],across),mix(start[1],next[1],across)-16*Math.sin(across*Math.PI)];
  }
  const drops=[0,1,2,3,4];
  const servings=[[0,1],[0,1],[0],[1]];
</script>

{#snippet plateBase()}
  <g transform="translate(160 125)">{@render platter()}</g>
{/snippet}

{#snippet onPlate(i:number, coat:number, seasoned:boolean, char:number, garnished:boolean, roll=0)}
  <g transform="translate({160+ears[i][0]} {125+ears[i][1]}) rotate({-8+roll*2}) scale(.81 {.81*(1-.09*roll)})">{@render ear(id,i,coat,seasoned,char,garnished)}</g>
{/snippet}

{#snippet coat()}
  {@const t=6*part(p,.145,.925)}
  {@const travel=ease(p,.055,.145)}
  {@const tool=sweep(t)}
  {@const dip=ease(p,.008,.063)}
  {@const lift=ease(p,.916,.985)}
  {@render plateBase()}
  {#each ears as pos,i (pos)}
    {@const fraction=part(t-i)}
    {@render onPlate(i,ease(fraction,.04,.76),false,0,false,Math.sin(ease(fraction,.04,.76)*Math.PI*2))}
  {/each}
  <g transform="translate(58 65) scale(.44)">{@render mayonnaise(1-.8*t/6)}
    {#each bits as b (b.i)}<path d="M{b.x} {b.y*.7} l2 -1.5" stroke="#c6b184" stroke-width="2"/>{/each}
  </g>
  {#if lift<1}
    <g transform="translate({mix(57,tool[0],travel)+13*lift} {mix(39+26*dip,tool[1],travel)-16*Math.sin(Math.PI*travel)-35*lift}) rotate({23+6*Math.sin(t*2*Math.PI)}) scale(.87) translate(0 -5)" opacity={1-lift}>
      {@render brushHead()}<path d="M-11 3 l4 1.6 3.2 -.8 4 1.3 7 -1.1" fill="none" stroke="#fff1c8" stroke-width="3" opacity={dip}/>
    </g>
  {/if}
{/snippet}

{#snippet scatter(kind:Topping, t:number)}
  {#each ears as pos,i (pos)}
    {#each bits as b (b.i)}
      {@const at=i+.09+.045*b.i}
      {@const fall=part(t,at,at+.195)}
      {#if t>at}
        {@const launch=sweep(at)}
        {@const to=point(i,b.x+(kind==='herb'?2.6:0),kind==='herb'?-b.y+1:kind==='cheese'?b.y-1:b.y)}
        {@const spin=kind==='herb'?b.i*23:kind==='cheese'?b.i%3*17-15:0}
        <g transform="translate({mix(launch[0],to[0],fall)} {mix(launch[1]-36,to[1],fall*fall)}) rotate({-8+spin+65*(1-fall)}) scale(.81)">{@render crumb(kind,kind==='pepper'?b.i+i:b.i)}</g>
      {/if}
    {/each}
  {/each}
{/snippet}

{#snippet season()}
  {@const t=6*part(p,.045,.93)}
  {@const s=sweep(t)}
  {@const away=ease(p,.92,.99)}
  {@render plateBase()}
  {#each ears as pos,i (pos)}{@render onPlate(i,1,false,0,false)}{/each}
  {@render scatter('pepper',t)}
  <g opacity={1-away} transform="translate({s[0]} {s[1]-36-63*.73-22*away}) scale(.73)">{@render shaker(0,true,t)}</g>
{/snippet}

{#snippet garnish()}
  {@const time=12*part(p,.03,.95)}
  {@render plateBase()}
  {#each ears as pos,i (pos)}{@render onPlate(i,1,true,1,false)}{/each}
  {#each ['cheese','herb'] as kind,k (kind)}
    {@const t=Math.min(6,Math.max(0,time-6*k))}
    {@const source=sweep(t)}
    {@const toolAway=k===0?ease(time,5.75,6):ease(p,.925,.99)}
    {@const ready=k===0?1:ease(time,5.77,6.08)}
    {@render scatter(kind==='cheese'?'cheese':'herb',t)}
    {#if toolAway<1}
      <g transform="translate({mix(242,source[0],ready)+28*toolAway} {mix(48,source[1]-36,ready)-26*toolAway}) rotate({-32*ready-6*Math.sin(5*Math.PI*t)}) scale(.36) translate(66 0)" opacity={1-toolAway}>
        {@render bowl()}
        {#each bits as b (b.i)}
          {#if t<6-.47*b.i}<g transform="translate({b.x*1.25} {b.y*1.3-3}) scale(1.7)">{@render crumb(kind==='cheese'?'cheese':'herb',b.i)}</g>{/if}
        {/each}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet squeeze()}
  {@const t=servings.length*part(p,.02,.935)}
  {@render plateBase()}
  {#each ears as pos,i (pos)}{@render onPlate(i,1,true,1,true)}{/each}
  <g transform="translate(74 54) scale(.62 .59)">{@render plate()}</g>
  {#each servings as columns,w (columns)}
    {@const row=Math.min(w,2)}
    {@const f=part(t-w)}
    {@const single=columns.length===1}
    {@const up=ease(f,.015,.19)}
    {@const across=single?columns[0]:ease(f,.32,.52)}
    {@const back=ease(f,.745,.99)}
    {@const startX=39+24*w}
    {@const x=mix(mix(startX,mix(117,203,across),up),startX,back)}
    {@const y=mix(mix(53,66+24*row,up),53,back)-10*Math.sin(up*Math.PI)-8*Math.sin(back*Math.PI)}
    {@const press=single?ease(f,.28,.40)-ease(f,.54,.67):ease(f,.18,.263)-ease(f,.287,.36)+ease(f,.515,.608)-ease(f,.635,.735)}
    {#each columns as col (col)}
      {#each drops as j (j)}
        {@const at=(single?.345:col===0?.213:.556)+j*.014}
        {@const fall=part(f,at,at+.096)}
        {@const baseX=col===0?117:203}
        {@const endX=baseX-17+j*8.3}
        {@const endY=101+row*24+(j*3%7)-3}
        {#if fall>0 && fall<1}<path d="M0 -3.2 Q3.8 1.4 1.1 3 Q-2.7 3.4 -1.9 .3Z" transform="translate({mix(baseX+(j-2)*1.5,endX,fall)} {mix(73+24*row,endY,fall*fall)}) rotate({(2-j)*11})" fill="#d5e7a5" stroke="#91ae69" stroke-width=".8"/>
        {:else if fall>=1}<path d="M{endX-1.6} {endY} q1.5 -1.7 3 -.8" stroke="#fff8d3" fill="none" stroke-width="1.7"/>{/if}
      {/each}
    {/each}
    <g transform="translate({x} {y}) rotate({(w%2?7:-9)+(up-back)*16}) scale({.78+.38*(up-back)-.30*press-.05*back} {.78+.38*(up-back)+.14*press-.26*back})">
      <PadThaiBite kind="lime"/>
      {#if back>0}<g opacity={back}>
        <path d="M-16 -3 Q-5 0 14 -9 Q18 2 6 9 Q-8 14 -16 -3Z" fill="#74984f" stroke="#466841"/>
        <path d="M-9 .7 q6 6 13 3 m3 -1 3 -2" stroke="#b4c783" fill="none" stroke-width="1.4"/>
      </g>{/if}
    </g>
  {/each}
{/snippet}

<g stroke="#493e31" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===2}<FalafelPitaPrep step={4} progress={p}/>
  {:else if step>=3 && step<=6}<Prep {step} progress={p}/>
  {:else}
    {@render cornDefs(id)}
    {#if step===1 || step===7 || step===10}<Cook {step} progress={p} {id}/>
    {:else if step===8}{@render coat()}{:else if step===9}{@render season()}
    {:else if step===11}{@render garnish()}{:else if step===12}{@render squeeze()}{/if}
  {/if}
</g>
