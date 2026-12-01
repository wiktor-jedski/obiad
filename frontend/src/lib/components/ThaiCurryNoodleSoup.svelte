<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import LaksaPrep from './LaksaKingPrawnNoodlesPrep.svelte';
  import BasilPrep from './RigatoniWithFennelSausageSaucePesto.svelte';
  import { board, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { chilli } from './TofuStirFryFood.svelte';
  import Hob from './ThaiCurryNoodleSoupHob.svelte';
  import Serve from './ThaiCurryNoodleSoupServe.svelte';

  let { step, progress }: { step: number; progress: number } = $props();
  const id = $props.id();
  const edges = [82, 96, 110, 124, 138, 152, 166, 180, 194, 208, 222, 237];
  const leftEdges = edges.slice(0, -1);
</script>

{#snippet onion(t: number)}
  {@const cuts = edges.length - 2}
  {@const time = cuts * part(t, .025, .94)}
  {@const n = Math.min(cuts - 1, Math.floor(time))}
  {@const f = time - n}
  {@const done = n + Number(f >= .53)}
  <defs>
    <linearGradient id="{id}-green"><stop stop-color="#fcf3d9"/><stop offset=".28" stop-color="#dce7b9"/><stop offset=".56" stop-color="#96bd71"/><stop offset="1" stop-color="#458453"/></linearGradient>
    <g id="{id}-stalk" stroke="#628351" stroke-width="1.35">
      <path d="M83 146 Q84 140 95 141 Q112 143 135 143 Q175 141 232 138 Q226 143 188 146 L152 149 L119 149 Q106 149 96 152 Q84 155 83 146Z" fill="url(#{id}-green)"/>
      <path d="M145 145 Q184 143 235 151 Q214 154 173 149 L148 150Z" fill="#77a65e"/>
      <path d="M88 145 Q94 142 101 144 M108 145 L128 146" fill="none" stroke="#fff8df"/>
    </g>
    <clipPath id="{id}-rest"><rect x={edges[done]} y="136" width={238-edges[done]} height="20"/></clipPath>
  </defs>
  {#if done < cuts}<use href="#{id}-stalk" clip-path="url(#{id}-rest)"/>{/if}
  {#each leftEdges as left, i (left)}
    {#if i < done || done === cuts}
      {@const released = ease(time, Math.min(i,cuts-1)+.53, Math.min(i,cuts-1)+.85)}
      {@const mid = (left+edges[i+1])/2}
      {@const dx = (i === cuts ? 4 : -(cuts-i)*2.1)*released}
      <g transform="translate({dx} {(i%2 ? 1 : -1)*1.8*released})">
        {#if released < 1}
          <clipPath id="{id}-slice{i}"><rect x={left} y="136" width={edges[i+1]-left} height="20"/></clipPath>
          <use href="#{id}-stalk" clip-path="url(#{id}-slice{i})" opacity={1-released}/>
        {/if}
        <g transform="translate({mid} 146.5) rotate({(i%3-1)*15*released}) scale({1.02+.18*released} 1.36)" opacity={released}>{@render ring(i<3 ? 0 : 1+i%2)}</g>
      </g>
    {/if}
  {/each}
  {#if t < 1}
    {@const depth = part(f,.08,.53)-ease(f,.59,.82)}
    <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({mix(edges[n+1],edges[Math.min(cuts,n+2)],ease(f,.82,1))} {121+31*depth}) rotate(-105) scale(.66) translate(48 22)"/></g>
  {/if}
{/snippet}

<g stroke="#42382e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1}
    <LaksaPrep step={2} {progress}/>
  {:else if step === 2}
    <BasilPrep step={24} {progress}/>
  {:else if step === 3}
    {#if progress < .43}
      {@render board()}
      <g transform="translate(181 122) scale(1.40 1.57)">{@render chilli(false)}</g>
    {:else}
      <LaksaPrep step={1} progress={part(progress,.43,1)}/>
    {/if}
    {@render onion(part(progress,0,.43))}
  {:else if step >= 4 && step <= 9}
    <Hob {step} {progress}/>
  {:else if step === 10 || step === 11}
    <Serve {step} {progress}/>
  {/if}
</g>
