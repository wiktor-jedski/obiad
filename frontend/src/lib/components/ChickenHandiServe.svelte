<svelte:options namespace="svg" />
<script module lang="ts">
  const scoops=[[2,3,7],[5,9,10]];
  export function scoopOf(i:number){return scoops[0].includes(i)?0:scoops[1].includes(i)?1:2}
</script>
<script lang="ts">
  import type { Snippet } from 'svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { crock } from './FrenchOnionSoupFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { meat, chicken, gravy, gravyColor, naan } from './ChickenHandiFood.svelte';
  let {progress:p,pan}:{progress:number;pan:Snippet<[number]>}=$props();
  const dest=[[[7,-4],[26,1],[9,5]],[[-24,-2],[-7,-6],[-15,5]]];
  const centers=[[29,-9],[-38,5]];
  const aside=$derived(ease(p,.31,.445));
  const present=$derived(ease(p,.855,.99));
  const panSize=$derived(mix(1,.58,aside));
  const panLeft=$derived(mix(146,74,aside)-205*present);
  const panTop=$derived(mix(120,103,aside));
  const bx=$derived(mix(414,214,aside)-101*present);
  const by=$derived(129-9*present);
  const bs=$derived(.90+.45*present);
  const clock=$derived(2*part(p,.445,.855));
  const k=$derived(Math.min(1,Math.floor(clock)));
  const f=$derived(clock-k);
  const gather=$derived(ease(f,.18,.29));
  const carry=$derived(ease(f,.29,.59));
  const back=$derived(ease(f,.84,1));
  const tip=$derived(42*(ease(f,.59,.70)-ease(f,.80,.85)));
  const lx=$derived(mix(mix(panLeft+centers[k][0]*panSize+10.7,bx+(k?-13:12)*bs,carry),k?306:panLeft+centers[1][0]*panSize+10.7,back));
  const ly=$derived(mix(mix(panTop+centers[k][1]*panSize-21*(1-ease(f,.015,.18)),by-27,carry)-32*Math.sin(Math.PI*carry),k?27:panTop+centers[1][1]*panSize-21,back)-20*Math.sin(Math.PI*back));
  const servings=$derived(ease(clock,.665,.80)+ease(clock,1.665,1.80));
  const sauce=gravyColor(1,1,1);
</script>

{#snippet garnishedPiece(i:number)}
  {@render chicken(1,.70,1)}
  <path d="M-6 -4l3 -1.7 1.3 .8 -1.3 1.6 -2.2 .3Z M3 -.6l2 -1.4 1.2 .9 -1 1.5Z" fill="#838851" stroke="#62603d" stroke-width=".45"/>
  <path d="m1 -4.7 1.4 .3 M-4 .2l2 .7" stroke="#935832" stroke-width=".9"/>
{/snippet}

{#if present<1}<g transform="translate({panLeft} {panTop}) scale({panSize}) translate(-146 -120)">{@render pan(k+Number(f>.18))}</g>{/if}
<g transform="translate({bx} {by}) scale({bs})">
  <g transform="translate(0 26) scale(1.05 .83)">{@render plate()}</g>
  {@render crock(0)}
  {#if servings>0}
    <g transform="translate({7*(1-Math.min(1,servings))} 0) scale(.526 .61)">{@render gravy(.68*Math.min(1,servings)+.32*Math.max(0,servings-1),1,1,1,.16)}</g>
  {/if}
  {#each scoops as group,n (group)}
    {#each group as index,j (index)}
      {#if clock>=n+.797+j*.013}<g transform="translate({dest[n][j][0]} {dest[n][j][1]}) rotate({meat[index][3]}) scale({meat[index][2]*.86})">{@render garnishedPiece(index)}</g>{/if}
    {/each}
  {/each}
  {#if servings>0}<g opacity={Math.min(1,servings)}>{@render steam(-11,-15,p)}{@render steam(19,-13,p+.23)}</g>{/if}
</g>

{#if p>=.445 && clock<2}
  {@const fill=gather*(1-part(f,.64,.785))}
  {@const flow=ease(f,.63,.675)-ease(f,.755,.80)}
  {#if flow>0}<path d="M{lx} {ly}Q{lx+4} {ly+12} {lx} {mix(ly,by,ease(f,.63,.675))}" stroke={sauce} stroke-width={5.5*flow} fill="none"/>{/if}
  <g transform="translate({lx} {ly}) rotate({tip}) scale(.83) translate(-2 1)" opacity={ease(clock,0,.045)*(1-ease(clock,1.93,2))}><KitchenLadle full={fill} liquid={sauce}/></g>
  {#each scoops[k] as index,j (index)}
    {#if f>.18 && f<.797+j*.013}
      {@const m=meat[index]}
      {@const drop=part(f,.64+j*.018,.797+j*.013)}
      {@const rad=tip*Math.PI/180}
      {@const dx=(-13+(j-1)*7)*.83}
      {@const dy=-2.3-(j===1?2:0)}
      {@const x=mix(mix(panLeft+m[0]*panSize,lx+dx*Math.cos(rad)-dy*Math.sin(rad),gather),bx+dest[k][j][0]*bs,drop)}
      {@const y=mix(mix(panTop+m[1]*panSize,ly+dx*Math.sin(rad)+dy*Math.cos(rad),gather),by+dest[k][j][1]*bs,drop*drop)}
      <g transform="translate({x} {y}) rotate({m[3]+tip*(1-drop)}) scale({m[2]*mix(mix(panSize,.58,gather),.86*bs,drop)})">{@render garnishedPiece(index)}</g>
    {/if}
  {/each}
{/if}
{#if present>0}<g transform="translate({mix(398,247,present)} {mix(147,139,present)})">
  <g transform="scale(.99 .98)">{@render plate()}</g>
  <g transform="translate(-4 2) rotate(3) scale(.93 .78)">{@render naan()}</g>
  <g transform="translate(3 -6) rotate(-8) scale(.89 .82)">{@render naan()}</g>
</g>{/if}
