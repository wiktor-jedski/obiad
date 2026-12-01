<svelte:options namespace="svg" />
<script module lang="ts">
  const pores=[[-29,3,2],[-21,-4,3.5],[-10,7,2.7],[-2,-7,4.2],[11,4,3.6],[23,-5,2.5],[30,-1,1.8]];
  export { toast };
</script>
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const positions=[111,205];
  const cut=$derived(ease(p,.08,.23));
  const time=$derived(2*part(p,.29,.95));
</script>

{#snippet toastedSlice()}
  <path d="M-42 2Q-43 -11 -19 -16Q12 -23 34 -13Q45 -10 42 1L41 6Q33 17 2 20Q-29 23 -41 12Z" fill="#b57837" stroke="#805733" stroke-width="1.8"/>
  <path d="M-41 -1Q-40 -12 -16 -16Q14 -21 34 -12Q48 -6 37 3Q27 14 2 16Q-24 20 -38 11Q-44 7 -41 -1Z" fill="#edc388" stroke="#b87736" stroke-width="3.3"/>
  <path d="M-34 7q4 5 13 4m15 -21q7 -4 13 -2m8 18q6 1 11 -3" fill="none" stroke="#ce9655" stroke-width="2.2"/>
  {#each pores as hole (hole)}<ellipse cx={hole[0]} cy={hole[1]} rx={hole[2]} ry={hole[2]*.59} fill="#b98547" stroke="none"/>{/each}
{/snippet}

{#snippet toast(oil:number)}
  {@render toastedSlice()}
  <path d="M-23 -3q8 -3 13 -1m9 6q8 -3 16 -1" stroke="#f6dd99" fill="none" opacity=".55" stroke-width="2"/>
  {#if oil>0}<path d="M-26 3l8 -7 8 8 8 -8 8 7 9 -7 8 5" fill="none" stroke="#b39535" stroke-width="3.5" opacity=".68" pathLength="1" stroke-dasharray="{oil} 2"/><path d="M-26 2l8 -7 8 8 8 -8 8 7 9 -7 8 5" fill="none" stroke="#f5d365" stroke-width="1.7" pathLength="1" stroke-dasharray="{oil} 2"/>{/if}
{/snippet}

{#if step===23}
  {@render board()}
  <g transform="translate(161 142) scale(1.35 .94)">{@render plate()}</g>
  {#each positions as x,i (x)}
    {@const rub=ease(time,i+.32,i+.76)}
    <g transform="translate({x} 135) scale(.93)">{@render toastedSlice()}
      <path d="M-23 -3q8 -3 13 -1m9 6q8 -3 16 -1" stroke="#f6dd99" fill="none" opacity={.55*rub} stroke-width="2"/>
    </g>
  {/each}
  {#each [0,1] as h (h)}
    {@const apart=ease(p,.206,.28)}
    {@const here=Math.min(1,Math.floor(time))}
    {@const f=time-here}
    {@const travel=ease(f,.04,.30)-ease(f,.81,.98)}
    {@const stroke=part(f,.3,.80)}
    {@const slide=Math.sin(stroke*Math.PI*4)}
    {@const x=h?mix(151+8*apart,positions[here]+18*slide,travel):151-9*apart}
    {@const y=h?mix(94,128+3*slide,travel)-13*Math.sin(Math.PI*travel):94}
    <clipPath id="{id}-clove{h}"><rect x={h?0:-26} y="-32" width="26" height="59"/></clipPath>
    <g transform="translate({x} {y}) rotate({h?-31*travel:0}) scale(.70)">
      <g clip-path="url(#{id}-clove{h})">{@render whole('garlic')}</g>
      {#if apart>0}<path d="M0 -26Q{(h?1:-1)*10*apart} -12 {(h?1:-1)*7*apart} 4Q{(h?1:-1)*4*apart} 14 0 15Z" fill="#f2dcab" stroke="#bba576" stroke-width="1.2"/>{/if}
    </g>
  {/each}
  {#if p<.29}<g opacity={1-ease(p,.23,.29)}><ChefKnife transform="translate(151 {67+40*cut-14*ease(p,.23,.29)}) rotate(-105) scale(.54) translate(48 22)"/></g>{/if}
{:else if step===24}
  <g transform="translate(161 143) scale(1.38 1.18)">{@render plate()}</g>
  {#each positions as x,i (x)}
    {@const f=part(p,.02+i*.47,.49+i*.47)}
    {@const run=part(f,.24,.71)}
    <g transform="translate({x} 135) scale(.93)">{@render toast(run)}</g>
    {#if f>0 && f<1}
      {@const vx=mix(-26,23,run)}
      {@const section=Math.min(5,Math.floor(6*run))}
      {@const heights=[3,-4,4,-4,3,-4,1]}
      {@const yy=mix(heights[section],heights[section+1],6*run-section)}
      <g transform="translate({x+.93*vx} {135+.93*yy}) scale(.87) translate(-159 -120)" opacity={ease(f,0,.07)-ease(f,.84,1)}>{@render oilBottle(f<.24?mix(0,.085,part(f,0,.24)):f<.71?mix(.085,.18,run):mix(.18,.30,part(f,.71,1)))}</g>
    {/if}
  {/each}
{/if}
