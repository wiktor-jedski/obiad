<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ChilliPrawnLinguinePrep from './ChilliPrawnLinguinePrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { round } from './ChickenGratinFood.svelte';
  import { potato } from './PierogiFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';

  let {step, progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[[72,83,92,101,110,119,128,141],[179,191,200,209,218,227,236,249]];
  const bands=[0,1,2,3,4,5,6];
  const seeds=[0,1,2,3,4,5,6];
  const rows=[99,121,144];
  const stalkEdges=[70,81,87,93,99,105,111,117,123,129,135,141,148,155,163];
  const leafEdges=[163,173,184,195,206,222];
  const halves=[-1,1];
  // The paths meet along the opened pod's curved central rib.
  const rib='M-67 -14 L-62 -14 L-42 -8 Q-17 1 4 3 Q26 7 56 -7';
  const stripLine='M-65 -12 L-42 -6 Q-17 3 4 5 Q26 9 56 -5';
  const at=(t:number,n:number)=>Math.min(n-1,Math.floor(t));
</script>

{#snippet slices()}
  {@const t=12*part(p,.035,.94)}
  {@const cut=at(t,12)}
  {@const index=cut%6}
  {@const phase=t-cut}
  {@const lane=Math.floor(cut/6)}
  {@const down=ease(phase,.035,.53)-ease(phase,.58,.81)}
  {@const x=edges[lane][index+1]}
  {@const next=Math.min(11,cut+1)}
  {@render board()}
  <defs>
    <g id="{id}-bulb"><g transform="translate(75 136) scale(.86)">{@render onionHalf()}</g></g>
    <g id="{id}-tuber"><g transform="translate(214 119) scale(.96 .89)">{@render potato()}</g></g>
  </defs>
  {#each edges as bounds,h (bounds)}
    {@const local=t-6*h}
    {@const done=Math.max(0,Math.min(6,Math.floor(local+.47)))}
    {@const href=`#${id}-${h?'tuber':'bulb'}`}
    {#if done<6}
      <clipPath id="{id}-rem{h}"><rect x={bounds[done]} y="82" width={bounds[7]-bounds[done]} height="63"/></clipPath>
      <use {href} clip-path="url(#{id}-rem{h})"/>
    {/if}
    {#each bands as i (i)}
      {#if i<done || done===6}
        {@const drop=ease(local,Math.min(i,5)+.53,Math.min(i,5)+.97)}
        {@const mid=(bounds[i]+bounds[i+1])/2}
        {@const target=h?166+17.9*i:50+15.2*i}
        {@const size=.6+.4*Math.sin(Math.PI*(i+.5)/7)}
        <g transform="translate({(target-mid)*drop} {(h?19:11)*drop})">
          {#if drop<1}
            <clipPath id="{id}-slice{h}-{i}"><rect x={bounds[i]} y="82" width={bounds[i+1]-bounds[i]} height="63"/></clipPath>
            <use {href} clip-path="url(#{id}-slice{h}-{i})" opacity={1-drop}/>
          {/if}
          {#if drop>0}
            <g transform="translate({mid} {h?119:125}) rotate({-68*drop}) scale({size*(.32+.68*drop)} {size})" opacity={drop}>
              {#if h}{@render round()}
              {:else}
                <path d="M-16 5 Q-11 -7 -1 -10 Q10 -9 16 4 Q3 9 -16 5Z" fill="#fff0cb" stroke="#bda679" stroke-width="1.3"/>
                <path d="M-13 4 Q-3 -14 11 3 M-9 4 Q-2 -7 7 4" fill="none" stroke="#d7be92" stroke-width="1.4"/>
              {/if}
            </g>
          {/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.98}<g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({mix(x,edges[Math.floor(next/6)][next%6+1],ease(phase,.81,1))} {87+51*down}) rotate(-104) scale(.60) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet strips()}
  {@const trim=ease(p,.463,.515)}
  {@const retired=ease(p,.515,.58)}
  {@const sweep=2*part(p,.58,.947)}
  {@const pass=at(sweep,2)}
  {@const f=sweep-pass}
  {@const travel=ease(f,.12,.68)}
  {@render board()}
  <defs>
    <g id="{id}-open">{@render chilli(true)}</g>
    <clipPath id="{id}-flesh"><rect x="-43" y="-30" width="100" height="59"/></clipPath>
    <clipPath id="{id}-stem"><rect x="-65" y="-30" width="22" height="59"/></clipPath>
    {#each halves as half (half)}
      <clipPath id="{id}-half{half}"><path d="{rib} V{half*45} H-67Z"/></clipPath>
      {#each halves as band (band)}
        <clipPath id="{id}-band{half}-{band}"><path transform="translate(0 {half===-1?-4.3:0})" d="{stripLine} V{band*48} H-65Z"/></clipPath>
      {/each}
    {/each}
  </defs>
  {#each seeds as s (s)}<ellipse cx={79+s%3*5} cy={110+s%4*3} rx="3.1" ry="2.2" fill="#ffedbd" stroke="#996d42" stroke-width="1"/>{/each}
  {#each halves as half,i (half)}
    {@const split=ease(sweep,i+.68,i+.94)}
    <g transform="translate(161 {120+10*half})">
      <g transform="translate({-14*retired} {half*2*retired})" clip-path="url(#{id}-half{half})"><use href="#{id}-open" clip-path="url(#{id}-stem)"/></g>
      {#each halves as band (band)}
        <g transform="translate({1.7*retired} {band*4.4*split})" clip-path="url(#{id}-flesh)">
          <g clip-path="url(#{id}-half{half})"><use href="#{id}-open" clip-path="url(#{id}-band{half}-{band})"/></g>
          {#if split>0}
            <path transform="translate(0 {half===-1?-4.3:0})" d="M-43 -6 Q-21 2 4 5 Q26 8 44 -3 Q29 8 6 8 Q-17 7 -43 -3Z" fill="#dc704c" stroke="#9e4332" stroke-width="1.1" opacity={split}/>
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if p<.58}<g opacity={1-ease(p,.53,.58)}><ChefKnife transform="translate(118 {85+51*trim-35*retired}) rotate(-104) scale(.60) translate(48 22)"/></g>
  {:else if p<.98}
    {@const h=halves[pass]}
    {@const lift=1-ease(f,0,.12)+ease(f,.68,.89)}
    {@const y=120+h*10+(h===-1?-4.3:0)-6+11*Math.sin(travel*2.7)}
    <g opacity={1-ease(p,.947,.98)}><ChefKnife transform="translate({119.7+87*travel} {y-23*lift}) rotate(4) scale(-.64 .64) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet coriander()}
  {@const divide=ease(p,.04,.16)}
  {@const apart=ease(p,.16,.245)}
  {@const stalkCuts=stalkEdges.length-2}
  {@const leafCuts=leafEdges.length-2}
  {@const stems=part(p,.26,.68)*stalkCuts}
  {@const leaves=part(p,.705,.946)*leafCuts}
  {@render board()}
  <defs>
    {#each rows as y,r (y)}
      <g id="{id}-branch{r}">
        <path d="M{73+r*2} {y+4-r} Q114 {y-2+r} 172 {y}" fill="none" stroke="#496d3d" stroke-width="4.3"/>
        <path d="M{73+r*2} {y+3.4-r} Q114 {y-2.8+r} 172 {y-.7}" fill="none" stroke="#a8c976" stroke-width="2"/>
        <g transform="translate(191 {y}) scale(.94 .59)">{@render sprig()}</g>
      </g>
    {/each}
  </defs>
  {#each rows as y,r (y)}
    {#each [stalkEdges,leafEdges] as limits,h (limits)}
      {@const time=h?leaves:stems}
      {@const sections=limits.length-1}
      {#each limits.slice(0,-1) as left,i (left)}
        {@const hit=Math.min(i,sections-2)+.18+r*.18}
        {@const slide=ease(time,hit,hit+.25)}
        {@const x=(h?32*apart:0)+(i-(sections-1))*(h?4:2.1)*slide}
        {@const dy=(r===1?1:-1)*((i*3+r*5)%7)*slide}
        {@const tilt=((i*31+r*19)%57-28)*(h?1:.45)*slide}
        <clipPath id="{id}-herb{r}-{h}-{i}"><rect x={left} y="77" width={limits[i+1]-left} height="92"/></clipPath>
        <g transform="translate({x} {dy}) rotate({tilt} {(left+limits[i+1])/2} {y})"><use href="#{id}-branch{r}" clip-path="url(#{id}-herb{r}-{h}-{i})"/></g>
      {/each}
    {/each}
  {/each}
  {#if p<.25}<g opacity={1-ease(p,.203,.25)}><ChefKnife transform="translate(163 {82+68*divide-40*apart}) rotate(-104) scale(.56) translate(48 22)"/></g>
  {:else if p<.98}
    {@const h=p>=.69}
    {@const limits=h?leafEdges:stalkEdges}
    {@const time=h?leaves:stems}
    {@const n=at(time,limits.length-2)}
    {@const f=time-n}
    {@const down=part(f,.04,.61)-ease(f,.61,.8)}
    {@const x=mix(limits[n+1],limits[Math.min(n+2,limits.length-2)],ease(f,.8,1))+(h?32:0)}
    <g opacity={(h?ease(p,.69,.705):ease(p,.25,.26)-ease(p,.68,.69))*(1-ease(p,.946,.98))}><ChefKnife transform="translate({x} {82+68*down}) rotate(-104) scale(.56) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}{@render slices()}
{:else if step===2}
  <!-- Keep the deseeding scene's clip IDs stable when the loop rewinds. -->
  <g display={p<.45?undefined:'none'}><ChilliPrawnLinguinePrep step={5} progress={part(p,0,.45)}/></g>
  {#if p>=.45}{@render strips()}{/if}
{:else if step===3}{@render coriander()}{/if}
