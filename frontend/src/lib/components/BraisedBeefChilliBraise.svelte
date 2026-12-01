<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { beans, bean, beanLayer, wholeJoint, seasonedBase, solids } from './BraisedBeefChilliFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const display=(minutes:number)=>`${Math.floor(minutes/60)}:${String(minutes%60).padStart(2,'0')} h`;
</script>
{#snippet filled(done:number,beanCook?:number)}
  {@render seasonedBase(-1,1,done)}{@render solids()}{#if beanCook!==undefined}{@render beanLayer(beanCook)}{/if}{@render wholeJoint(id,done)}
{/snippet}
{#snippet cover(close:number)}
  {#if close>0}<g transform="translate({160+53*(1-close)} {91-37*(1-close)}) rotate({-10*(1-close)})" opacity={Math.min(1,3*close)}>{@render lid()}</g>{/if}
{/snippet}
{#snippet checkFork(t:number)}
  {@const down=ease(t,.04,.34)-ease(t,.65,.95)}
  {@const test=Math.sin(part(t,.34,.65)*Math.PI*2)}
  {#if down>0}<g transform="translate({142+1.5*test} {81-21*(1-down)+2.5*down}) rotate({-48+6*test}) scale(.89)" opacity={Math.min(1,down*3)}>{@render fork()}</g>{/if}
{/snippet}
{#snippet wood()}
  <g transform="translate(160 164) scale(.81 .26) translate(-160 -125)">{@render board()}</g>
{/snippet}
{#if step===11 || step===13}
  {@const second=step===13}
  {@const close=ease(p,.005,second?.11:.23)}
  {@const into=ease(p,second?.11:.25,second?.23:.48)}
  {@const shut=ease(p,second?.23:.49,second?.30:.63)}
  {@const time=ease(p,second?.30:.64,second?.51:.965)}
  {@const open=second?ease(p,.51,.58):0}
  {@const out=second?ease(p,.58,.67):0}
  {@const reveal=second?ease(p,.67,.735):0}
  {@const inRack=into-out}
  {@const done=second?.66+.34*time:.66*time}
  {@const py=mix(93,92,inRack)-12*Math.sin(Math.PI*inRack)}
  {@const size=mix(1,.40,inRack)}
  {@const potTransform=`translate(160 ${py}) scale(${size}) translate(-160 -93)`}
  {#snippet contents()}{@render filled(done,second?time:undefined)}{@render cover(close-reveal)}{/snippet}
  {#if inRack<1}<g opacity={1-inRack}>{#if second}{@render wood()}{:else}{@render burner(160,177,.81*(1-close))}{/if}</g>{/if}
  {#if inRack>0}<g opacity={Math.min(1,3*inRack)}>
    <KitchenOven setting="120°C" heat={1} door={1-shut+open} timing={display(Math.round((second?60:120)*time))}>
      {#if inRack===1}<g transform={potTransform}>{@render contents()}</g>{/if}
    </KitchenOven>
  </g>{/if}
  {#if inRack<1}<g transform={potTransform}>{@render contents()}</g>{/if}
  {#if second && reveal>0}
    {@const probe=.68+.32*part(p,.862,.988)}
    {@render checkFork(part(p,.735,.862))}
    <g transform="translate(-12 {-47+31*(1-ease(probe,.68,.84))})">{@render thermometer(probe,'63°C')}</g>
  {/if}
{:else if step===12}
  {@const open=ease(p,0,.09)}
  {@const out=ease(p,.09,.21)}
  {@const reveal=ease(p,.21,.33)}
  {@const t=part(p,.44,.98)}
  {@const potTransform=`translate(160 ${mix(92,93,out)-9*Math.sin(Math.PI*out)}) scale(${mix(.40,1,out)}) translate(-160 -93)`}
  {#if out>0}<g opacity={out}>{@render wood()}</g>{/if}
  {#if out<1}<g opacity={1-ease(out,.35,1)}>
    <KitchenOven setting="120°C" heat={1} door={open} timing="2:00 h">
      {#if out===0}<g transform={potTransform}>{@render filled(.66)}{@render cover(1)}</g>{/if}
    </KitchenOven>
  </g>{/if}
  {#if out>0}<g transform={potTransform}>{@render filled(.66)}{@render cover(1-reveal)}</g>{/if}
  {@render checkFork(part(p,.30,.48))}
  {#if p>=.415}
    {#each [0,1] as i (i)}
      {@const u=part(t,i*.48,i*.48+.51)}
      {@const reach=ease(u,0,.18)}
      {@const clear=ease(u,.86,1)}
      {@const x=mix(62+i*185,121+66*i,reach)}
      {@const y=mix(52,50,reach)}
      {@const tip=(i?-1:1)*95*ease(u,.07,.29)}
      {#if u<1}<g transform="translate({x+(i?55:-55)*clear} {y-24*clear}) rotate({tip}) scale(.74) translate({i?19:-19} 0)" opacity={ease(p,.415,.445)*(1-clear)}>
        {@render openedCan('bean',1-ease(u,.25,.8))}<g transform="translate(0 22) scale(1.48)">{@render bean(i)}</g>
      </g>{/if}
      {#each beans as s (s.i)}
        {#if s.i%2===i}
          {@const launch=.27+.026*Math.floor(s.i/2)}
          {@const drop=part(u,launch,launch+.21)}
          {#if u>launch}<g transform="translate({mix(x,160+83*s.x,drop)} {mix(y,93+17*s.y,drop*drop)}) rotate({s.angle+50*(1-drop)}) scale(.72 .68)">{@render bean(s.i)}</g>{/if}
        {/if}
      {/each}
    {/each}
  {/if}
{:else if step===14}
  {@const rest=part(p,.07,.95)}
  {@render wood()}{@render filled(1,1)}
  <g transform="translate(163 68)">{@render steam(p,1-.67*rest)}</g>
  <g transform="translate(244 44) scale(1.2) translate(-244 -44)">{@render clock(244,44,`${Math.floor(3*rest)}:${String(Math.floor(180*rest)%60).padStart(2,'0')}`,rest)}</g>
{/if}
