<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cube, coin } from './BeefStewFood.svelte';
  import { onionBit } from './RadishPieFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { strip } from './SukumaWikiHob.svelte';
  import { steam } from './ChickenCouscousTools.svelte';

  let { progress: p }: { progress: number } = $props();
  const greens = sites(31).sort((a,b) => a.y-b.y);
  const gravyPieces = [[-26,-5],[-10,-10],[12,-9],[29,-3],[-13,2],[5,4],[22,4]];
  const scoops = [{sx:60,sy:55,x:145,y:155},{sx:85,sy:58,x:179,y:157}];
  const time = $derived(2*part(p,.03,.92));
  const current = $derived(Math.min(1,Math.floor(time)));
  const t = $derived(time-current);
  const panAway = $derived(ease(p,.92,1));

  function carried(i: number, t: number) {
    const s = scoops[i], fly = ease(t,.26,.68);
    return { x: mix(s.sx,s.x+3,fly), y: mix(s.sy,s.y-19,fly)-27*Math.sin(Math.PI*fly) };
  }
</script>

{#snippet ugali()}
  <path d="M-34 2Q-34 -8 -29 -16Q-24 -28 -15 -31Q-3 -38 12 -33Q23 -30 29 -21Q35 -14 37 -.5Q33 6 22 8Q5 12 -12 9Q-28 9 -34 2Z" fill="#e9ddbd" stroke="#b6a681" stroke-width="1.7" />
  <path d="M-32 -.5q0 -12 9 -23q10 -13 26 -11q18 -1 27 16q-4 3 -8 2q-7 6 -17 5q-5 5 -16 3q-7 5 -21 8Z" fill="#f6ecd1" stroke="none" />
  <g fill="none" stroke-linecap="round">
    <path d="M-21 -18q4 -7 11 -9m18 -1q6 1 11 5m-13 13 5 -1m18 6 -4 3" stroke="#dcd0af" stroke-width="1.7" />
    <path d="m-25 -7 2 -1m19 -18 3 -.8m19 9 2 .7m-19 6 2 -.6m12 13 3 -.6" stroke="#cabb99" stroke-width="1.25" />
  </g>
{/snippet}

{#snippet stew()}
  <path d="M-44 1q-2 -9 14 -14q8 -7 25 -6q13 -4 27 1q16 -1 22 6q12 4 8 11q-5 8 -21 8q-8 7 -26 5q-16 5 -27 -1q-15 2 -19 -4q-7 0 -3 -6Z" fill="#aa5232" stroke="#83452e" stroke-width="1.5" />
  <path d="M-37 -2q9 -5 16 -4m34 15q12 1 20 -4" stroke="#d58b54" stroke-width="2" fill="none" />
  {#each gravyPieces as pos,i (pos)}
    <g transform="translate({pos[0]} {pos[1]}) rotate({(i%3-1)*17}) scale({i%3===0?.55:.49})">
      {#if i === 1 || i === 5}{@render coin()}{:else}{@render cube(1,.64)}{/if}
    </g>
  {/each}
{/snippet}

<!-- The pan is set behind the dinner plate. The two loose heaps below are picked up from its surface. -->
<g transform="translate({7-153*panAway} 0) scale(.46)">
  <Skillet />
  <ellipse cx="146" cy="120" rx="77" ry="22" fill="#b7bb8d" stroke="#989b75" />
  {#each greens as s (s.i)}
    <g transform="translate({145+76*s.x} {119+22*s.y}) rotate({s.angle}) scale(.83 .68)">{@render strip(s.i,1,1)}</g>
  {/each}
</g>
<g transform="translate(169 141) scale(1.95 2.05)">{@render plate()}</g>
<g transform="translate(112 128)">{@render ugali()}</g>
<g transform="translate(208 129)">{@render stew()}</g>

{#if p < .925}
  {@const at = carried(current,t)}
  {@const retreat = ease(t,.91,1)}
  {@const x = mix(at.x,current === 0 ? scoops[1].sx : 225,retreat)}
  {@const y = mix(at.y-24*(1-ease(t,0,.14)),current === 0 ? scoops[1].sy-24 : 79,retreat)-20*Math.sin(Math.PI*retreat)}
  <g transform="translate({x} {y}) rotate({29+34*ease(t,.67,.89)*(1-retreat)}) scale(.94)" opacity={current === 1 ? 1-retreat : 1}>{@render spoon()}</g>
{/if}
{#each scoops as s,i (s)}
  {@const age = part(time-i)}
  {@const at = carried(i,age)}
  {@const slip = ease(age,.685,.88)}
  <g transform="translate({mix(at.x,s.x,slip)} {mix(at.y,s.y,slip*slip)}) scale({mix(.49,1,slip)} {mix(.48,1,slip)})">
    <path d="M-26 1q-3 -4 3 -6q2 -5 11 -5q8 -4 14 -2q11 -2 17 4q10 1 9 7q6 5 -4 8q-8 4 -19 2q-9 4 -16 0q-13 1 -15 -8Z" fill="#aeb78a" stroke="#7c8968" stroke-width="1.3" />
    {#each greens as bit (bit.i)}
      <g transform="translate({23*bit.x} {7.5*bit.y-3*(1-bit.x**2-bit.y**2)}) rotate({bit.angle+i*8}) scale(.66 .58)">
        {#if bit.i%11 === 1}{@render onionBit(1)}{:else}{@render strip(bit.i+i,1,1)}{/if}
      </g>
    {/each}
  </g>
{/each}
{#if time > .85}<g opacity={.35*ease(time,.85,1.3)}>{@render steam(170,137,p)}</g>{/if}
