<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { base, plain, pork, herbs, greens, porkSalad, mintSalad, ingredient, dressing, sliceDefs, steakSlice, edges } from './ThaiRiceNoodleSaladFood.svelte';
  import type { Piece } from './ThaiRiceNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const pi=Math.PI;
  const small=[[180,67],[260,85],[178,132],[257,150]];
  const table=[[93,67],[226,67],[93,141],[226,141]];
  const fans=[[76,51],[145,51],[76,78],[145,78]];
  const servings=porkSalad.map(b=>({...b,serving:b.i%4}));
  const pi2=2*pi;
  function pick(b:Piece){return b.x>0?1:0;}
</script>

{#snippet tossing()}
  {@const initial=step===9}
  {@const meat=step===13}
  {@const under=initial?plain:base}
  {@const additions=initial?greens:meat?pork:herbs}
  {@const pour=initial?part(p,.02,.305):1}
  {@const feed=part(p,initial?.275:.025,initial?.59:.46)}
  {@const toss=2*part(p,initial?.59:.46,.96)}
  {@const phase=Math.min(1,Math.floor(toss))}
  {@const f=toss-phase}
  {@const q=ease(f,.15,.86)}
  {@const from=phase===0?-1:1}
  {@const lipX=139}
  {@const lipY=64}
  {@const rim=meat?51:47}
  {@const cx=165}
  {@const cy=134}
  <g transform="translate({cx} {cy}) scale(1.47 1.04)">{@render bowl()}</g>
  {#each under as b (b.key)}
    {@const local=part(toss-pick(b))}
    {@const fold=ease(local,.15,.86)}
    {@const x=1.27*b.x*mix(1,-.82,fold)}
    {@const y=b.y-((b.kind==='noodles'?23:30)+5*Math.cos(b.i))*Math.sin(pi*fold)}
    <g transform="translate({cx+x} {cy-5+y}) rotate({b.angle+mix(0,22*Math.sin(b.i),fold)-23*Math.sin(pi2*fold)}) scale({b.size*1.17})">{@render ingredient(b)}</g>
  {/each}
  {#if initial && pour>0}
    {@const coat=ease(pour,.21,.65)}
    <g opacity={coat*(1-.79*ease(toss,0,1.8))} fill="none" stroke="#c69d57" stroke-width="2.3"><path d="M174 127q7 3 12 0t14 1m-20 5q6 3 15 0m-22 -8 7 -2"/></g>
  {/if}
  {#if initial && pour<1}
    {@const tip=ease(pour,.04,.30)-ease(pour,.74,.92)}
    {@const out=ease(pour,.78,1)}
    {@render stream(207,67,187,129,'#b4954f',4.4,ease(pour,.25,.32)-ease(pour,.68,.77))}
    <g transform="translate({207+39*out} {67-22*out}) rotate({-51*tip}) scale(.69) translate(56.8 0)" opacity={1-out}>{@render dressing(1,1,1-ease(pour,.26,.75))}</g>
  {/if}
  {#if (!initial || p>.275) && feed<1}
    <g transform={tipPose(feed,lipX,lipY,rim,meat?103:86)} opacity={initial?ease(p,.275,.304):1}>
      {#if meat}<g transform="scale(-1 1) translate(-146 -120)"><Skillet/></g>{:else}{@render plate()}{/if}
    </g>
  {/if}
  {#if !initial || p>.275}
    {#each additions as b,i (b.key)}
      {@const local=part(toss-pick(b))}
      {@const fold=ease(local,.15,.86)}
      {@const srcX=initial?((b.kind==='leaf'?-.36:.37)+b.x/155):b.x/65}
      {@const order=i/(additions.length-1)}
      {@const x=cx+b.x*1.27*mix(1,-.82,fold)}
      {@const y=cy-5+b.y-(29+6*Math.cos(b.i))*Math.sin(pi*fold)}
      <g transform="{feedPose(feed,lipX,lipY,rim,srcX,b.y/17,order,x,y)} rotate({b.angle+22*Math.sin(b.i)*fold-23*Math.sin(pi2*fold)}) scale({b.size*mix(meat?.71:.70,1.16,ease(feed,.20+.36*order,.43+.36*order))})" opacity={initial?ease(p,.275,.304):1}>{@render ingredient(b)}</g>
    {/each}
  {/if}
  {#if toss>0 && toss<2}
    {@const enter=ease(f,0,.14)-ease(f,.86,1)}
    <g transform="translate({cx+from*(39-77*q)} {cy-4-29*Math.sin(pi*q)-25*(1-enter)}) rotate({16-29*q}) scale(.88)" opacity={enter}>{@render tongs(1-(ease(f,.07,.17)-ease(f,.73,.85)))}</g>
  {/if}
  {#if meat}<g opacity={.63*ease(feed,.43,.90)}>{@render steam(cx,cy-26,p)}</g>{/if}
{/snippet}

{#snippet portionPork()}
  {@const time=4*part(p,.025,.79)}
  {@const focus=ease(p,.80,.98)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const grip=ease(f,.13,.31)-ease(f,.79,.91)}
  {@const transfer=ease(f,.32,.78)}
  <g transform="translate({76-148*focus} 104) scale(.93 .91)">{@render bowl()}</g>
  {#each small as xy,i (xy)}
    <g transform="translate({mix(xy[0],table[i][0],focus)} {mix(xy[1],table[i][1],focus)}) scale({.51+.27*focus} {.61+.13*focus})">{@render bowl()}</g>
  {/each}
  {#each servings as b (b.key)}
    {@const i=b.serving}
    {@const q=part(time-i)}
    {@const lift=ease(q,.31,.78)}
    {@const gather=ease(q,.13,.32)-ease(q,.79,.92)}
    {@const tx=mix(small[i][0],table[i][0],focus)}
    {@const ty=mix(small[i][1],table[i][1],focus)}
    {@const bx=76+b.x*.84}
    {@const by=102+b.y*.76}
    {@const bx2=mix(bx,76+b.x*.21,gather)}
    {@const by2=mix(by,100+b.y*.38,gather)}
    {@const dx=tx+b.x*(.43+.19*focus)*(1-.52*gather)}
    {@const dy=ty-3+b.y*(.47+.16*focus)*(1-.45*gather)}
    <g transform="translate({mix(bx2,dx,lift)} {mix(by2,dy,lift)-29*Math.sin(pi*lift)}) rotate({b.angle-13*Math.sin(pi*lift)}) scale({b.size*mix(.81,.69+.13*focus,lift)})">{@render ingredient(b)}</g>
  {/each}
  {#if time>0 && time<4}
    {@const enter=ease(f,0,.11)-ease(f,.87,1)}
    <g transform="translate({mix(76,small[k][0],transfer)} {mix(99,small[k][1]-4,transfer)-30*Math.sin(pi*transfer)-21*(1-enter)}) scale(.72)" opacity={enter}>{@render tongs(1-grip)}</g>
  {/if}
  {#each small as xy,i (xy)}<g opacity={.55*ease(time,i+.64,i+.89)} transform="translate({mix(xy[0],table[i][0],focus)} {mix(xy[1],table[i][1],focus)-14}) scale(.68)">{@render steam(0,0,p)}</g>{/each}
{/snippet}

{#snippet steakServing()}
  {@const time=4*part(p,.035,.92)}
  {@const leave=ease(p,.88,1)}
  {@render sliceDefs(id)}
  <g transform="translate(111 {65-111*leave}) scale(.58 .65) translate(-159 -120)">{@render board()}</g>
  <g transform="translate(168 140) scale(1.78 1.03)">{@render bowl()}</g>
  {#each mintSalad as b (b.key)}
    <g transform="translate({168+1.50*b.x} {134+1.14*b.y}) rotate({b.angle}) scale({b.size*1.23})">{@render ingredient(b)}</g>
  {/each}
  {#each fans as xy,i (xy)}
    {@const f=part(time-i)}
    {@const move=ease(f,.23,.78)}
    {@const lift=Math.sin(pi*move)}
    {@const x=mix(xy[0],134+(i%2)*68,move)}
    {@const y=mix(xy[1],121+Math.floor(i/2)*19,move)-29*lift}
    {#if f>0 && f<1}<g transform="translate({x+7+16*(1-ease(f,0,.18))+19*ease(f,.81,1)} {y+4+5*(1-ease(f,0,.18))+6*ease(f,.81,1)}) scale(.66)" opacity={ease(f,0,.16)-ease(f,.82,1)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({-8*move}) scale({.51+.12*move} {.50+.09*move})">
      {#each edges.slice(1) as right,j (right)}<g transform="translate({(j-3)*(3.6+1.1*move)} {(j-3)*move*.9})">{@render steakSlice(id,j,1)}</g>{/each}
    </g>
  {/each}
{/snippet}

{#if step===9 || step===13 || step===23}{@render tossing()}
{:else if step===14}{@render portionPork()}
{:else if step===24}{@render steakServing()}{/if}
