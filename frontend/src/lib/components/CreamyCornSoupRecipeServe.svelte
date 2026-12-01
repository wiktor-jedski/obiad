<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import ColdStorage from './BreadOmeletteLeftovers.svelte';
  import { burner, stream } from './CarbonaraFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { creamy, smooth, bowlful, ladle } from './CreamyCornSoupRecipeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[{x:239,y:93,size:.77},{x:185,y:145,size:.96}];
  const leaves=sites(15), sticks=sites(9);
</script>

{#snippet serve()}
  {@const set=ease(p,.02,.20)}
  {@const time=2*part(p,.19,.975)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const t=time-n}
  {@const target=bowls[n]}
  {@const dip=ease(t,.015,.166)}
  {@const lift=ease(t,.21,.38)}
  {@const carry=ease(t,.32,.61)}
  {@const back=ease(t,.82,1)}
  {@const wet=ease(t,.153,.211)}
  {@const pour=ease(t,.64,.82)}
  {@const remaining=1-.31*(n+wet)}
  {@const sx=mix(160,77,set)}
  {@const sy=mix(112,114,set)}
  {@const sz=mix(1.13,.77,set)}
  {@const atY=114+14*.77*.31*n}
  {@const x=mix(mix(77,target.x-10,carry),77,back)}
  {@const y=mix(mix(mix(78,atY,dip)-38*lift,target.y-29,carry),78,back)}
  {@const tilt=47*(ease(t,.595,.727)-ease(t,.818,.914))}
  {@const lipX=x+12*Math.cos(tilt*Math.PI/180)}
  {@const lipY=y+12*Math.sin(tilt*Math.PI/180)}
  <g transform="translate({sx} {sy}) scale({sz})">
    {#if set<1}<g opacity={1-set} transform="translate(-160 -112)">{@render burner(160,172,.64*(1-set))}</g>{/if}
    <g transform="translate(-160 -112)"><SoupVessel fill="#877260"/></g>
    {@render smooth(id+'-stock',remaining,1)}
    <g transform="translate(0 -14)">{@render steam(p,.60)}</g>
  </g>
  {#each bowls as b,i (b.x)}
    <g transform="translate({b.x+90*(1-set)} {b.y}) scale({b.size})" opacity={set}>
      {@render bowlful(id+'-bowl'+i,i<n?1:i===n?pour:0,1)}
    </g>
  {/each}
  {#if p>=.17}
    {@render stream(`M${lipX} ${lipY} Q${lipX+4} ${lipY+6} ${target.x+2} ${target.y+12*target.size*(1-pour)}`,.618,.838,t,creamy,5.1)}
    <g opacity={ease(p,.17,.205)*(n===1?1-back:1)}>{@render ladle(x,y,tilt,wet*(1-pour),1,creamy)}</g>
  {/if}
{/snippet}

{#snippet garnish()}
  {@const out=ease(p,.835,.98)}
  {@const time=3*part(p,.025,.88)}
  {@const n=Math.min(2,Math.floor(time))}
  {@const t=time-n}
  {@const take=ease(t,.04,.22)}
  {@const carry=ease(t,.23,.62)}
  {@const next=ease(t,.81,1)}
  {@const bowl=bowls[n===0?0:1]}
  {@const sourceX=n===2?78:45+n*12}
  {@const sourceY=n===2?119:109}
  {@const x=mix(mix(sourceX,bowl.x-2,carry),n===0?57:78,next)}
  {@const y=mix(mix(sourceY+2-15*(1-take),bowl.y-22,carry)-32*Math.sin(Math.PI*carry),n===0?94:104,next)}
  {@const tilt=37*(ease(t,.61,.76)-ease(t,.81,.94))}
  <g transform="translate({66-120*out} 116) scale(.74 .79)" opacity={1-out}>{@render plate()}</g>
  {#each bowls as b,i (b.x)}
    <g transform="translate({b.x-30*out} {b.y-5*out}) scale({b.size*(1+.11*out)})">{@render bowlful(id+'-b'+i,1,1)}</g>
  {/each}
  {#if p<.888}<g transform="translate({x} {y}) rotate({tilt}) scale(.72)" opacity={1-ease(p,.845,.888)}>{@render spoon()}</g>{/if}
  {#each [0,1,2] as job (job)}
    {@const bits=job===2?sticks:leaves}
    {@const b=bowls[job===0?0:1]}
    {#each bits as s (s.i)}
      {@const load=part(time-job,.15,.23)}
      {@const fall=part(time-job,.648+s.i*.004,.748+s.i*.004)}
      {@const transported=(job<n || (job===n && load>0))}
      {@const srcX=(job===2?78:45+12*job)+s.x*(job===2?10:7)}
      {@const srcY=(job===2?118:107)+s.y*(job===2?5:3)}
      {@const angle=tilt*Math.PI/180}
      {@const left=x+(.2+s.x*5)*Math.cos(angle)+2*Math.sin(angle)}
      {@const top=y+(.2+s.x*5)*Math.sin(angle)-2*Math.cos(angle)+1.4*s.y}
      {@const destX=b.x-30*out+(job===2?7:-3)*b.size+30*s.x*b.size*(1+.11*out)}
      {@const destY=b.y-5*out+s.y*7*b.size*(1+.11*out)}
      <g transform="translate({transported?mix(mix(srcX,left,load),destX,fall):srcX} {transported?mix(mix(srcY,top,load),destY,fall*fall):srcY}) rotate({s.angle*(job===2?1.18:.9)+fall*(s.i%3-1)*11}) scale({(job===2?.79:.69)*mix(1,b.size*(1+.11*out),fall)})">
        {#if job===2}<path d="M-11 -.7 l2.8 -1.6 17.9 -.4 1.8 2 -2 1.8 -18.3 .4Z" fill={s.i%3?'#dca747':'#e9b955'} stroke="#9e7136" stroke-width="1"/><path d="M-8 -.6 l16 -.8" stroke="#ffe2a0" fill="none" stroke-width="1.1"/>
        {:else}{@render chopped()}{/if}
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet store()}
  <!-- Use the approved snap-lid container and fridge animation. Omit its omelette-specific holding-time dial. -->
  <clipPath id="{id}-fridge"><path d="M0 104 H150 V0 H320 V200 H0Z"/></clipPath>
  <g clip-path="url(#{id}-fridge)"><ColdStorage step={6} progress={p}>
    {#snippet leftovers()}<g transform="scale(.79 .82)">{@render smooth(id+'-cold',1,1)}</g>{/snippet}
  </ColdStorage></g>
  <g transform="translate(66 58)" stroke="#846b50" stroke-width="1.7">
    <rect x="-28" y="-21" width="56" height="46" rx="4" fill="#d5bfa2"/>
    <rect x="-28" y="-23" width="55" height="45" rx="4" fill="#f5ebd6"/>
    <path d="M-28 -18 Q-28 -23 -23 -23 H22 Q27 -23 27 -18 V-10 H-28Z" fill="#b4644d" stroke="none"/>
    <path d="M-14 -27 v9 M14 -27 v9" stroke="#a8b7b4" stroke-width="3.4"/>
    <text text-anchor="middle" y="12" font-family="system-ui,sans-serif" font-size="17" font-weight="680" stroke="none" fill="#574b3c">≤ 3 d</text>
  </g>
{/snippet}

{#if step===14}{@render serve()}{:else if step===15}{@render garnish()}{:else if step===16}{@render store()}{/if}
