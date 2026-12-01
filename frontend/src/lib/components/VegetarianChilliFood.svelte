<svelte:options namespace="svg" />
<script module lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dish, seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { chunk } from './RatatouilleFood.svelte';
  import { kidney } from './CabbageAndMincedMeatCasseroleFood.svelte';
  import { bite } from './StuffedPepperFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { stream, bubbles } from './OssobucoFood.svelte';

  export { casserole, can, roast, kidney, tomato };
  export const chilliRed = '#ac492f';
  const vegetables = sites(34).sort((a,b) => a.y-b.y);
  const beans = sites(19);
  const tomatoBits = sites(15);
  const varieties = ['zucchini', 'pepper', 'eggplant', 'pepper', 'onion'] as const;
  // The pouring lip and matching landing centres use dish-local coordinates.
  const lipY = -66;
  const beanX = -40;
  const tomatoX = 42;
</script>

{#snippet roast(i: number)}
  <g transform="scale({i%5===4 ? 1.35 : 1})">
    {@render chunk(varieties[i%5], 1+i%2, 1)}
    {#if i%5!==4}
      <path d="M-5 -3 q1.5 -2 4 -1.5 m3 4 2.4 -.8" stroke="#86522e" stroke-width="1.7" fill="none" />
    {/if}
  </g>
{/snippet}
{#snippet tomato()}{@render bite('tomato')}{/snippet}

{#snippet can(isBean: boolean, t: number)}
  {@const x = isBean ? beanX : tomatoX}
  {@const tilt = ease(t,.035,.23)-ease(t,.78,.97)}
  {@const leave = ease(t,.82,1)}
  {@const flow = ease(t,.20,.27)-ease(t,.71,.79)}
  {#if leave<1}
    {@render stream(x,lipY,x,0,isBean?'#a34f36':'#c95b3d',7.4,flow)}
    <g transform="translate({x-20*leave} {lipY-24*leave}) rotate({109*tilt}) translate(-19 0)" opacity={1-leave}>
      {@render openedCan(isBean?'bean':'tomato', 1-ease(t,.20,.78))}
    </g>
  {/if}
{/snippet}

{#snippet filling(isBean: boolean, t: number, stir: number, turn: number)}
  {@const items = isBean ? beans : tomatoBits}
  {@const origin = isBean ? beanX : tomatoX}
  {#each items as s (s.i)}
    {@const at = .215+.39*s.i/(items.length-1)}
    {#if t>=at}
      {@const fall = part(t,at,at+.135)}
      {@const scatter = ease(t,at+.135,at+.27)}
      {@const a = turn + (isBean ? 1.05 : -1.3)}
      {@const u = Math.cos(a)*s.x-Math.sin(a)*s.y}
      {@const v = Math.sin(a)*s.x+Math.cos(a)*s.y}
      {@const dx = mix(origin+45*s.x,101*u,stir)}
      {@const dy = mix(14*s.y,23*v,stir)}
      <g transform="translate({mix(origin,mix(origin,dx,scatter),fall)} {mix(lipY,dy,fall*fall)}) rotate({s.angle+41*(1-fall)+15*Math.sin(turn)}) scale({isBean ? .98 : .87} {isBean ? .84 : .70})">
        {#if isBean}{@render kidney()}{:else}{@render tomato()}{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet casserole(bt: number, tt: number, stir: number, salt: number, pepper: number, hot: number, t: number, remaining = 1)}
  {@const blend = ease(stir,.08,.91)}
  {@const turn = 2*Math.PI*1.22*ease(stir,.09,.91)}
  {@const beanWet = Math.sqrt(ease(bt,.205,.79))}
  {@const tomatoWet = Math.sqrt(ease(tt,.205,.79))}
  <g transform="translate(-160 -123)">{@render dish()}</g>
  <g transform="translate(0 {4*(1-remaining)}) scale({remaining} {remaining})">
    {#if beanWet>0}<ellipse cx={beanX*(1-blend)} rx={beanWet*(66+48*blend)} ry={beanWet*(20+9*blend)} fill={chilliRed} stroke="#964a34" stroke-width="1.1" />{/if}
    {#if tomatoWet>0}<ellipse cx={tomatoX*(1-blend)} rx={tomatoWet*(64+48*blend)} ry={tomatoWet*(20+8*blend)} fill="#cb583a" fill-opacity={1-.76*blend} stroke="none" />{/if}
    {#if blend>0}
      <path d="M-89 -5 q8 -8 25 -9 m70 33 q18 1 32 -4 m23 -25 q13 0 23 5" fill="none" stroke="#e08858" stroke-width="1.8" opacity={blend}/>
    {/if}
    {#each vegetables as s (s.i)}
      {@const a = turn*(.81+.045*(s.i%5))}
      {@const u = s.x*Math.cos(a)-s.y*Math.sin(a)}
      {@const v = s.y*Math.cos(a)+s.x*Math.sin(a)}
      <g transform="translate({106*u} {23*v-2}) rotate({s.angle*.69+18*Math.sin(a)}) scale({1.14-.35*blend} {.96-.36*blend})">
        {@render roast(s.i)}
      </g>
    {/each}
    {@render filling(true,bt,blend,turn)}
    {@render filling(false,tt,blend,turn)}
    {#if salt>0}{@render seasoning(salt,'salt',-29,-2,49)}{/if}
    {#if pepper>0}{@render seasoning(pepper,'pepper',31,1,46)}{/if}
    {#if hot>0}{@render bubbles(t,0,0,89,20,hot*.84)}{/if}
  </g>
{/snippet}
