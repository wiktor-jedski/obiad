<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { bean } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';
  export const broth='#69453e';
  export const food=sites(60).map(s=>({...s,group:s.i%15===2?2:s.i%3===0?1:0}));
  export type Piece=typeof food[number];
  export const grains=sites(14);
  export const spiceX=[-43,-14,18,44];
  export { morsel, water, raw, cooked, spice, spices };
</script>

{#snippet morsel(s:Piece, soft=false)}
  {#if s.group===0}<g transform="scale({soft?.87:.77})">{@render bean(s.i,soft?1:0)}</g>
  {:else if s.group===2}<g transform="scale({soft?.22:.41})">{@render garlicMash()}</g>
  {:else if s.i%4===0}{@render onionDie()}
  {:else if s.i%4===1}<path d="M-5 -2 Q-1 1 4 -3 l1 4 Q0 5 -5 1Z" fill={soft?'#9eab6c':'#bad485'} stroke="#778d56" stroke-width=".9" />
  {:else}<g transform="scale(.59)">{@render chunk('pepper',s.i%4===2?1:0)}</g>{/if}
{/snippet}

{#snippet water(level:number)}
  {#if level>0}<g transform="translate(0 {5*(1-level)}) scale({Math.sqrt(level)})">
    <ellipse rx="73" ry="17" fill="#b2c9bd" opacity={.45*level} stroke="none" />
    <path d="M-64 -1 q5 -2 13 -2 m69 -8 q12 0 19 2 m-33 20 q13 1 25 -2" fill="none" stroke="#e3e7d5" stroke-width="1.25" opacity={level} />
  </g>{/if}
{/snippet}

{#snippet spice(kind:number,i:number)}
  {#if kind===1}<path d="M-2 -.7 q0 -1.7 2.8 -1.4 q1.5 .8 -.5 2.4 l-2.6 .8Z" fill={i%2?'#637e45':'#8c9650'} stroke="#4e653e" stroke-width=".55" />
  {:else if kind===2}<path d="M-1.6 0 l1.6 -1.5 1.4 1.3 -1.2 1.5Z" fill="#faf4dc" stroke="#bcae91" stroke-width=".45" />
  {:else}<ellipse rx={kind===0?1.8:1.35} ry={kind===0?1.05:1} fill={kind===0?(i%2?'#a8783e':'#c6974e'):(i%2?'#302e2d':'#4c443f')} stroke="none" />{/if}
{/snippet}
{#snippet spices()}
  {#each spiceX as x,k (x)}{#each grains as s (s.i)}<g transform="translate({x+10*s.x} {3*(k%2?1:-1)+4*s.y}) rotate({s.angle})">{@render spice(k,s.i)}</g>{/each}{/each}
{/snippet}

<!-- All surface drawings are centred on the inner pot, not the appliance body. -->
{#snippet raw(seasoned=false)}
  {#each food as s (s.i)}<g transform="translate({64*s.x} {12*s.y}) rotate({s.angle})">{@render morsel(s)}</g>{/each}
  {@render water(1)}{#if seasoned}{@render spices()}{/if}
{/snippet}
{#snippet cooked()}
  <ellipse rx="73" ry="17" fill={broth} stroke="none" />
  <path d="M-65 -1 q9 -6 22 -6 m33 19 q17 1 28 -3 m18 -19 q9 0 16 3" fill="none" stroke="#a77b60" stroke-width="1.4" />
  {#each food as s (s.i)}<g transform="translate({65*s.x} {12.4*s.y}) rotate({s.angle*.78})" opacity={s.group===0?1:.8}>
    {@render morsel(s,true)}
  </g>{/each}
  <path d="M-53 4 q7 2 11 0 m28 -12 q5 1 10 -.3 m29 14 q7 0 11 -2" fill="none" stroke="#c09173" stroke-width="1.2" />
{/snippet}
