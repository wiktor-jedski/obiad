<svelte:options namespace="svg" />
<script lang="ts">
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { rice,serving,squeeze } from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const bowls=[87,232], sources=[59,156,253], offsets=[[-24,-8],[27,-7],[4,2]];
  const zig=[[-44,-4],[-33,3],[-24,-12],[-12,5],[-3,-13],[9,4],[19,-11],[29,2],[39,-8],[44,-4]];
  const juiceHits=[[-16,-9,-18],[-7,-1,12],[4,2,-14],[12,-7,8],[18,-3,-9]];
  function nib(f:number){const u=f*(zig.length-1),k=Math.min(zig.length-2,Math.floor(u));return [mix(zig[k][0],zig[k+1][0],u-k),mix(zig[k][1],zig[k+1][1],u-k)];}
  function line(f:number){const k=Math.floor(f*(zig.length-1));return 'M'+zig.slice(0,k+1).map(a=>a.join(' ')).join('L')+'L'+nib(f).join(' ');}
  const time=$derived((step===21?6:2)*part(p,.035,.965));
  const k=$derived(Math.min(step===21?5:1,Math.floor(time)));
  const f=$derived(time-k);
  const load=$derived(ease(f,.07,.25));
  const across=$derived(ease(f,.25,.58));
  const empty=$derived(ease(f,.60,.77));
  const back=$derived(ease(f,.78,1));
  const sx=$derived(step===21?sources[Math.floor(k/2)]:step===20?141:153);
  const tx=$derived(bowls[k%2]+(step===21?offsets[Math.floor(k/2)][0]:0));
  const ty=$derived(128+(step===21?offsets[Math.floor(k/2)][1]:-4));
  const nx=$derived(step===21?sources[Math.floor(Math.min(5,k+1)/2)]:sx);
  const x=$derived(mix(mix(sx,tx,across),nx,back));
  const y=$derived(mix(mix(58,ty,across)-24*Math.sin(across*Math.PI),58,back)-20*Math.sin(back*Math.PI));
</script>

{#snippet utensil(kind:number)}
  <g transform="translate({x} {y-16*(1-load)*(k===0?1:0)}) rotate({-24*empty*(1-back)})" opacity={1-ease(p,.945,.99)}>
    <g transform="scale(.86)">{@render spoon()}</g>
    {#if load>0 && empty<1}<g transform="translate(0 -3) scale({.48*Math.sqrt(load*(1-empty))} {.60*Math.sqrt(load*(1-empty))})">{@render serving(kind)}</g>{/if}
  </g>
{/snippet}
{#if step===20}
  {@const remaining=1-(k+load)/2}
  <g transform="translate(141 59) scale(.66)">{@render saucepan(id,0,'')}{@render rice(remaining)}</g>
{:else if step===21}
  {#each sources as cx,j (cx)}
    {@const taken=Math.min(2,Math.max(0,k-2*j+(Math.floor(k/2)===j?load:0)))}
    <g transform="translate({cx} 59) scale(.53 .47)">{@render bowl()}</g>
    {#if taken<2}<g transform="translate({cx} 57) scale({1.08*Math.sqrt(1-taken/2)} {.95*Math.sqrt(1-taken/2)})">{@render serving(j+1)}</g>{/if}
  {/each}
{:else if step===23}
  <g transform="translate(154 54) scale(.54 .5)">{@render bowl()}<ellipse rx="57" ry="11" fill="#edaa84" stroke="#c58b73" stroke-width="1.3"/><path d="M-36 0q17 -6 33 -3t26 -.7" stroke="#f9c8a9" fill="none" stroke-width="2.3"/></g>
{/if}
{#each bowls as cx,h (cx)}
  {@const filled=step===20?(h<k?1:h===k?empty:0):1}
  <g transform="translate({cx} 137) scale(.94 .96)">
    {@render bowl()}{@render rice(filled)}
    {#if step>=21}
      {#each offsets as o,j (o)}
        {@const served=step===21?(j*2+h<k?1:j*2+h===k?empty:0):1}
        {#if served>0}<g transform="translate({o[0]} {o[1]-7*(1-served)}) scale({.87*Math.sqrt(served)})">{@render serving(j+1)}</g>{/if}
      {/each}
    {/if}
    {#if step>=22}
      {#each juiceHits as spot,j (spot)}
        {@const wet=step===22?ease(time-h,.47+.048*j,.55+.048*j):1}
        {#if wet>0}<g transform="translate({spot[0]} {spot[1]}) rotate({spot[2]}) scale({Math.sqrt(wet)})">
          <ellipse rx="3.8" ry="1.9" fill="#e1e9ab" fill-opacity=".72" stroke="#86945b" stroke-width=".65"/>
          <path d="M-2.1-.4q1.1-1 2.7-.7" stroke="#fff9da" stroke-width="1.05" fill="none"/>
        </g>{/if}
      {/each}
    {/if}
    {#if step===23}
      {@const disp=ease(time-h,.45,.84)}
      {#if disp>0}<path d={line(disp)} fill="none" stroke="#ba7662" stroke-width="4.8"/><path d={line(disp)} fill="none" stroke="#f3bb99" stroke-width="3.45"/>{/if}
    {/if}
  </g>
{/each}
{#if step===20 || step===21}{@render utensil(step===20?0:1+Math.floor(k/2))}
{:else if step===22}{@render squeeze(f,bowls[k],71,130,1.22)}
{:else if step===23 && p<.99}
  {@const scoop=ease(f,.035,.17)}
  {@const move=ease(f,.17,.43)}
  {@const drizzle=ease(f,.45,.84)}
  {@const end=ease(f,.85,1)}
  {@const tip=nib(drizzle)}
  {@const dx=mix(mix(154,bowls[k]+.94*tip[0],move),154,end)}
  {@const surface=137+.96*tip[1]}
  {@const dy=mix(mix(54,surface-31,move)-17*Math.sin(move*Math.PI),54,end)-14*Math.sin(end*Math.PI)}
  {#if f>.43 && f<.87}<path d="M{dx} {dy}Q{dx+2} {dy+8} {dx} {mix(dy,surface,ease(f,.43,.45))}" stroke="#f0b592" stroke-width={2.7*(1-ease(f,.84,.87))} fill="none"/>{/if}
  <g transform="translate({dx} {dy}) rotate({-35*move*(1-end)}) scale(.79) translate(12 -3)" opacity={1-ease(p,.94,.99)}>{@render spoon()}
    {#if scoop>0 && drizzle<1}<ellipse cy="-.5" rx={11*Math.sqrt(scoop*(1-drizzle))} ry={5*Math.sqrt(scoop*(1-drizzle))} transform="rotate(-20)" fill="#eca982" stroke="#c38f76" stroke-width=".8"/>{/if}
  </g>
{/if}
