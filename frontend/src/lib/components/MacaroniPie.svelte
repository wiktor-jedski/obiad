<svelte:options namespace="svg" />

<script lang="ts">
  import BoxGrater from './BoxGrater.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { cheddar, elbow, reserved, strands } from './MacaroniPieFood.svelte';
  import Pot from './MacaroniPiePot.svelte';
  import Eggs from './MacaroniPieEggs.svelte';
  import Bake from './MacaroniPieBake.svelte';

  let {step, progress: p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const bends = [3,2,1];
  const elbows = [[247,108,-21],[262,125,24],[238,143,-27],[266,149,18]];
</script>

{#snippet tube(length:number, open:boolean)}
  <path d="M0 -3.4 H{length} V3.4 H0 Q-2 0 0 -3.4Z" fill="#e6b353" stroke="#ac793c" stroke-width="1.1" />
  <path d="M1 -1.5 H{length-1}" stroke="#ffe2a2" fill="none" stroke-width="1.1" />
  {#if open}<ellipse cx={length} rx="1.75" ry="3.4" fill="#a76a2a" stroke="#f2cb77" stroke-width="1.05" />{/if}
{/snippet}
{#snippet snap()}
  {@render board()}
  {#each elbows as [x,y,a] (x)}<g transform="translate({x} {y}) rotate({a}) scale(.83)">{@render elbow(0)}</g>{/each}
  {#each [0,1,2] as row (row)}
    {@const count = part(p,.045+row*.046,.825+row*.046)*3}
    {@const left = 4-Math.ceil(count)}
    {@const split = count>=3}
    <g transform="translate({43+row} {99+row*24}) rotate(-2)">
      {#if !split}
        <clipPath id="{id}-long-{row}"><rect x="-2" y="-5" width={2+left*36+(left===4?2:0)} height="10" /></clipPath>
        <g clip-path="url(#{id}-long-{row})">{@render tube(144,true)}</g>
        {#if left<4}<ellipse cx={left*36} rx={1.6*ease(count%1||1,.32,.6)} ry="3.3" fill="#a96e33" stroke="#f3d288" stroke-width=".8" />{/if}
      {:else}{@render tube(36,true)}{/if}
      {#each bends as j (j)}
        {@const phase = part(count-(3-j))}
        {@const snap = ease(phase,.32,.79)}
        {@const bend = ease(phase,0,.32)-ease(phase,.32,.64)}
        {#if phase>0}<g transform="translate({j*36+(5+j*3)*snap} {(j%2?4:-3)*snap}) rotate({-14*bend+(j%2?4:-3)*snap})">
          {@render tube(36,true)}
        </g>{/if}
        {#if phase>.32 && phase<.52}<g transform="translate({36*j} 0)" opacity={Math.sin(Math.PI*part(phase,.32,.52))} stroke="#bb9252" stroke-width="1.5"><path d="m1 -6 2 -4 m-7 4 -2 -3 m5 15 1 4" /></g>{/if}
      {/each}
    </g>
  {/each}
{/snippet}

{#snippet grate()}
  {@const cycle=part(p,.035,.67)*4}
  {@const pass=(1-Math.cos(2*Math.PI*cycle))/2}
  {@const abraded=(Math.floor(cycle)+Math.min(1,2*(cycle%1)))/4}
  {@const withdraw=ease(p,.66,.76)}
  {@const pick=ease(p,.70,.78)}
  {@const carry=ease(p,.79,.90)}
  {@const release=part(p,.90,.96)}
  {@const retract=ease(p,.94,1)}
  {@const sx=mix(148,246,carry)}
  {@const sy=141-32*(1-pick)-46*Math.sin(Math.PI*carry)-36*carry}
  <g transform="translate(143 146) scale(.96 .77)">{@render bowl()}</g>
  <g transform="translate(249 146) scale(.48 .43)">{@render bowl()}</g>
  {#if withdraw<1}
    <g transform="translate({42-26*withdraw} {15-22*withdraw}) scale(.79)" opacity={1-withdraw}>
      <BoxGrater />
      {#if abraded<1}
        {@const w=57*(1-abraded)}
        <g transform="translate({164-12*pass} {61+54*pass}) rotate(13)">
          <path d="M{-w} -9 l10 -7 L10 -15 0 -8Z" fill="#ffd884" stroke="#ac733b" stroke-width="1.45" />
          <path d="M{-w} -9 L0 -8 V9 L{-w} 8Z" fill="#e8a34c" stroke="#ac733b" stroke-width="1.45" />
          <path d="M0 -8 l10 -7 v16 L0 9Z" fill="#f2bf6e" stroke="#ac733b" stroke-width="1.45" />
          {#if w>17}<path d="M{-w+4} -4 l7 .2 m-3 7 4 .3" stroke="#fbd191" stroke-width="1.8" />{/if}
        </g>
      {/if}
    </g>
  {/if}
  {#each [false,true] as saving (saving)}
    {#each saving?reserved:strands as s (s.i)}
      {@const at=.045+.152*Math.floor((s.i%(saving?9:51))*4/(saving?9:51))+.063*((s.i*13)%17)/16}
      {@const fall=part(p,at,at+.10)}
      {@const x=143+s.x*(saving?8:43)}
      {@const y=144+s.y*(saving?2.7:8)-4*(1-s.x*s.x)}
      {#if fall>0 && (!saving || p<.77)}<g transform="translate({mix(162+5*s.x,x,fall)} {mix(106+4*s.y,y,fall*fall)}) rotate({s.angle+65*(1-fall)})">{@render cheddar(s.i)}</g>{/if}
    {/each}
  {/each}
  {#if p>=.69 && retract<1}<g transform="translate({sx+7*retract} {sy-22*retract}) rotate({23*release}) scale(.85)" opacity={ease(p,.69,.73)*(1-retract)}>{@render spoon()}</g>{/if}
  {#if p>=.77}{#each reserved as s (s.i)}
    <g transform="translate({mix(sx+s.x*9,249+s.x*14,release)} {mix(sy-2+s.y*3,145+3*s.y,release*release)}) rotate({s.angle+18*carry}) scale(.93)">{@render cheddar(s.i)}</g>
  {/each}{/if}
{/snippet}

<g stroke="#493c33" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step===1}{@render snap()}
  {:else if step===3}<KitchenOven setting="180°C / 350°F" heat={ease(p,.035,.94)} />
  {:else if step===6}{@render grate()}
  {:else if step===2 || step===4 || step===5 || step===7 || step===10}<Pot {step} progress={p} />
  {:else if step===8 || step===9}<Eggs {step} progress={p} />
  {:else if step>=11 && step<=14}<Bake {step} progress={p} />{/if}
</g>
