<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { powder } from './CurryRiceWithChickenFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { film } from './BrownStewChickenFood.svelte';
  import { timer } from './PadThai.svelte';
  import { batch, batchClock, shallowDish, brood, joint, yogurtSurface, shreds, spiceColor, onion } from './TandooriChickenFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const paprika=[106,141,177,212], spices=['#896544','#a77f46','#bb4930','#d3a332'];
  const aromatics=[[-9,0,-12],[-4,-4,36],[2,1,-17],[5,-2,55],[9,1,14],[-4,3,-19]];
</script>

{#snippet lemonMix()}
  {@const add=part(p,.035,.28)}
  {@const tilt=ease(add,.03,.30)-ease(add,.77,1)}
  {@const leave=ease(add,.77,1)}
  {@const stir=part(p,.57,.95)}
  {@const spin=stir*Math.PI*4}
  {@const rad=.82*tilt}
  <g transform="translate(160 128)">{@render shallowDish(1,ease(stir,.02,.8))}</g>
  {#if leave<1}<g transform="translate({94-67*leave} {66-22*leave}) rotate({47*tilt}) scale(.59) translate(-71 0)">{@render bowl()}</g>{/if}
  {#each onion as s (s.i)}
    {@const at=.24+.36*s.i/onion.length}
    {@const slide=ease(add,at-.14,at)}
    {@const fall=part(add,at,at+.21)}
    {@const dx=(-41+30*s.x)*(1-slide)}
    {@const dy=6*s.y*(1-slide)}
    {@const landedX=mix(126+19*s.x,160+113*(s.x*Math.cos(spin)-s.y*Math.sin(spin)),ease(stir,0,.60))}
    {@const landedY=mix(126+10*s.y,128+32*(s.y*Math.cos(spin)+s.x*Math.sin(spin)),ease(stir,0,.60))}
    <g transform="translate({mix(94+dx*Math.cos(rad)-dy*Math.sin(rad),landedX,fall)} {mix(66+dx*Math.sin(rad)+dy*Math.cos(rad),landedY,fall*fall)}) rotate({s.angle+spin*40}) scale(.67)">{@render onionBit()}</g>
  {/each}
  {#each paprika as x,i (x)}
    {@const t=4*part(p,.275,.565)-i}
    {#if p>=.275 && t>=0 && stir<.74}<g opacity={1-ease(stir,0,.74)}>{@render powder(Math.min(1,t),x,128+(i%2)*6,'#b8492c')}</g>{/if}
  {/each}
  {#if p>.552 && p<.99}<g opacity={ease(p,.552,.58)-ease(p,.955,.99)}>
    <WoodenSpoon x={160-51*Math.cos(spin)} y={129+12*Math.sin(spin)-35*(1-ease(p,.552,.59))-33*ease(p,.95,.99)} angle={21+24*Math.sin(spin)}/>
  </g>{/if}
{/snippet}

{#snippet turns(clock:number,cream=0,undercoat=0)}
  {#each batch as s,i (s)}
    {@const f=part(clock-i)}
    {@const grip=ease(f,.06,.19)-ease(f,.80,.94)}
    {@const flip=ease(f,.22,.77)}
    {@const lift=Math.sin(flip*Math.PI)}
    {@const y=s.y-16*lift}
    {@const color=ease(f,.45,.82)}
    {@const poured=undercoat*ease(cream,(s.x+112)/298,(s.x+152)/298)}
    {@const scored=undercoat?flip>=.5:flip<.5}
    <g transform="translate({s.x} {y}) rotate({s.angle+6*lift}) scale(.79 {.67*(1-.83*lift)*(scored?1:-1)})">
      {@render joint(scored?3:0,undercoat?1:color,undercoat?Math.max(.5*poured,color):0)}
    </g>
    {#if f>0 && f<1}<g transform="translate({s.x} {y-2-17*(1-grip)}) rotate(-8) scale(.73)" opacity={ease(f,0,.08)-ease(f,.92,1)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{/snippet}

{#snippet coating(creamy:boolean)}
  {@const pour=creamy?part(p,.025,.465):0}
  {@const travel=ease(pour,.21,.76)}
  {@const spread=ease(pour,.245,.88)}
  {@const tilt=ease(pour,0,.20)-ease(pour,.79,.96)}
  {@const lipX=103+134*travel}
  {@const out=ease(pour,.86,1)}
  {@const clock=batchClock(part(p,creamy?.46:.02,creamy?.97:.76),batch.length)}
  <g transform="translate(160 129)">
    {@render shallowDish(1,1,1)}
    {#if creamy && spread>0}
      <clipPath id="{id}-mouth"><ellipse rx="129" ry="40"/></clipPath>
      <g clip-path="url(#{id}-mouth)"><ellipse cx={mix(-57,0,spread)} cy="-2" rx={145*spread} ry={45*Math.sqrt(spread)} fill={spiceColor} stroke="none"/></g>
    {/if}
    {@render turns(clock,spread,Number(creamy))}
  </g>
  {#if creamy && pour<1}
    {@const head=part(pour,.14,.245)}
    {@const tail=part(pour,.77,.87)}
    {#if head>tail}<path d="M{lipX} 76 Q{lipX+4} 93 {lipX+1} 128" stroke={spiceColor} stroke-width="8" fill="none" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({lipX+33*out} {76-35*out}) rotate({44*tilt}) scale(.66) translate(-71 0)" opacity={1-out}>{@render bowl()}{@render yogurtSurface(1,1-ease(pour,.14,.79))}</g>
  {/if}
  {#if !creamy && p>.75}<g opacity={ease(p,.75,.81)}>{@render timer('10 min',part(p,.78,.98))}</g>{/if}
{/snippet}

{#snippet dollop(which:number)}
  {#if which===0}{#each aromatics as a (a)}<g transform="translate({a[0]} {a[1]}) rotate({a[2]})">{@render shreds()}</g>{/each}
  {:else}{@render garlicMash()}{/if}
{/snippet}

{#snippet yogurtMix()}
  {@const stir=part(p,.62,.96)}
  {@const angle=4.5*Math.PI*stir}
  {@const blend=ease(stir,.02,.81)}
  <g transform="translate(159 124) scale(1.38 1.15)">{@render bowl()}{@render yogurtSurface(blend)}</g>
  {#each [0,1] as i (i)}
    {@const f=part(p,.017+.14*i,.18+.14*i)}
    {@const land=part(f,.34,.61)}
    {@const enter=ease(f,0,.24)}
    {@const leave=ease(f,.67,1)}
    {@const x=118+35*i}
    {#if p>=.017+.14*i && leave<1}<g transform="translate({x-20*(1-enter)+35*leave} {71-22*(1-enter)-25*leave}) rotate({-37*ease(f,.22,.47)}) scale(.76)" opacity={enter-leave}>{@render spoon()}</g>{/if}
    {#if p>=.017+.14*i && blend<1}<g transform="translate({x-20*(1-enter)-9*land+14*stir} {68-22*(1-enter)+54*land*land}) scale({.73*(1-blend)})" opacity={enter*(1-blend)}>{@render dollop(i)}</g>{/if}
  {/each}
  {#each spices as color,i (color)}
    {@const t=4*part(p,.30,.62)-i}
    {#if p>=.30 && t>=0 && blend<1}<g opacity={1-blend}>{@render powder(Math.min(t,1),127+i*20,126+(i%2)*4,color,i>1)}</g>{/if}
  {/each}
  {#if p>.605 && p<.99}<g opacity={ease(p,.605,.63)-ease(p,.958,.99)}><WoodenSpoon x={159+47*Math.sin(angle)} y={123+8*Math.cos(angle)-33*(1-ease(p,.605,.64))-40*ease(p,.96,.99)} angle={27+19*Math.sin(angle)}/></g>{/if}
{/snippet}

{#snippet refrigerate()}
  {@const seal=ease(p,.025,.26)}
  {@const reveal=ease(p,.255,.44)}
  {@const stow=ease(p,.44,.69)}
  {@const close=ease(p,.705,.85)}
  <clipPath id="{id}-cabinet"><path d="M150 0H281V59H276V199H150Z"/></clipPath>
  <g transform="translate({178*(1-reveal)} 0)" clip-path="url(#{id}-cabinet)">{@render fridge()}</g>
  <g transform="translate({mix(mix(160,84,reveal),218,stow)} {mix(129,122,stow)-15*Math.sin(Math.PI*stow)}) scale({mix(mix(1,.56,reveal),.32,stow)})">
    {@render shallowDish(1,1,1,1)}{@render brood()}
    <g transform="translate({14*(1-seal)} {-53*(1-seal)}) scale(1.9 2.13)" opacity={.45+.55*seal}>{@render film()}</g>
  </g>
  {@const edge=mix(308,157,close)}
  <g transform="translate({178*(1-reveal)} 0)">
    <path d="M276 60 L{edge} {60+12*(1-close)} V{173+11*(1-close)} L276 173Z" fill="#c7d7cc" stroke="#79918e"/>
    {#if edge>276}<path d="M277 106l{edge-278} {9*(1-close)}v7l{278-edge} {-9*(1-close)}Z M277 139l{edge-278} {9*(1-close)}v7l{278-edge} {-9*(1-close)}Z" fill="#b2c7bd" stroke="#98ada5"/>
    {:else}<path d="M{edge+10} 74v18" stroke="#79908d" stroke-width={3.5*close}/>{/if}
  </g>
  <g transform="translate(35 37)" opacity={ease(p,.71,.83)}>{@render timer('1–24 h',part(p,.76,.98))}</g>
{/snippet}

{#if step===3}{@render lemonMix()}{:else if step===5}{@render coating(false)}{:else if step===9}{@render yogurtMix()}{:else if step===10}{@render coating(true)}{:else if step===11}{@render refrigerate()}{/if}
