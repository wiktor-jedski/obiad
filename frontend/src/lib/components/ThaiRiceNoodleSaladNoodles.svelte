<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { kettle } from './BeefStewFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { tap, drips, liquid } from './KoshariFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plain, ingredient } from './ThaiRiceNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#if step===1}
  {@const tilt=ease(p,.02,.15)-ease(p,.46,.59)}
  {@const fill=ease(p,.14,.49)}
  {@const soft=ease(p,.43,.93)}
  {@const flow=ease(p,.125,.17)-ease(p,.45,.50)}
  {@const leave=ease(p,.5,.65)}
  <g transform="translate(161 129) scale(1.38 1.07)">{@render bowl()}
    {@render liquid(0,0,64,14,fill)}
    <clipPath id="{id}-soak"><ellipse cy={-7*(1-fill)} rx={mix(101,63,fill)} ry={mix(61,13.5,fill)}/></clipPath>
    <g clip-path="url(#{id}-soak)">
      <g transform="scale(1 {1-.54*fill})">
        {#each plain as b (b.key)}
          {@const dry=b.kind==='noodles'?1-soft:0}
          <g transform="translate({b.x*(1-.18*dry)} {b.y-(3.5+6*dry)*(1-fill)}) rotate({mix(b.angle,-13-7*(b.i%2),dry)}) scale({b.size*(1+.18*dry)} {b.size})">{@render ingredient(b,soft)}</g>
        {/each}
      </g>
    </g>
    <ellipse rx={63*fill} ry={13.5*fill} fill="#91bdc3" stroke="none" opacity={fill*.44}/>
    <path d="M-51 -4q9 -5 19 -4m49 18q10 1 17 -2" stroke="#e0f3ef" stroke-width="1.5" fill="none" opacity={fill}/>
  </g>
  {#if leave<1}
    {@render stream(208,64,186,127,'#a5d7da',5.7,flow)}
    <g transform="translate({208+106*leave} {64-37*leave}) rotate({-43*tilt}) scale(.61) translate(66 42)" opacity={1-leave}>{@render kettle(.85-.68*fill,1,p,id+'-kettle',tilt)}</g>
  {/if}
  <g opacity={fill*.85}>{@render steam(141,109,p)}</g>
  {#if fill>.7}<g opacity={ease(fill,.7,1)}>{@render timer('≈4 min',soft)}</g>{/if}
{:else if step===2 || step===3}
  {@const rinsing=step===2}
  {@const move=part(p,.035,rinsing?.52:.94)}
  {@const rinse=rinsing?ease(p,.49,.59)-ease(p,.77,.84):0}
  {@const shake=rinsing?Math.sin(part(p,.81,.97)*6*Math.PI)*4*(ease(p,.79,.84)-ease(p,.94,.98)):0}
  {@const x=174+shake}
  {@const y=rinsing?111:123}
  {@const rim=rinsing?51:45}
  {#if rinsing}{@render basin()}{@render tap(181,26,72,rinse)}{/if}
  <g transform="translate({x} {y}) scale({rinsing?1.19:1.28} {rinsing?.91:1.05})">{#if rinsing}{@render colander()}{:else}{@render bowl()}{/if}</g>
  {#if move<1}
    <g transform={tipPose(move,136,68,rim,rinsing?71:60)}>
      {#if rinsing}{@render bowl()}{@render liquid(0,0,63,14,1-ease(move,.20,.64))}{:else}{@render colander()}{/if}
    </g>
  {/if}
  {#if rinsing}
    {@render stream(136,68,158,109,'#9ccdd3',6,ease(move,.15,.25)-ease(move,.62,.75))}
    {@render drips(x,147,p,ease(move,.24,.46)-ease(p,.85,.975))}
  {/if}
  {#each plain as b,i (b.key)}
    {@const arrived=ease(move,.24+.36*i/(plain.length-1),.43+.36*i/(plain.length-1))}
    <g transform="{feedPose(move,136,68,rim,b.x/65,b.y/17,i/(plain.length-1),x+(rinsing?.94:1.22)*b.x,y-3+b.y*(rinsing?.57:.94))} rotate({b.angle+22*(1-arrived)*ease(move,.04,.22)}) scale({b.size*mix(.61,rinsing?.9:1.12,arrived)})">{@render ingredient(b)}</g>
  {/each}
  {#if rinsing && move<.64}
    <g transform={tipPose(move,136,68,rim,71)} opacity={1-ease(move,.20,.64)}>
      <ellipse rx="63" ry="13.5" fill="#91bdc3" stroke="none" opacity=".44"/>
      <path d="M-51 -4q9 -5 19 -4m49 18q10 1 17 -2" stroke="#e0f3ef" stroke-width="1.5" fill="none"/>
    </g>
  {/if}
  {#if rinse>0}<path d="M178 108 l-4 -5m9 6 3 -5m-6 2 1 -5" stroke="#d5efeb" fill="none" stroke-width="2" opacity={rinse}/>{/if}
{/if}
