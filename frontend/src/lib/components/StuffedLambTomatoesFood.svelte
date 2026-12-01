<svelte:options namespace="svg" />
<script module lang="ts">
  import { mince } from './CabbageRollFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  export { whole, lid, shell, pulp, filling, juice, bakingTray, trayful };
  export const boardXs = [61,127,193,259];
  export const nests = [[118,94],[198,94],[88,132],[216,132]];
  export const size = .82;
  const grains = sites(12), flecks = sites(9);
  const top = 'M-33 0 C-32 -11 -23 -19 -12 -18 Q-6 -19 -2 -16 Q5 -20 14 -18 Q29 -17 33 0';
  const bottom = 'C38 11 33 30 23 37 Q13 45 4 41 Q-4 46 -16 41 C-29 39 -39 18 -33 0';
  const seam = 'C21 9 -20 10 -33 0';
  const skin = (r:number) => `hsl(${7-2*r} ${72-13*r}% ${54-10*r}%)`;
</script>

{#snippet calyx(roast:number)}
  <path d="M-2 -15 Q-4 -21 1 -29 L5 -28 Q0 -21 2 -17 Q10 -20 16 -17 L6 -14 L13 -9 Q5 -10 0 -13 Q-4 -10 -10 -8 L-7 -14 L-20 -13 Q-12 -19 -2 -15Z" fill={roast>.6?'#64633c':'#648248'} stroke="#475335" stroke-width="1.5" />
  <path d="M0 -16 q-4 -.5 -9 1 m12 -12 -1 4" fill="none" stroke="#a2ad6c" stroke-width="1.4" />
{/snippet}
{#snippet sheen(roast:number)}
  <path d="M-26 5 q-3 6 -.5 14 m2 4 2 4" fill="none" stroke="#ffad85" opacity={.88-.48*roast} stroke-width="3.2" />
  <path d="M23 7 q4 15 -6 25 M0 37 q9 2 15 -3" fill="none" stroke="#ae3b2e" opacity=".7" stroke-width="2.4" />
  {#if roast>0}<g fill="none" stroke="#91382a" stroke-width="1.6" opacity={roast}><path d="M-28 15 q7 3 4 9 t6 8 M6 35 q5 -2 6 -7 t6 -8 M26 10 l3 -4"/><path d="M-19 35 l5 2 m33 -8 3 -5" stroke="#73392a" stroke-width="2.7" /></g>{/if}
{/snippet}
{#snippet whole()}
  <path d={top+bottom+'Z'} fill={skin(0)} stroke="#963c2d" />
  {@render sheen(0)}{@render calyx(0)}
{/snippet}
{#snippet lid(roast=0, oil=0)}
  <path d={top+seam+'Z'} fill={skin(roast)} stroke="#933a2c" />
  <path d="M-27 -5 q3 -6 8 -7 M6 4 q11 0 17 -4" fill="none" stroke="#f48a65" stroke-width="2" />
  {@render calyx(roast)}
  <path d="M-22 -8 q2 7 11 8 m9 2 q9 2 15 -1" fill="none" stroke="#ffe49b" stroke-width="2.3" opacity={oil*.88} />
  <path d="M-28 -4 q2 -6 7 -8 M15 -9 q4 1 5 5 m2 4 4 -2" fill="none" stroke="#84422c" stroke-width="2.6" opacity={roast} />
{/snippet}
{#snippet pulp()}
  <path d="M-23 0 Q-25 -5 -18 -6 Q-12 -12 -6 -8 Q0 -12 7 -8 Q14 -10 18 -5 Q25 -4 23 2 Q24 7 15 7 Q7 12 0 7 Q-7 11 -13 7 Q-21 8 -23 0Z" fill="#ed7950" stroke="#b95036" stroke-width="1.3" />
  <path d="M-20 1 q0 -6 9 -7 q8 1 7 4 q-4 5 -11 5Z M1 2 q3 -7 10 -6 q8 2 6 6 q-5 4 -15 3Z" fill="#c94f35" stroke="none" />
  <path d="M-16 -1 l2 -1 m4 -1 2 1 M6 2 l2 -1 m4 -1 2 .3" fill="none" stroke="#ffcf80" stroke-width="2.3" />
{/snippet}
{#snippet filling(herbed=true)}
  <path d="M-27 0 Q-28 -4 -21 -5 Q-17 -11 -11 -8 Q-6 -13 -1 -9 Q5 -13 11 -9 Q17 -11 21 -5 Q28 -5 27 1 Q26 6 17 6 Q7 11 0 7 Q-10 10 -18 6 Q-24 6 -27 0Z" fill="#a36240" stroke="#855136" stroke-width="1.1" />
  {#each grains as s (s.i)}
    <g transform="translate({21*s.x} {-1+6*s.y}) rotate({s.angle}) scale(.59)">{@render mince(1)}</g>
    <g transform="translate({21*s.x+1} {6*s.y-2}) rotate({s.angle-15}) scale(.61)">{@render longGrain(s.i,1,.28)}</g>
  {/each}
  {#if herbed}{#each flecks as s (s.i)}<g transform="translate({s.x*22-1} {s.y*6-1}) rotate({s.angle}) scale(.44)">{@render chopped()}</g>{/each}{/if}
{/snippet}
{#snippet shell(remaining=0,load=0,roast=0,oil=0,sugar=0)}
  <path d={'M-33 0 C-25 -11 24 -11 33 0 '+bottom+'Z'} fill={skin(roast)} stroke="#953a2b" />
  {@render sheen(roast)}
  <ellipse rx="33" ry="8.5" fill="#fc9a72" stroke="#b94934" stroke-width="1.7" />
  <ellipse rx="27.4" ry="5.9" fill="#963f2e" stroke="#df6e4a" stroke-width="1" />
  <path d="M-24 .5 Q-15 -4 -9 -2 M9 2 q6 1 11 -1" fill="none" stroke="#bd6549" stroke-width="1.5" />
  {#if remaining>0}<g transform="scale({1.14*Math.sqrt(remaining)} {.65*remaining})">{@render pulp()}</g>{/if}
  {#if sugar>0}{#each flecks as s (s.i)}{#if sugar>(s.i+.25)/flecks.length}<path d="M{s.x*23} {s.y*4} l.8 -.45" fill="none" stroke="#fff2cd" stroke-width="1.6" />{/if}{/each}{/if}
  {#if load>0}<g transform="translate(0 {2-3*load}) scale({Math.sqrt(load)} {load})">{@render filling()}</g>{/if}
  {#if oil>0}<path d="M-23 5 q-3 2 -1 8 t0 6 m41 -14 q3 3 1 7" fill="none" stroke="#f9c16e" opacity={.8*oil} stroke-width="2.1" />{/if}
{/snippet}
{#snippet juice(x:number,y:number,rx:number,ry:number)}
  <g transform="translate({x} {y}) scale({rx/75} {ry/17})"><path d="M-74 0 C-77 -9 -49 -13 -28 -12 Q-4 -20 20 -13 C42 -15 76 -8 74 1 Q78 12 38 14 Q18 18 -4 14 Q-27 18 -47 10 Q-68 11 -74 0Z" fill="#db7860" stroke="#bf6950" stroke-width="1"/><path d="M-61 -1 q8 -4 16 -5 M25 10 q19 1 28 -4" fill="none" stroke="#fbb896" stroke-width="1.8" /></g>
{/snippet}
{#snippet bakingTray(water=0)}
  <g transform="translate(0 32)">{@render tray()}</g>
  {#if water>0}<g transform="translate(157 139) scale({Math.sqrt(water)})"><path d="M-87 3 Q-99 -6 -79 -12 Q-51 -19 -22 -12 Q5 -21 39 -17 Q63 -20 77 -11 Q98 -6 91 8 Q97 18 70 21 Q28 26 10 20 Q-12 26 -41 21 Q-83 23 -92 14Z" fill="#acc4c4" stroke="#8ea9aa" stroke-width="1.4"/><path d="M-79 13 q14 5 31 4 m78 1 q16 3 32 -1" fill="none" stroke="#e1eee6" stroke-width="1.9"/></g>{/if}
{/snippet}
{#snippet trayful(roast:number,water:number,oil:number,omit=-1)}
  {@render bakingTray(water)}
  {#each nests as [x,y],i (x)}{#if i!==omit}<g transform="translate({x} {y}) scale({size})">{@render shell(0,1,roast,oil)}{@render lid(roast,oil)}</g>{/if}{/each}
{/snippet}
