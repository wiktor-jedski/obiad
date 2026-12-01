<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { sauce } from './ChiliConCarneFood.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { groups, panCenter, tortillaCenter, ingredient, portions, filling, fillingBase, rolled, tortilla } from './ChickenTortillaFood.svelte';

  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const frame=$derived(step===8?ease(p,.005,.14):1);
  const ps=$derived(mix(1,.51,frame));
  const py=$derived(mix(120,39,frame));
  const px=$derived(mix(146,148,frame));
  const clock=$derived(4*part(p,.145,.975));
  const taken=$derived(groups.reduce((sum,g)=>sum+ease(clock-g,.06,.24),0));
  const away=$derived(step===8?ease(p,.942,1):1);
</script>

<g transform="translate(0 {172*(1-frame)})">
  <g transform="translate(-25 -51) scale(1.17 1.44)">{@render board()}</g>
  {#each groups as g (g)}
    {@const at=tortillaCenter(g)}
    {@const turn=step===9?ease(p,.015+g*.235,.255+g*.235):0}
    {@const edge=mix(31,-31,turn)}
    <g transform="translate({at[0]} {at[1]})">
      {#if turn<1}
        <clipPath id="{id}-unrolled-{g}"><rect x="-61" y="-32" width="124" height={edge+32} /></clipPath>
        <g clip-path="url(#{id}-unrolled-{g})">
          {@render tortilla(g)}
          {#if step===9}<g transform="translate(0 6)">{@render filling(g,id)}</g>{/if}
        </g>
      {/if}
      {#if turn>0}
        {@const curl=ease(turn,0,.37)}
        <g transform="translate(0 {edge+7*curl}) scale({Math.sqrt(curl)} {curl})">{@render rolled(g,ease(turn,.27,.54))}</g>
      {/if}
    </g>
  {/each}
</g>

{#if step===8}
  <g transform="translate({px-270*away} {py-27*away}) scale({ps}) translate(-146 -120)">
    <g opacity={1-frame}>{@render burner(146,169,.64)}</g><Skillet />
    {@render oil(.9*(1-taken/4),1,p)}{@render sauce(1-taken/4,1)}
  </g>
  {#each portions as portion,g (portion)}
    {@const q=part(clock-g)}
    {@const gather=ease(q,.04,.24)}
    {@const fly=ease(q,.24,.64)}
    {@const unload=ease(q,.64,.82)}
    {@const back=ease(q,.82,1)}
    {@const c=panCenter(g)}
    {@const startX=px+(c[0]-146)*ps}
    {@const startY=py+(c[1]-120)*ps}
    {@const dst=tortillaCenter(g)}
    {@const sx=mix(startX,dst[0],fly)}
    {@const sy=mix(startY,dst[1]+6,fly)-19*Math.sin(Math.PI*fly)}
    {#if q>0 && q<1}
      {@const next=panCenter(Math.min(3,g+1))}
      {@const x=mix(sx,px+(next[0]-146)*ps,back)}
      {@const y=mix(sy,py+(next[1]-120)*ps,back)-20*Math.sin(Math.PI*back)-17*(1-ease(q,0,.07))}
      <g transform="translate({x} {y+1}) rotate({-27*unload*(1-back)}) scale(.98)" opacity={ease(q,0,.065)*(g===3?1-back:1)}>{@render spoon()}</g>
    {/if}
    {#if gather>0}<g transform="translate({sx} {sy}) scale({(.39+.61*unload)*gather} {(.57+.43*unload)*gather})">{@render fillingBase()}</g>{/if}
    {#each portion as b (b.i)}
      {@const spread=mix(mix(ps,.34,gather),1,unload)}
      {@const f=mix(ps,mix(.37,.89,unload),gather)}
      <g transform="translate({sx+b.x*spread} {sy+b.y*mix(ps,mix(.32,.56,unload),gather)}) rotate({b.angle*mix(1,.7,gather)}) scale({f} {mix(ps,mix(.46,.71,unload),gather)})">{@render ingredient(b,id,1,1,1)}</g>
    {/each}
  {/each}
{/if}
