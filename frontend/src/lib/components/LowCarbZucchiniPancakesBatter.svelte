<svelte:options namespace="svg" />

<script lang="ts">
  import ZucchiniDrain from './ZucchiniDrain.svelte';
  import { bowl, ease, mix, part, ribbons, shred, spoon } from './ZucchiniKitchen.svelte';
  import { eggContents, shells } from './CrackedEgg.svelte';
  import { shaker } from './KatsuCoating.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const eggs = [{ x: -24, y: 1, start: .30 }, { x: 8, y: -3, start: .42 }];
  const seasonings = [{ x: 144, pepper: false, start: .73 }, { x: 184, pepper: true, start: .84 }];
  const grains = ribbons.slice(0, 9);
  const dust = ribbons.slice(0, 24);
  const deposited = $derived(step === 7 ? t : 1);
  const settle = $derived(ease(deposited, .28, .40));
  const cx = $derived(mix(211, 160, settle));
  const cy = $derived(mix(124, 119, settle));
  const size = $derived(mix(.86, 1, settle));
  const stir = $derived(step === 8 ? part(t, .11, .89) : 0);
  const wet = $derived(ease(stir, .025, .95));
  const lap = $derived(4 * Math.PI * stir);
  const flour = $derived(part(deposited, .55, .81));
  const arrival = $derived(ease(flour, .38, .85));
</script>

{#snippet mound()}
  <path d="M-23 3 Q-24 -1 -16 -3 Q-13 -6 -10 -6 Q-5 -12 0 -12 Q6 -13 10 -7 Q14 -6 15 -4 Q22 -2 23 2 Q24 6 14 7 Q3 10 -7 7 Q-17 8 -23 3Z" fill="#ebcd86" stroke="#b59a66" stroke-width="1.3" />
  <path d="M-13 1 l4 -2 M-6 -6 l3 -2 M6 -5 l4 2 M12 2 l3 1" fill="none" stroke="#c6a866" stroke-width="1.3" />
{/snippet}

{#if step === 7}
  <!-- Once the transfer is complete, slide just the juice bowl out of view. -->
  <clipPath id="{id}-juice"><rect width="142" height="200" /></clipPath>
  <g transform="translate({-148*settle} 0)" clip-path={t >= .28 ? `url(#${id}-juice)` : undefined} display={settle === 1 ? 'none' : undefined}>
    <ZucchiniDrain step={11} progress={part(t, 0, .28)} />
  </g>
{/if}
{#if step === 8 || t >= .28}
  <g transform="translate({cx} {cy}) scale({size})">
    {@render bowl()}
    {#if wet > 0}
      <g transform="scale({.42+.58*wet} {.5+.5*wet})" opacity={wet}>
        <path d="M-56 2 Q-59 -4 -49 -8 Q-37 -15 -25 -12 Q-9 -18 6 -14 Q21 -16 34 -11 Q48 -13 54 -5 Q64 0 56 7 Q45 14 26 12 Q12 16 -1 13 Q-17 17 -31 12 Q-48 13 -56 2Z" fill="#d5cb8c" stroke="#999358" stroke-width="1.5" />
      </g>
    {/if}
    {#each ribbons as r, i (r)}
      {@const a = lap * (.7 + .075*(i % 5))}
      {@const x = r.x*Math.cos(a) - 3.4*r.y*Math.sin(a)}
      {@const y = (r.y*Math.cos(a) + r.x/3.4*Math.sin(a)) * mix(.64, .83, wet)}
      <g transform="translate({x} {y}) rotate({r.angle + a*38}) scale({1-.27*wet})">{@render shred(i)}</g>
    {/each}
    {#each eggs as egg (egg)}
      {@const f = part(deposited, egg.start, egg.start + .20)}
      {@const drop = part(f, .30, .73)}
      {#if drop > 0 && wet < 1}
        <g transform="translate({egg.x*(1-wet) + 15*Math.sin(lap)*wet} {mix(-50, egg.y, drop*drop)}) rotate({8 * Math.sin(lap)}) scale({mix(.49, .78, drop) + .62*wet} {mix(1.05, .86, drop) - .42*wet})" opacity={1-wet}>
          {@render eggContents()}
        </g>
      {/if}
    {/each}
    {#if arrival > 0 && wet < 1}
      <g transform="translate({28 - 21*wet + 11*wet*Math.sin(lap)} {4 + 3*wet*Math.cos(lap)}) scale({arrival*(1+.47*wet)} {arrival*(1-.65*wet)})" opacity={1-wet}>{@render mound()}</g>
    {/if}
  </g>
  {#if step === 7}
    {#each eggs as egg (egg)}
      {@const f = part(t, egg.start, egg.start+.20)}
      {#if f > 0 && f < 1}
        {@const drop = part(f,.30,.73)}
        <g transform="translate({cx + size*egg.x - 179} {cy - 119 - 21*(1-ease(f,0,.22))})" opacity={ease(f,0,.15)}>
          {#if drop > 0 && drop < .89}
            <path d="M177 66 Q176 76 175 {73 + 39*drop*drop} Q179 {80 + 39*drop*drop} 182 {73 + 39*drop*drop} Q179 75 182 66Z" fill="#e9e2b3" stroke="none" />
          {/if}
          {@render shells(f)}
        </g>
      {/if}
    {/each}
    {#if flour > 0 && flour < 1}
      {@const tip = ease(flour, .09, .30) - ease(flour,.75,1)}
      {@const show = ease(flour,0,.14) - ease(flour,.78,1)}
      <g transform="translate({177-15*(1-show)} {66-21*(1-show)}) rotate({53*tip}) translate(-28 0) scale(.40 .48)" opacity={show}>
        {@render bowl()}
        <g transform="scale({2.19*(1-ease(flour,.22,.71))} {1.6*(1-ease(flour,.22,.71))})">{@render mound()}</g>
        <!-- A chickpea stamp on the measured flour dish. -->
        <path d="M-35 22 q-2 -10 8 -13 l3 -5 4 5 q14 1 11 12 q-1 10 -14 11 q-10 0 -12 -10Z" fill="#e6c286" stroke="#83693f" stroke-width="2.4" />
        <path d="M-22 12 q-8 0 -7 9" fill="none" stroke="#aa8c59" stroke-width="2" />
        <text x="12" y="32" font-size="19" text-anchor="middle" font-weight="bold" font-family="sans-serif" fill="#f9f7de" stroke="none">65 g</text>
      </g>
      {#each dust as r, i (r)}
        {@const f = part(flour, .23 + i*.016, .45+i*.016)}
        {#if f > 0 && f < 1}<ellipse cx={mix(177+r.x*.042, 188+r.x*.36, f)} cy={mix(66, 122+r.y*.36, f*f)} rx={1.4+(i%3)*.65} ry="1.6" fill="#e9c982" stroke="none" />{/if}
      {/each}
    {/if}
  {/if}
  {#each seasonings as s (s)}
    {@const dose = part(deposited, s.start, s.start+.16)}
    {#if dose > 0 && dose < 1}
      <g opacity={ease(dose,0,.16)-ease(dose,.74,1)}>{@render shaker(s.x,s.pepper,dose)}</g>
    {/if}
    {#each grains as r, i (r)}
      {@const fall = part(dose, .17 + i*.041, .55 + i*.041)}
      {@const angle = lap * (.65 + .08*(i%3))}
      {@const x = s.x - 160 + r.x*.36}
      {#if fall > 0}
        <circle cx={mix(s.x, 160 + x*Math.cos(angle) - 3*r.y*.42*Math.sin(angle), fall)} cy={mix(64, 119 + r.y*.42*Math.cos(angle) + x*.24*Math.sin(angle), fall*fall)} r={s.pepper ? 1.65 : 1.45} fill={s.pepper ? '#594735' : '#fffbe6'} stroke={s.pepper ? 'none' : '#aaa68c'} stroke-width=".5" opacity={s.pepper ? 1-.22*wet : 1-wet} />
      {/if}
    {/each}
  {/each}
  {#if step === 8 && t < .995}
    {@const lower = ease(t,0,.13) - ease(t,.87,.995)}
    <g transform="translate({cx + 33*Math.sin(lap)} {cy - 42 + 41*lower + 7*Math.cos(lap)*lower}) rotate({12*Math.sin(lap)})" opacity={1-ease(t,.90,.995)}>
      {@render spoon()}
      {#if wet > 0}<path d="M-10 2 q3 -6 10 -7 q8 -1 10 2 q-5 5 -14 7Z" fill="#cfc98d" stroke="none" opacity={.88*wet} />{/if}
    </g>
  {/if}
{/if}
