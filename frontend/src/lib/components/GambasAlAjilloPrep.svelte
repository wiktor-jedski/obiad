<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { meat, shell } from './PrawnFennelBisqueFood.svelte';
  import { stick } from './LambAndLemonSouvlakiFood.svelte';
  import { crystals } from './IrishStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  // The last prawn is prepared in close-up; the other eleven are on the platter.
  const batch=[[-55,-9,12],[-28,-13,170],[0,-14,-8],[28,-13,162],[52,-8,8],[-59,2,170],[-31,0,15],[-3,0,177],[25,0,-12],[53,3,155],[-29,11,166],[9,11,5]];
  const saltTargets=batch.map(([x,y,a])=>{
    const r=a*Math.PI/180;
    return [155+1.49*x-4*Math.cos(r)+4*Math.sin(r),122+1.49*y+6-4*Math.sin(r)-4*Math.cos(r)];
  });
  const branches=[[-16,-16,-24,-6],[18,-13,21,6]];
  const hero={x:156,y:123,s:1.75};
</script>

{#snippet platter(x:number,y:number,s:number,count:number)}
  <g transform="translate({x} {y}) scale({s})">
    <g transform="scale(1 1.32)">{@render plate()}</g>
    {#each batch.slice(0,count) as [dx,dy,a] (dx)}<g transform="translate({dx} {dy}) rotate({a}) scale(.44 .38)">{@render meat(0,true)}</g>{/each}
  </g>
{/snippet}

{#snippet peel()}
  {@const grip=ease(p,.08,.28)}
  {@const up=ease(p,.29,.57)}
  {@const toBowl=ease(p,.48,.78)}
  {@const exit=ease(p,.80,.97)}
  {@const x=hero.x+105*toBowl}
  {@const y=hero.y-49*up-26*Math.sin(Math.PI*toBowl)-9*toBowl}
  {@const s=mix(hero.s,.55,toBowl)}
  {@const a=-13*up+24*toBowl}
  {@const rad=a*Math.PI/180}
  {@const jawX=x+s*(-22*Math.cos(rad)+7*Math.sin(rad))}
  {@const jawY=y+s*(-22*Math.sin(rad)-7*Math.cos(rad))}
  {@render board()}
  {@render platter(77,51,.72,11)}
  <g transform="translate(247 62) scale(.71 .63)">{@render bowl()}</g>
  <g transform="translate({hero.x} {hero.y}) scale({hero.s})">{@render meat(0,true)}
    <path d="M-24 -6 Q-16 -16 -3 -13 Q18 -13 21 6" fill="none" stroke="#615b4c" stroke-width="1.3"/>
  </g>
  <g transform="translate({x} {y}) rotate({a}) scale({s})">{@render shell(0,false)}</g>
  {#if p<.97}<g transform="translate({jawX+9*(1-grip)+20*exit} {jawY-24*(1-grip)-25*exit}) rotate(16) scale(.69)" opacity={1-exit}>{@render tongs(1-grip+exit)}</g>{/if}
{/snippet}

{#snippet vein()}
  {@const insert=ease(p,.04,.24)}
  {@const unthread=ease(p,.26,.60)}
  {@const detach=ease(p,.60,.69)}
  {@const discard=ease(p,.69,.83)}
  {@const drop=ease(p,.83,.94)}
  {@const retire=ease(p,.85,.98)}
  {@const x=-3+4*unthread+53*discard}
  {@const y=-13-24*unthread-9*Math.sin(Math.PI*discard)-11*discard}
  {@render board()}
  {@render platter(77,51,.72,11)}
  <g transform="translate(247 62) scale(.71 .63)">{@render bowl()}</g>
  <g transform="translate(261 65) rotate(11) scale(.55)">{@render shell(0,false)}</g>
  <g transform="translate({hero.x} {hero.y}) scale({hero.s})">
    {@render meat(0,true)}
    <g fill="none" stroke="#51473f" stroke-width="1.5">
      {#each branches as [cx,cy,ex,ey],i (ex)}
        {@const q=unthread}
        {@const splitX=(1-q)**2*-3+2*q*(1-q)*cx+q*q*ex}
        {@const splitY=(1-q)**2*-13+2*q*(1-q)*cy+q*q*ey}
        {@const looseX=mix(splitX,x+(i?4:-5),detach)}
        {@const looseY=mix(splitY,y+(i?17:11),detach)}
        {#if q<1}<path d="M{splitX} {splitY} Q{mix(cx,ex,q)} {mix(cy,ey,q)} {ex} {ey}"/>{/if}
        {#if q>0}<g transform="translate(54 -34) scale({1-.72*drop} {1-.78*drop}) translate(-54 34)">
          <path d="M{x} {y+10*drop} Q{(x+looseX)/2+(i?4:-3)*q} {(y+looseY)/2+7*q} {looseX} {looseY}"/>
        </g>{/if}
      {/each}
    </g>
    {#if retire<1}
      <g transform="translate({x+18*(1-insert)+4*retire} {y-16*(1-insert)-3*retire}) rotate(-26) scale(.22 .33) translate(79 0)" opacity={1-retire}>{@render stick()}</g>
    {/if}
  </g>
{/snippet}

{#if step===1}{@render peel()}
{:else if step===2}{@render vein()}
{:else if step===3}
  {@render platter(155,122,1.49,12)}
  <g class="seasoning">{@render crystals(part(p,.03,.95),151,82,122,80,false,saltTargets)}</g>
{/if}

<style>
  .seasoning > :global(path) { stroke: #8c8069; stroke-width: 1.15; paint-order: stroke; }
</style>
