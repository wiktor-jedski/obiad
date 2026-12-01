<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Pan from './MoussakaPan.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { microwave, door } from './KoshariMicrowave.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { aubergine, cuts, disc, marks } from './MoussakaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ox=160,oy=97,scale=1.37;
</script>

{#if step===5}
  {@const t=marks.length*part(p,.035,.92)}
  {@const n=Math.min(marks.length-1,Math.floor(t))}
  {@const f=t-n}
  {@const dip=ease(f,.10,.46)-ease(f,.55,.78)}
  {@const move=ease(f,.74,1)}
  {@const next=marks[Math.min(n+1,marks.length-1)]}
  <g transform="translate(13 -9) scale(.43)"><Pan step={4} progress={.24+.37*p}/></g>
  {@render board()}
  <g transform="translate(158 128) scale(1.82)">{@render aubergine(0,n+ease(f,.40,.48))}</g>
  <g transform="translate({158+1.82*mix(marks[n][0],next[0],move)+6*(1-dip)} {128+1.82*mix(marks[n][1],next[1],move)-27*(1-dip)-18*ease(p,.92,1)}) scale(1.05)" opacity={1-ease(p,.92,1)}>{@render fork()}</g>
{:else if step===6}
  {@const inside=ease(p,.025,.235)-ease(p,.795,.975)}
  {@const shut=ease(p,.245,.35)-ease(p,.67,.77)}
  {@const on=ease(p,.34,.38)-ease(p,.65,.69)}
  {@const soft=ease(p,.38,.69)}
  {@const x=mix(76,197,ease(inside,0,.62))}
  {@const y=mix(166,121,ease(inside,.48,1))}
  {@const size=mix(.81,.52,inside)}
  {@render microwave(on)}
  {#if shut===0}{@render door(0)}{/if}
  <g transform="translate({x} {y}) scale({size})">
    {@render plate()}
    <g transform="translate(0 {-12+3*soft}) scale(1.34 .93)">{@render aubergine(soft,6)}</g>
  </g>
  {#if shut>0}{@render door(shut)}{/if}
  {#if on>0}
    <g opacity={on}><rect x="265" y="64" width="30" height="13" fill="#425b57" stroke="none"/><text x="280" y="74" fill="#d5ecae" font-size="9" font-family="monospace" font-weight="bold" text-anchor="middle" stroke="none">HIGH</text></g>
  {/if}
  {#if p>.31}<g opacity={ease(p,.31,.38)-ease(p,.72,.84)}>{@render clock(75,77,'3–5 min',part(p,.36,.66))}</g>{/if}
  {#if p>.71}<g transform="translate({x} {y-24})">{@render steam(p,.65*ease(p,.71,.83))}</g>{/if}
{:else if step===12}
  {@const t=cuts.length*part(p,.045,.953)}
  {@const n=Math.min(cuts.length-1,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.5)}
  {@const right=done?cuts[done-1].edge:58}
  {@const edge=cuts[n]}
  {@const next=cuts[Math.min(n+1,cuts.length-1)]}
  {@const gap=ease(f,.78,1)}
  {@const bottom=oy+scale*(3+.77*(edge.y+edge.r))}
  {@const down=ease(f,.04,.5)-ease(f,.56,.78)}
  {@render board()}
  <defs>
    <g id="{id}-whole">{@render aubergine(1,6)}</g>
    <clipPath id="{id}-rest"><rect x="-56" y="-24" width={right+56} height="50"/></clipPath>
    {#each cuts as c,i (c.edge)}<clipPath id="{id}-slice{i}"><rect x={c.edge} y="-24" width={(i?cuts[i-1].edge:58)-c.edge} height="50"/></clipPath>{/each}
  </defs>
  <g transform="translate({ox} {oy}) scale({scale})">
    {#if done<cuts.length}<use href="#{id}-whole" clip-path="url(#{id}-rest)"/>
      {#if done>0}<ellipse cx={right} cy={3+.77*cuts[done-1].y} rx="2.5" ry={.77*cuts[done-1].r} fill="#decea0" stroke="#746251" stroke-width="1"/>{/if}
    {:else}
      {@const aside=ease(f,.5,.94)}
      <g transform="translate({-18*aside} {3*aside}) rotate({-11*aside} -47 -4)"><use href="#{id}-whole" clip-path="url(#{id}-rest)"/><ellipse cx={right} cy="-.9" rx="1.7" ry="4.6" fill="#e2d3a2" stroke="#746251" stroke-width="1"/></g>
    {/if}
  </g>
  {#each cuts as c,i (c.edge)}
    {#if i<done}
      {@const roll=ease(t-i,.5,1)}
      {@const mid=(c.edge+(i?cuts[i-1].edge:56))/2}
      {@const cy=3+c.y*.77}
      {@const x=mix(ox+scale*mid,c.bx,roll)}
      {@const y=mix(oy+scale*cy,c.by,roll)}
      <g transform="translate({x} {y})">
        {#if roll<1}<g transform="scale({scale}) translate({-mid} {-cy})" opacity={1-roll}><use href="#{id}-whole" clip-path="url(#{id}-slice{i})"/></g>{/if}
        <g transform="scale({c.r/18*mix(.18,1.08,roll)} {c.r/18*mix(1.48,.9,roll)})" opacity={Math.min(1,.34+3*roll)}>{@render disc(i)}</g>
      </g>
    {/if}
  {/each}
  {#if p<1}<g opacity={1-ease(p,.952,1)}><ChefKnife transform="translate({ox+scale*mix(edge.edge,next.edge,gap)} {mix(71,bottom,down)-3*ease(p,.953,1)}) rotate(-103) scale(.48) translate(48 22)"/></g>{/if}
{/if}
