<svelte:options namespace="svg" />

<script lang="ts">
  import BeefCut from './BeefStroganoffPrep.svelte';
  import BroccoliPrep from './PastaWithPorkAndBroccoliInMushroomSauceBroccoli.svelte';
  import GarlicPrep from './FalafelPitaPrep.svelte';
  import Bowls from './BeefAndBroccoliStirFryBowls.svelte';
  import WokPrep from './BeefAndBroccoliStirFryWokPrep.svelte';
  import Wok from './BeefAndBroccoliStirFryWok.svelte';
  import { broccoli, greens, water } from './BeefAndBroccoliStirFryFood.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { timer } from './PadThai.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  let {step, progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
</script>

<g stroke="#42382e" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}<g transform="translate(0 6)"><BeefCut step={4} progress={p} /></g>
  {:else if step===2 || step===3 || step===4 || step===7}<Bowls {step} progress={p} />
  {:else if step===5}
    <!-- Begin at the branch-cutting phase of the existing scene, after its separate trim and rinse. -->
    <BroccoliPrep step={1} progress={.44+.56*p} />
  {:else if step===6}<GarlicPrep step={4} progress={p} />
  {:else if step===8}
    {@const load=part(p,.035,.525)}
    {@const cook=ease(p,.50,.96)}
    <g transform="translate(164 119) scale(1.13) translate(-160 -112)">
      {@render burner(160,166,.9)}<SoupVessel fill={water}/>
    </g>
    {#if load<1}<g transform={tipPose(load,130,62,47,67)}>{@render plate()}</g>{/if}
    {#each greens as s,i (s)}
      {@const landed=ease(load,.24+.36*i/5,.43+.36*i/5)}
      {@const bob=landed*Math.sin(16*p+i)}
      <g transform="{feedPose(load,130,62,47,s[0]/66,s[1]/13,i/5,164+.91*s[0]+bob,118+.62*s[1]+bob)} rotate({s[2]+2*bob}) scale({mix(.78,.68,cook)})" opacity={1-.1*landed}>{@render broccoli(cook)}</g>
    {/each}
    <g transform="translate(164 119) scale(1.08)">{@render ripples(p,.96)}</g>
    {@render steam(170,97,p)}
    {#if cook>0}<g opacity={ease(p,.50,.56)}>{@render timer('≈2 min',cook)}</g>{/if}
  {:else if step===9}
    {@const pour=part(p,.02,.78)}
    {@const emptied=ease(pour,.19,.76)}
    {@const shake=part(p,.72,.95)}
    {@const dx=5*Math.sin(shake*4*Math.PI)*Math.sin(shake*Math.PI)}
    {@const cy=115-3*Math.abs(dx)/5}
    {@render basin()}
    {#each [-33,-17,0,17,33] as offset,i (offset)}
      {@render stream(`M${170+offset} ${cy+39-offset*offset*.006} q.5 9 2 ${169-cy-39+offset*offset*.006}`,.22+i*.021,.91-i*.02,pour,water,2.4)}
    {/each}
    <g transform="translate({170+dx} {cy})">{@render colander()}</g>
    {#if pour<1}
      <g transform="{tipPose(pour,132,64,48,65)} translate(-160 -112)">
        <SoupVessel fill="#837668"/>
        <clipPath id="{id}-pot"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
        <rect x={99+123*emptied} y="95" width="124" height="34" fill={water} stroke="none" clip-path="url(#{id}-pot)" />
      </g>
    {/if}
    {@render stream('M132 64 Q149 71 160 114',.16,.77,pour,water,6)}
    {#each greens as s,i (s)}
      {@const landing=ease(pour,.24+.36*i/5,.43+.36*i/5)}
      <g transform="{feedPose(pour,132,64,48,s[0]/66,s[1]/13,i/5,170+dx+s[0]*.78,cy+s[1]*.6-2)} rotate({s[2]}) scale({mix(.48,.72,landing)})">{@render broccoli(1)}</g>
    {/each}
    {#each [-16,21,-4] as x,i (x)}
      {@const drip=part(p,.72+i*.06,.80+i*.06)}
      {#if drip>0 && drip<1}<ellipse cx={170+x} cy={cy+42+13*drip*drip} rx="1.5" ry="2.5" fill={water} stroke="none" />{/if}
    {/each}
    <g opacity={.55}>{@render steam(167,89,p)}</g>
  {:else if step===10 || step===11}<WokPrep action={step===10?'heat':'oil'} progress={p}/>
  {:else if step>=12 && step<=16}<Wok {step} progress={p} />{/if}
</g>
