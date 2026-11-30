<svelte:options namespace="svg" />

<script lang="ts">
  import type { Snippet } from 'svelte';
  import { board, bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './KitchenWok.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { cutlet, mixture } from './CottageCheeseCutletsFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const tray = Array.from({length: 12}, (_,i) => ({i, x: 144 + 42*(i%4), y: 101 + 24*Math.floor(i/4)}));
  const batch = [
    { rx: 100, ry: 47, x: 111, y: 109, tx: 200, ty: 113, px: -28, py: -6, a: -7 },
    { rx: 152, ry: 44, x: 178, y: 110, tx: 251, ty: 117, px: 22, py: -6, a: 8 },
    { rx: 198, ry: 52, x: 144, y: 136, tx: 229, ty: 141, px: 0, py: 9, a: -4 },
  ];
  const shaping = $derived(part(p,.02,.97)*3);
</script>

{#snippet pan(heat: number)}
  <g transform="translate(0 -7)">{@render burner(heat)}</g>
  <Skillet />
  <path d="M64 120 Q65 108 99 104 Q124 97 147 102 Q175 99 201 107 Q234 112 227 125 Q220 137 185 139 Q152 148 116 140 Q79 139 66 128Z" fill="#9b8d4b" stroke="#716f49" stroke-width="1.4" />
  <path d="M76 119 q9 -9 29 -10 M187 136 q19 -3 27 -9" fill="none" stroke="#e7d88b" stroke-width="1.7" />
{/snippet}

{#snippet liftTool(x: number, y: number, size: number, t: number, angle = 0, utensil: Snippet = spatula)}
  {@const under = ease(t,0,.2) - ease(t,.75,.98)}
  {#if t > 0 && t < 1}
    <g transform="translate({x+(1-under)*27*size+4*size} {y+3*size-(1-under)*9}) rotate({angle}) scale({size})" opacity={Math.min(ease(t,0,.13),1-ease(t,.83,1))}>
      {@render utensil()}
    </g>
  {/if}
{/snippet}

{#if step === 6}
  <g transform="translate(93 23) scale(.73 .84)">{@render board()}</g>
  <g transform="translate(56 108) scale(.67 .74)">{@render bowl()}</g>
  {@const remaining = 1 - (ease(shaping,.1,.23)+ease(shaping,1.1,1.23)+ease(shaping,2.1,2.23))/3}
  {#if remaining > 0}
    <g transform="translate(56 107) scale({.48*Math.sqrt(remaining)} {.65*Math.sqrt(remaining)})">{@render mixture()}</g>
  {/if}
  <g transform="translate(51 158) scale(.36 .42)">
    {@render bowl()}
    <ellipse rx="60" ry="12" fill="#a2cacf" stroke="#86acaf" />
    <path d="M-36 0 q10 -4 21 -3" fill="none" stroke="#e2f1e7" stroke-width="3" />
  </g>
  {#each tray as s (s.i)}
    {#if s.i < 9}
      <g transform="translate({s.x} {s.y}) rotate({(s.i%3-1)*7}) scale(.72 .69)">{@render cutlet(false,0)}</g>
    {:else}
      {@const t = part(shaping - (s.i-9))}
      {@const take = ease(t,.1,.23)}
      {@const fly = ease(t,.23,.55)}
      {@const press = ease(t,.68,.85)}
      {@const touch = ease(t,0,.11)}
      {@const x = mix(56,s.x,fly)}
      {@const y = mix(105,s.y,fly) - 36*Math.sin(Math.PI*fly)}
      {@const tip = ease(t,.48,.6) - ease(t,.6,.73)}
      {@const above = ease(t,.55,.65) - ease(t,.65,.76)}
      {@const lift = 1-touch + ease(t,.84,1)}
      {@const spoonX = x + 7*tip + 15*above}
      {@const spoonY = y + 3 - 10*ease(t,.6,.76) - 14*above - 28*lift}
      {#if t > 0 && t < .65}
        <g transform="translate({spoonX} {spoonY}) rotate({-27*tip}) scale(.88)">{@render spoon()}</g>
      {/if}
      {#if take > 0}
        <g transform="translate({x} {y-2*(1-press)}) scale({take*mix(.44,.72,press)} {take*mix(.95,.69,press)})">{@render cutlet(false,0)}</g>
      {/if}
      {#if t >= .65 && t < 1}
        <g transform="translate({spoonX} {spoonY}) rotate({-8*press}) scale(.88)" opacity={1-ease(t,.89,.99)}>{@render spoon()}</g>
      {/if}
    {/if}
  {/each}
{:else if step === 7}
  {@const boardExit = ease(p,.37,.45)}
  <g transform="translate({52 - 27*boardExit} {-10 - 66*boardExit}) scale(.6 .46)" opacity={1-boardExit}>{@render board()}</g>
  {@render pan(mix(.92,.33,ease(p,.34,.45)))}
  {#each batch as s, i (s.x)}
    {@const load = part(p,.004+.124*i,.124+.124*i)}
    {@const shift = ease(load,.2,.76)}
    {@const flip = part(p,.46+.125*i,.583+.125*i)}
    {@const turn = ease(flip,.24,.74)}
    {@const lift = Math.sin(Math.PI*turn)}
    {@const x = mix(s.rx,s.x,shift)}
    {@const y = mix(s.ry,s.y,shift) - 12*Math.sin(shift*Math.PI) - 24*lift}
    {@const crust = turn < .5 ? ease(p,.28+.06*i,.48+.06*i) : ease(p,.68+.06*i,.86+.06*i)}
    {@const size = mix(.76,1,shift)}
    {#if load === 1}
      <g opacity={Math.min(.9,ease(p,.14+.106*i,.3+.106*i))} fill="none" stroke="#f0d99c" stroke-width="1.3">
        {#each [-22,-12,8,22] as dx, k (dx)}
          {@const wave = (p*6 + k*.23) % 1}
          <ellipse cx={s.x+dx} cy={s.y+(k%2 ? -8 : 9)-wave*1.6} rx={1+1.6*wave} ry={.8+wave} opacity={1-wave*.82} />
        {/each}
      </g>
    {/if}
    {@render liftTool(x,y,size*1.12,load,0,spoon)}
    {@render liftTool(x,y,size,flip,-18*lift)}
    <g transform="translate({x} {y}) rotate({s.a + 9*lift}) scale({size} {size*Math.max(.065,Math.abs(Math.cos(Math.PI*turn)))})">{@render cutlet(turn>.5,crust)}</g>
  {/each}
{:else if step === 8}
  {@const frame = ease(p,0,.15)}
  {@const swap = ease(p,.45,.58)}
  {@const panScale = mix(1,.61,frame)}
  {@const panX = -28*frame - 194*swap}
  {@const panY = 48*frame}
  {@const paperX = 162*(1-frame)}
  {@const plateX = mix(-92,80,swap)}
  {@const plateSize = .84}
  <g transform="translate({panX} {panY}) scale({panScale})">{@render pan(.33*(1-frame))}</g>
  <g transform="translate({plateX} 132) scale({plateSize} {plateSize*1.27})">{@render plate()}</g>
  <g transform="translate({paperX} 0)">
    <g transform="translate(227 129) rotate(-5) scale(1.19 1.7)">{@render towel(0)}</g>
    <g transform="translate(226 125) rotate(-9) scale(1.21 1.75)">{@render towel(0)}</g>
    <path d="M175 114 l4 2 3 -3 4 2 3 -3 M255 139 l4 2 3 -3 4 2 3 -3" fill="none" stroke="#d0cbbb" stroke-width="1.4" />
    {#each batch as s, i (s.x)}
      {@const oil = ease(p,.194+.116*i,.35+.116*i)}
      <g transform="translate({s.tx} {s.ty}) scale({oil})" fill="#c6b784" opacity=".58" stroke="none">
        <path d="M-22 -1 Q-24 -9 -12 -10 Q-6 -15 5 -10 Q19 -14 22 -6 Q28 -2 23 5 Q15 13 3 12 Q-9 16 -17 9 Q-27 6 -22 -1Z" />
        <ellipse cx="25" cy="4" rx="2.3" ry="1.7" />
      </g>
    {/each}
  </g>
  {#each batch as s, i (s.x)}
    {@const drain = part(p,.105+.116*i,.218+.116*i)}
    {@const ontoPaper = ease(drain,.19,.76)}
    {@const serve = part(p,.58+.125*i,.7+.125*i)}
    {@const ontoPlate = ease(serve,.19,.76)}
    {@const x = mix(mix(panX+s.x*panScale,paperX+s.tx,ontoPaper),plateX+s.px*plateSize,ontoPlate)}
    {@const y = mix(mix(panY+s.y*panScale,s.ty,ontoPaper),130+s.py*plateSize,ontoPlate) - 21*(Math.sin(Math.PI*ontoPaper)+Math.sin(Math.PI*ontoPlate))}
    {@const size = mix(mix(panScale,.8,ontoPaper),.89*plateSize,ontoPlate)}
    {@render liftTool(x,y,size,drain)}
    {@render liftTool(x,y,size,serve)}
    <g transform="translate({x} {y}) rotate({s.a}) scale({size})">{@render cutlet(true,1)}</g>
  {/each}
{/if}
