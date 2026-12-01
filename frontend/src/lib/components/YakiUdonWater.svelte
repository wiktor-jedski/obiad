<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { cupPour } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { drips } from './KoshariFood.svelte';
  import { udon } from './YakiUdonFood.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  let {step, progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const water='#97c1c8';
  const split=$derived(step===2?0:step===3?ease(p,.39,.55):1);
  const boil=$derived(step===2?ease(p,.23,.90):step===3?1-.69*ease(p,.11,.31):.31+.69*ease(p,.015,.39));
  const waterPour=$derived(part(p,.012,.39));
</script>

{#snippet pan(fresh:boolean)}
  {@const add=step===3?part(p,.55,.95):step===4?1:0}
  {@const lower=ease(add,.03,.64)}
  {@const release=ease(add,.54,.67)}
  {@const out=ease(add,.64,.99)}
  {@const soft=step===4?ease(p,.08,fresh?.66:.93):0}
  {@const bend=fresh?1:.30*ease(add,.60,.99)+.70*soft}
  {@const width=fresh?mix(.60,1,soft):1}
  {@const ny=mix(fresh?62:67,113,lower)}
  {@const jitter=(step===4?Math.sin(p*25)*Math.sin(Math.PI*p):0)}
  {@render burner(0,55,step===2?ease(p,.01,.28):1)}
  {@render saucepan(id+(fresh?'fresh':'dry'),step===2?.8:.8+.2*(step===4?1:ease(waterPour,.28,.8)),water)}
  {#if step===4 || (step===3 && p>=.54)}
    <g transform="translate({jitter} {ny-115+jitter*.5}) scale({width} {fresh?mix(1.05,.82,soft):.92})" opacity={step===3?ease(p,.54,.585):1}>{@render udon(bend)}</g>
    {#if step===3 && out<1}
      <g transform="translate({(fresh?0:1)+24*out} {ny-115-(fresh?7:42)*(1-release)-27*release-49*out}) scale(.70)" opacity={(1-out)*ease(p,.54,.585)}>{@render tongs(release)}</g>
    {/if}
  {/if}
  <g transform="scale(1 .9)">{@render ripples(p,boil)}</g>
  <g opacity={.75*boil}>{@render steam(-35,-12,p)}</g>
{/snippet}

{#if step<=4}
  <!-- One pot for the water; after it is poured, compare the two alternative starting forms. -->
  {#each [false,true] as fresh (fresh)}
    {#if !fresh || split>0}
      <g transform="translate({mix(145,fresh?228:74,split)} {mix(115,132,split)}) scale({mix(1.19,.74,split)})" opacity={fresh?split:1}>{@render pan(fresh)}</g>
    {/if}
  {/each}
  {#if step===3 && waterPour<1}
    <g opacity={1-ease(waterPour,.82,1)}>{@render cupPour(waterPour,165,65,161,114,water,1,.91)}
      <text x="235" y="39" fill="#f1e5c9" stroke="none" font-size="12" font-weight="650">250 ml</text>
    </g>
  {/if}
  {#if split>0}
    <g opacity={split}>
      <path d="M159 51v107" fill="none" stroke="#9e9683" stroke-width="1" stroke-dasharray="3 6" opacity=".55"/>
      <text x="159" y="34" text-anchor="middle" fill="#ecdfc5" stroke="none" font-size="12">or</text>
      {#each [74,228] as x,i (x)}
        <text {x} y="17" text-anchor="middle" fill="#ecdfc5" stroke="none" font-size="13" font-weight="650">{i?'Fresh / frozen':'Dried'}</text>
        <text {x} y="34" text-anchor="middle" fill="#ecdfc5" stroke="none" font-size="13" font-weight="650">{i?'400 g':'250 g'}</text>
        {#if step===4}{@render clock(x,56,i?'2 min':'5–6 min',part(p,.035,i?.66:.93))}{/if}
      {/each}
    </g>
  {/if}
{:else if step===5}
  {@const gone=ease(p,.75,.93)}
  {@const a=.40*ease(p,.06,.24)*(1-gone)}
  {@const lipX=157}
  {@const lipY=86}
  {@const empty=ease(p,.20,.71)}
  {@render basin()}
  {#if gone<1}
    <g transform="translate({lipX} {lipY-7*gone}) rotate({a*180/Math.PI}) scale(-.74 .74) translate(65 0)" opacity={1-gone}>{@render saucepan(id+'drain',1-empty,water,1)}</g>
  {/if}
  {@render stream(`M${lipX} ${lipY}Q171 90 181 112`,.18,.74,p,water,7)}
  {@render stream(`M${lipX} ${lipY}Q170 90 179 112`,.18,.74,p,'#d4e8e4',2)}
  {@render drips(183,151,p,ease(p,.24,.39)-ease(p,.73,.96))}
  <g transform="translate(183 112)">{@render colander()}</g>
  {#each [0,1,2,3,4,5,6] as i (i)}
    {@const at=.24+i*.047}
    {@const slide=ease(p,at-.14,at)}
    {@const f=part(p,at,at+.18)}
    {@const dx=-.74*65*(1-slide)}
    {@const squeeze=mix(.74-.43*slide,1,f)}
    <g transform="translate({mix(lipX+dx*Math.cos(a),183,f)} {mix(lipY+dx*Math.sin(a)-2,110,f*f)}) rotate({a*180/Math.PI*(1-f)}) scale({squeeze} {.70+.20*f+.83*Math.sin(f*Math.PI)})">{@render udon(1,0,i)}</g>
  {/each}
  <g opacity=".63">{@render steam(mix(lipX-.74*65,184,empty),mix(65,90,empty),p)}</g>
{/if}
