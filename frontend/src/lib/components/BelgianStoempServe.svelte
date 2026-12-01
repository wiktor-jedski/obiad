<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Skillet from './Skillet.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cover } from './ChickenCouscousTools.svelte';
  import { stoemp, link, links, onions, onion, liquor, drippings, gravy } from './BelgianStoempFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const plates=[83,234];
  const liftLink=(i:number)=>part(p,.50+.20*i,.75+.20*i);
  const ladlePass=(i:number)=>part(p,.015+i*.44,.448+i*.44);
</script>

{#snippet pan(t:number,left:number)}
  <g transform="translate(221 {65-111*t}) scale(.55) translate(-146 -120)">
    <Skillet metalHandle />{@render drippings(1)}
    <g transform="translate(146 120) scale({.72+.28*left} {.77+.23*left}) translate(-146 -120)">
      {@render liquor(1,1)}
      {#each onions as s (s.i)}
        {#if s.i<18+8*left}<g transform="translate({146+62*s.x} {120+13*s.y}) rotate({s.angle*.72})">{@render onion(1,1)}</g>{/if}
      {/each}
    </g>
  </g>
{/snippet}
{#snippet dressed(amount:number)}
  {#if amount>0}
    <g transform="translate(2 0) scale({Math.sqrt(amount)} {amount})">
      <path d="M-7 -4 Q1 -5 9 -3 Q18 -6 25 -2 Q34 0 29 4 Q26 7 15 6 Q7 9 0 6 Q-9 8 -16 5 Q-23 5 -24 2 Q-25 -1 -18 0 Q-12 1 -7 -4Z" fill={gravy} stroke="#86522e" stroke-width="1.25" />
      <g transform="translate(13 3) rotate(14) scale(.6 .46)">{@render onion(1,1)}</g>
      <g transform="translate(-12 3) rotate(-17) scale(.52 .43)">{@render onion(1,1)}</g>
    </g>
  {/if}
{/snippet}
{#snippet onTop(amount:number)}
  {#if amount>0}
    <g transform="translate(2 -12) scale({Math.sqrt(amount)} {amount})">
      <path d="M-4 -5 Q-1 -8 3 -5 Q7 -3 6 1 Q5 4 9 6 L11 8 Q8 10 5 7 Q2 5 2 2 Q3 0 0 -1 Q-4 -1 -4 -5Z" fill={gravy} stroke="#86522e" stroke-width="1" />
      <path d="M-1 -5 q3 0 4 3" fill="none" stroke="#e1b779" stroke-width="1.4" />
    </g>
  {/if}
{/snippet}
{#snippet plating()}
  {@const clear=ease(p,.39,.53)}
  {@const unlid=ease(p,.40,.55)}
  {#if clear<1}<g transform="translate(88 {65-97*clear}) scale(.68) translate(-160 -112)" opacity={1-clear}>
    <SoupVessel />
    {#each [-25,24] as x,i (x)}
      {@const scoop=ease(p,.06+.19*i,.11+.19*i)}
      {#if scoop<1}<g transform="translate({160+x} 108) scale({.95*(1-scoop)} {.89*(1-scoop)})">{@render stoemp()}</g>{/if}
    {/each}
  </g>{/if}
  {@render pan(0,1)}
  {#each plates as cx,i (cx)}
    {@const m=part(p,.02+.19*i,.23+.19*i)}
    {@const reach=ease(m,0,.24)}
    {@const scoop=ease(m,.19,.40)}
    {@const fly=ease(m,.36,.83)}
    {@const out=ease(m,.84,1)}
    {@const x=mix(88+(i?16:-17),cx,fly)}
    {@const y=mix(62,143,fly)-13*Math.sin(Math.PI*fly)}
    <g transform="translate({cx} 148) scale(1.09 1.13)">{@render plate()}</g>
    {#if m>0 && out<1}<g transform="translate({x+22*(1-reach)+30*out} {y-23*(1-reach)-18*out}) scale(.87)" opacity={Math.min(1,4*reach)*(1-out)}>{@render spoon()}</g>{/if}
    {#if scoop>0}<g transform="translate({x} {y}) scale({scoop*mix(.64,1.30,fly)} {scoop*mix(.61,1.10,fly)})">{@render stoemp()}</g>{/if}
  {/each}
  {#each plates as cx,i (cx)}
    {@const src=links[i]}
    {@const t=liftLink(i)}
    {@const carry=ease(t,.17,.80)}
    {@const hold=ease(t,0,.17)-ease(t,.81,1)}
    {@const x=mix(221+.55*(src[0]-146),cx,carry)}
    {@const y=mix(65+.55*(src[1]-120),135,carry)-23*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({mix(src[2],-8,carry)}) scale({mix(.517,.89,carry)} {mix(.468,.82,carry)})">{@render link(id+'-plating'+i,1)}</g>
    {#if hold>0}<g transform="translate({x} {y-21*(1-hold)}) scale(.70)" opacity={Math.min(1,4*hold)}>{@render tongs(1-hold)}</g>{/if}
  {/each}
  <g transform="translate(221 65) scale(.55) translate(-146 -120)">{@render cover(unlid,.63)}</g>
{/snippet}
{#snippet finish()}
  {@const present=ease(p,.89,.995)}
  {@const left=1-.5*(ease(ladlePass(0),.10,.22)+ease(ladlePass(1),.10,.22))}
  {@render pan(present,left)}
  {#each plates as cx,i (cx)}
    {@const t=ladlePass(i)}
    {@const sauce=ease(t,.61,.84)}
    <g transform="translate({cx} {143-27*present}) scale({1+.045*present})">
      <g transform="translate(0 5) scale(1.09 1.13)">{@render plate()}</g>
      <g transform="scale(1.30 1.10)">{@render stoemp()}</g>
      {@render dressed(sauce)}
      <g transform="translate(0 -8) rotate(-8) scale(.89 .82)">{@render link(id+'-served'+i,1)}</g>
      {@render onTop(sauce)}
      <g transform="translate(2 -26)">{@render steam(p,.35+.50*present)}</g>
    </g>
  {/each}
  {#each plates as cx,i (cx)}
    {@const t=ladlePass(i)}
    {@const dip=ease(t,.01,.15)}
    {@const fill=ease(t,.13,.22)}
    {@const carry=ease(t,.22,.53)}
    {@const pour=ease(t,.52,.65)}
    {@const drain=ease(t,.58,.82)}
    {@const out=ease(t,.84,1)}
    {@const x=mix(235,cx+3,carry)+16*out}
    {@const y=mix(62,94,carry)-17*(1-dip)-22*Math.sin(Math.PI*carry)-36*out}
    {@const head=part(t,.55,.63)}
    {@const tail=part(t,.79,.87)}
    {#if t>0 && out<1}
      {#if head>tail}<path d="M{x} {y} Q{x+3} {y+11} {cx+2} 131" fill="none" stroke={gravy} stroke-width="4.7" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
      {#each [-1,1] as strip,k (strip)}
        {@const drop=part(t,.64+.069*k,.75+.069*k)}
        {#if fill>0 && drop<1}<g transform="translate({mix(x-7+7*pour,cx+strip*4,drop)} {mix(y,130,drop*drop)}) rotate({24*pour+46*drop}) scale({.43*fill})">{@render onion(1,1)}</g>{/if}
      {/each}
      <g transform="translate({x} {y}) rotate({32*pour}) scale(.80)" opacity={Math.min(1,4*dip)*(1-out)}><KitchenLadle full={fill*(1-drain)} liquid={gravy} /></g>
    {/if}
  {/each}
{/snippet}

{#if step===18}{@render plating()}{:else if step===19}{@render finish()}{/if}
