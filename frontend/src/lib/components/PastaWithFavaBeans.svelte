<svelte:options namespace="svg" />

<script lang="ts">
  import FavaBeans from './FavaBeans.svelte';
  import { beans, skin } from './FavaFood.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import Pasta from './PastaWithFavaBeansPasta.svelte';
  import Prep from './PastaWithFavaBeansPrep.svelte';
  import Pan from './PastaWithFavaBeansPan.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const tau = 2 * Math.PI;
  const id = $props.id();
</script>

{#snippet rinse()}
  {@const run = ease(p,.08,.2)-ease(p,.78,.9)}
  {@const swing = Math.sin(tau*2*ease(p,.16,.82))*run}
  {@const x = 162 + 27*swing}
  {@render basin()}
  {#each [-38,-22,-9,7,23,37] as dx,i (dx)}
    {@const wet = run*(.76+.22*Math.sin(40*p+i))}
    <path d="M{x+dx} {147-dx*dx*.007} q{dx*.09} 11 {dx*.11} 20" fill="none" stroke="#8abfcd" stroke-width={2.2*wet} opacity={wet} />
  {/each}
  <g transform="translate({x} 117) rotate({3*swing}) scale(1.08)">
    {@render colander()}
    {#each beans as b (b.i)}
      <g transform="translate({b.x*.61+1.6*run*Math.sin(p*21+b.i)} {b.y*.39-2}) rotate({b.a+3*swing}) scale(.61)">{@render skin()}</g>
    {/each}
  </g>
  {@render shower(162,40,63,run)}
  {#each [-1,1] as side (side)}
    <path d="M{159+side*6} 111 q{side*5} -5 {side*9} -4" stroke="#cce8e7" fill="none" opacity={run} />
  {/each}
{/snippet}

{#snippet checkBeans()}
  {@const lift = ease(p,0,.12)}
  {@const dip = ease(p,.11,.22)}
  {@const carry = ease(p,.23,.44)}
  {@const present = ease(p,.71,.90)}
  {@const withdraw = ease(p,.91,.995)}
  {@const sx = mix(mix(116,214,carry),253,present)}
  {@const sy = mix(mix(121,98,carry)-31*Math.sin(carry*Math.PI),125,present)-16*Math.sin(present*Math.PI)}
  {@const flow = ease(p,.43,.50)-ease(p,.67,.73)}
  <g transform="translate(116 121) scale(.9) translate(-160 -112)">
    {@render burner(160,166,.55)}<SoupVessel fill="#a3c6c7" />
    <g transform="translate(160 111)">{@render ripples(p,.63)}</g>
  </g>
  {#each beans.slice(2) as b (b.i)}<g transform="translate({116+b.x*.56} {121+b.y*.48}) rotate({b.a}) scale(.53)">{@render skin()}</g>{/each}
  <g opacity={.65}>{@render steam(98,98,p)}</g>
  <g transform="translate(237 142) scale(.56 .34) translate(-160 -165)">{@render basin()}</g>
  <g transform="translate(254 130) scale(.51 .57)">{@render plate()}</g>
  <g opacity={ease(p,.08,.14)*(1-withdraw)} transform="translate({sx+14*withdraw} {sy-32*(1-dip)-25*withdraw}) rotate(-10) scale(1.13)">{@render spoon()}</g>
  <g transform="translate({sx} {sy-3})">
    <g transform="translate(-6 -.4) rotate(-17) scale(.63)">{@render skin()}</g>
    <g transform="translate(9 -1.6) rotate(14) scale(.38)">{@render skin()}</g>
  </g>
  <g transform="translate(116 121) scale(.6 .48) translate(-146 -120)">{@render cover(lift,1)}</g>
  {@render shower(217,37,48,flow)}
  {#each [-11,5,14] as dx (dx)}<path d="M{214+dx} 104 q2 8 1 17" fill="none" stroke="#98c9d1" opacity={flow} />{/each}
{/snippet}

{#snippet drainBeans()}
  {@const tip = ease(p,.035,.23)-ease(p,.61,.77)}
  {@const angle = .66*tip}
  {@const lx = 171+44*tip}
  {@const ly = 121-23*tip}
  {@const emptied = ease(p,.19,.59)}
  {@const rinse = ease(p,.68,.75)-ease(p,.90,.98)}
  {@const runoff = ease(p,.21,.27)-ease(p,.56,.64)+rinse}
  <g transform="translate(236 161) scale(.60 .89) translate(-160 -161)">{@render basin()}</g>
  {#each [-27,-12,5,21] as dx (dx)}
    <path d="M{223+dx} {169-dx*dx*.007} v9" stroke="#90bdc9" stroke-width="2.3" opacity={runoff} />
  {/each}
  <g transform="translate(223 141) scale(.8)">{@render sieve()}</g>
  <g transform="translate({lx} {ly}) rotate({angle*180/Math.PI}) scale(.9) translate(-221 -112)">
    <SoupVessel fill="#807968" />
    <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60.4" ry="14.8" /></clipPath>
    <rect x={99+123*emptied} y="96" width="123" height="32" fill="#a3c6c7" stroke="none" clip-path="url(#{id}-water)" />
  </g>
  {@render stream(`M${lx} ${ly} Q${lx+5} ${ly+6} 222 139`,.19,.60,p,'#95c3cc',5.6)}
  {#each beans as b (b.i)}
    {@const release = .24+.019*b.i}
    {@const slip = 1-ease(p,release-.14,release)}
    {@const fall = part(p,release,release+.13)}
    {@const dx = (-55+b.x*.56)*slip}
    {@const dy = b.y*.48*slip}
    {@const x = lx+dx*Math.cos(angle)-dy*Math.sin(angle)}
    {@const y = ly+dx*Math.sin(angle)+dy*Math.cos(angle)}
    <g transform="translate({mix(x,223+b.x*.47,fall)} {mix(y,138+b.y*.35,fall*fall)}) rotate({b.a}) scale(.53)">{@render skin()}</g>
  {/each}
  {@render shower(233,54,69,rinse)}
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render rinse()}
  {:else if step===2}<FavaBeans step={1} progress={p*.86} />
  {:else if step===3}{@render checkBeans()}
  {:else if step===4}{@render drainBeans()}
  {:else if step===5}<FavaBeans step={3} progress={p} />
  {:else if step===6 || step===11}<Pasta {step} progress={p} />
  {:else if step>=7 && step<=10}<Prep {step} progress={p} />
  {:else if step>=12 && step<=17}<Pan {step} progress={p} />{/if}
</g>
