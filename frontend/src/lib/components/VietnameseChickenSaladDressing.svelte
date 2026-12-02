<svelte:options namespace="svg" />
<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import BalloonWhisk from './BalloonWhisk.svelte';
  import { board, spoon, mix, part, ease } from './ZucchiniKitchen.svelte';
  import { lime, limeHalf } from './ThaiSteamedFishFood.svelte';
  import { chilli } from './SesameCucumberSaladFood.svelte';
  import { zest } from './ChilliPrawnLinguineFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { dressing, aromatics, zestBits, chilliBits } from './VietnameseChickenSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const liquids=['#a96d39','#633e2e','#d1a342'];
  const added=(time:number,i:number)=>(ease(time,1+i*2+.31,1+i*2+.77)+.5*ease(time,2+i*2+.31,2+i*2+.77))/1.5;
</script>

{#snippet symbol(i:number)}
  {#if i===0}<path d="M-15 0q8 -11 21 -3l8 -6v16L6 2Q-8 12 -15 0Z" fill="#8ba9a4" stroke="#526f68"/><circle cx="-8" cy="-1.6" r="1.3" fill="#3d514e" stroke="none"/>
  {:else if i===1}<path d="M-14 3q2 -12 14 -11q9 -5 16 -1Q12 6 1 7q-10 5 -15 -4Z" fill="#8d9c67" stroke="#657748"/>{#each [-7,1,9] as x,i (x)}<ellipse cx={x} cy={3-i*3} rx="3.5" ry="2.6" fill="#d5d69f" stroke="#81925b" stroke-width=".8"/>{/each}
  {:else}{#each [-8,1,9] as x,i (x)}<path d="M-4 0Q-1 -5 5 -2Q3 3 -2 3Q-4 3 -4 0Z" transform="translate({x} {i%2?-4:3}) rotate({18-i*21})" fill="#ead191" stroke="#a58b5e" stroke-width="1.15"/>{/each}{/if}
{/snippet}

{@render board()}
{#if step===2}
  {@const lift=ease(p,.80,.95)}
  {@const contact=ease(p,.035,.16)-ease(p,.79,.96)}
  {@const strokes=3*part(p,.16,.79)}
  {@const rub=(1-Math.cos(strokes*Math.PI*2))*.5}
  {@render dressing(0,0,0,0)}
  {#if lift<1}<g transform="translate({33+91*lift} {2-111*lift}) scale(.79)" opacity={1-lift}><BoxGrater/></g>{/if}
  {#each zestBits as b (b.i)}
    {@const at=.17+Math.floor(b.i/6)*.21+(b.i%6)*.015}
    {@const fall=part(p,at,at+.115)}
    {#if p>=at}<g transform="translate({mix(151+b.x*7,161+17*b.x,fall)} {mix(112+b.i%4,132+4*b.y,fall*fall)}) rotate({b.angle+50*(1-fall)}) scale(.83)">{@render zest(b.i)}</g>{/if}
  {/each}
  <g transform="translate({mix(92,159-12*rub,contact)} {mix(94,51+44*rub,contact)}) rotate({-14+38*rub}) scale(.82)">{@render lime(ease(strokes,0,2.7))}</g>
{:else if step===3}
  {@const split=ease(p,.164,.27)}
  {@const press=2*part(p,.30,.97)}
  {@const wet=(ease(press,.32,.66)+ease(press,1.32,1.66))/2}
  {@render dressing(wet,0,0,0)}{@render aromatics(wet*.36,0)}
  {#each [-1,1] as side,h (side)}
    {@const f=part(press-h)}
    {@const rise=ease(f,.01,.27)-ease(f,.77,1)}
    {@const pinch=ease(f,.30,.52)-.8*ease(f,.65,.77)}
    {@const x=mix(92+side*19*split,157+side*7,rise)}
    {@const y=mix(94+side*3*split,76,rise)}
    <clipPath id="{id}-lime{h}"><rect x={h?0:-32} y="-30" width="32" height="60"/></clipPath>
    {@render stream(`M${x} ${y+3}Q${x+side*2} 94 ${162+side*7} 132`,.30,.66,f,'#ccd274',3.3)}
    <g transform="translate({x} {y}) rotate({side*(12*split+153*rise)}) scale({.82*(1-.29*pinch)} {.82*(1+.07*pinch)})">
      {#if split<1}<g opacity={1-split} clip-path="url(#{id}-lime{h})"><g transform="rotate(-14)">{@render lime(1)}</g></g>{/if}
      {#if split>0}<g opacity={split} transform="scale(.86 .87)">{@render limeHalf(true)}</g>{/if}
    </g>
  {/each}
  {#if p<.285}<g opacity={1-ease(p,.191,.285)}><ChefKnife transform="translate(92 {72+41*(ease(p,.03,.164)-ease(p,.18,.27))}) rotate(-106) scale(.53) translate(48 22)"/></g>{/if}
{:else if step===4}
  {@const time=7*part(p,.018,.67)}
  {@const whisk=part(p,.67,.96)}
  {@const turn=2*Math.PI*2*whisk}
  {@const swirl=ease(whisk,0,.84)}
  {@const dark=.35*added(time,0)+.65*added(time,1)}
  {@render dressing(1,dark,added(time,2),swirl)}
  {#each zestBits as b (b.i)}<g transform="translate({161+(b.x*Math.cos(turn)-b.y*Math.sin(turn))*(33.92+30.08*swirl)} {132+(b.x*Math.sin(turn)+b.y*Math.cos(turn))*(6.16+3.84*swirl)}) rotate({b.angle+50*swirl}) scale(.83)">{@render zest(b.i)}</g>{/each}
  {#if time<1}<g transform="translate({mix(105,136,ease(time,0,.25))-50*ease(time,.78,1)} {77-22*ease(time,.78,1)}) rotate({-42*ease(time,.26,.48)}) scale(.81)" opacity={1-ease(time,.78,1)}>{@render spoon()}</g>{/if}
  {#each chilliBits as b (b.i)}
    {@const fall=part(time,.28+.012*b.i,.53+.012*b.i)}
    {@const a=.5*Math.PI+turn}
    {@const x=mix(136+b.x*12,161+(b.y*Math.sin(a)+b.x*Math.cos(a))*65,swirl)}
    {@const y=mix(132+b.y*3,132+(b.y*Math.cos(a)-b.x*Math.sin(a))*9,swirl)}
    <g transform="translate({mix(mix(105,136,ease(time,0,.25))+7*b.x,x,fall)} {mix(75.8+2.6*b.y,y,fall*fall)}) rotate({b.angle+30*Math.sin(turn)})">{@render chilli(b.i)}</g>
  {/each}
  {#each liquids as color,i (color)}
    {#if time>=1+2*i && time<3+2*i}
      {@const f=time-1-2*i}
      {@const small=f>=1}
      <g transform="translate({112+27*i} 61)" opacity={ease(f,0,.10)-ease(f,1.83,2)}>{@render symbol(i)}</g>
      <g transform="translate({145+i*17} 132) scale({small?.74:.93}) translate({-145-i*17} -132)">{@render spoonPour(f%1,145+17*i,132,color,false)}</g>
    {/if}
  {/each}
  {#if whisk>0 && whisk<1}
    {@const dip=ease(whisk,0,.10)-ease(whisk,.88,1)}
    <path d="M132 131q10 -4 25 -4m19 12q13 0 20 -4" stroke="#edce81" fill="none" opacity={dip}/>
    <g transform="translate({161+39*Math.cos(turn)} {131+6*Math.sin(turn)-30*(1-dip)}) rotate({22+12*Math.sin(turn)})" opacity={dip}><BalloonWhisk/></g>
  {/if}
{/if}
