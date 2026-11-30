<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './RiceWithMincedMeatAndBroccoliPrep.svelte';
  import Finish from './RiceWithMincedMeatAndBroccoliFinish.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { stream, cupPour } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { crumbs, sauce, oil, soyPool, meatBit, meat, veggies, pouringBowl, stir, blackPepper } from './RiceWithMincedMeatAndBroccoliFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const holes = [-7,-2,3,8];
</script>

{#snippet pan(heat: number)}
  {@render burner(146,169,heat)}<Skillet />
{/snippet}

{#snippet measureOil(t:number)}
  {@const load = ease(t,.06,.30)}
  {@const move = ease(t,.34,.65)}
  {@const drop = ease(t,.64,.86)}
  {@const gone = ease(t,.85,1)}
  {@const x = mix(105,151,move)}
  {@const y = mix(76,84,move)-10*Math.sin(move*Math.PI)}
  <g opacity={1-gone} transform="translate({44*gone} {-6*gone})">
    {@render stream(x-8,y+1,146,120,'#e0c369',3.3,ease(t,.62,.68)-ease(t,.81,.87))}
    <g transform="translate({x} {y}) rotate({-42*drop}) scale(.87)">
      {@render spoon()}
      {#if load>0 && drop<1}<ellipse cx="0" cy="-1" rx={11*load*(1-drop)} ry={4.5*load*(1-drop)} transform="rotate(-19)" fill="#d5b75a" stroke="none" />{/if}
    </g>
  </g>
  {#if t<.44}<g transform="translate(105 76) scale(.67) translate(-159 -120)">{@render oilBottle(t*.70)}</g>{/if}
{/snippet}

{#snippet pressing(t:number)}
  {@const load = ease(t,.06,.27)}
  {@const squeeze = ease(t,.29,.62)}
  {@const leave = ease(t,.74,.98)}
  {#if t<1}
    <g transform="translate({136-41*leave} {70-45*leave})" opacity={1-leave}>
      <!-- The basket hangs from the fixed handle. The other handle drives the piston down. -->
      <path d="M-23 -7 l18 -4 75 13 q6 1 4 5 q-1 3 -6 3 L-7 -2 -22 2Z" fill="#9faba8" stroke="#536461" />
      <path d="M-14 -7 Q-4 -11 11 -7 l-2 17 q-11 7 -21 0Z" fill="#c3d0c8" stroke="#596e6b" />
      <ellipse cx="-1" cy="-7" rx="13" ry="4" fill="#617573" stroke="#526863" stroke-width="1.3" />
      {#if squeeze<.73}<g transform="translate(-1 {-29+21*load+5*squeeze}) rotate(21) scale(.48 {(.48-.32*squeeze)})">{@render garlic()}</g>{/if}
      <g transform="rotate({-21+21*squeeze} -21 -7)">
        <path d="M-22 -13 L69 -30 Q77 -31 78 -25 Q78 -22 73 -21 L-17 -5Z" fill="#a8b7b4" stroke="#536461" />
        <path d="M-5 -14 L4 -16 7 -9 11 -8 10 -4 -12 -3 -12 -7 -6 -9Z" fill="#d7dfd8" stroke="#647874" stroke-width="1.4" />
        <path d="M12 -19 l53 -9" stroke="#dee6dc" stroke-width="2" />
      </g>
      <circle cx="-21" cy="-8" r="3.7" fill="#717e7b" stroke="#465d5b" />
      {#each holes as x (x)}<circle cx={x-1} cy="9" r="1.1" fill="#506663" stroke="none" />{/each}
    </g>
  {/if}
  {#each holes as x,i (x)}
    {@const extrude = ease(t,.43+i*.025,.64+i*.024)}
    {@const fall = ease(t,.65+i*.025,.80+i*.025)}
    {#if extrude>0}<path transform="translate({136+x-1+fall*(i-1)*3} {79+38*fall}) rotate({fall*(i-2)*27})" d="M0 0 q-2 2 0 4 t-1 3" fill="none" stroke="#eed8a6" stroke-width={2.6*extrude} stroke-dasharray="10" stroke-dashoffset={10*(1-extrude)} />{/if}
  {/each}
{/snippet}

{#snippet transferMeat()}
  {@const tip = ease(p,.06,.32)-ease(p,.9,.99)}
  {@const a = -23*tip*Math.PI/180}
  {@const flow = ease(p,.29,.39)-ease(p,.85,.92)}
  {@const poured = ease(p,.30,.90)}
  <g transform="translate(102 149) scale(.90 .78)">{@render bowl()}</g>
  {@render soyPool(102,148,55,10,poured)}
  {@render stream(114,105,103,148,sauce,5.7,flow)}
  <g transform="translate(114 105) rotate({-23*tip}) scale(.69) translate(-44 -118)">
    <Skillet />
    <clipPath id="{id}-skillet"><ellipse cx="146" cy="120" rx="97" ry="32.5" /></clipPath>
    <g clip-path="url(#{id}-skillet)">{@render soyPool(mix(146,50+20*(1-poured),tip),118,mix(86,30,tip),mix(24,12,tip),1-poured)}</g>
  </g>
  {#each crumbs as s (s.i)}
    {@const slide = ease(p,.18+s.i*.010,.33+s.i*.010)}
    {@const fall = ease(p,.33+s.i*.010,.50+s.i*.010)}
    {@const dx = mix(102+s.x*81,0,slide)}
    {@const dy = mix(1+s.y*23,0,slide)}
    {@const x = 114+.69*(dx*Math.cos(a)-dy*Math.sin(a))}
    {@const y = 105+.69*(dx*Math.sin(a)+dy*Math.cos(a))}
    <g transform="translate({mix(x,102+s.x*47,fall)} {mix(y,146+s.y*8,fall*fall)}) rotate({s.angle-23*tip*(1-fall)}) scale(.72)">{@render meatBit(s.i,1,1)}</g>
  {/each}
{/snippet}

<g stroke="#41382d" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
  {#if step<=6}<Prep {step} progress={p} />
  {:else if step===7 || step===11}
    {@const n = step===7 ? 1 : 2}
    {@const time = part(p,.01,.77)*n}
    {@const index = Math.min(n-1,Math.floor(time))}
    {@const t = time-index}
    {@const added = index+ease(t,.64,.86)}
    {@render pan(.32+.45*ease(p,.18,.88))}
    {@render oil(.57*added**.68,ease(p,.50,.92),p)}
    {#if time<n}{@render measureOil(t)}{/if}
  {:else if step===8}
    {@const load = part(p,0,.24)}
    {@const breaking = part(p,.23,.84)}
    {@const done = ease(p,.35,.96)}
    {@const phase = breaking*4}
    {@const group = Math.min(3,Math.floor(phase))}
    {@const f = phase-group}
    {@const press = ease(f,.02,.23)-ease(f,.60,.92)}
    {@const leave = ease(p,.84,.97)}
    {@render pan(.78)}{@render oil(.57,1,p)}
    {@render pouringBowl(load,true)}
    {@render meat(load,breaking,done,0)}
    {#if p>.18 && leave<1}
      <g opacity={ease(p,.18,.24)*(1-leave)}><WoodenSpoon x={100+group*30+9*ease(f,.21,.65)+12*ease(f,.8,1)} y={117+(group===2?7:-3)-26*(1-press)-32*leave} angle={20+15*press} /></g>
    {/if}
    <g transform="translate(158 88)">{@render steam(p,.48*done)}</g>
  {:else if step===9}
    {@const garlicTime = part(p,0,.30)}
    {@const soy = part(p,.30,.54)}
    {@const glaze = ease(soy,.22,.80)}
    {@const season = part(p,.52,.71)}
    {@const turn = part(p,.66,.97)}
    {@render pan(.75)}{@render oil(.57,1,p)}
    {@render soyPool(146,119,87,25,glaze)}
    {@render meat(1,1,1,glaze,Math.sin(turn*4*Math.PI))}
    {#if garlicTime<1 || turn<.5}<g opacity={1-ease(turn,0,.5)}>{@render pressing(garlicTime)}</g>{/if}
    {#if soy>0 && soy<1}{@render cupPour(soy,171,58,158,118,sauce,.7,.74)}{/if}
    {@render blackPepper(season,160,0)}{@render stir(turn)}
    {#if turn>0}<g opacity={ease(turn,0,.17)}>{@render timer('1 min',turn)}</g>{/if}
    <g transform="translate(182 86)">{@render steam(p,.48)}</g>
  {:else if step===10}
    {@render transferMeat()}
  {:else if step===12}
    {@const load = part(p,0,.38)}
    {@const turn = part(p,.30,.96)}
    {@render pan(.76)}{@render oil(.57*2**.68,1,p)}
    {@render pouringBowl(load)}
    {@render veggies(load,ease(p,.36,.95),Math.sin(turn*4*Math.PI))}
    {@render stir(turn)}
    {#if load>.8}<g opacity={ease(load,.8,1)}>{@render timer('4 min',turn)}</g>{/if}
    <g transform="translate(165 87)">{@render steam(p,.52*turn)}</g>
  {:else if step>=13 && step<=19}
    <Finish {step} progress={p} />
  {/if}
</g>
