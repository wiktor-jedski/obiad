<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { crown } from './BroccoliCreamSoupFood.svelte';
  import { burner, ripples, stream } from './CarbonaraFood.svelte';
  import { floret } from './TofuStirFryFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { board, ease, part, mix, sieve } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const branches = [
    [128,107,-53,.73,70,111], [134,98,-27,.82,96,145], [146,93,-8,.86,127,99],
    [157,92,18,.81,155,144], [166,99,34,.90,200,107], [174,109,58,.73,238,140],
  ].map(([x,y,angle,size,tx,ty]) => ({
    x,y,angle,size,tx,ty,
    jointX:x-14*size*Math.sin(angle*Math.PI/180), jointY:y+14*size*Math.cos(angle*Math.PI/180),
  }));
  const florets = sites(branches.length);
</script>

{#snippet broccoliPrep()}
  {@const trimming = p<.21}
  {@const rinsing = !trimming && p<.44}
  {@const t = trimming?part(p,0,.21):rinsing?part(p,.21,.44):part(p,.44,1)}
  {@const trim = ease(t,.12,.55)}
  {@const free = ease(t,.55,.88)}
  {@const cuts = trimming || rinsing?0:branches.length*part(t,.015,.86)}
  {@const index = Math.min(branches.length-1,Math.floor(cuts))}
  {@const stroke = cuts-index}
  {@const clear = trimming || rinsing?0:ease(t,.86,.99)}
  {#if rinsing}
    <g transform="translate(159 124) scale(1.18 2.24) translate(-165 -171)">{@render basin()}</g>
  {:else}{@render board()}{/if}
  <defs>
    <g id="{id}-stem">
      <path d="M116 157 Q136 132 137 117 L126 109 131 105 141 112 139 103 145 99 150 113 155 102 161 105 158 117 168 112 172 117 Q157 128 147 144 L130 165 Q121 165 116 157Z" fill="#9fbc73" stroke="#63854f" stroke-width="1.7" />
      <path d="M121 156 Q141 132 146 118 M129 155 L151 128" stroke="#d5e0a4" stroke-width="2.3" fill="none" />
      <path d="M117 157 q8 1 13 7 q-10 3 -13 -7Z" fill="#c5c58b" stroke="#9b986a" stroke-width="1" />
    </g>
    <clipPath id="{id}-base"><rect x="-110" y="-130" width="220" height="130" transform="translate(131 146) rotate(30)" /></clipPath>
    <clipPath id="{id}-heel"><rect x="-45" width="90" height="50" transform="translate(131 146) rotate(30)" /></clipPath>
  </defs>
  <g transform="translate({-21*clear} {-35*clear})" opacity={1-clear}><use href="#{id}-stem" clip-path="url(#{id}-base)" /></g>
  {#if trimming}<g transform="translate({-21*free} {8*free}) rotate({-24*free} 125 156)"><use href="#{id}-stem" clip-path="url(#{id}-heel)" /></g>{/if}
  {#each branches as b,i (b.tx)}
    {@const release=ease(cuts-i,.49,.93)}
    <g transform="translate({mix(b.x,b.tx,release)} {mix(b.y,b.ty,release)-4*Math.sin(Math.PI*release)}) rotate({b.angle*(1-release)}) scale({b.size})">{@render floret()}</g>
  {/each}
  {#if trimming}
    <g opacity={1-free}><ChefKnife transform="translate({119+21*trim} {139+12*trim-23*(1-ease(t,0,.12))}) rotate(29) scale(.67) translate(48 22)" /></g>
  {:else if rinsing}
    {@render shower(128+53*ease(t,.1,.79),34,54,ease(t,0,.11)-ease(t,.8,.97))}
  {:else if t<.95}
    {@const b=branches[index]}
    {@const next=branches[Math.min(index+1,branches.length-1)]}
    {@const move=ease(stroke,.81,1)}
    {@const down=ease(stroke,.05,.49)-ease(stroke,.55,.81)}
    <g opacity={1-ease(t,.86,.95)}><ChefKnife transform="translate({mix(b.jointX,next.jointX,move)} {mix(b.jointY,next.jointY,move)-25*(1-down)}) rotate(-18) scale(.58) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet cook()}
  {@const load = part(p,.20,.74)}
  {@const cooked = ease(p,.57,.97)}
  <g transform="translate(160 119) scale(1.13) translate(-160 -112)">
    {@render burner(160,168,.91)}<SoupVessel fill="#92bdc1" />
  </g>
  {#if load<1}<g transform={tipPose(load,125,62,47,67)}>{@render plate()}</g>{/if}
  {#each florets as b (b.i)}
    {@const r=b.i/(florets.length-1)}
    {@const landed=ease(load,.24+.36*r,.43+.36*r)}
    {@const bob=landed*Math.sin(p*16+b.i)}
    <g transform="{feedPose(load,125,62,47,b.x,b.y,r,160+55*b.x+bob,116+10*b.y+bob)} rotate({b.angle+3*bob}) scale({.72-.11*cooked})" opacity={1-.14*landed}>{@render crown(cooked)}</g>
  {/each}
  <g transform="translate(160 119)">{@render ripples(p,.85)}</g>
  <g opacity={1-ease(p,.23,.33)}>{@render seasoning(part(p,0,.25),'salt',180,117,25)}</g>
  <g transform="translate(182 93)">{@render steam(p,.65+.3*cooked)}</g>
{/snippet}

{#snippet basin()}
  <ellipse cx="165" cy="171" rx="99" ry="19" fill="#b6c8c4" stroke="#7c9697" />
  <ellipse cx="165" cy="171" rx="86" ry="13" fill="#94acad" stroke="#829b9b" />
  <ellipse cx="173" cy="173" rx="12" ry="3.6" fill="#748887" stroke="#c2d1c9" />
{/snippet}

{#snippet drainAndCool()}
  {@const drain=part(p,0,.58)}
  {@const rinse=part(p,.54,.97)}
  {@const water=ease(drain,.22,.74)}
  {@const spray=ease(rinse,.07,.19)-ease(rinse,.74,.92)}
  {@render basin()}
  {#if drain<1}
    <g transform="{tipPose(drain,138,76,48,65)} translate(-160 -112)">
      <SoupVessel fill="#807369" />
      <clipPath id="{id}-water"><ellipse cx="160" cy="112" rx="60" ry="15" /></clipPath>
      <rect x={99+122*water} y="95" width="125" height="34" fill="#9ec5c8" stroke="none" clip-path="url(#{id}-water)" />
    </g>
  {/if}
  {@render stream('M138 76 Q145 85 146 118',.181,.737,drain,'#93c4d2',6.6)}
  {#each [-33,-16,1,16,30] as dx,i (dx)}
    {@render stream(`M${165+dx} ${155-Math.abs(dx)*.14} q1 7 ${dx*.08} 14`,.25+i*.025,.925-i*.02,drain,'#92c4c9',2.4)}
    {@render stream(`M${165+dx} ${155-Math.abs(dx)*.14} q-1 6 ${dx*.10} 15`,.19+i*.02,.98-i*.02,rinse,'#88bdc9',2.4)}
  {/each}
  <g transform="translate(165 118)">{@render sieve()}</g>
  {#each florets as b (b.i)}
    {@const r=b.i/(florets.length-1)}
    {@const landed=ease(drain,.24+.36*r,.43+.36*r)}
    <g transform="{feedPose(drain,138,76,48,b.x,b.y,r,165+45*b.x,115+6*b.y)} rotate({b.angle+9*(1-landed)}) scale({mix(.49,.70,landed)})">{@render crown()}</g>
  {/each}
  <g transform="translate(164 93)">{@render steam(p,.75*(1-ease(rinse,.12,.70)))}</g>
  {#if rinse>0}
    <g opacity={ease(rinse,0,.09)-ease(rinse,.9,1)}>{@render shower(135+59*ease(rinse,.13,.77),40,54,spray)}</g>
  {/if}
{/snippet}

{#if step===1}{@render broccoliPrep()}
{:else if step===2}{@render cook()}
{:else if step===3}{@render drainAndCool()}{/if}
