<svelte:options namespace="svg" />
<script module lang="ts">
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  // Coordinates from the centre of the saucepan, carried through poaching and plating.
  export const prawns = [
    [-55,-3,-20], [-29,-8,12], [0,-8,24], [32,-7,-13],
    [56,1,16], [-37,6,-18], [-10,6,9], [22,6,-20],
  ] as const;
  const portions = [[5], [2,6]];
  const landings = [[[191,147]], [[205,143],[214,152]]];
  const atScoop = (p: number, n: number) => part(2 * part(p, .16, .69), n, n + 1);
  export function scooped(p: number, i: number) {
    return portions.some((group, n) => group.includes(i) && atScoop(p,n) >= .24);
  }
  export const arrange = (p: number) => ease(p, 0, .155);
  export const closer = (p: number) => ease(p, .69, .80);
</script>
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { prawn } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { herbs } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let { progress:p, ink, sauce }: { progress:number; ink:string; sauce:string } = $props();
  const garnish = sites(9);
  const near = $derived(closer(p));
  const show = $derived(arrange(p));
  const sprinkle = $derived(part(p,.795,.975));
  const zoom = $derived(1 + .48*near);
</script>

{#if show > 0}
  <g transform="translate({225 + 145*(1-show) - 65*near} {145 - 17*near}) scale({zoom}) translate(-225 -145)">
    <g transform="translate(225 146) scale(1.23 1.17)">{@render plate()}</g>
    <g transform="translate(247 142)">{@render riceMound(28,11,1)}</g>
    {#each portions as group,n (group)}
      {@const f = atScoop(p,n)}
      {@const spread = ease(f,.65,.87)}
      {#if spread > 0}
        <g transform="translate({n ? 206 : 194} {n ? 149 : 147}) scale({Math.sqrt(spread)})">
          <path d="M-23 0Q-24 -6 -11 -8Q-4 -11 8 -8Q19 -9 24 -4Q32 0 25 6Q14 11 4 9Q-14 12 -23 5Z" fill={sauce} stroke="#aa5535" stroke-width=".9" />
          <path d="M-16 -4q5 -3 13 -2m14 13q6 -.3 9 -3" fill="none" stroke="#eea06a" stroke-width="1.3" />
          {#each [-13,4,15] as x,i (x)}<g transform="translate({x} {(i%2)*6-3}) scale(.37)">{@render chunk('tomato',i,1)}</g>{/each}
        </g>
      {/if}
    {/each}
    {#each portions as group,n (group)}
      {@const f = atScoop(p,n)}
      {@const dip = ease(f,0,.24)}
      {@const move = ease(f,.32,.6)}
      {@const tip = ease(f,.58,.74) - ease(f,.84,.99)}
      {@const leave = ease(f,.84,1)}
      {@const startX = 77 + .70 * prawns[group[0]][0]}
      {@const startY = 90 + .70 * prawns[group[0]][1]}
      {@const targetX = n ? 203 : 191}
      {@const x = mix(startX, targetX, move) - 10*leave}
      {@const y = mix(startY-26*(1-dip),119,move) - 31*Math.sin(Math.PI*move) - 28*leave}
      {#if f > 0 && f < 1}
        {@const head = ease(f,.62,.666)}
        {@const tail = ease(f,.79,.84)}
        {#if head > tail}<path d="M{x+9} {y+5}Q{targetX+10} 135 {targetX+3} 148" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={sauce} stroke-width="6.4" />{/if}
        <g transform="translate({x} {y}) rotate({36*tip}) scale(.99) translate(11 1)" opacity={ease(f,0,.08)-leave}><KitchenLadle full={ease(f,.18,.27)-ease(f,.64,.82)} liquid={sauce}/></g>
      {/if}
      {#each group as index,j (index)}
        {#if f >= .24}
          {@const pick = ease(f,.24,.315)}
          {@const fall = part(f,.66+j*.035,.80+j*.035)}
          {@const end = landings[n][j]}
          {@const px = mix(mix(77+.70*prawns[index][0],x+4*j,pick),end[0],fall)}
          {@const py = mix(mix(90+.70*prawns[index][1],y-2+j,pick),end[1],fall*fall)}
          <g transform="translate({px} {py}) rotate({prawns[index][2] + 16*fall}) scale({mix(.49,.56,fall)} {mix(.39,.46,fall)})">{@render prawn(ink)}</g>
        {/if}
      {/each}
    {/each}
    {#if sprinkle > 0}
      {@const enter = ease(sprinkle,0,.12)}
      <g transform="translate(0 {-13*(1-enter)})" opacity={enter}>
        {#if sprinkle < 1}<g transform={tipPose(sprinkle,208,110,21,71)}>{@render bowl()}</g>{/if}
        {#each garnish as leaf (leaf.i)}
          <g transform="{feedPose(sprinkle,208,110,21,leaf.x,leaf.y,leaf.i/(garnish.length-1),204+24*leaf.x,148+7*leaf.y)} scale(.5)">{@render herbs(leaf.i)}</g>
        {/each}
      </g>
    {/if}
  </g>
{/if}
