<svelte:options namespace="svg" />

<script lang="ts">
  import ZucchiniFrying, { spatula } from './ZucchiniFrying.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { patty, cream } from './PotatoAndCarrotPancakesFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const batch = [
    {x: 105,y: 117, tx: 192,ty: 114, px: -34,py: -7, a: -7},
    {x: 168,y: 110, tx: 254,ty: 110, px: 33,py: -8, a: 10},
    {x: 150,y: 136, tx: 225,ty: 142, px: -1,py: 12, a: -2},
  ];
  const time = $derived(3*part(t,.025,.955));
  const flipTime = $derived(3*part(t,.19,.72));
  const reframe = $derived(step===14 ? ease(t,0,.19) : Number(step===15));
  const panScale = $derived(mix(1,.63,reframe));
  const panX = $derived(-24*reframe-(step===15 ? 198*ease(t,.01,.17) : 0));
  const panY = $derived(33*reframe);
  const travelTime = $derived(3*part(t,step===14 ? .19 : .16,step===14 ? .92 : .66));
  const center = $derived(94-208*(1-ease(t,0,.16))+66*ease(t,.68,.85));
  const paperX = $derived(177*(1-reframe)+(step===15 ? 178*ease(t,.68,.86) : 0));
</script>

{#snippet sizzle(x: number,y: number,strength: number)}
  <g transform="translate({x} {y})" stroke="#f1e4a4" fill="none" opacity={strength} stroke-width="1.25">
    {#each [-23,-15,11,24] as dx,i (dx)}
      {@const f = (t*6+i*.24)%1}
      <ellipse cx={dx} cy={(i%2 ? -7 : 6)-2*f} rx={.9+1.9*f} ry={.55+1.1*f} opacity={1-f} />
    {/each}
  </g>
{/snippet}

{#snippet paper()}
  <g transform="translate({paperX} 0)">
    <path d="M149 101 L275 83 L301 151 L173 177Z" fill="#d5d9ca" stroke="#b1b8aa" />
    <path d="M149 96 L274 81 L300 148 L172 173Z" fill="#fbfaeb" stroke="#b8bca9" stroke-width="1.5" />
    <path d="M156 99 L270 86 L293 145 L177 166Z" fill="none" stroke="#cfd3c3" stroke-width="1.4" stroke-dasharray="1.6 3.2" />
    <path d="M163 107 l7 -5 7 3 7 -5 7 3 M250 96 l7 -5 7 3 m-73 63 7 -5 7 3 7 -5 7 3 M259 148 l7 -5 7 3 7 -5" fill="none" stroke="#e1e2d3" stroke-width="1.6" />
    {#each batch as site,i (site)}
      {@const absorbed = step===15 ? 1 : ease(travelTime-i,.68,.99)}
      {#if absorbed>0}
        <g transform="translate({site.tx} {site.ty}) rotate({site.a}) scale({absorbed})" fill="#d1c799" stroke="none">
          <path d="M-30 -2 Q-27 -12 -15 -10 Q-6 -16 8 -12 Q22 -13 26 -6 Q34 -2 29 6 Q25 13 14 11 Q0 16 -9 12 Q-24 14 -27 7 Q-36 4 -30 -2Z" />
          <ellipse cx="28" cy="8" rx="3" ry="1.8"/>
        </g>
      {/if}
    {/each}
  </g>
{/snippet}

{#snippet scoopBatter(i: number)}
  {@const site = batch[i]}
  {@const f = part(time-i)}
  {@const lower = ease(f,.015,.34)}
  {@const drop = ease(f,.37,.63)}
  {@const exit = ease(f,.61,.96)}
  {@const sx = mix(site.x-48,site.x,lower)+26*exit}
  {@const sy = mix(site.y-50,site.y-25,lower)-12*exit}
  {#if (time>=i || i===0) && f<1}
    <g transform="translate({sx} {sy}) rotate({-56*(ease(f,.3,.56)-exit)})" opacity={1-exit}>{@render spoon()}</g>
  {/if}
  {#if time>=i || i===0}
    <g transform="translate({mix(sx,site.x,drop)} {mix(sy-4,site.y,drop*drop)}) rotate({site.a*drop-14*(1-drop)}) scale({mix(.78,1,drop)})">{@render patty(0)}</g>
    {@render sizzle(site.x,site.y,drop*.6)}
  {/if}
{/snippet}

{#snippet flatten(i: number)}
  {@const site = batch[i]}
  {@const f = part(time-i)}
  {@const down = ease(f,.025,.36)-ease(f,.65,.95)}
  {@const flat = ease(f,.35,.64)}
  <g transform="translate({site.x} {site.y}) rotate({site.a})">{@render patty(flat)}</g>
  {@render sizzle(site.x,site.y,.65)}
  {#if time>=i && f<1}
    <g transform="translate({site.x-6+12*flat} {site.y-42+36*down}) rotate({13-23*flat})" opacity={1-ease(f,.80,.99)}>
      {@render spoon()}
      <path d="M-12 2 Q-15 -6 -3 -9 Q7 -12 12 -7 Q16 -1 4 5 Q-8 10 -12 2Z" fill="#aebfc0" stroke="#708889" stroke-width="1.1" /><path d="M-8 -2 q2 -4 9 -5" fill="none" stroke="#e6ece5" stroke-width="1.8" />
    </g>
  {/if}
{/snippet}

{#snippet fry(i: number)}
  {@const site = batch[i]}
  {@const f = part(flipTime-i)}
  {@const check = i===2 ? ease(t,.83,.94) : 0}
  {@const under = ease(f,.02,.23)-ease(f,.75,.98)+(i===2 ? ease(t,.76,.83)-ease(t,.94,.99) : 0)}
  {@const turn = ease(f,.28,.72)}
  {@const face = Math.cos(Math.PI*(turn+check))}
  {@const lift = 24*Math.sin(Math.PI*turn)+18*Math.sin(Math.PI*check)}
  {@const rim = ease(t,.015,.28)}
  {#if under>0}
    <g transform="translate({site.x+7+31*(1-under)} {site.y+5-lift}) rotate({8-13*under}) scale(.83)" opacity={under}>{@render spatula()}</g>
  {/if}
  <g transform="translate({site.x} {site.y-lift}) rotate({site.a+9*Math.sin((turn+check)*Math.PI)})">
    <g transform="scale(1 {Math.max(.09,Math.abs(face))})">{@render patty(1,turn<.5 ? 0 : .90+.10*ease(t,.73,.92),rim)}</g>
  </g>
  {@render sizzle(site.x,site.y,1-lift/24)}
{/snippet}

{#snippet transfer(i: number)}
  {@const site = batch[i]}
  {@const f = part(travelTime-i)}
  {@const go = ease(f,.24,.70)}
  {@const lift = ease(f,.15,.32)-ease(f,.57,.70)}
  {@const under = ease(f,.015,.18)-ease(f,.71,.97)}
  {@const x = step===14 ? mix(panX+site.x*panScale,site.tx+paperX,go) : mix(site.tx+paperX,center+site.px,go)}
  {@const y = (step===14 ? mix(panY+site.y*panScale,site.ty,go) : mix(site.ty,133+site.py,go))-24*lift}
  {@const size = step===14 ? mix(panScale,.91,go) : mix(.91,1.04,go)}
  {#if under>0}<g transform="translate({x+5+26*(1-under)} {y+4}) scale({.76*size})" opacity={Math.min(1,4*under)}>{@render spatula()}</g>{/if}
  <g transform="translate({x} {y}) rotate({site.a}) scale({size})">{@render patty(1,1)}</g>
  {#if step===14 && lift>0 && go<.8}
    {@const drop = part(f,.27,.54)}
    <path d="M0 0 q-4 5 -1 6 q4 0 1 -6Z" transform="translate({x-10} {y+8+15*drop}) scale(.65)" fill="#dbc164" stroke="none" opacity={Math.sin(Math.PI*drop)} />
  {/if}
{/snippet}

{#if step===10}
  <ZucchiniFrying step={18} progress={t} />
{:else}
  <g transform="translate({panX} {panY}) scale({panScale})"><ZucchiniFrying step={18} progress={1} /></g>
  {#if step>=14}{@render paper()}{/if}
  {#if step===15}<g transform="translate({center} 133) scale(1.42 1.53)">{@render plate()}</g>{/if}
  {#each batch as site,i (site)}
    {#if step===11}{@render scoopBatter(i)}
    {:else if step===12}{@render flatten(i)}
    {:else if step===13}{@render fry(i)}
    {:else if step===14 || step===15}{@render transfer(i)}{/if}
  {/each}
  {#if step===15 && t>.74}
    {@const reach = ease(t,.74,.87)}
    {@const leave = ease(t,.89,.98)}
    {@const drop = ease(t,.865,.915)}
    {@const aim = center+batch[1].px}
    {@const x = mix(aim+48,aim,reach)+29*leave}
    {@const y = mix(56,112,reach)-46*leave}
    {#if leave<1}<g transform="translate({x} {y}) rotate({-40*drop}) scale(.82)" opacity={reach-leave}>{@render spoon()}</g>{/if}
    <g transform="translate({mix(x,aim,drop)} {mix(y-3,124,drop*drop)}) scale({.87+.13*drop})" opacity={reach}>{@render cream()}</g>
    <g transform="translate({center-12} 114)">{@render steam(t,ease(t,.75,.91))}</g>
  {/if}
{/if}
