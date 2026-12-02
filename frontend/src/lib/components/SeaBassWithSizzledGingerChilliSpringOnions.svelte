<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { fish, grains, onBoard, scores } from './SeaBassWithSizzledGingerChilliSpringOnionsFood.svelte';
  import Fry from './SeaBassWithSizzledGingerChilliSpringOnionsFry.svelte';
  import Cuts from './SeaBassWithSizzledGingerChilliSpringOnionsCuts.svelte';
  import Finish from './SeaBassWithSizzledGingerChilliSpringOnionsFinish.svelte';
  import Peel from './KidneyBeanCurryPrep.svelte';
  import Garlic from './GambasAlAjillo.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const size=.96;
  function tip(k:number,f:number){
    const [x,y]=onBoard[Math.floor(k/3)], [dx,dy,w,h]=scores[k%3];
    return [x+size*(dx+f*w),y+size*(dy+f*h)];
  }
</script>

{#snippet patDry()}
  {@const t=6*part(p,.035,.92)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const travel=ease(f,.67,1)}
  {@const down=ease(f,.04,.32)-ease(f,.53,.73)}
  {@const a=onBoard[k]}
  {@const b=onBoard[Math.min(k+1,5)]}
  {@const exit=ease(p,.91,.985)}
  {@render board()}
  {#each onBoard as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) scale({size})">{@render fish(true,0,0,0,0,0,1-ease(t-i,.32,.50))}</g>{/each}
  {#if exit<1}<g transform="translate({mix(a[0],b[0],travel)+24*exit} {mix(a[1],b[1],travel)-30*(1-down)-20*exit}) scale(.83 {.72-.16*down})" opacity={1-exit}>{@render towel(Math.min(1,(k+ease(f,.32,.50))/2))}</g>{/if}
{/snippet}

{#snippet season()}
  {@const t=6*part(p,.025,.94)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@const travel=ease(f,.80,1)}
  {@const a=onBoard[k]}
  {@const b=onBoard[Math.min(k+1,5)]}
  {@const x=mix(a[0],b[0],travel)}
  {@const y=mix(a[1],b[1],travel)}
  {@const exit=ease(p,.94,.99)}
  {@render board()}
  {#each onBoard as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) scale({size})">{@render fish(true,0,0,0,part(t-i,.39,.68),part(t-i,.47,.76))}</g>{/each}
  {#if exit<1}
    {#each [false,true] as dark (dark)}
      {@const off=dark?16:-19}
      <g transform="translate({x+off+25*exit} {y-86-27*exit}) scale(.78)" opacity={1-exit}>{@render shaker(0,dark,f)}</g>
      {#each grains as g,i (g)}
        {@const drop=part(f,.09+i*.036+Number(dark)*.08,.39+i*.036+Number(dark)*.08)}
        {#if drop>0 && drop<1}<circle cx={x+mix(off,g[0]*size+(dark?2:0),drop)} cy={y+mix(-36,g[1]*size+(dark?2:0),drop*drop)} r="1.25" fill={dark?'#584433':'#fff8df'} stroke={dark?'none':'#afa58b'} stroke-width=".45"/>{/if}
      {/each}
    {/each}
  {/if}
{/snippet}

{#snippet scoreSkin()}
  {@const t=3*part(p,.025,.32)+15*part(p,.32,.94)}
  {@const k=Math.min(17,Math.floor(t))}
  {@const f=t-k}
  {@const draw=part(f,.16,.72)}
  {@const reset=ease(f,.76,1)}
  {@const from=tip(k,draw)}
  {@const to=tip(Math.min(17,k+1),0)}
  {@const exit=ease(p,.94,.985)}
  {@render board()}
  {#each onBoard as xy,i (xy)}
    {@const age=Math.min(3,Math.max(0,t-i*3))}
    <g transform="translate({xy[0]} {xy[1]}) scale({size})">{@render fish(true,0,0,Math.floor(age)+part(age%1,.16,.72),1,1)}</g>
  {/each}
  {#if exit<1}<g opacity={1-exit}><ChefKnife transform="translate({mix(from[0],to[0],reset)+15*exit} {mix(from[1],to[1],reset)-16*(1-ease(f,0,.16))-12*Math.sin(Math.PI*reset)-21*exit}) rotate(-49) scale(.64) translate(48 22)"/></g>{/if}
{/snippet}

<g stroke="#493e33" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render patDry()}
  {:else if step===2}{@render season()}
  {:else if step===3}{@render scoreSkin()}
  {:else if step>=4 && step<=7}<Fry {step} progress={p}/>
  {:else if step===8}<Peel step={1} progress={p}/>
  {:else if step===9 || step===11}<Cuts {step} progress={p}/>
  {:else if step===10}<Garlic step={4} progress={p}/>
  {:else if step>=12 && step<=16}<Finish {step} progress={p}/>{/if}
</g>
