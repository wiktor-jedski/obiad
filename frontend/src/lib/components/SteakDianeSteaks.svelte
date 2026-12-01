<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { fond } from './BeefStroganoffFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steak, pool, vegetables, panSites, plates, restSites } from './SteakDianeFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const boardSites=[[103,100,-6],[205,100,6],[102,141,5],[204,140,-5]];
  function local(t:number,i:number){return part(4*t-i);}
</script>

{#snippet grip(x:number,y:number,t:number,scale=.78)}
  {@const reach=ease(t,0,.19)-ease(t,.81,1)}
  {#if reach>0}<g transform="translate({x+6*(1-reach)} {y-27*(1-reach)}) scale({scale})" opacity={Math.min(1,reach*3)}>{@render tongs(1-ease(t,.11,.24)+ease(t,.76,.9))}</g>{/if}
{/snippet}
{#snippet cleanTurner(x:number,y:number,t:number,size:number)}
  {@const reach=ease(t,0,.19)-ease(t,.81,1)}
  {#if reach>0}<g transform="translate({x+4+6*(1-reach)} {y+6+13*(1-reach)}) scale({size})" opacity={Math.min(1,reach*3)}>{@render spatula()}</g>{/if}
{/snippet}
{#snippet seasoning(t:number)}
  {@const source=83+143*ease(t,.08,.84)}
  {#if t>0 && t<1}
    <g opacity={Math.min(ease(t,0,.08),1-ease(t,.9,1))}>
      {@render shaker(source-9,false,t)}{@render shaker(source+10,true,t+.12)}
      {#each [0,1,2,3,4,5,6,7,8,9,10,11] as i (i)}
        {@const fall=(t*4+i*.123)%1}
        <circle cx={83+143*ease(t-fall*.08,.08,.84)+(i%2?10:-9)+(i%3-1)*7*fall} cy={mix(63,i%4<2?99:138,fall)} r="1.3" fill={i%2?'#453728':'#fff3d4'} stroke={i%2?'none':'#bdab89'} stroke-width=".45"/>
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet turning(sites:number[][],turn:number,sear:number,salt1:number,salt2:number,sauced=false)}
  {#each sites as s,i (s)}
    {@const phase=local(turn,i)}
    {@const flip=ease(phase,.23,.77)}
    {@const arch=Math.sin(Math.PI*flip)}
    {@const size=step===5?1:.86}
    {@const seasoningPass=flip>=.5?salt2:salt1}
    {@const salt=step===5?ease(seasoningPass,i%2?.55:.12,i%2?.87:.42):seasoningPass}
    {@const y=s[1]-19*arch}
    {#if sauced}{@render cleanTurner(s[0],y,phase,.78)}{/if}
    <g transform="translate({s[0]} {y}) rotate({s[2]+9*arch}) scale({size} {size*(step===5?.96:.77)*(1-.66*arch)})">
      {@render steak(step===5?0:sauced?1:flip>=.5?1:.09*sear,salt,sauced?.14+.36*flip:0,step===5?0:sear,flip>=.5)}
    </g>
  {/each}
  {#if !sauced && turn>0 && turn<1}
    {@const i=Math.min(3,Math.floor(turn*4))}
    {@const q=local(turn,i)}
    {@render grip(sites[i][0]+11,sites[i][1]-19*Math.sin(Math.PI*ease(q,.23,.77)),q)}
  {/if}
{/snippet}
{#if step===5}
  {@const side1=part(p,.015,.29)}
  {@const flip=part(p,.29,.68)}
  {@const side2=part(p,.69,.985)}
  <g style="filter: hue-rotate(323deg) saturate(.83)">{@render board()}</g>
  {@render turning(boardSites,flip,0,side1,side2)}
  {#if p<.29}{@render seasoning(side1)}{:else if p>.69}{@render seasoning(side2)}{/if}
{:else if step===6}
  {@const sear=ease(p,.08,.38)}
  {@const turn=part(p,.29,.70)}
  {@render burner(146,177,.92)}<Skillet/>{@render fat(1,sear*.8)}
  <g opacity={sear}>{@render fond()}</g>
  {@render bubbles(p,146,119,78,15,ease(p,.03,.24)*.67)}
  {@render turning(panSites,turn,sear,1,1)}
  <g opacity={sear*.56}>{@render steam(141,90,p)}</g>
  <g transform="translate(1 1) scale(.85)">{@render timer('4–5 min',part(p,.02,.72))}</g>
  <g transform="translate(6 -3)">{@render thermometer(p,'63°C')}</g>
{:else if step===7 || step===16 || step===17}
  {@const back=step===16}
  {@const serving=step===17}
  {@const load=part(p,.06,back?.44:serving?.94:.72)}
  {@const zoom=back?ease(p,.48,.60):0}
  {@const size=mix(serving?.64:.70,1,zoom)}
  {@const cx=mix(serving?83:97,146,zoom)}
  {@const cy=mix(serving?125:133,120,zoom)}
  {@const camera=`translate(${cx} ${cy}) scale(${size}) translate(-146 -120)`}
  {@const turn=back?part(p,.61,.90):0}
  {@const thick=serving?1:ease(p,.53,.98)}
  <g transform={camera}>
    {@render burner(146,177,step===7?.9:.39)}<Skillet/>
    {#if step===7}{@render fat(.9,.85)}{@render fond()}
    {:else}{@render pool(1-.13*thick,.99,thick)}{@render vegetables(id,1,1)}{@render bubbles(p,146,119,81,18,.45)}{/if}
  </g>
  {#if !serving}
    {#if !back || p<.48}
      <g transform="translate(233 86) scale(.83 1.09)" opacity={back?1-ease(p,.44,.48):1}>{@render plate()}</g>
    {/if}
  {:else}
    {#each plates as s (s)}
      <g transform="translate({s[0]} {s[1]}) scale(.51 .73)">{@render plate()}</g>
      <g opacity={.4*(1-load)} transform="translate({s[0]} {s[1]-13}) scale(.48)">{@render steam(0,0,p)}</g>
    {/each}
  {/if}
  {#if back && p>=.48}
    <g transform={camera}>{@render turning(panSites,turn,1,1,1,true)}<g opacity={.25+.4*thick}>{@render steam(142,90,p)}</g></g>
    <g transform="translate(0 1) scale(.83)" opacity={ease(p,.52,.62)}>{@render timer('≈4 min',part(p,.55,.98))}</g>
  {:else}
    {#each panSites as s,i (s)}
      {@const q=local(load,i)}
      {@const move=ease(q,.21,.78)}
      {@const dist=back?1-move:move}
      {@const target=serving?plates[i]:restSites[i]}
      {@const x=mix(cx+(s[0]-146)*size,target[0],dist)}
      {@const y=mix(cy+(s[1]-120)*size,target[1]-(serving?4:0),dist)-28*Math.sin(move*Math.PI)}
      {@const scale=mix(size*.86,serving?.76:.55,dist)}
      {@render cleanTurner(x,y,q,.58)}
      <g transform="translate({x} {y}) rotate({s[2]}) scale({scale} {scale*.77})">{@render steak(1,1,serving?.50:back?.14*move:0,1,true)}</g>
    {/each}
  {/if}
  {#if step===7}<g opacity={ease(p,.69,.77)} transform="translate(0 10) scale(.83)">{@render timer('≥3 min',part(p,.72,.98))}</g>{/if}
{/if}
