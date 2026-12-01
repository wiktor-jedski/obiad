<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { piece } from './ChickenBasquaiseFood.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  let {progress: p}: {progress: number} = $props();
  const id = $props.id();
  const cloves = [[199,101],[245,101],[199,141],[245,141]];
  const onionSlices = [0,1,2,3,4,5,6,7];
  const garlicSlices = [0,1,2,3,4];
  const split = $derived(ease(p,.115,.23));
  const turn = $derived(ease(p,.16,.23));
  const blade = $derived(ease(p,.015,.115)-ease(p,.12,.19));
</script>

{#snippet half()}
  <g transform="translate(-40 6) scale(1.08 .8)">{@render onionHalf()}</g>
{/snippet}
{#snippet clove()}
  <g transform="translate(-6 -.5) scale(1.78 .9) rotate(90)">{@render whole('garlic')}</g>
{/snippet}
{#snippet sliceFood(t:number, garlic:boolean, active:boolean, label:string)}
  {@const slices=garlic?garlicSlices:onionSlices}
  {@const cuts=slices.length-1}
  {@const time=part(t,.035,.94)*cuts}
  {@const index=Math.min(cuts-1,Math.floor(time))}
  {@const phase=time-index}
  {@const done=Math.min(cuts,Math.floor(time+.44))}
  {@const width=80/(cuts+1)}
  {@const edge=done===0?-45:-40+done*width}
  {#if done<cuts}
    <clipPath id="{id}-{label}"><rect x={edge} y="-50" width={50-edge} height="100"/></clipPath>
    <g clip-path="url(#{id}-{label})">{#if garlic}{@render clove()}{:else}{@render half()}{/if}</g>
  {/if}
  {#each slices as i (i)}
    {#if i<done || done===cuts}
      {@const release=ease(time,Math.min(i,cuts-1)+.56,Math.min(i,cuts-1)+.87)}
      {@const x=-40+(i+.5)*width+(i===cuts?3:-3-1.3*(cuts-i))*release}
      {@const size=.66+.34*Math.sin(Math.PI*(i+.5)/(cuts+1))}
      <g transform="translate({x} {4*release}) scale({size*(.25+.75*release)} {size})">
        {#if garlic}<g transform="rotate({-27+i%2*8}) scale(2.55 1.85)">{@render piece('garlic',i)}</g>
        {:else}<g transform="rotate({-53+i%3*5}) scale(1.36 1.45)">{@render onion(i,0,0)}</g>{/if}
      </g>
    {/if}
  {/each}
  {#if active}
    {@const down=ease(phase,.04,.56)-ease(phase,.65,.90)}
    {@const x=-40+(1+Math.min(cuts-1,index+ease(phase,.88,1)))*width}
    <g opacity={1-ease(t,.94,1)}>
      <ChefKnife transform="translate({x} {mix(garlic?-22:-33,garlic?16:9,down)}) rotate(-103) scale({garlic?1.12:.64}) translate(48 22)"/>
    </g>
  {/if}
{/snippet}

{@render board()}
{#each [0,1] as h (h)}
  {@const t = part(p,.23+.192*h,.422+.192*h)}
  {@const x = mix(122,h?124:108,split)}
  {@const y = mix(115,h?145:101,split)}
  <g transform="translate({x} {y})">
    {#if turn < 1}
      <clipPath id="{id}-half{h}"><rect x={h?0:-46} y="-50" width="46" height="100"/></clipPath>
      <g transform="rotate({(h?26:-26)*split}) scale(.88)" opacity={1-turn}>
        <g clip-path="url(#{id}-half{h})"><g transform="translate(-148 -115)">{@render peeledOnion()}</g></g>
        <path d="M0 -34 Q{(h?-16:16)*split} -18 {(h?-16:16)*split} 0 Q{(h?-14:14)*split} 20 0 31Z" fill="#fff1cd" stroke="#c5ac83" opacity={split}/>
      </g>
    {/if}
    {#if turn > 0}<g opacity={turn} transform="scale(.86)">
      {@render sliceFood(t,false,p>=.23+.192*h && t<1,`onion${h}`)}
    </g>{/if}
  </g>
{/each}
{#if p<.21}<g opacity={1-ease(p,.15,.21)}><ChefKnife transform="translate(122 {78+65*blade}) rotate(-123) scale(.63) translate(48 22)"/></g>{/if}
{#each cloves as xy,i (xy)}
  {@const t = part(p,.624+i*.088,.712+i*.088)}
  <g transform="translate({xy[0]} {xy[1]}) scale(.45)">
    {@render sliceFood(t,true,p>=.624+i*.088 && t<1,`garlic${i}`)}
  </g>
{/each}
