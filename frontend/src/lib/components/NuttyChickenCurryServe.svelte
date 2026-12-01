<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { rice } from './ChineseTomatoEggStirFryFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { chicken, greens, topping, red, chickenBite, leaf, sauce, slice, finishedColor } from './NuttyChickenCurryFood.svelte';
  let {progress:p}:{progress:number}=$props();
  const draw=$derived(ease(p,.02,.23));
  const tip=$derived(ease(p,.23,.47)-ease(p,.74,.85));
  const exit=$derived(ease(p,.78,.96));
  const lipX=$derived(mix(49,151,draw)+195*exit), lipY=$derived(mix(120,98,draw)-58*exit);
  const k=$derived(mix(1,.63,draw));
  const a=$derived(-25*tip*Math.PI/180);
  const platterX=$derived(mix(-135,132,draw)+28*exit), platterY=$derived(149-26*exit);
  const platterK=$derived(1.03+.42*exit);
  const drain=$derived(ease(p,.37,.752));
  const fill=$derived(ease(p,.41,.78));
  const bits=[
    ...chicken.map(s=>({...s,kind:'chicken'})),
    ...greens.map(s=>({...s,x:146+79*s.x,y:120+23*s.y,kind:'folded',k:.57})),
    ...topping.map(s=>({...s,x:146+75*s.x,y:117+22*s.y,kind:'leaf',k:.64})),
    ...red.map(s=>({...s,x:145+75*s.y,y:120-21*s.x,angle:s.angle*.50,kind:'red',k:.88}))
  ];
  function path(s:typeof bits[number]){
    const at=.30+.18*(s.x-68)/158+.012*(s.i%4);
    const slide=ease(p,at,at+.135), fall=part(p,at+.135,at+.28);
    const x=(s.x-49)*(1-slide)*k, y=(s.y-120)*(1-slide)*k;
    return {x:mix(lipX+x*Math.cos(a)-y*Math.sin(a),platterX+(21+(s.x-146)*.49)*platterK,fall),
      y:mix(lipY+y*Math.cos(a)+x*Math.sin(a),platterY+((s.y-120)*.47-.6)*platterK,fall*fall),
      angle:s.angle-25*tip*(1-fall)+15*Math.sin(Math.PI*fall),k:s.k*mix(k,.69*platterK,fall)};
  }
</script>

<g transform="translate({platterX} {platterY}) scale({platterK})">
  {@render plate()}<g transform="translate(-37 -5) scale(.71 .74)">{@render rice()}</g>
  {#if fill>0}<g transform="translate(21 0) scale(.55 .52)">{@render sauce(fill,1,1)}</g>{/if}
</g>
{#if exit<1}
  <g transform="translate({49-172*draw} {120+47*draw}) scale({k}) translate(-49 -120)" opacity={1-draw}>{@render burner(146,169,.39*(1-draw))}</g>
  <g transform="translate({lipX} {lipY}) rotate({-25*tip}) scale({k}) translate(-49 -120)">
    <Skillet/>
    {#if drain<1}<g transform="translate({146-89*(1-Math.sqrt(1-drain))} 120)">{@render sauce(1-drain,1,1)}</g>{/if}
  </g>
{/if}
{#if p>.36 && p<.79}
  {@const reach=part(p,.364,.416)}
  {@const stop=part(p,.741,.789)}
  {@const x=platterX+21*platterK}
  {@const y=platterY}
  <path d="M{mix(lipX,x,stop)} {mix(lipY,y,stop*stop)} Q{mix(lipX,x,(stop+reach)/2)} {mix(lipY,y,stop*reach)} {mix(lipX,x,reach)} {mix(lipY,y,reach*reach)}" fill="none" stroke={finishedColor} stroke-width={7*(ease(p,.36,.404)-ease(p,.745,.79))}/>
{/if}
{#each bits as s (`${s.kind}-${s.i}`)}
  {@const pos=path(s)}
  <g transform="translate({pos.x} {pos.y}) rotate({pos.angle}) scale({pos.k})" opacity={s.kind==='folded'?.73:1}>
    {#if s.kind==='chicken'}{@render chickenBite(1,1)}<path d="m-6 -3 3 -2 2 1 -2 2Z" fill="#8b593b" stroke="none" opacity=".4"/>
    {:else if s.kind==='red'}{@render slice()}
    {:else}{@render leaf(+(s.kind==='folded'))}{/if}
  </g>
{/each}
{#if fill>0}<g opacity={.55*fill}>{@render steam(platterX+20*platterK,platterY-16*platterK,p)}</g>{/if}
