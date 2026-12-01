<svelte:options namespace="svg" />
<script lang="ts">
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { ingredient, type Dice } from './PotatoSaladOlivierSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const foods = [[65,105],[127,103],[188,105],[249,104],[83,145],[160,145],[237,145]];
  const sequence=[4,5,6,0,1,2,3];
  const time=$derived(7*part(p,.035,.965));
</script>

{#if step===1}
  <g transform="translate(0 -178) scale(1 1.95)">{@render basin()}</g>
  {#each foods as pos,i (pos)}
    {@const carrot=i>=4}
    {@const t=time-i}
    {@const up=ease(t,0,.24)-ease(t,.73,1)}
    {@const turn=ease(t,.25,.72)}
    {@const x=mix(pos[0],162+(carrot?16:9)*Math.sin(turn*2*Math.PI),up)}
    {@const y=mix(pos[1],104,up)}
    <g transform="translate({x} {y}) rotate({(carrot?-6:11)*Math.sin(turn*2*Math.PI)}) scale({carrot?.48:.65})">
      {@render ingredient(carrot?'carrot':'potato',true)}
      <g fill="#795b41" opacity={.72*(1-turn)} stroke="none"><ellipse cx="-8" cy="3" rx="6" ry="2.3"/><ellipse cx="12" cy="-7" rx="5" ry="2.2"/><circle cx="16" cy="4" r="2"/><circle cx="-17" cy="-2" r="1.7"/></g>
      {#if turn>0}<path d="M-12 -4q3 -2 6 -2 m15 8 3 -2" fill="none" stroke="#d7edef" stroke-width="2.5" opacity={turn*.78}/>{/if}
    </g>
  {/each}
  {@const wet=ease(p,.02,.07)-ease(p,.925,.975)}
  {@render shower(164,34,52,wet)}
  {#if wet>0}{#each [-1,1] as side (side)}
    {@const d=(p*26+(side+1)*.19)%1}
    <path d="M0 -3q-3 3 -.6 4.8q2.8 .8 .6 -4.8Z" transform="translate({162+side*(8+13*d)} {103-6*Math.sin(Math.PI*d)+7*d})" stroke="none" fill="#96cbd4" opacity={wet*(1-d)}/>
  {/each}{/if}
{:else}
  {@render board()}
  {#each sequence as i,order (i)}
    {@const carrot=i>=4}
    {@const kind:Dice=carrot?'carrot':'potato'}
    {@const size=carrot?.48:.65}
    {@const rx=carrot?72:37}
    {@const ry=carrot?20:24}
    {@const timeHere=(time-order)*2}
    <g transform="translate({foods[i][0]} {foods[i][1]}) scale({size})">
      {@render ingredient(kind)}
      {#each [-1,1] as side,k (side)}
        {@const f=timeHere-k}
        {@const sweep=ease(f,.045,.74)}
        {@const drop=ease(f,.74,.98)}
        {@const x=mix(rx,-rx,sweep)}
        {@const y=side*(carrot?3+4*part(x,-rx,rx):8)}
        {#if sweep<1}
          <clipPath id="{id}-skin{i}-{k}"><rect x={-rx} y={side<0?-ry-.25:0} width={x+rx} height={ry+.4}/></clipPath>
          <g clip-path="url(#{id}-skin{i}-{k})">{@render ingredient(kind,true)}</g>
        {/if}
        {#if sweep>0}<path d="M0 0 q8 -1 11 4 t10 4 q7 -3 11 0" transform="translate({mix(x,-rx*.7+11*k,drop)} {mix(y,ry+5+7*k,drop)}) rotate({11*drop})" fill="none" pathLength="1" stroke-dasharray="{sweep} 2" stroke={carrot?'#cd803c':'#a4784b'} stroke-width={carrot?4.7:5.2}/>{/if}
        {#if f>=0 && f<1}<g transform="translate({x} {y-5*(1-ease(f,0,.045)+ease(f,.8,1))}) rotate(76) scale({carrot?1.5:1.15})" opacity={1-ease(f,.80,1)}>{@render peeler()}</g>{/if}
      {/each}
    </g>
  {/each}
{/if}
