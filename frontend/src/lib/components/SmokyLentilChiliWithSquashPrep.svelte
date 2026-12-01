<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import Leek from './FlemishHutsepotLeek.svelte';
  import { board, part, mix, ease, onionDie } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const id=$props.id();
  const roots=[94,120,146], edges=[-2,24,49,74,99,122,143], ends=edges.slice(1);
  const onionX=[119,132,146,159,173,184];
  const camera=$derived(320*ease(p,.266,.326)+320*ease(p,.568,.625));
  const overview=$derived(ease(p,.925,.99));
</script>

{#snippet carrots(t:number)}
  {@const time=5*part(t,.045,.95)}
  {@const k=Math.min(4,Math.floor(time))}
  {@const f=time-k}
  {@render board()}
  <defs><g id="{id}-root">{@render carrot()}</g></defs>
  {#each roots as y,r (y)}
    <g transform="translate(94 {y}) scale(.94 .78)">
      {#each ends as end,i (end)}
        {@const hit=.12+.58*(y-78+8)/83}
        {@const n=Math.min(i,4)}
        {@const spread=ease(time,n+hit,n+hit+.23)}
        {@const center=(end+edges[i])/2}
        <clipPath id="{id}-cell-{r}-{i}"><rect x={edges[i]} y="-17" width={end-edges[i]} height="34"/></clipPath>
        <g transform="translate({(i-2.5)*7.5*spread} {(r-1)*3*spread}) rotate({(i%2?7:-7)*spread} {center} 0)">
          <use href="#{id}-root" clip-path="url(#{id}-cell-{r}-{i})"/>
          {#if spread>0 && i!==5}
            {@const thick=Math.min(13,end*.106+1)}
            <ellipse cx={end-.8} rx={2.6*spread} ry={thick} fill="#ec9342" stroke="#b76a36" stroke-width="1"/>
            <ellipse cx={end-.5} rx={1.2*spread} ry={thick*.50} fill="#dc7f37" stroke="none"/>
          {/if}
        </g>
      {/each}
    </g>
  {/each}
  {#if t<.995}<g opacity={1-ease(t,.95,.995)}><ChefKnife transform="translate({94+.94*mix(edges[k+1],edges[Math.min(k+2,5)],ease(f,.81,1))} {78+83*(part(f,.12,.70)-ease(f,.76,.89))}) rotate(-104) scale(.54) translate(48 22)"/></g>{/if}
{/snippet}

<!-- Keep the carrots on their own working board, with the two completed boards above it. -->
<!-- Keep the shared onion scene mounted so its clip-path ID survives a loop. -->
<g transform="translate({-camera} 0)" display={p < .30 ? undefined : 'none'}>
  <OnionPrep action="dice" progress={part(p,.012,.27)}/>
</g>
{#if p>=.30 && (camera<310 || overview>0)}
  <g transform={overview>0?`translate(80 ${mix(-32,62,overview)}) scale(.57) translate(-160 -125)`:`translate(${-camera} 0)`}>
    {@render board()}
    <g transform="translate(144 133) scale({1+.26*overview}) translate(-144 -133)">
      {#each onionX as x (x)}{#each [0,1,2,3,4,5] as b (b)}<g transform="translate({x-15+(b%2)*3} {123+Math.floor(b/2)*8+(b%2?7:-2)}) rotate({b%2?21:-14})">{@render onionDie()}</g>{/each}{/each}
    </g>
  </g>
{/if}
{#if (camera>20 && camera<625) || overview>0}
  <g transform={overview>0?`translate(240 ${mix(-32,62,overview)}) scale(.57) translate(-160 -125)`:`translate(${320-camera} 0)`}><Leek step={10} progress={part(p,.32,.567)}/></g>
{/if}
{#if camera>340}
  <g transform="translate({800-camera} {mix(125,149,overview)}) scale({mix(1,.82,overview)}) translate(-160 -125)">{@render carrots(part(p,.624,.923))}</g>
{/if}
