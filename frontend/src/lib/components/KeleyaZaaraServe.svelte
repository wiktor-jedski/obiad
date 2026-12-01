<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { wedge } from './ChickenBasquaiseFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { garnish as parsley } from './PotatoSaladFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { bowl, onionDie, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { meat, lamb, onions, onion, sauce, reserveSites, herbs, gravy } from './KeleyaZaaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const lift=$derived(step===13?ease(p,.025,.32):1);
  const pour=$derived(step===13?part(p,.32,.88):1);
  const lip=$derived({x:49+108*lift,y:120-18*lift+6*ease(pour,.04,.3),r:-97,s:1-.48*lift});
  const drain=$derived(ease(pour,.23,.78));
  const pool=$derived(ease(pour,.30,.85));
  const retreat=$derived(step===13?ease(p,.84,.99):1);
  const wedges=[[205,47,5,80,128,-30],[237,47,-11,91,152,18],[201,64,-6,247,131,33],[237,64,14,230,156,-24]];
  const wedgeTime=$derived(step===14?4*part(p,.45,.95):0);
  function carry(i:number){
    const w=wedges[i],t=ease(wedgeTime,i+.17,i+.73);
    return {x:mix(w[0],w[3],t),y:mix(w[1],w[4],t)-24*arc(t),a:mix(w[2],w[5],t),s:mix(.82,1.08,t)};
  }
</script>

{#snippet dish()}
  <g transform="translate(160 137) scale(1.76 2.03)">{@render plate()}</g>
{/snippet}
{#snippet platedSauce()}
  {#if pool>0}<g transform="translate({mix(157,160,pool)} 137) scale({1.12*Math.sqrt(pool)} {1.28*Math.sqrt(pool)})">{@render sauce(1,1,1,1)}</g>{/if}
{/snippet}

{#if step===13 && lift<1}<g opacity={1-lift}>{@render burner(146,175,.42*(1-lift))}</g>{/if}
<g transform="translate(0 {16*(1-lift)})" opacity={lift}>{@render dish()}{@render platedSauce()}</g>
{#if retreat<1}
  <g transform="translate({12*retreat} {-4*retreat}) {tipped(pour,lip)}" opacity={1-retreat}>
    <g transform="translate(-146 -120)"><Skillet/></g>
    {#if drain<1}<g transform="translate({-96*drain} 0) scale({1-drain} {Math.sqrt(1-drain)})">{@render sauce(1,1,1,1)}</g>{/if}
  </g>
{/if}
{#if step===13}
  {@const head=part(pour,.23,.30)}
  {@const tail=part(pour,.75,.83)}
  {#if head>tail}<path d="M{lip.x} {lip.y}Q158 120 157 137" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={gravy} stroke-width="6.4"/>{/if}
{/if}
{#each onions as s (s.i)}
  {@const pos=transfer(pour,lip,79*s.x,18*s.y,160+85*s.x,137+22*s.y,s.i)}
  <g transform="translate({pos.x} {pos.y}) rotate({s.angle+pos.turn}) scale({mix(lip.s,1.1,pos.fall)})">{@render onion(1)}</g>
{/each}
{#each meat as m,i (m)}
  {@const pos=transfer(pour,lip,m[0],m[1],160+m[0]*1.07,137+m[1]*1.18,i)}
  {@const s=mix(lip.s,1.13,pos.fall)}
  <g transform="translate({pos.x} {pos.y}) rotate({m[2]+pos.turn}) scale({.92*s} {.86*s})">{@render lamb(i,1,.21,1,1)}</g>
{/each}
{#if pool>0}<g opacity={.46*pool}>{@render steam(170,108,p)}</g>{/if}

{#if step===14}
  {@const addOnion=part(p,.015,.27)}
  {@const addParsley=part(p,.24,.51)}
  {#each [false,true] as green (green)}
    {@const bits=green?herbs:reserveSites}
    {@const t=green?addParsley:addOnion}
    {@const x=green?168:95}
    {@const y=green?46:63}
    {@const r=green?31:30}
    {#if t<1}<g transform={tipPose(t,x,y,r,71)} opacity={1-ease(t,.83,1)}>{@render bowl()}</g>{/if}
    {#each bits as b (b.i)}
      {@const i=b.i%meat.length}
      {@const tx=160+meat[i][0]*1.07+(green?5+7*b.x:-7+4*b.x)}
      {@const ty=137+meat[i][1]*1.18-5+4*b.y}
      <g transform={feedPose(t,x,y,r,b.x,b.y,b.i/(bits.length-1),tx,ty)}>
        <g transform="rotate({b.angle}) scale({green?.75:.78})">{#if green}{@render parsley(1)}{:else}{@render onionDie()}{/if}</g>
      </g>
    {/each}
  {/each}
  {@const leave=ease(p,.94,.995)}
  <g transform="translate({220+37*leave} {57-72*leave}) scale(.76 .86)" opacity={1-leave}>{@render plate()}</g>
  {#each wedges as w,i (w)}
    {@const q=carry(i)}
    <g transform="translate({q.x} {q.y}) rotate({q.a}) scale({q.s})">{@render wedge()}</g>
  {/each}
  {#if p>.40 && p<.99}
    {@const k=Math.min(3,Math.floor(wedgeTime))}
    {@const f=wedgeTime-k}
    {@const q=carry(k)}
    {@const next=wedges[Math.min(3,k+1)]}
    {@const back=k<3?ease(f,.77,1):0}
    {@const dip=ease(p,.40,.465)-ease(p,.92,.99)}
    <g transform="translate({mix(q.x,next[0],back)+14*(1-dip)} {mix(q.y,next[1],back)-21*arc(back)-6*(1-dip)}) rotate({q.a*.25}) scale(.64)" opacity={dip}>
      {@render tongs(1-ease(f,.04,.17)+ease(f,.73,.88))}
    </g>
  {/if}
{/if}
