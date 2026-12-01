<svelte:options namespace="svg" />
<script lang="ts">
  import { tongs } from './KatsuCoating.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { legs, spread, leg } from './VenetianDuckRaguFood.svelte';
  let {progress:t,fromPan,cx,cy,size,px,py,plateSize,braise=0}:{progress:number;fromPan:boolean;cx:number;cy:number;size:number;px:number;py:number;plateSize:number;braise?:number}=$props();
  let clock=$derived(4*part(t,.015,.97));
  let active=$derived(Math.min(3,Math.floor(clock)));
  function pose(i:number,f:number){
    const go=ease(f,.21,.76),k=fromPan?go:1-go;
    return {x:mix(cx+legs[i][0]*size,px+spread[i][0]*plateSize,k),y:mix(cy+legs[i][1]*size,py+spread[i][1]*plateSize,k)-32*Math.sin(go*Math.PI),a:mix(legs[i][2],spread[i][2],k),s:mix(.87*size,plateSize,k)};
  }
  let pos=$derived(pose(active,clock-active));
  let next=$derived(pose(Math.min(3,active+1),0));
</script>

{#each legs as site,i (site)}
  {@const at=pose(i,clock-i)}
  <g transform="translate({at.x} {at.y}) rotate({at.a}) scale({at.s} {at.s*.82})">{@render leg(1,braise,1)}</g>
{/each}
{#if t>0 && t<1}
  {@const f=clock-active}
  {@const reset=ease(f,.81,1)}
  {@const contact=ease(f,.02,.20)-ease(f,.77,.94)}
  <g transform="translate({mix(pos.x,next.x,reset)} {mix(pos.y,next.y,reset)-22*(1-contact)}) rotate(-8) scale(.71)" opacity={ease(t,0,.03)-ease(t,.97,1)}>{@render tongs(1-contact)}</g>
{/if}
