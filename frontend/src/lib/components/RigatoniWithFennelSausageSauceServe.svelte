<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import ColdStorage from './BreadOmeletteLeftovers.svelte';
  import {steam} from './ChickenCouscousTools.svelte';
  import {frond} from './PrawnFennelBisqueFood.svelte';
  import {board,bowl,spoon,ease,mix,part} from './ZucchiniKitchen.svelte';
  import {sauce,pesto,coin,dressed,seeds} from './RigatoniWithFennelSausageSauceFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[[184,95,.77],[231,144,.89]];
  const cutEdges=[-2,7,16,25,34,48];
</script>
{#snippet serveSauce()}
  {@const t=4*part(p,.02,.97)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const phase=t-k}
  {@const green=k>=2}
  {@const b=bowls[k%2]}
  {@const sourceX=green?62:68}
  {@const sourceY=green?150:84}
  {@const scoop=ease(phase,.04,.20)}
  {@const carry=ease(phase,.22,.62)}
  {@const tip=ease(phase,.62,.75)}
  {@const drain=ease(phase,.67,.88)}
  {@const back=ease(phase,.90,1)}
  {@const x=mix(sourceX,b[0],carry)+(sourceX-b[0])*back}
  {@const y=mix(sourceY-18*(1-scoop),b[1]-31,carry)-32*Math.sin(Math.PI*carry)+(sourceY-18-b[1]+31)*back-24*Math.sin(Math.PI*back)}
  <g transform="translate(67 86) scale(.52) translate(-146 -120)"><Skillet/>
    <g transform="translate(146 120) scale({.99-.16*part(t/2)})">{@render sauce()}</g>
    {@render steam(141,95,p)}
  </g>
  <g transform="translate(63 151) scale(.55)">{@render bowl()}<g transform="scale({1.66-.62*part((t-2)/2)} .91)">{@render pesto()}</g></g>
  {#each bowls as dish,i (dish)}<g transform="translate({dish[0]} {dish[1]}) scale({dish[2]})">{@render bowl()}{@render dressed(ease(t,i+.76,i+.90),ease(t,i+2.76,i+2.90))}</g>{/each}
  {#if p<.98}
    {@const full=scoop*(1-drain)}
    <g opacity={1-ease(p,.94,.98)}>
      {#if green}
        <g transform="translate({x} {y}) rotate({-44*tip}) scale(.81)">{@render spoon()}
          {#if full>0}<g transform="translate(-1 -2) scale({.54*Math.sqrt(full)} {.48*Math.sqrt(full)})">{@render pesto()}</g>{/if}
        </g>
      {:else}
        <g transform="translate({x} {y}) rotate({-31*tip}) scale(.86) translate(11 0)"><KitchenLadle {full} liquid="#b64f35"/>
          {#if full>0}<g transform="translate(-10 -3) scale({.69*Math.sqrt(full)})">{@render coin(1)}</g>{/if}
        </g>
      {/if}
      {#if phase>.66 && phase<.88}
        {@const drop=part(phase,.66,.76)}
        <path d="M{x-3} {y+1} Q{x-5} {y+9} {mix(x-3,b[0]-1,drop)} {mix(y+1,b[1]-5,drop)}" fill="none" stroke={green?'#628349':'#b85036'} stroke-width={(green?4:6)*(1-ease(phase,.81,.88))}/>
        <g transform="translate({x-1} {mix(y+1,b[1]-7,drop*drop)}) scale({green?.36:.52})" opacity={1-ease(drop,.84,1)}>{#if green}{@render pesto()}{:else}{@render coin(1)}{/if}</g>
      {/if}
    </g>
  {/if}
{/snippet}
{#snippet garnish()}
  {@const cutting=part(p,.025,.44)*4}
  {@const index=Math.min(3,Math.floor(cutting))}
  {@const phase=cutting-index}
  {@const done=index+Number(phase>=.54)}
  {@const scoops=2*part(p,.46,.88)}
  {@const scoopIndex=Math.min(1,Math.floor(scoops))}
  {@const beat=scoops-scoopIndex}
  {@const fly=ease(beat,.20,.63)}
  {@const retreat=ease(beat,.89,1)}
  {@const b=bowls[scoopIndex]}
  {@const x=mix(73,b[0],fly)-(b[0]-73)*retreat}
  {@const y=mix(121,b[1]-25,fly)-29*Math.sin(Math.PI*fly)+(121-b[1]+25)*retreat-18*Math.sin(Math.PI*retreat)}
  {@const serve=ease(p,.87,.995)}
  <g transform="translate({-87*serve} 0)" opacity={1-serve}>
    <g transform="translate(-7 63) scale(.50 .55)">{@render board()}</g>
    <g transform="translate(57 129) scale(1.05)">
      <clipPath id="{id}-frond"><rect x={cutEdges[done]} y="-29" width={51-cutEdges[done]} height="53"/></clipPath>
      {#if done<4}<g clip-path="url(#{id}-frond)">{@render frond()}<g transform="translate(1 -4) rotate(-8)">{@render frond()}</g></g>{/if}
    </g>
    {#if p<.45}
      {@const down=ease(phase,.05,.54)-ease(phase,.59,.85)}
      <g opacity={1-ease(p,.43,.45)}><ChefKnife transform="translate({57+1.05*mix(cutEdges[index+1],cutEdges[Math.min(index+2,4)],ease(phase,.84,1))} {102+34*down}) rotate(-104) scale(.43) translate(48 22)"/></g>
    {/if}
  </g>
  {#each bowls as dish,i (dish)}
    <g transform="translate({dish[0]-(i?7:75)*serve} {dish[1]+(i?2:-1)*serve}) scale({dish[2]+.16*serve})">
      {@render bowl()}{@render dressed()}<g opacity={.70+.30*serve}>{@render steam(0,-19,p+i*.2)}</g>
    </g>
  {/each}
  {#if p>.45 && p<.89}<g transform="translate({x} {y+2}) rotate({-33*ease(beat,.62,.84)}) scale(.69)" opacity={ease(p,.45,.49)-ease(p,.87,.89)}>{@render spoon()}</g>{/if}
  {#each seeds as s (s.i)}
    {@const col=s.i%5}
    {@const split=ease(cutting,Math.min(col,3)+.54,Math.min(col,3)+.88)}
    {@const batch=s.i%2}
    {@const phase=part(scoops-batch)}
    {@const gather=ease(phase,.03,.20)}
    {@const carry=ease(phase,.20,.63)}
    {@const fall=part(phase,.65+s.i*.002,.81+s.i*.002)}
    {@const target=bowls[batch]}
    {@const xx=57+1.05*(cutEdges[col]+2.5+s.x*2.7-(4-col)*2*split)}
    {@const yy=126+s.y*7+(s.i%3-1)*3*split}
    {@const bx=target[0]-(batch?7:75)*serve}
    {@const by=target[1]+(batch?2:-1)*serve}
    {#if split>0}<g transform="translate({mix(mix(mix(xx,73+s.x*6,gather),target[0]+s.x*6,carry),bx+s.x*(36+9*serve),fall)} {mix(mix(mix(yy,121+s.y*3,gather),target[1]-25+s.y*3,carry)-29*Math.sin(Math.PI*carry),by-5+s.y*8,fall*fall)}) rotate({s.angle})"><path d="m-1.6 1.5 2.8 -3m-1 1.4 1.8 .2" fill="none" stroke={s.i%2?'#4e713e':'#67904d'} stroke-width="1.6"/></g>{/if}
  {/each}
{/snippet}
{#if step===27}{@render serveSauce()}
{:else if step===28}{@render garnish()}
{:else if step===29}
  <!-- Keep the two-hour refrigerator limit, but omit the unrelated shelf-life text. -->
  <clipPath id="{id}-cold"><path d="M0 0H320V200H0V101H138V81H0Z"/></clipPath>
  <g clip-path="url(#{id}-cold)"><ColdStorage step={6} progress={p}>
    {#snippet leftovers()}<g transform="scale(.73 .78)">{@render dressed()}</g>{/snippet}
  </ColdStorage></g>
{/if}
