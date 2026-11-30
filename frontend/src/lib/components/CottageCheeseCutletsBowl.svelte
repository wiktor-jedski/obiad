<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { curd, cloth } from './PierogiFood.svelte';
  import { eggContents } from './CrackedEgg.svelte';
  import { ring } from './PorkGyozaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { flake, mixture } from './CottageCheeseCutletsFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const eggs = [[-15,-7], [15,-7], [-16,7], [15,7]];
  const dishes = [
    { x: 41, dir: 1, cx: 109, cy: 121, rx: 24, ry: 9, n: 22 },
    { x: 115, dir: 1, cx: 160, cy: 125, rx: 0, ry: 0, n: 4 },
    { x: 208, dir: -1, cx: 215, cy: 119, rx: 22, ry: 9, n: 54 },
    { x: 280, dir: -1, cx: 164, cy: 111, rx: 21, ry: 6, n: 19 },
  ].map((d,j) => ({ ...d, j, pieces: Array.from({length: d.n}, (_,i) => {
    const r = Math.sqrt((i+.5)/d.n), a = i*2.4, u = r*Math.cos(a), v = r*Math.sin(a);
    return { i, sx: j === 1 ? eggs[i][0]*.78 : u*21, sy: j === 1 ? eggs[i][1]*.77 : v*6-2,
      tx: d.cx + (j === 1 ? eggs[i][0] : u*d.rx), ty: d.cy + (j === 1 ? eggs[i][1] : v*d.ry-4*(1-r*r)) };
  }) }));
  const grains = Array.from({length: 17}, (_,i) => ({ i, dx: 19 * Math.cos(i * 2.4) * Math.sqrt((i+.5)/17), dy: 7 * Math.sin(i*2.4) }));
  const spices = [{x: 118, color: '#fff8e4'}, {x: 163, color: '#574636'}, {x: 203, color: '#b95232'}];
  const stir = $derived(step === 3 ? ease(p,.44,.94) : Number(step === 4));
</script>

{#snippet ingredient(j: number, i: number)}
  {#if j === 0}{@render curd()}{:else if j === 1}{@render eggContents()}{:else if j === 2}{@render flake()}{:else}{@render ring(i)}{/if}
{/snippet}

<g transform="translate(161 124) scale(1.48 1.16)">{@render bowl()}</g>
{#if step < 4}
  {#each dishes as d (d.j)}
    {@const t = step === 2 ? part(p, .018 + .233*d.j, .295 + .233*d.j) : 1}
    {@const tip = ease(t,0,.32) - ease(t,.81,1)}
    {@const angle = d.dir * 62 * tip}
    {@const rad = angle * Math.PI / 180}
    {@const lip = d.x + 28 * d.dir}
    {#if step === 2 && t < 1}
      <g transform="translate({lip} {40 - 16*ease(t,.81,1)}) rotate({angle}) translate({-28*d.dir} 0) scale(.4 .51)" opacity={1-ease(t,.81,1)}>
        {@render bowl()}
      </g>
    {/if}
    {#each d.pieces as bit (bit.i)}
      {@const delay = .24 * bit.i / Math.max(1,d.n-1)}
      {@const slide = ease(t,.09+delay,.32+delay)}
      {@const fall = part(t,.32+delay,.71+delay)}
      {@const dx = (bit.sx - 28*d.dir) * (1-slide)}
      {@const dy = bit.sy * (1-slide)}
      {@const sx = lip + dx*Math.cos(rad) - dy*Math.sin(rad)}
      {@const sy = 40 + dx*Math.sin(rad) + dy*Math.cos(rad)}
      {@const size = mix(d.j === 1 ? .46 : .83, d.j === 1 ? .72 : 1, fall)}
      {@const fold = Math.sin(stir*Math.PI)}
      <g transform="translate({mix(sx,bit.tx,fall) + (160-bit.tx)*.5*fold} {mix(sy,bit.ty,fall*fall) + 2.7*fold*Math.sin(bit.i)}) rotate({d.j === 1 ? 0 : (bit.i * 37) % 70 - 35}) scale({size})" opacity={1-stir}>
        {@render ingredient(d.j, bit.i)}
      </g>
    {/each}
  {/each}
{/if}
{#if step === 3}
  {#each spices as s, j (s.x)}
    {@const t = part(p,.013 + .12*j,.21 + .12*j)}
    {@const tilt = ease(t,0,.28) - ease(t,.69,1)}
    {#if t > 0 && t < 1}
      <g opacity={Math.min(ease(t,0,.1),1-ease(t,.74,1))}>
        {#if j < 2}
          {@render shaker(s.x,j === 1,t)}
        {:else}
          <g transform="translate({s.x} 61) rotate({-27*tilt})">
            {@render spoon()}
            <path d="M-11 0 q5 -11 13 -7 q8 1 4 5 q-9 5 -17 2Z" fill="#bf5831" stroke="#9b4829" stroke-width="1" opacity={1-ease(t,.19,.61)} />
          </g>
        {/if}
      </g>
    {/if}
    {#each grains as g (g.i)}
      {@const f = part(t,.16 + .34*g.i/grains.length,.53 + .34*g.i/grains.length)}
      {#if f > 0 && stir < 1}
        <circle cx={s.x + f*g.dx + (j===2 ? -7 : 0)} cy={mix(65,121+g.dy,f*f)} r={j === 2 ? 1.8 : 1.3} fill={s.color} stroke={j===0 ? '#bcbba5' : 'none'} stroke-width=".45" opacity={1-stir} />
      {/if}
    {/each}
  {/each}
{/if}
{#if stir > 0}
  <g transform="translate(161 123) scale({.83+.17*stir} 1)" opacity={stir}>{@render mixture()}</g>
{/if}
{#if step === 3 && p > .41 && p < .995}
  {@const lift = 1-ease(p,.41,.49) + ease(p,.91,.995)}
  {@const a = 4*Math.PI*stir}
  <g opacity={1-ease(p,.94,.995)}>
    <WoodenSpoon x={162+35*Math.cos(a)} y={122+7*Math.sin(a)-35*lift} angle={29 + 10*Math.cos(a)} />
    <path d="M-5 0 q4 2 10 0" transform="translate({162+35*Math.cos(a)} {125+7*Math.sin(a)})" fill="none" stroke="#c6a674" opacity={1-lift} />
  </g>
{:else if step === 4}
  {@const cover = ease(p,.045,.41)}
  <g transform="translate({176 - 15*cover} {48 + 72*cover}) rotate({-8*(1-cover)}) scale(1.71 {1.03+.25*cover})">
    {@render cloth()}
  </g>
  <g transform="translate(8 8)" opacity={ease(p,.31,.47)}>{@render timer('≈ 1 h',ease(p,.43,.98))}</g>
{/if}
