<svelte:options namespace="svg" />
<script module lang="ts">
  import { casserole, oil, fond } from './BeefBourguignonFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { bay } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { mix, onionDie } from './ZucchiniKitchen.svelte';
  export { pan, platter, browningPlate, bone, flesh, skin, fat, leg, shred, fiberPile, tube, sauce, tomato, herbs, onion, garlic, aromatics };
  // In the pan, the four thighs face the centre; their shanks point outwards.
  export const legs=[[-44,-9,-167],[34,-8,16],[-29,5,193],[49,8,12]];
  export const spread=[[-53,-14,-167],[40,-14,10],[-42,13,191],[51,12,17]];
  export const tubes=sites(16).sort((a,b)=>a.y-b.y);
  export const fibers=sites(8);
  export const solids=sites(35);
  const thigh='M-33 -3 Q-33 -12 -24 -15 Q-12 -21 -3 -15 Q4 -10 8 -8 Q16 -13 26 -11 L33 -14 L36 -8 Q27 -1 20 1 Q14 3 8 3 Q0 16 -14 17 Q-30 18 -33 6Z';
  const cap='M-32 -4 Q-32 -13 -24 -15 Q-11 -20 -3 -14 L6 -7 Q14 -12 23 -10 Q14 -3 8 -1 Q4 5 -2 6 Q-9 13 -15 12 Q-20 15 -24 9 Q-32 6 -32 -4Z';
</script>

{#snippet pan(heat:number, greased=0, browned=0)}
  <g transform="translate(-160 -93)">{@render casserole(heat,'#665b50')}</g>
  {@render oil(greased)}{@render fond(browned)}
{/snippet}
{#snippet platter(sx:number,sy:number)}<g transform="scale({sx} {sy})">{@render plate()}</g>{/snippet}
{#snippet browningPlate()}
  <ellipse rx="106" ry="41" fill="#c68e62" stroke="#714b38"/>
  <ellipse rx="94" ry="31" fill="#f3dcc0" stroke="#9e684c"/>
  <ellipse rx="101" ry="36.5" fill="none" stroke="#f5d3ab" stroke-width="2.5"/>
{/snippet}
{#snippet bone()}
  <path d="M-24 8q-5 -2 -1 -6q1 -3 4 -2l4 2Q5 -2 24 -10l7 -4q1 -5 5 -5q5 .4 4 5q6 -.9 6 3.2q-1 5 -6 5l-8 -.6Q2 4 -17 8q-4 5 -7 0Z" fill="#e9cfa9" stroke="#9d7c61" stroke-width="1.5"/><path d="M-14 3q18 -4 39 -12m10 -4 1 -2" fill="none" stroke="#fff0cf" stroke-width="1.8"/>
{/snippet}
{#snippet flesh(braise=1)}
  <path d={thigh} fill={braise?'#96634e':'#bf8174'} stroke="#714735" stroke-width="1.8"/>
  <path d="M-27 4q7 5 17 1q8 -3 15 -7m-28 13q10 3 20 -4m6 -6q9 -5 18 -7m-49 3q8 -5 14 -3" fill="none" stroke={braise?'#c79372':'#e2af93'} stroke-width="1.9"/>
{/snippet}
{#snippet fat(brown=1)}
  <path d="M-20 8q8 -1 15 -8q6 -4 14 -4l-3 6q-8 2 -12 7q-6 7 -14 5Z" fill={brown?'#e7c288':'#f3d9ac'} stroke="#ac8c68" stroke-width="1.1"/>
{/snippet}
{#snippet skin(brown=1,braise=0,back=0)}
  <path d={cap} fill={`hsl(${29+4*brown} ${42+15*brown-12*braise}% ${80-34*brown-10*braise}%)`} stroke={brown>.5?'#83502e':'#b28a70'} stroke-width="1.25"/>
  <path d="M-28 -7q5 -7 12 -7m3 .2 6 2m4 10 5 -3" fill="none" stroke={brown>.5?'#e8ae72':'#fce4c5'} stroke-width="2.3"/>
  {#each [-24,-18,-12,-6,0] as x,i (x)}<path d="M{x} {-6+(i%2)*2}l1.9 -.7m-3 4.8 1.5 -.6" stroke={brown>.5?'#90542f':'#bd9c7d'} stroke-width="1.3" fill="none"/>{/each}
  {#if back>0}<path d="M-30 -2q9 8 18 2q9 -5 13 -5m-24 10q8 5 15 0" stroke="#945631" fill="none" stroke-width="2.5" opacity={back}/>{/if}
{/snippet}
{#snippet leg(brown:number,braise=0,back=0)}{@render bone()}{@render flesh(brown>.4?1:0)}{@render fat(brown)}{@render skin(brown,braise,back)}{/snippet}
{#snippet shred(i:number)}
  <path d="M-12 2q4 -4 9 -4l6 -1 10 -2q-2 2 -6 3l6 -1q-5 4 -11 4l-8 1 -8 2Z" fill={i%2?'#966148':'#a97355'} stroke="#684332" stroke-width="1.2"/>
  <path d="M-8 1q3 -2 7 -2l7 -1.6" stroke="#d5a180" fill="none" stroke-width="1"/>
{/snippet}
{#snippet fiberPile(i:number,k=1)}
  {#each fibers as f (f.i)}<g transform="translate({f.x*18*k} {f.y*8*k}) rotate({f.angle*.51}) scale({.69+f.i%3*.10})">{@render shred(i+f.i)}</g>{/each}
{/snippet}
{#snippet tomato(i:number)}
  <path d="m-5.3 -.3 .5 -3.1 3.4 -1 5.2 1.3 1.6 3 -2.6 2.7 -5 .3Z" fill={i%3?'#bd5035':'#d26441'} stroke="#93402d" stroke-width="1"/><path d="m-2.7 -1.7 2 -.6" fill="none" stroke="#e88a59" stroke-width="1.2"/>
{/snippet}
{#snippet sauce(level:number, rich=1, milk=0)}
  {#if level>0}<g transform="scale({Math.sqrt(level)})">
    <ellipse rx="94" ry="22.5" fill={`hsl(${mix(346,374,rich)} ${43+6*rich}% ${32+3*rich+4*milk}%)`} stroke="#753929" stroke-width="1.1"/>
    <path d="M-85 0q5 -6 23 -8m18 -10 16 -1m55 36q15 -1 20 -3m18 -24q12 1 16 6" fill="none" stroke={rich>.65?'#d18459':'#ab6571'} stroke-width="1.8"/>
    {#if rich>0}<g opacity={rich}>{#each solids as s (s.i)}<g transform="translate({s.x*85} {s.y*18}) rotate({s.angle}) scale({s.i%4===0?.73:.45})">{@render tomato(s.i)}</g>{/each}</g>{/if}
  </g>{/if}
{/snippet}
{#snippet herbs(amount:number,leafCount=2)}
  {#if amount>0}<g opacity={amount}>{#each solids as s (s.i)}<path d="m-2 .6 3.7 -1.5" stroke={s.i%3?'#64764b':'#839153'} stroke-width="1.4" transform="translate({s.x*86+1.5} {s.y*17+2}) rotate({2*s.angle})"/>{/each}</g>{/if}
  {#each [[-14,9,-22],[34,-8,24]].slice(0,leafCount) as l (l)}<g transform="translate({l[0]} {l[1]}) rotate({l[2]}) scale(.72)">{@render bay()}</g>{/each}
{/snippet}
{#snippet onion(soft:number,toast:number)}
  <g transform="scale(.82 {mix(.79,.58,soft)})">{@render onionDie()}<path d="M-4 -2L0 -5 5 -3V3L1 5 -4 3Z" fill={toast?'#ba8450':'#dfbd7d'} opacity={.70*soft} stroke="none"/></g>
{/snippet}
{#snippet garlic()}
  <path d="m-2.2 -.8 1.6 -1.7 2.8 .8 .6 2 -2.9 1.1 -2.2 -.8Z" fill="#f3d9a1" stroke="#ad8b5e" stroke-width=".75"/>
{/snippet}
{#snippet aromatics(toast=1)}
  {#each solids as s (s.i)}
    <g transform="translate({s.x*82} {s.y*17}) rotate({s.angle})">{@render onion(1,toast)}</g>
    {#if s.i<20}<g transform="translate({s.x*77+3} {s.y*16-1}) rotate({s.angle})">{@render garlic()}</g>{/if}
  {/each}
{/snippet}
{#snippet tube(soft=1,coat=0)}
  <g transform="scale({1+.1*soft} {1+.10*soft})" stroke-width="1.3">
    <path d="M-14 -5.7 Q-16 -.9 -12.8 6 L8 7 Q13 7 15.4 3.3 Q17.2 -1.1 14.4 -5.3 Q12.8 -7.4 10 -7Z" fill={`hsl(${43-24*coat} ${78-13*coat}% ${71-16*coat}%)`} stroke={coat>.4?'#a55630':'#ae8442'}/>
    <path d="M-11 -3.3q10 1.6 20 -.5 M-11 2.1q7 1.9 18 1.5" fill="none" stroke={coat>.4?'#ed9f57':'#f8e3a7'} stroke-width="1.4"/>
    <ellipse cx="11.5" rx="4.6" ry="6.8" transform="rotate(7 11.5 0)" fill={coat>.4?'#9d4e2f':'#a87c3b'} stroke={coat>.4?'#e49450':'#eed18a'}/><path d="M10.8 -4.4q2.3 1 1.5 4" fill="none" stroke={coat>.4?'#84402c':'#876536'} stroke-width="1.2"/>
  </g>
{/snippet}
