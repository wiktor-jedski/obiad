<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { board, bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { cream } from './CheeseBurekFood.svelte';
  import { basil } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { herb, filling, season, sites } from './ProvencalOmeletteCakeFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cuts=Array.from({length:14},(_,i)=>i);
</script>

{#snippet beat()}
  {@const soften=ease(p,.12,.43)}
  {@const pulses=3*part(p,.40,.82)}
  {@const cycle=Math.min(2,Math.floor(pulses))}
  {@const phase=pulses-cycle}
  {@const pour=ease(phase,.12,.38)-ease(phase,.59,.79)}
  {@const milk=(cycle+ease(phase,.18,.69))/3}
  {@const spin=part(p,.055,.92)*Math.PI*10}
  {@const dip=ease(p,.025,.11)-ease(p,.91,.995)}
  <g transform="translate(155 125) scale(1.20 1.08)">
    {@render bowl()}
    {#if soften<1}<g opacity={1-soften}><path d="M-36 -14l21 -9 50 4 2 20-21 8-50 -5Z" fill="#f5ebd2" stroke="#baac92"/><path d="M-36 -14l21 -9 50 4-21 8Z" fill="#fff9e6" stroke="#cfc3a7"/><path d="M14 -10v19" stroke="#cebfa1"/></g>{/if}
    {#if soften>0}<g opacity={soften}>
      {@render filling(0,49+13*milk,10+3.4*milk)}
      {#each [-1,0,1] as side (side)}<g opacity={1-milk} transform="translate({side*21} {-3+Math.abs(side)*2}) scale({.99-.34*milk} {.75-.39*milk})">{@render cream()}</g>{/each}
    </g>{/if}
    {#if pour>0}<ellipse cx="-23" cy="-2" rx={11*pour} ry="2.9" fill="#fffbed" stroke="none"/>{/if}
  </g>
  {#if p>.31 && p<.90}
    {@const arrival=ease(p,.31,.40)-ease(p,.82,.90)}
    <g transform="translate(117 {80-22*(1-arrival)}) rotate({-30-32*pour}) scale(.83) translate(27 25)" opacity={arrival}>{@render measuringCup(.87*(1-milk),'#fff9e4')}</g>
    {#if pour>0}<path d="M117 80Q118 98 127 123" fill="none" stroke="#fff6df" stroke-width={3.5*pour}/>{/if}
  {/if}
  {#if dip>0}<g transform="translate({166+19*Math.cos(spin)} {124-35*(1-dip)+4*Math.sin(spin)}) rotate({24+11*Math.cos(spin)}) scale(1.05)" opacity={Math.min(1,3*dip)}><BalloonWhisk/></g>{/if}
{/snippet}

{#snippet scissors(shut:number)}
  {#each [-1,1] as side (side)}
    <g transform="rotate({side*(18-17*shut)}) scale({side} 1)">
      <path d="M-2 -3L-2 0 -1 23Q0 28 1 32L4 1 3 -8 9 -21 6 -23Z" fill={side<0?'#c3d1d1':'#9eafb1'} stroke="#57696c" stroke-width="1.3"/>
      <ellipse cx="10" cy="-27" rx="8" ry="10" fill="none" stroke={side<0?'#bb7450':'#df9f65'} stroke-width="5.1"/>
    </g>
  {/each}
  <circle r="2.4" fill="#e2e5d9" stroke="#5d6e71" stroke-width="1.2"/>
{/snippet}

{#snippet herbs(row:number)}
  {#if row===0}
    {#each [-6,-2,2,6] as y (y)}<path d="M103 {y+1}Q145 {y-2} 186 {y+1}L216 {y+2}Q201 {y+4} 184 {y+4}Q144 {y+1} 103 {y+4}Z" fill={y<0?'#599251':'#83aa64'} stroke="#4a7548" stroke-width="1.1"/>{/each}
  {:else}<g transform="translate(159 0) scale(1.4 .62)">{@render basil()}</g>{/if}
{/snippet}

{#snippet snip()}
  {@const time=2*part(p,.035,.965)}
  {@const active=Math.min(1,Math.floor(time))}
  {@render board()}
  {#each [106,144] as y,row (y)}
    {@const cut=13*part(time-row)}
    {@const k=Math.min(12,Math.floor(cut))}
    {@const phase=cut-k}
    {@const n=k+Number(phase>=.54)}
    <defs><g id="{id}-herb{row}">{@render herbs(row)}</g></defs>
    <g transform="translate(0 {y})">
      {#if n<13}<clipPath id="{id}-uncut{row}"><rect x={103+8.2*n} y="-21" width="119" height="42"/></clipPath><use href="#{id}-herb{row}" clip-path="url(#{id}-uncut{row})"/>{/if}
      {#each cuts as c (c)}
        {#if c<n || (c===13 && n===13)}
          {@const dx=c===13?2*ease(phase,.54,.88):-2.8*(Math.max(0,k-c)+ease(phase,.54,.88))}
          {@const release=ease(cut-Math.min(c,12),.54,.88)}
          {@const jitter=(c*7+row*3)%9-4}
          <clipPath id="{id}-snip-{row}-{c}"><rect x={103+c*8.2} y="-21" width={c===13?14:8.2} height="42"/></clipPath>
          <g transform="translate({dx} {jitter*1.6*release}) rotate({jitter*8*release} {103+(c+.5)*8.2} 0)"><use href="#{id}-herb{row}" clip-path="url(#{id}-snip-{row}-{c})"/></g>
        {/if}
      {/each}
    </g>
    {#if row===active && p<.998}
      {@const close=ease(phase,.11,.54)-ease(phase,.59,.87)}
      <g transform="translate({103+(k+1+ease(phase,.87,1))*8.2} {y-16-3*(1-close)}) scale(.86)" opacity={1-ease(p,.965,.998)}>{@render scissors(close)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet combine()}
  {@const turn=ease(p,.52,.96)*Math.PI*3}
  {@const show=1-ease(p,.42,.55)}
  <g transform="translate(158 126) scale(1.16 1.08)">{@render bowl()}{@render filling(0)}</g>
  {#if show>0}<g transform="translate({112-36*(1-show)} {63-19*(1-show)}) rotate({17*ease(p,.03,.20)}) scale(.65 .75)" opacity={show}>{@render plate()}</g>{/if}
  {#each sites as s (s.i)}
    {@const d=ease(p,.072+s.i*.006,.22+s.i*.006)}
    <g transform="translate({mix(112+37*s.x,158+64*(s.x*Math.cos(turn)-s.y*Math.sin(turn)),d)} {mix(62+7*s.y+10*s.x*ease(p,.03,.20),125+12*(s.x*Math.sin(turn)+s.y*Math.cos(turn)),d*d)}) rotate({s.angle+turn*10}) scale({1-.27*d})">{@render herb(s.i)}</g>
  {/each}
  {@render season(part(p,.43,.70),157,125,53)}
  {#if p>.49 && p<1}
    {@const dip=ease(p,.49,.59)-ease(p,.92,1)}
    <g opacity={Math.min(1,3*dip)}><WoodenSpoon x={158+28*Math.cos(turn)} y={125+7*Math.sin(turn)-35*(1-dip)} angle={15+19*Math.cos(turn)}/></g>
  {/if}
{/snippet}

{#if step===21}{@render beat()}{:else if step===22}{@render snip()}{:else if step===23}{@render combine()}{/if}
