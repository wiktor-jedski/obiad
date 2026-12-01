<svelte:options namespace="svg" />
<script lang="ts">
  import { grilledFish, tip } from './SalmonPrawnRisottoSeafood.svelte';
  import { meat } from './PrawnFennelBisqueFood.svelte';
  import { grain } from './RisottoPot.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { peeler, slotted } from './BeefStewTools.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { zest } from './ChickenQuinoaGreekSaladFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const grains=sites(111), flecks=sites(27);
  const shavings=[[109,143,-14],[144,128,9],[179,139,-8],[207,130,7],[137,151,12],[176,154,-9],[217,148,-6]];
  const time=$derived(shavings.length*part(p,.035,.94));
  const index=$derived(Math.min(shavings.length-1,Math.floor(time)));
  const f=$derived(time-index);
  const rasp=$derived(ease(f,.11,.57));
  const top=(i:number)=>59+3.25*i;
  const face='M-24 1L21 -9Q24 -10 25 -6L27 6Q26 9 23 9Z';
  const pairs=[0,1];
</script>

{#snippet platedRice()}
  <g transform="translate(160 144) scale(2.0 2.07)">{@render plate()}</g>
  <g transform="translate(160 143)">
    <path d="M-91 2Q-95 -4 -82 -11Q-75 -18 -62 -17Q-50 -24 -34 -22Q-23 -29 -9 -25Q6 -29 20 -25Q37 -27 47 -22Q59 -23 69 -16Q84 -14 87 -6Q99 1 88 8Q79 17 64 16Q51 23 38 20Q25 26 10 23Q-6 28 -21 23Q-37 25 -49 20Q-66 21 -73 14Q-86 13 -91 2Z" fill="#ecd5a6" stroke="#b79b70" stroke-width="1.5"/>
    {#each grains as g (g.i)}<g transform="translate({88*g.x} {22*g.y-1}) rotate({g.angle}) scale(.87)">{@render grain(1,1)}</g>{/each}
    {#each flecks as s (s.i)}
      <g transform="translate({83*s.x} {19*s.y-1}) rotate({s.angle}) scale(.76)">
        {#if s.i%3===0}{@render zest(s.i)}{:else}<ellipse rx="1.55" ry="1.02" fill="#594c3e" stroke="none"/>{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet ribbon()}
  <!-- The thin lifted end rolls back on itself, unlike a grated thread. -->
  <path d="M0 0Q-5 7 -12 3L-19 -2Q-22 -4 -24 -1L-27 -6Q-23 -13 -16 -9L-8 -4Q-4 -1 -2 -5Z" fill="#fff3ba" stroke="#ad843f" stroke-width="1.25"/>
  <path d="M-27 -6q5 -6 10 -2l3 2q-6 -2 -10 5Z" fill="#e1b463" stroke="#ad843f" stroke-width="1"/>
  <path d="M-12 -3q6 5 9 2" fill="none" stroke="#fffbe4" stroke-width="1.5"/>
{/snippet}

{#snippet shave()}
  {@const blade=mix(-25,28,rasp)}
  {@const returnToStart=ease(f,.67,.98)}
  {@const height=top(index)}
  {@const bottom=top(shavings.length)}
  <!-- The lower block stays still. Only the layer above its new face is clipped by the cutting bar. -->
  <g transform="translate(160 0)">
    {#if index<shavings.length-1}
      <path d="M-24 {height+4.25}L24 {height+12}L27 {height+8}V{bottom+6}L24 {bottom+9}L-24 {bottom+1}Z" fill="#e6c47b" stroke="#ac8c51" stroke-width="1.4"/>
      <path transform="translate(0 {height+3.25})" d={face} fill="#f7dda1" stroke="#c3a365" stroke-width="1.2"/>
      <path d="M24 {height+12}v{bottom-height-3.25}" fill="none" stroke="#c09b59" stroke-width="1.3"/>
    {/if}
    {#if rasp<1}
      <clipPath id="{id}-shave"><rect x={blade} y={height-13} width={30-blade} height="29"/></clipPath>
      <g clip-path="url(#{id}-shave)">
        <path d="M-24 {height+1}L25 {height+8}L27 {height+5}v3.25l-3 4.1 -48 -8Z" fill="#e3bd75" stroke="#b8975b" stroke-width="1"/>
        <path transform="translate(0 {height})" d={face} fill="#f9dfa2" stroke="#b6955a" stroke-width="1.25"/>
        <path d="M-12 {height+1}l9 -2m11 -1 8 -2m-5 8 7 .3" fill="none" stroke="#fff0bf" stroke-width="1.55"/>
      </g>
    {/if}
  </g>
  {#each shavings as dest,i (dest)}
    {@const local=part(time-i)}
    {@const sliced=ease(local,.11,.57)}
    {@const fall=part(time-i,.57,.97)}
    {#if sliced>0}
      <g transform="translate({mix(135+53*sliced,dest[0],fall)} {mix(top(i)+1,dest[1],fall*fall)}) rotate({mix(-16,dest[2],fall)}) scale({sliced} {Math.sqrt(sliced)})">{@render ribbon()}</g>
    {/if}
  {/each}
  {#if time<shavings.length}
    {@const rise=(index===0 ? 1-ease(f,0,.11) : 0)+Math.sin(Math.PI*returnToStart)}
    <g transform="translate({160+mix(blade,-25,returnToStart)} {height+1-16*rise+3.25*returnToStart}) rotate(-74) scale(1.19) translate(-2 -3.4)" opacity={1-ease(time,shavings.length-.33,shavings.length)}>{@render peeler()}</g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const away=ease(p,.87,.985)}
  <g opacity={1-away}>
    <g transform="translate(77 {66-21*away}) scale(.90 .81)">{@render plate()}</g>
    <g transform="translate(229 {65-21*away}) scale(1.01 .90)">{@render plate()}</g>
  </g>
  {@const travel=ease(p,.065,.30)}
  {@const lift=Math.sin(Math.PI*travel)}
  {@const support=ease(p,0,.065)-ease(p,.31,.375)}
  {@const fx=mix(77,160,travel)}
  {@const fy=mix(67,145,travel)-28*lift}
  {#if support>0}<g transform="translate({fx+14+18*(1-support)} {fy+4+4*(1-support)}) rotate(14) scale(.93)" opacity={Math.min(1,support*2)}>{@render spatula()}</g>{/if}
  <g transform="translate({fx} {fy}) rotate({mix(-3,-8,travel)}) scale({mix(1.23,1.42,travel)})">{@render grilledFish(1)}</g>
  {#each pairs as i (i)}
    {@const t=part(p,.362+.132*i,.502+.132*i)}
    {@const move=ease(t,.20,.76)}
    {@const grip=ease(t,0,.18)-ease(t,.78,1)}
    {@const x=mix(196+13*i,93+15*i,move)}
    {@const y=mix(58+13*i,137+15*i,move)-21*Math.sin(Math.PI*move)}
    {#if grip>0}<g transform="translate({x+5+12*(1-grip)} {y+4}) scale(.70)" opacity={grip}>{@render slotted()}</g>{/if}
    {#each [-1,1] as side (side)}
      <g transform="translate({x+side*(8+3*move)} {y+side*(3+1.5*move)}) rotate({(side<0?-14:165)+i*9}) scale({.43+.06*move})">{@render meat(1,true)}</g>
    {/each}
  {/each}
  {#each pairs as i (i)}
    {@const t=part(p,.634+.141*i,.788+.141*i)}
    {@const move=ease(t,.17,.76)}
    {@const grip=ease(t,.015,.17)-ease(t,.78,.97)}
    {@const x=mix(247+12*i,222+9*i,move)}
    {@const y=mix(59+10*i,133+15*i,move)-22*Math.sin(Math.PI*move)}
    {#each [-1,1] as side (side)}<g transform="translate({x+side*2} {y+side*2.9}) rotate({mix(-18+5*i,-29+5*i,move)}) scale(.81)">{@render tip(1)}</g>{/each}
    {#if t>0 && t<1}<g transform="translate({x+8} {y-2-12*(1-grip)}) rotate(-11) scale(.62)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>{/if}
  {/each}
{/snippet}

{@render platedRice()}
{#if step===13}{@render shave()}
{:else if step===14}
  {#each shavings as dest (dest)}<g transform="translate({dest[0]} {dest[1]}) rotate({dest[2]})">{@render ribbon()}</g>{/each}
  {@render serve()}
{/if}
