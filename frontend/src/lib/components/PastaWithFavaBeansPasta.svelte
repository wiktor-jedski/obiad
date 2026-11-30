<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  export const noodles = sites(15);
  export { ribbon };
</script>
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
</script>

<!-- Broad egg ribbons have a lit upper edge and a darker return fold. Dry coils open in the water. -->
{#snippet ribbon(i: number, soft = 1)}
  {@const u = soft}
  {@const w = i%3-1}
  {@const d = `M${-13-15*u} ${2+2*w} C${-23-8*u} ${-6-4*u} ${-1-12*u} ${-15+u} ${11+6*u} ${-10+4*u} C${26+6*u} ${-6+w} ${8+11*u} ${9+2*u} ${-7+2*u} ${6+w} C${-22-4*u} ${4+3*u} ${-18+3*u} ${-5+4*u} ${-2+2*u} ${-6+3*u} Q${10+6*u} ${-8+8*u} ${12+16*u} ${-3+5*u}`}
  <g fill="none" stroke-linecap="butt" stroke-linejoin="round">
    <path {d} stroke="#a77b3f" stroke-width="5.1" />
    <path {d} stroke={i%3===0 ? '#f4cd7f' : i%3===1 ? '#f6d894' : '#e8b767'} stroke-width="3.8" />
    <path {d} transform="translate(0 -.65)" stroke="#fff0bf" stroke-width=".86" />
  </g>
{/snippet}

{#snippet cook()}
  {@const t = part(p,.12,.76)}
  {@const soften = ease(p,.45,.93)}
  {@const season = part(p,.01,.21)}
  <g transform="translate(164 121) scale(1.13) translate(-160 -112)">
    {@render burner(160,166,.84)}<SoupVessel fill="#9ac2c5" />
  </g>
  {#if t<1}<g transform={tipPose(t,132,64,46,65)}>{@render plate()}</g>{/if}
  {#each noodles as s (s.i)}
    {@const group = Math.floor(s.i/5)}
    {@const layer = s.i%5}
    {@const dryX = (group-1)*.76 + Math.cos(layer*2.4)*.10}
    {@const dryY = group===1 ? -.56+layer*.15 : -.15+layer*.15}
    {@const afloat = part(t,.24+group*.18,.43+group*.18)}
    {@const wave = Math.sin(p*15+s.i)*afloat}
    {@const dx = 164+mix((group-1)*31+s.x*4,s.x*42,soften)+1.2*wave}
    {@const dy = 121+mix((group===1?-6:3)+layer*.65,s.y*7,soften)+wave}
    <g transform="{feedPose(t,132,64,46,dryX,dryY,group/2,dx,dy)} rotate({mix((layer-2)*5,s.angle*.3,soften)}) scale({.73+.16*afloat})" opacity={1-.12*afloat}>
      {@render ribbon(s.i,soften)}
    </g>
  {/each}
  {#if season<1}
    {@render salt(211,67,season)}
    {#each [0,1,2,3,4,5] as i (i)}
      {@const fall = part(season,.08+i*.087,.46+i*.087)}
      {#if fall>0 && fall<1}<path d="m-1.6 0 1.7 -1.6 1.6 1.7 -1.7 1.3Z" transform="translate({211-(15+4*i)*fall} {67+53*fall*fall})" fill="#fff9e6" stroke="#a29377" stroke-width=".6" />{/if}
    {/each}
  {/if}
  <g transform="translate(164 121) scale(1.13)">{@render ripples(p,.88)}</g>
  {@render steam(170,97,p)}
{/snippet}

{#snippet drain()}
  {@const t = part(p,.025,.97)}
  {@const drained = ease(t,.18,.76)}
  {@render basin()}
  {#each [-38,-19,0,17,34] as dx,i (dx)}
    {@render stream(`M${179+dx} ${158-dx*dx*.007} q${dx*.06} 5 ${dx*.11} 13`,.25+i*.013,.90-i*.012,t,'#93c4d2',2.4)}
  {/each}
  <g transform="translate(179 123) scale(.93)">{@render colander()}</g>
  {#if t<1}
    <g transform="{tipPose(t,141,75,48,65)} translate(-160 -112)">
      <SoupVessel fill="#857b69" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+123*drained} y="95" width="124" height="34" fill="#a8c7c3" stroke="none" clip-path="url(#{id}-water)" />
    </g>
  {/if}
  {@render stream('M141 75 Q150 83 152 119',.16,.736,t,'#9cc9ce',6.5)}
  {@render stream('M140 75 Q148 83 150 118',.16,.736,t,'#e1eeea',1.5)}
  {#each noodles as s (s.i)}
    {@const order = s.i/(noodles.length-1)}
    {@const slide = ease(t,.24+.36*order,.43+.36*order)}
    <g transform="{feedPose(t,141,75,48,s.x*.83,s.y,order,179+s.x*32,120+s.y*6)} rotate({s.angle*.3+12*(1-slide)*ease(t,.04,.24)}) scale({.67+.12*slide})">
      {@render ribbon(s.i)}
    </g>
  {/each}
  <g opacity={.55+.25*drained}>{@render steam(166,99,p)}</g>
{/snippet}

{#if step===6}{@render cook()}{:else if step===11}{@render drain()}{/if}
