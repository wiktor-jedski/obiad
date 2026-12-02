<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { shred } from './PiriPiriChickenAndSlawRoots.svelte';
  import { cabbageFace, ribbon } from './RosemaryBraisedRedCabbageWithKabanosFood.svelte';
  import { halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const roots = [86, 108, 130, 152];
  const curls = sites(16);
  const veg = [
    { kind: 'cabbage', x: 127, y: 121, radius: 43.5, height: 36.5, cuts: 11 },
    { kind: 'onion', x: 229, y: 102, radius: 23, height: 18.5, cuts: 7 },
    { kind: 'onion', x: 229, y: 148, radius: 23, height: 18.5, cuts: 7 }
  ];
  const cells = Array.from({ length: 12 }, (_, i) => i);
  const boundary = (v: typeof veg[number], n: number) => v.x - v.radius + (n + 1) * 2 * v.radius / (v.cuts + 1);
  const extent = (v: typeof veg[number], x: number) => Math.sqrt(Math.max(0, 1 - ((x - v.x) / v.radius) ** 2));
  const top = 82, stroke = 89;
  const hit = (v: typeof veg[number], n: number) => .08 + .56 * (v.y + v.height * extent(v, boundary(v, n)) - top) / stroke;
</script>

{#snippet bulb()}
  <path d="M-3 -18Q-2 -15 -10 -14Q-23 -10 -21 3Q-20 13 -9 16Q0 21 9 16Q20 12 21 3Q24 -10 10 -14Q5 -15 4 -18Z" fill="#ab729c" stroke="#754969" stroke-width="1.5"/>
  <path d="M-2 -14Q-15 -4 -10 11M1 -15Q-7 -4 -3 13M5 -14Q15 -4 10 10" fill="none" stroke="#d7a9c6" stroke-width="1.8"/>
  <ellipse cy="-16.5" rx="4.2" ry="1.4" fill="#e2c7d4" stroke="#ad7c9c" stroke-width=".8"/>
{/snippet}

{@render board()}
{#if step === 1}
  {@const time = 4 * part(p, .02, .94)}
  {@const lift = ease(p, .94, .995)}
  <g transform="translate({31*lift} {-35*lift})" opacity={1-lift}><BoxGrater/></g>
  {#each roots as ry, k (ry)}
    {@const f = part(time-k)}
    {@const reach = ease(f, 0, .19)}
    {@const strokes = 2 * part(f, .19, .98)}
    {@const pass = Math.min(1, Math.floor(strokes))}
    {@const phase = strokes-pass}
    {@const down = ease(phase, .025, .65)}
    {@const slide = down-ease(phase, .71, 1)}
    {@const left = 142*(1-(pass+down)/2)}
    {#if left > 0}
      <clipPath id="{id}-root{k}"><rect x="-1" y="-17" width={left+1} height="35"/></clipPath>
      <g transform="translate({mix(43,175-14*slide-.65*left,reach)} {mix(ry,60+62*slide,reach)-12*Math.sin(reach*Math.PI)}) scale(.65)" clip-path="url(#{id}-root{k})">{@render carrot()}</g>
    {/if}
    {#each curls as c (c.i)}
      {@const at = Math.floor(c.i/8)+.09+(c.i%8)*.071}
      {@const fall = part(strokes, at, at+.28)}
      {@const rub = ease(at%1,.025,.65)}
      {#if fall>0}<g transform="translate({mix(175-14*rub,148+k*8+32*c.x,fall)} {mix(60+62*rub,157+7*c.y-2.6*k,fall*fall)}) rotate({mix(58,c.angle+7*k,fall)}) scale(.91)">{@render shred(0,c.i)}</g>{/if}
    {/each}
  {/each}
{:else if step === 2}
  {@const time = 18 * part(p, .025, .955)}
  <defs>
    <g id="{id}-cabbage" transform="scale(.58 .80)">{@render cabbageFace()}</g>
    <g id="{id}-onion">{@render bulb()}</g>
  </defs>
  {#each veg as v, k (v.y)}
    {@const t = time - (k ? 11 : 0)}
    {@const w = v.radius*2/(v.cuts+1)}
    {@const cut = Math.max(0, Math.min(v.cuts-1, Math.floor(t)))}
    {@const done = cut + Number(t >= cut + hit(v,cut))}
    {#if done<v.cuts}
      <clipPath id="{id}-uncut{k}"><rect x={-v.radius+done*w} y="-41" width={(v.cuts+1-done)*w} height="82"/></clipPath>
      <g transform="translate({v.x} {v.y})"><use href="#{id}-{v.kind}" clip-path="url(#{id}-uncut{k})"/></g>
    {/if}
    {#each cells as i (i)}
      {#if i<done || (i===v.cuts && done===v.cuts)}
        {@const n = Math.min(i,v.cuts-1)}
        {@const release = n + hit(v,n)}
        {@const off = ease(t, release, release+.25)}
        {@const mid = -v.radius+(i+.5)*w}
        {@const len = .45+.55*extent(v,v.x+mid)}
        <clipPath id="{id}-band{k}-{i}"><rect x={mid-w/2} y="-41" width={w} height="82"/></clipPath>
        <g transform="translate({v.x+(i-v.cuts+1)*(k?3:2.9)*off} {v.y+((i%3)-1)*2*off})">
          {#if off<1}<use href="#{id}-{v.kind}" clip-path="url(#{id}-band{k}-{i})" opacity={1-off}/>{/if}
          {#if off>0}<g transform="translate({mid} 0) rotate({-87+(i%3-1)*3})" opacity={off}>
            {#if k===0}<g transform="scale({1.88*len} .84)">{@render ribbon(i,0)}</g>
            {:else}<g transform="scale({1.32*len} .72)">{@render halfMoon()}</g>{/if}
          </g>{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.995}
    {@const k = Math.min(17,Math.floor(time))}
    {@const f = time-k}
    {@const after = Math.min(17,k+1)}
    {@const x = boundary(veg[k<11?0:1],k<11?k:k-11)}
    {@const nx = boundary(veg[after<11?0:1],after<11?after:after-11)}
    <g opacity={1-ease(p,.955,.995)}><ChefKnife transform="translate({mix(x,nx,ease(f,.84,1))} {top+stroke*(part(f,.08,.64)-ease(f,.67,.84))}) rotate(-106) scale(.57) translate(48 22)"/></g>
  {/if}
{/if}
