<svelte:options namespace="svg" />
<script lang="ts">
  import Prep from './SpicyArrabiataPennePrep.svelte';
  import Pan from './SpicyArrabiataPennePan.svelte';
  import Pasta from './PastaWithMincedMeatAndSpinachPasta.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { seasoningBit } from './ChiliConCarneFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { feedPose, tipPose, tubes, penne } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crystals=sites(18);
</script>

{#snippet saltedWater()}
  {@const boil=ease(p,.08,.51)}
  {@const salt=part(p,.48,.96)}
  {@const enter=ease(salt,0,.19)-ease(salt,.75,.98)}
  <g transform="translate(161 119) scale(1.19 1.05) translate(-160 -112)">
    {@render burner(160,168,.48+.41*boil)}<SoupVessel fill="#92bdc1" />
    <g transform="translate(160 112)">{@render ripples(p,boil)}</g>
  </g>
  <g transform="translate(182 94)">{@render steam(p,.82*boil)}</g>
  {#if salt>0 && salt<1}
    {@const tip=ease(salt,.17,.43)}
    {@const x=153+78*(1-enter)}
    {@const y=65-26*(1-enter)}
    <g opacity={Math.min(1,4*enter)}>
      <g transform="translate({x} {y}) rotate({-37*tip})">{@render spoon()}</g>
      {#each crystals as s (s.i)}
        {@const release=.27+.017*s.i}
        {@const fall=part(salt,release,release+.19)}
        {@const slip=ease(salt,release-.09,release)}
        <g transform="translate({mix(x+mix(8*s.x,-10,slip),145+32*s.x,fall)} {mix(y+2.7*s.y*(1-slip)+3*slip,118+7*s.y,fall*fall)}) rotate({s.angle})" opacity={1-ease(salt,release+.18,release+.24)}>{@render seasoningBit(0)}</g>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet drain()}
  {@const t=part(p,.015,.94)}
  {@const empty=ease(t,.21,.76)}
  {@render basin()}
  {#if t<1}
    <g transform="{tipPose(t,132,67,48,65)} translate(-160 -112)">
      <SoupVessel fill="#806e60" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+123*empty} y="96" width="124" height="33" fill="#adcac2" stroke="none" clip-path="url(#{id}-water)" />
    </g>
  {/if}
  {@render stream('M132 67 Q148 76 151 111',.19,.77,t,'#a4ced0',7)}
  {@render stream('M131 68 Q146 79 150 111',.19,.76,t,'#e3ead6',2)}
  {#each [-27,-15,-3,11,26] as dx,i (dx)}
    {@render stream(`M${170+dx} ${152-Math.abs(dx)*.14}q0 8 ${dx*.10} 17`,.26+i*.021,.91-i*.02,t,'#99c9ce',2.2)}
  {/each}
  <g transform="translate(170 110)">{@render colander()}</g>
  {#each tubes as s (s.i)}
    {@const order=s.i/(tubes.length-1)}
    {@const fall=ease(t,.24+.36*order,.43+.36*order)}
    <g transform="{feedPose(t,132,67,48,s.x,s.y,order,170+42*s.x,107+8*s.y-3*(1-s.x*s.x))} rotate({s.angle+35*ease(t,.04,.24)*(1-fall)}) scale({.59+.20*fall})">{@render penne(1)}</g>
  {/each}
  <g transform="translate({mix(94,172,empty)} {mix(50,87,empty)})">{@render steam(p,.61)}</g>
{/snippet}

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<Prep progress={p} />
  {:else if step===2}{@render saltedWater()}
  {:else if step===3}
    <Pasta step={11} progress={p} />
    <g opacity={ease(p,.57,.64)}>{@render timer('≈9 min',part(p,.60,.95))}</g>
  {:else if step===9}{@render drain()}
  {:else if (step>=4 && step<=8) || step===10 || step===11}<Pan {step} progress={p} />{/if}
</g>
