<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './CroatianBeanStewPrep.svelte';
  import Hob from './CroatianBeanStewHob.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Storage from './BreadOmeletteLeftovers.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, thermometer } from './ChickenCouscousTools.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbling } from './BeefPumpkinStewFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part, bowl } from './ZucchiniKitchen.svelte';
  import { food, contents, largest, broth, color, morsel } from './CroatianBeanStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const big=food.find(s=>s.i===largest)!;
  // Two neighboring scoopfuls leave the pot. Each morsel is drawn once, from pickup to bowl.
  const scoopX=[-.37,.32], scoopY=[-.12,.33];
  const picked=food.flatMap(s=>{
    const group=scoopX.findIndex((x,i)=>Math.hypot(s.x-x,s.y-scoopY[i])<.52);
    return group<0?[]:[{s,group}];
  });
  const bowlSites=sites(picked.length);
  const resting=food.filter(s=>!picked.some(b=>b.s.i===s.i));
</script>

{#snippet simmer()}
  {@const lid=ease(p,.02,.30)}
  {@const cooked=ease(p,.28,.96)}
  {@render burner(164,181,.25+.07*cooked)}{@render pan(164,110,'#93765d')}
  <g transform="translate(164 110)">{@render contents(cooked)}<g transform="scale(.88 .77)">{@render bubbling(p,.34*cooked)}</g></g>
  <g transform="translate(164 110) scale(.905 .65) translate(-146 -120)">{@render cover(1-lid,cooked)}</g>
  <g transform="translate(101 98) scale(.70)">{@render steam(p,cooked*.68)}</g>
  {#if lid>0}<g opacity={lid}>{@render clock(248,48,'20 min',cooked)}</g>{/if}
{/snippet}

{#snippet bake()}
  {@const load=ease(p,.025,.26)}
  {@const shut=ease(p,.27,.39)-ease(p,.71,.83)}
  {@const cooked=ease(p,.34,.77)}
  {@const pull=ease(p,.83,.985)}
  {@const size=mix(.89,.51,load)+.38*pull}
  {@const y=mix(125,89,load)+36*pull}
  <KitchenOven setting="180°C" timing="30 min" heat={.92} door={1-shut}>
    <g transform="translate(160 {y}) scale({size})">
      {@render pan(0,0,'#8e7962')}{@render contents(cooked)}
      <g transform="scale(.88 .77)">{@render bubbling(p,.49*cooked)}</g>
      <g transform="translate(6 -15)">{@render steam(p,cooked*(.37+.63*pull))}</g>
    </g>
  </KitchenOven>
{/snippet}

{#snippet check()}
  {@const dip=ease(p,.035,.23)}
  {@const pick=ease(p,.22,.29)}
  {@const lift=ease(p,.29,.51)}
  {@const x=164+72*big.x}
  {@const y=108+14*big.y}
  {@const sx=mix(x,143,lift)}
  {@const sy=mix(y,73,lift)}
  {@const z=mix(big.size,2.1,lift)}
  {@render pan(164,108,'#957a5d')}
  <g transform="translate(164 108)">{@render contents(1,0,largest)}<g transform="translate(-37 -14) scale(.77)">{@render steam(p,.72)}</g></g>
  <g opacity={Math.min(1,dip*5)} transform="translate({sx} {sy-33*(1-dip)+4*lift}) rotate({-21*lift}) scale({.91+.62*lift}) translate(11 1)"><KitchenLadle full={.87*pick} liquid={color}/></g>
  <g transform="translate({sx} {sy-2*pick}) rotate({big.angle*.59}) scale({z})">{@render morsel(big)}</g>
  <g transform="translate(143 71) scale(.91) translate(-171 -134)">{@render thermometer(mix(.677,.89,ease(p,.51,.92)),'74°C')}</g>
  <g transform="translate({sx} {sy-11}) scale(.72)">{@render steam(p,.55*lift)}</g>
{/snippet}

{#snippet serve()}
  {@const t=2*part(p,.035,.84)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const f=t-k}
  {@const zoom=ease(p,.835,.98)}
  {@const potX=90-174*zoom}
  {@const potY=91}
  {@const ps=.73}
  {@const bx=mix(224,160,zoom)}
  {@const by=mix(138,118,zoom)}
  {@const bs=mix(.94,1.45,zoom)}
  {@const a=ease(f,.17,.27)}
  {@const lift=ease(f,.27,.38)}
  {@const carry=ease(f,.32,.55)}
  {@const tilt=ease(f,.55,.69)-ease(f,.77,.87)}
  {@const empty=ease(f,.61,.77)}
  {@const back=k===0?ease(f,.81,1):0}
  {@const px=potX+72*ps*scoopX[k]}
  {@const py=potY+14*ps*scoopY[k]}
  {@const lx=mix(mix(px,bx-9,carry),potX+72*ps*scoopX[1],back)}
  {@const ly=mix(mix(py-26*(1-ease(f,.04,.16))-27*lift,by-32,carry),potY+14*ps*scoopY[1]-26,back)}
  {@const ladleScale=.92}
  {@const head=part(f,.59,.65)}
  {@const tail=part(f,.75,.81)}
  {@const amount=(k+ease(f,.65,.82))/2}
  {#if zoom<1}<g transform="translate({potX} {potY}) scale({ps})" opacity={1-zoom}>
    {@render pan(0,0,'#907863')}{@render broth(1-.12*amount)}
    {#each resting as s (s.i)}<g transform="translate({72*s.x} {14*s.y}) rotate({s.angle*.59}) scale({s.size})">{@render morsel(s)}</g>{/each}
    <g transform="translate(2 -16)">{@render steam(p,.87)}</g>
  </g>{/if}
  <g transform="translate({bx} {by}) scale({bs})">{@render bowl()}<g transform="scale(.79 .76)">{@render broth(amount)}</g></g>
  {#if head>tail}<path d="M{lx+7} {mix(ly+5,by,tail)}Q{lx+8} {mix(ly+5,by,(head+tail)/2)} {lx+8} {mix(ly+5,by,head)}" stroke={color} fill="none" stroke-width="5.1"/>{/if}
  {#if t<2}<g transform="translate({lx} {ly}) rotate({44*tilt}) scale({ladleScale}) translate(11 1)" opacity={ease(p,.005,.045)*(k===1?1-ease(f,.80,.98):1)}><KitchenLadle full={a*(1-empty)} liquid={color}/></g>{/if}
  {#each picked as b,j (b.s.i)}
    {@const s=b.s}
    {@const bt=t-b.group}
    {@const gather=ease(bt,.16,.27)}
    {@const fall=part(bt,.60+(s.i%4)*.025,.72+(s.i%4)*.025)}
    {@const fromX=potX+72*s.x*ps}
    {@const fromY=potY+14*s.y*ps}
    {@const site=bowlSites[j]}
    {@const xx=mix(mix(fromX,lx+8*site.x+7*tilt,gather),bx+bs*56*site.x,fall)}
    {@const yy=mix(mix(fromY,ly-2+2.7*site.y+2*tilt,gather),by+bs*10*site.y,fall*fall)}
    <g transform="translate({xx} {yy}) rotate({s.angle*.59+9*Math.sin(fall*Math.PI)}) scale({s.size*mix(mix(ps,.60,gather),bs*.86,fall)})">{@render morsel(s)}</g>
  {/each}
  <g transform="translate({bx} {by-10*bs}) scale({bs})">{@render steam(p,amount*.93)}</g>
{/snippet}

{#snippet chill()}
  {@const cool=1-ease(p,.02,.32)}
  <!-- Keep the shared shallow tub, snap lid and fridge, without borrowing another recipe's time limits. -->
  <clipPath id="{id}-cabinet"><path d="M0 104H146V0H320V200H0Z"/></clipPath>
  <g clip-path="url(#{id}-cabinet)"><Storage step={6} progress={part(p,.30,.985)}>
    {#snippet leftovers()}<g transform="scale(.56 .76)">{@render contents()}</g>{/snippet}
  </Storage></g>
  <g transform="translate(75 143) scale(.92)">{@render steam(p,cool)}</g>
{/snippet}

{#snippet reheat()}
  {@const flame=ease(p,.035,.24)}
  {@const hot=ease(p,.32,.94)}
  {@const stir=part(p,.15,.86)}
  {@const angle=4*Math.PI*ease(stir,.11,.86)}
  {@const dip=ease(stir,0,.11)-ease(stir,.86,1)}
  {@render burner(164,181,.75*flame)}{@render pan(164,110,'#897361')}
  <g transform="translate(164 111) scale(.98 .90)">{@render contents(1,angle)}<g transform="scale(.88 .77)">{@render bubbling(p,.67*hot)}</g></g>
  {#if dip>0}<g opacity={Math.min(1,dip*4)}><WoodenSpoon x={164+45*Math.cos(angle)} y={111+9*Math.sin(angle)-36*(1-dip)} angle={31+17*Math.cos(angle)}/></g>{/if}
  {#each [-38,2,43] as x,i (x)}<g transform="translate({164+x} {102-3*(i%2)}) scale(.75 {1+.4*hot})">{@render steam(p+i*.26,hot)}</g>{/each}
{/snippet}

<g fill="none" stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=3}<Prep {step} progress={p}/>
  {:else if step>=4 && step<=6}<Hob {step} progress={p}/>
  {:else if step===7}{@render simmer()}
  {:else if step===8}{@render bake()}
  {:else if step===9}{@render check()}
  {:else if step===10}{@render serve()}
  {:else if step===11}{@render chill()}
  {:else if step===12}{@render reheat()}{/if}
</g>
