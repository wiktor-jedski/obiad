<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import Skillet from './Skillet.svelte';
  import PaellaCatch from './PaellaCatch.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { mayonnaise } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  import { paste } from './ChickenCouscousFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { crustyBread } from './CarbonadaCriollaFood.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { finishedSauce } from './FishStewWithRouilleHob.svelte';
  import { portions, mussels, checkedBite, leaves, thymeLeaf, rouille, red, orange } from './FishStewWithRouilleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[87,227], dx=[-20,13,21,-8], dy=[-4,-4,4,4];
  const helpings=[[0,4,7],[3,5,8]], shell=[0,4];
  function path(t:number,b:number){
    const dip=ease(t,.02,.17),travel=ease(t,.21,.53),tip=ease(t,.54,.73),out=ease(t,.82,1);
    const x=mix(80,bowls[b]-4,travel)+10*out;
    const y=mix(65-13*(1-dip),102,travel)-19*Math.sin(Math.PI*travel)-24*out;
    return {x,y,angle:34*tip,full:ease(t,.14,.21)*(1-ease(t,.62,.79)),out};
  }
</script>

{#if step===26}
  {@const tilt=ease(p,.025,.18)}
  {@const drop=part(p,.19,.32)}
  {@const stir=part(p,.38,.93)}
  {@const blend=ease(stir,.05,.92)}
  {@const a=stir*4*Math.PI}
  <g transform="translate(153 128) scale(1.27 1.07)">
    {@render mayonnaise(.85)}
    {#if blend>0}<ellipse rx="61" ry="13" fill={orange} stroke="none" opacity={blend}/>{/if}
    {#if stir>0}<g transform="scale(1 .26) rotate({a*180/Math.PI})" fill="none" stroke-linecap="round">
      <path d="M-34 -8Q-12 -35 15 -28Q49 -22 44 2Q40 26 10 29Q-19 35 -26 18Q-28 1 -11 -4Q5 -9 14 -1" stroke="#b75233" stroke-width={5.5*(1-blend)} opacity={1-blend}/>
      <path d="M-39 6Q-28 38 8 34Q45 33 49 9 M-20 1Q-10 -16 7 -13T26 -3" stroke="#ffe0ac" stroke-width="4" opacity={.86-.48*blend}/>
    </g>{/if}
  </g>
  {#if p<.41}<g transform="translate({145-23*ease(p,.31,.41)} {64-19*ease(p,.31,.41)}) rotate({-41*tilt}) scale(.89)" opacity={1-ease(p,.31,.41)}>{@render spoon()}</g>{/if}
  {#if blend<1}<g transform="translate({mix(145,139,drop)+19*Math.sin(a)*blend} {mix(62,128,drop*drop)}) scale({.87+.40*drop+.6*blend} {.87-.27*drop-.42*blend})" opacity={1-blend}>{@render paste()}</g>{/if}
  {#if p>.33 && p<1}
    {@const dip=ease(p,.33,.40)-ease(p,.91,.99)}
    <g transform="translate({153+40*Math.cos(a)} {127+7*Math.sin(a)-36*(1-dip)}) rotate({-8+12*Math.cos(a)})" opacity={Math.min(1,dip*3)}>{@render spoon()}<ellipse rx={8*blend} ry={3.1*blend} fill={orange} stroke="none"/></g>
  {/if}
{:else if step===27}
  {@const away=ease(p,.83,.97)}
  {@const pcx=80-184*away}
  {@const pcy=66-15*away}
  <g transform="translate({pcx} {pcy}) scale(.55) translate(-146 -120)">
    {@render burner(146,174,0)}<Skillet/>{@render finishedSauce(1)}
    {#each portions as v,i (v)}
      {#if !helpings.some(h=>h.includes(i))}<g transform="translate({v.x} {v.y})">{@render checkedBite(i,id,1)}</g>{/if}
    {/each}
    {#each mussels as v,i (v)}{#if i!==2 && !shell.includes(i)}<g transform="translate({v[0]} {v[1]}) rotate({v[2]}) scale(.73)"><PaellaCatch kind="mussel" open={1}/></g>{/if}{/each}
    {#each leaves as v (v.i)}<g transform="translate({146+81*v.x} {120+23*v.y})">{@render thymeLeaf(v.i)}</g>{/each}
  </g>
  <g transform="translate({245+125*away} {60-12*away}) scale(.53 .51)">{@render bowl()}<ellipse rx={58-6*ease(p,.64,.87)} ry="11" fill={orange} stroke="#bb8057"/><path d="M-32 0 q10 -6 22 -3t26 -.7" stroke="#ffd0a0" fill="none" stroke-width="2"/></g>
  {#each bowls as bx,b (bx)}
    {@const t=part(p,.012+.285*b,.297+.285*b)}
    {@const pos=path(t,b)}
    {@const fill=ease(t,.66,.82)}
    <g transform="translate({bx} 137) scale(.91 .78)">{@render bowl()}{#if fill>0}<ellipse rx={61*Math.sqrt(fill)} ry={13.5*Math.sqrt(fill)} fill={red} stroke="#9b523a" stroke-width="1"/>{/if}</g>
    {#if t>0 && t<1}
      {@const lipX=pos.x+12*Math.cos(pos.angle*Math.PI/180)}
      {@const lipY=pos.y+12*Math.sin(pos.angle*Math.PI/180)}
      <g transform="translate({pos.x} {pos.y}) rotate({pos.angle}) scale(.88) translate(11 1)" opacity={1-pos.out}><KitchenLadle full={pos.full} liquid={red}/></g>
      {@render stream(`M${lipX} ${lipY} Q${lipX+2} ${lipY+10} ${bx} 136`,.615,.81,t,red,5.1)}
    {/if}
    {#each [0,1,2,3] as j (j)}
      {@const i=j<3?helpings[b][j]:shell[b]}
      {@const v=j<3?[portions[i].x,portions[i].y]:mussels[i]}
      {@const scoop=ease(t,.14,.215)}
      {@const fall=part(t,.63+.019*j,.76+.019*j)}
      {@const x=mix(mix(pcx+.55*(v[0]-146),pos.x+(j-1.5)*5.7,scoop),bx+dx[j],fall)}
      {@const y=mix(mix(pcy+.55*(v[1]-120),pos.y-2-(j%2)*2,scoop),136+dy[j],fall*fall)}
      <g transform="translate({x} {y}) scale({mix(mix(.55,.38,scoop),.81,fall)})">
        {#if j===3}<g transform="scale(.73)"><PaellaCatch kind="mussel" open={1}/></g>{:else}{@render checkedBite(i,id,1)}{/if}
      </g>
    {/each}
    {#if fill>0}<g opacity={fill}>{#each leaves.slice(0,6) as v (v.i)}<g transform="translate({bx+38*v.x} {137+7*v.y}) scale(.65)">{@render thymeLeaf(v.i+b)}</g>{/each}</g>{/if}
    {@const r=part(p,.586+.126*b,.712+.126*b)}
    {@const dip=ease(r,.03,.20)}
    {@const carry=ease(r,.23,.70)}
    {@const dollop=ease(r,.68,.81)}
    {@const sx=mix(245,bx+2,carry)}
    {@const sy=mix(60-19*(1-dip),132,carry)-22*Math.sin(Math.PI*carry)}
    {#if r>0 && r<1}
      <g transform="translate({sx+14*ease(r,.81,.99)} {sy-20*ease(r,.81,.99)}) rotate({-32*dollop}) scale(.69)" opacity={ease(r,0,.06)-ease(r,.84,1)}>{@render spoon()}</g>
    {/if}
    {#if r>.16}<g transform="translate({sx} {sy-2+4*dollop}) scale({(.63+.14*dollop)*ease(r,.16,.22)})">{@render rouille()}</g>{/if}
    <g opacity={fill*.49}>{@render steam(bx,117,p)}</g>
  {/each}
  {@const bread=ease(p,.82,.97)}
  <g transform="translate(158 {181+60*(1-bread)})" opacity={bread}><g transform="scale(.62 .38)">{@render plate()}</g><g transform="translate(-5 -3) rotate(-12) scale(.91 .72)">{@render crustyBread()}</g></g>
{/if}
