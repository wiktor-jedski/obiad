<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { microwave, door } from './KoshariMicrowave.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { kernel } from './IrishStewFood.svelte';
  import { longGrain } from './CurryRiceWithChickenFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { casserole, kidney, roast, tomato, chilliRed } from './VegetarianChilliFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const windowGrains = sites(18);
  const grains = sites(73);
  const bites = sites(8);
  const helpings = [{x:124,y:145},{x:152,y:142}];
</script>

{#snippet grain(i: number)}
  {#if i%3===0}{@render longGrain(i,1,.14)}{:else}{@render kernel(i,1)}{/if}
{/snippet}

<!-- The cut corner at (27,-30) is both the steam vent and the pouring lip. -->
{#snippet pouch(level: number)}
  <path d="M-27 -39 H17 L27 -30 Q22 -11 28 24 L31 36 Q13 43 -1 40 Q-18 43 -31 36 L-27 21 Q-22 0 -27 -31Z" fill="#247b78" stroke="#345856" />
  <path d="M-25 -37 H15 L19 -33 H-25Z M-28 33 Q-18 28 -19 18 M26 34 L20 21" stroke="#87b5a2" fill="none" stroke-width="1.7" />
  <path d="M17 -39 L27 -30 L19 -32Z" fill="#555a4d" stroke="#b6c4a4" stroke-width="1" />
  <path d="M-19 -16 Q-1 -23 20 -16 L20 18 Q2 24 -20 17Z" fill="#f4deb2" stroke="#ced0aa" stroke-width="1" />
  <g stroke="#996b37" stroke-width="1" fill="#d6a858">
    <path d="M-7 0 L6 -14" fill="none" stroke-width="1.6" />
    <path d="M-3 -4 Q-9 -5 -8 -11 Q-2 -10 -3 -4Z M-3 -4 Q3 -3 7 -8 Q1 -9 -3 -4Z M2 -9 Q-3 -12 -2 -16 Q4 -15 2 -9Z M2 -9 Q8 -8 10 -13 Q4 -14 2 -9Z" />
  </g>
  <ellipse cy="10" rx="17" ry="6.4" fill="#e2d3ab" stroke="#b59d71" stroke-width="1" />
  {#each windowGrains as s (s.i)}
    {#if s.x>1-2*level}<g transform="translate({14*s.x} {10+4*s.y}) rotate({s.angle}) scale(.46)">{@render grain(s.i)}</g>{/if}
  {/each}
  <path d="M-24 -23 Q-21 -10 -22 3 M18 29 l4 -1" fill="none" stroke="#7ab5a1" stroke-width="2" />
{/snippet}

{#snippet microwaveGrains()}
  {@const inside = ease(p,.045,.265)-ease(p,.754,.947)}
  {@const shut = ease(p,.266,.39)-ease(p,.64,.75)}
  {@const on = ease(p,.392,.425)-ease(p,.622,.645)}
  {@const elapsed = part(p,.406,.63)}
  {@const seconds = Math.ceil(60*(1-elapsed))}
  {@const x = mix(70,196,inside)}
  {@const y = mix(126,100,inside)-7*Math.sin(Math.PI*inside)}
  {@render microwave(on)}
  <rect x="258" y="55" width="44" height="31" rx="3" fill="#384e49" stroke="none" />
  <g text-anchor="middle" fill="#d3efa9" stroke="none" font-family="monospace" font-weight="bold">
    <text x="280" y="68" font-size="12">HIGH</text>
    <text x="280" y="82" font-size="13">{seconds===60?'1:00':'0:'+String(seconds).padStart(2,'0')}</text>
  </g>
  <g transform="translate({x} {y}) scale({mix(1,.65,inside)})">
    {@render pouch(1)}
    <g transform="translate(23 -33) scale(.43 .66)" opacity={ease(p,.61,.79)}>{@render steam(0,0,p)}</g>
  </g>
  {@render door(shut)}
{/snippet}

{#snippet grainServing(t: number)}
  {@const tip = ease(t,.035,.20)-ease(t,.78,.96)}
  {@const leave = ease(t,.81,1)}
  {@const lipX = mix(266,207,tip)+65*leave}
  {@const lipY = mix(39,77,tip)-57*leave}
  {@const mound = Math.sqrt(part(t,.37,.87))}
  {#if mound>0}
    <g transform="translate(207 141) scale({mound})">
      <path d="M-42 2 Q-42 -4 -36 -6 Q-31 -14 -22 -12 Q-11 -22 0 -18 Q12 -23 22 -13 Q33 -13 38 -5 Q49 3 39 8 Q27 14 12 12 Q0 16 -14 11 Q-30 13 -42 6Z" fill="#d4b481" stroke="#a88458" stroke-width="1.3" />
    </g>
  {/if}
  {#each grains as s (s.i)}
    {@const at = .202+.46*s.i/(grains.length-1)}
    {#if t>=at}
      {@const fall = part(t,at,at+.17)}
      {@const roll = ease(t,at+.17,at+.25)}
      {@const gx = 207+38*s.x}
      {@const gy = 140+12*s.y-4*(1-s.x*s.x)}
      <g transform="translate({mix(207+2*s.x,mix(207+8*s.x,gx,roll),fall)} {mix(77,gy,fall*fall)}) rotate({s.angle+65*(1-fall)}) scale(.78 .69)">{@render grain(s.i)}</g>
    {/if}
  {/each}
  {#if leave<1}
    <g transform="translate({lipX} {lipY}) rotate({109*tip}) scale(.73) translate(-27 30)" opacity={1-leave}>
      {@render pouch(1-ease(t,.202,.7))}
    </g>
  {/if}
{/snippet}

{#snippet served(n: number,t: number)}
  {@const h = helpings[n]}
  {@const poured = ease(t,.615,.83)}
  {#if poured>0}
    <g transform="translate({h.x} {h.y}) scale({Math.sqrt(poured)})">
      <path d="M-29 -1 Q-30 -8 -22 -10 Q-14 -17 -6 -14 Q4 -19 13 -12 Q25 -13 27 -6 Q36 1 27 7 Q19 12 9 10 Q-2 17 -13 11 Q-28 13 -29 -1Z" fill={chilliRed} stroke="#914531" stroke-width="1.1"/>
      <path d="M-25 -1 q3 -4 9 -5 M8 8 q6 .6 12 -3" fill="none" stroke="#d47f50" stroke-width="1.4"/>
    </g>
    {#each bites as s (s.i)}
      {@const at = .62+.012*s.i}
      {@const f = part(t,at,at+.105)}
      {#if t>=at}
        <g transform="translate({mix(h.x,h.x+21*s.x,f)} {mix(111,h.y+8*s.y-2,f*f)}) rotate({s.angle+53*(1-f)+21*n}) scale(.80 .71)">
          {#if s.i%3===0}{@render roast(s.i+n)}{:else if s.i%3===1}{@render kidney()}{:else}{@render tomato()}{/if}
        </g>
      {/if}
    {/each}
  {/if}
{/snippet}

{#snippet serve()}
  {@const clock = 2*part(p,.40,.865)}
  {@const n = Math.min(1,Math.floor(clock))}
  {@const f = clock-n}
  {@const focus = ease(p,.875,.986)}
  {@const travel = ease(f,.25,.568)-ease(f,.83,1)}
  {@const load = ease(f,.135,.22)-ease(f,.612,.774)}
  {@const tilt = 49*(ease(f,.555,.68)-ease(f,.775,.87))}
  {@const a = tilt*Math.PI/180}
  {@const tx = helpings[n].x}
  {@const lx = mix(82,tx-9,travel)}
  {@const ly = mix(44,105,travel)+21*(ease(f,.04,.14)-ease(f,.22,.38))-12*Math.sin(Math.PI*travel)}
  <g transform="translate({75-106*focus} {66-105*focus}) scale(.52)">
    {@render casserole(1,1,1,1,1,.60,p,1-.115*(n+ease(f,.135,.22)))}
    {@render steam(-11,-15,p)}
  </g>
  <g transform="translate({mix(165,160,focus)} {mix(145,119,focus)}) scale({1+.15*focus}) translate(-165 -145)">
    <g transform="translate(165 145) scale(1.43 1.48)">{@render plate()}</g>
    {@render grainServing(part(p,0,.4))}
    {#each helpings as h,i (h.x)}{@render served(i,part(clock-i))}{/each}
    {#if focus>0}<g opacity={focus*.8}>{@render steam(140,126,p)}{@render steam(206,123,p+.26)}</g>{/if}
  </g>
  {#if p>=.389 && p<.885}
    {@const show = ease(p,.389,.405)-ease(p,.866,.885)}
    {@render stream(lx+12*Math.cos(a),ly+12*Math.sin(a),tx,helpings[n].y,chilliRed,5.6,ease(f,.59,.63)-ease(f,.755,.79))}
    <g transform="translate({lx} {ly-16*(1-show)}) rotate({tilt}) scale(.95) translate(11 1)" opacity={show}>
      <KitchenLadle full={load} liquid={chilliRed}/>
      <g opacity={load}>
        <g transform="translate(-15 -2) scale(.53)">{@render kidney()}</g>
        <g transform="translate(-7 -2) rotate(21) scale(.47)">{@render roast(1+n)}</g>
      </g>
    </g>
  {/if}
{/snippet}

{#if step===6}{@render microwaveGrains()}{:else if step===7}{@render serve()}{/if}
