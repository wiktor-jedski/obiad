<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import HeatOil from './ChickenLiverWithChickpeasPan.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pistoOil } from './PistoPan.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { bean } from './EasyWhiteBeanSoupFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, part, mix, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { veg, sausage, beans, morsel, broth } from './CroatianBeanStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const px=164, py=110;
  const order=(x:number)=>(1-x)/2;
</script>

{#snippet sauté()}
  {@const feed=part(p,.01,.34)}
  {@const pinch=part(p,.31,.48)}
  {@const stir=part(p,.46,.95)}
  {@const turn=2*Math.PI*ease(stir,.10,.9)}
  {@const tender=ease(p,.50,.92)}
  {@render burner(146,169,.80)}<Skillet metalHandle/>{@render pistoOil(1)}
  {#if tender>0}<ellipse cx="146" cy="120" rx={82*Math.sqrt(tender)} ry={22*Math.sqrt(tender)} fill="#bc7043" opacity=".85" stroke="none"/>{/if}
  {#if feed<1}<g transform={tipPose(feed,144,63,51,71)}>{@render bowl()}</g>{/if}
  {#if p>=.285 && pinch<1}
    <g transform={tipPose(pinch,183,67,13,15)} opacity={ease(p,.285,.315)}>{@render spoon()}</g>
  {/if}
  {#each veg as s (s.i)}
    {@const herb=s.kind==='parsley'}
    {@const x=146+80*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
    {@const y=120+23*(s.y*Math.cos(turn)+s.x*Math.sin(turn))}
    {#if !herb || p>=.285}
      <g transform={feedPose(herb?pinch:feed,herb?183:144,herb?67:63,herb?13:51,s.x,s.y,order(s.x),x,y)} opacity={herb?ease(p,.285,.315):1}>
        <g transform="rotate({s.angle*.59+8*Math.sin(turn)}) scale({s.size})">{@render morsel(s,tender)}</g>
      </g>
    {/if}
  {/each}
  {#if stir>0 && stir<1}
    {@const dip=ease(stir,0,.1)-ease(stir,.9,1)}
    <g opacity={Math.min(1,dip*4)}><WoodenSpoon x={146+55*Math.cos(turn)} y={120+16*Math.sin(turn)-35*(1-dip)} angle={33+17*Math.cos(turn)}/></g>
  {/if}
  <g transform="translate(144 104)">{@render steam(p,tender*.84)}</g>
{/snippet}

{#snippet assemble()}
  {@const pourVeg=part(p,.01,.29)}
  {@const cans=2*part(p,.30,.71)}
  {@const meat=part(p,.73,.975)}
  {@const liquid=(ease(cans,.26,.88)+ease(cans,1.26,1.88))/2}
  {@render pan(px,py,'#8e7862')}
  <g transform="translate({px} {py})">{@render broth(liquid,0)}</g>
  {#if pourVeg<1}
    <g transform={tipPose(pourVeg,156,58,62,103)}><g transform="scale(-1 1) translate(-146 -120)"><Skillet metalHandle/></g></g>
  {/if}
  {#each veg as s (s.i)}
    <g transform={feedPose(pourVeg,156,58,62,s.x,s.y,order(s.x),px+72*s.x,py+14*s.y)}>
      <g transform="rotate({s.angle*.59}) scale({s.size*(.76+.24*ease(pourVeg,.23,.78))})">{@render morsel(s,1)}</g>
    </g>
  {/each}
  {#each [0,1] as i (i)}
    {@const f=part(cans-i)}
    {@const reach=ease(f,.01,.20)}
    {@const tip=ease(f,.05,.25)-ease(f,.83,.97)}
    {@const withdraw=ease(f,.82,1)}
    {@const lipX=mix(211+i*53,146+34*i,reach)+37*withdraw}
    {@const lipY=mix(42,65,reach)-59*withdraw}
    {@const level=1-ease(f,.24,.81)}
    {#if p>=.25 && f<1}
      <g opacity={ease(p,.25,.30)*(1-withdraw)}>
        {@render stream(lipX,lipY,lipX,py,'#d3ad79',5.8,ease(f,.23,.31)-ease(f,.78,.85))}
        <g transform="translate({lipX} {lipY}) rotate({111*tip}) scale(.85) translate(-19 0)">
          {@render openedCan('bean',0)}
          <ellipse rx={16.5*level} ry={3.5*level} fill="#d6c197" stroke="none"/>
          <path d="M-15 12Q0 16 15 12V30Q0 34 -15 30Z" fill="#e6d3ac" stroke="none"/>
          <g transform="translate(-3 22) rotate(-23)">{@render bean(i)}</g><g transform="translate(6 23) rotate(34) scale(.63)">{@render bean(i+1)}</g>
        </g>
      </g>
    {/if}
    {#each beans as s,j (s.i)}
      {#if j%2===i}
        {@const at=.24+.39*order(s.x)}
        {@const drop=part(f,at,at+.18)}
        {#if drop>0}
          <g transform="translate({mix(146+34*i,px+72*s.x,drop)} {mix(65,py+14*s.y,drop*drop)}) rotate({s.angle*.59+40*Math.sin(Math.PI*drop)}) scale({s.size})">{@render morsel(s)}</g>
        {/if}
      {/if}
    {/each}
  {/each}
  {#if p>=.70 && meat<1}<g transform={tipPose(meat,177,62,46,71)} opacity={ease(p,.70,.73)}>{@render bowl()}</g>{/if}
  {#if p>=.70}
    {#each sausage as s (s.i)}
      <g transform={feedPose(meat,177,62,46,s.x,s.y,order(s.x),px+72*s.x,py+14*s.y)} opacity={ease(p,.70,.73)}>
        <g transform="rotate({s.angle*.59}) scale({s.size})">{@render morsel(s,1,0)}</g>
      </g>
    {/each}
  {/if}
{/snippet}

{#if step===4}<HeatOil step={7} progress={p}/>
{:else if step===5}{@render sauté()}
{:else if step===6}{@render assemble()}{/if}
