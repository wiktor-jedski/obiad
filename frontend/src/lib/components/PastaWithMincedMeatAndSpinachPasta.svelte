<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { ease, part, sieve } from './ZucchiniKitchen.svelte';
  import { tubes, penne, feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let { step, progress:p }: { step:number; progress:number }=$props();
  const id=$props.id();
</script>

{#snippet cook()}
  {@const t=part(p,0,.57)}
  {@const soften=ease(p,.31,.89)}
  <g transform="translate(161 119) scale(1.19 1.05) translate(-160 -112)">
    {@render burner(160,168,.89)}<SoupVessel fill="#92bdc1" />
  </g>
  {#if t<1}<g transform={tipPose(t,135,62,47,67)}>{@render plate()}</g>{/if}
  {#each tubes as s (s.i)}
    {@const r=s.i/(tubes.length-1)}
    {@const afloat=part(t,.45+.36*r,.62+.36*r)}
    {@const wave=Math.sin(p*15+s.i)*afloat}
    {@const destX=161+55*s.x+wave*1.6}
    {@const destY=118+9*s.y+wave*1.15}
    <g transform="{feedPose(t,135,62,47,s.x,s.y,r,destX,destY)} rotate({s.angle+wave*5}) scale(.70)" opacity={1-.23*afloat}>{@render penne(soften)}</g>
  {/each}
  <g transform="translate(161 119) scale(1.19 1.05)">{@render ripples(p,.96)}</g>
  <g transform="translate(182 94)">{@render steam(p,.82)}</g>
{/snippet}

{#snippet drain()}
  {@const t=part(p,.02,.95)}
  {@const water=ease(t,.21,.76)}
  {@const tilt=35*ease(t,.04,.24)}
  <ellipse cx="166" cy="169" rx="99" ry="19" fill="#b6c8c4" stroke="#7c9697" />
  <ellipse cx="166" cy="169" rx="87" ry="13" fill="#92abac" stroke="#839ea0" />
  <ellipse cx="172" cy="171" rx="11" ry="3.4" fill="#738583" stroke="#d5ddd1" />
  {#if t<1}
    <g transform="{tipPose(t,137,78,49,65)} translate(-160 -112)">
      <SoupVessel fill="#8a776a" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+122*water} y="95" width="124" height="34" fill="#a6c8c4" clip-path="url(#{id}-water)" stroke="none" />
    </g>
  {/if}
  {@render stream('M137 78 Q144 89 144 116',.181,.737,t,'#93c4d2',6.8)}
  {@render stream('M136 79 Q142 90 142 115',.181,.737,t,'#d7eff0',1.8)}
  {#each [-33,-17,0,15,28] as x,i (x)}
    {@render stream(`M${165+x} ${153-Math.abs(x)*.13} q1 7 ${x*.09} 14`,.25+i*.025,.925-i*.022,t,'#92c4c9',2.4)}
  {/each}
  <g transform="translate(165 116)">{@render sieve()}</g>
  {#each tubes as s (s.i)}
    {@const r=s.i/(tubes.length-1)}
    {@const landed=ease(t,.24+.36*r,.43+.36*r)}
    <g transform="{feedPose(t,137,78,49,s.x,s.y,r,165+45*s.x,113+8*s.y-4*(1-s.x*s.x))} rotate({s.angle+tilt*(1-landed)}) scale({.59+.20*landed})">{@render penne(1)}</g>
  {/each}
  <g transform="translate(164 95)">{@render steam(p,.50*water)}</g>
{/snippet}

{#if step===11}{@render cook()}{:else if step===12}{@render drain()}{/if}
