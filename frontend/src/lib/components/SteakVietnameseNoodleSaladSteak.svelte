<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { board,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steak } from './SteakDianeFood.svelte';
  import { shaker,tongs } from './KatsuCoating.svelte';
  import { thermometer,steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { edges,starts,sliceDefs,steakSlice } from './SteakVietnameseNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=Array.from({length:20},(_,i)=>({i,dx:Math.sin(i*2.4)*9,dy:Math.cos(i*2.4)*6}));
</script>

{#snippet pan(heat:number,level:number,hot:number)}
  {@render burner(146,169,heat)}<Skillet/>{@render oil(level,hot,p)}
{/snippet}
{#snippet pincers(x:number,y:number,open:number,show:number,k=.86)}
  <g transform="translate({x} {y-26*(1-show)}) scale({k})" opacity={show}>{@render tongs(open)}</g>
{/snippet}
{#snippet spice(t:number,pepper:boolean)}
  {@const visible=ease(t,0,.09)-ease(t,.88,1)}
  {#if visible>0}
    {@const sweep=ease(t,.11,.73)}
    <g opacity={visible}>{@render shaker(119+72*sweep,pepper,t)}</g>
    {#each grains as g (g.i)}
      {@const start=.11+g.i*.027}
      {@const fall=part(t,start,start+.24)}
      {#if fall>0 && fall<1}<circle cx={119+72*ease(start,.11,.73)+g.dx*fall} cy={66+fall*fall*(52+g.dy)} r={pepper?1.4:1.55} fill={pepper?'#453628':'#fff1d2'} stroke="none"/>{/if}
    {/each}
  {/if}
{/snippet}

{#if step===13}
  {@const dose=part(p,.035,.68)}
  {@render pan(.26+.74*ease(p,.12,.87),.57*ease(dose,.31,.76),ease(p,.49,.95))}
  <g transform="translate(146 120) scale(.74) translate(-146 -120)">{@render spoonPour(dose,146,120,'#dcc06b',false)}</g>
{:else if step===14}
  {@const flip=ease(p,.405,.56)}
  {@const loft=Math.sin(Math.PI*flip)}
  {@const side=flip>.50?1:0}
  {@const salt=side?ease(p,.618,.73):ease(p,.08,.23)}
  <g transform="translate(159 127) scale(1.43 1.73)">{@render plate()}</g>
  <g transform="translate(160 {120-31*loft}) rotate({-8*loft}) scale(1.58 {1.38*(1-.89*loft)})">{@render steak(0,salt,0,0,side===1)}</g>
  {@render spice(part(p,.012,.20),false)}{@render spice(part(p,.19,.38),true)}
  {@render spice(part(p,.59,.78),false)}{@render spice(part(p,.77,.96),true)}
  {#if p>.38 && p<.60}{@render pincers(168,117-31*loft,1-ease(p,.38,.406)+ease(p,.56,.59),ease(p,.38,.405)-ease(p,.56,.60))}{/if}
{:else if step===15}
  {@const load=ease(p,.075,.22)}
  {@const first=part(p,.22,.46)}
  {@const flip=ease(p,.47,.585)}
  {@const second=part(p,.59,.81)}
  {@const loft=Math.sin(Math.PI*flip)}
  {@const x=mix(166,146,load)}
  {@const y=mix(61,119,load)-15*Math.sin(load*Math.PI)-27*loft}
  {@render pan(1,.57,1)}
  {#if p<.29}<g transform="translate(166 {67-108*ease(p,.17,.29)}) scale(.85 .88)" opacity={1-ease(p,.17,.29)}>{@render plate()}</g>{/if}
  <g transform="translate({x} {y}) rotate({-9*loft}) scale({1.08+.43*load} {(1+.21*load)*(1-.9*loft)})">{@render steak(.07*first+.76*ease(flip,.44,.55)+.17*second,1,0,.85*first+.15*second,flip<.5)}</g>
  {#if p<.26}{@render pincers(x+8,y-2,1-ease(p,.015,.07)+ease(p,.216,.25),ease(p,.005,.055)-ease(p,.22,.26))}
  {:else if p>.44 && p<.62}{@render pincers(x+8,y-2,1-ease(p,.44,.47)+ease(p,.58,.61),ease(p,.44,.47)-ease(p,.59,.62))}{/if}
  {#if load>.98}<g opacity={.57*ease(p,.22,.36)}>{@render steam(130,94,p)}</g>
    <g opacity={ease(p,.22,.27)}>{@render timer('2–3 min',flip<.5?first:second)}</g>
  {/if}
  <g transform="translate(-25 -15)">{@render thermometer(.67+.33*part(p,.81,.97),'63°C')}</g>
{:else if step===16}
  {@const move=ease(p,.12,.49)}
  {@const zoom=ease(p,.52,.76)}
  {@const x=mix(86,222,move)-44*zoom}
  {@const y=mix(122,103,move)-38*Math.sin(move*Math.PI)+18*zoom}
  {#if zoom<1}<g transform="translate({86-190*zoom} 122) scale(.60) translate(-146 -120)">{@render pan(0,.57,0)}</g>{/if}
  <g transform="translate({222-62*zoom} {104+18*zoom}) scale({.59+.41*zoom} {.76+.24*zoom}) translate(-160 -122)">{@render board()}</g>
  {#if p<.55}
    {@const under=ease(p,.025,.12)-ease(p,.49,.55)}
    <g transform="translate({x+8+32*(1-under)} {y+4}) scale(.78)" opacity={ease(p,0,.055)-ease(p,.51,.55)}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) scale({.91+.76*zoom} {.77+.86*zoom})">{@render steak(1,1)}</g>
  {#if p>.49}<g opacity={ease(p,.49,.60)}>{@render timer('5 min',part(p,.55,.97))}</g>{/if}
{:else if step===17}
  {@const n=starts.length-1}
  {@const time=n*part(p,.035,.95)}
  {@const k=Math.min(n-1,Math.floor(time))}
  {@const f=time-k}
  {@render board()}{@render sliceDefs(id)}
  <g transform="translate(178 121) scale(1.67 1.63)">
    {#each starts as left,i (left)}
      {@const hit=Math.min(i,n-1)+.57}
      {@const freed=ease(time,hit,hit+.23)}
      <g transform="translate({(i-n)*4.9*freed} {((i%3)-1)*1.25*freed})">{@render steakSlice(id,i,freed)}</g>
    {/each}
  </g>
  {#if p<.99}
    {@const x=mix(edges[k+1],edges[Math.min(k+2,n)],ease(f,.83,1))}
    {@const down=part(f,.08,.57)-ease(f,.64,.83)}
    <g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({178+1.67*x} {79+75*down}) rotate(-104) scale(.76) translate(48 22)"/></g>
  {/if}
{/if}
