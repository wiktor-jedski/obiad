<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { timer } from './PadThai.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cube, filling, pastry, pie, roastDish, tin } from './RadishPieFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id = $props.id();
  const temperature = '175°C';
  const emptySector = 'M0 0 L160 -21 V-90 H-160 V90 H147Z';
  const portion = 'M0 0 L160 -21 V99Z';
</script>

{#snippet ovenFood(fired: number)}
  {#if step===5 || step===6}{@render roastDish(fired)}
  {:else}{@render pie(1,1,fired,+(step>=20),0)}{/if}
{/snippet}

{#snippet rack()}
  <g stroke="#6d7978" stroke-width="2.3" fill="none"><path d="M-111 2 L-86 -27 H83 L110 3 L91 30 H-88Z M-102 -8 H99 M-95 -18 H92 M-99 15 H101 M-78 -23 l-18 25 m38 -26 -24 42 m47 -42 -20 45 m43 -44 -14 46 m40 -46 -10 46 m36 -46 -2 47 m27 -46 7 45 m17 -45 15 33" /></g>
{/snippet}

{#if step===5 || step===18 || step===20}
  {@const reveal = ease(t,0,.19)}
  {@const load = ease(t,.22,.52)}
  {@const door = ease(t,.07,.21)-ease(t,.54,.67)}
  {@const cook = ease(t,.66,.97)}
  {@const fired = step===5?cook:step===18?.5*cook:.5+.5*cook}
  {@const y = mix(145,step===5?110:99,load)}
  {@const size = mix(1,.58,load)}
  <g transform="translate(0 {-168*(1-reveal)})">
    <KitchenOven setting={temperature} timing={step===5?'~1 h':step===18?'20 min':'15–20 min'} heat={1} {door}>
      {#if load===1}<g transform="translate(160 {y}) scale({size})">{@render ovenFood(fired)}</g>{/if}
    </KitchenOven>
  </g>
  {#if load<1}<g transform="translate(160 {y}) scale({size})">{@render ovenFood(fired)}</g>{/if}
{:else if step===6}
  {@const door = ease(t,.02,.14)}
  {@const unload = ease(t,.15,.37)}
  {@const cool = ease(t,.32,.69)}
  {@const fridgeIn = ease(t,.64,.78)}
  {@const store = ease(t,.78,.97)}
  {@const x = mix(160-65*fridgeIn,217,store)}
  {@const y = mix(mix(110,125,unload),127,store)}
  {@const size = mix(mix(.58,1,unload)-.24*fridgeIn,.46,store)}
  {#if unload<1}<g transform="translate(0 {-173*unload})"><KitchenOven setting={temperature} timing="~1 h" heat={1} {door}>
    {#if unload===0}<g transform="translate(160 110) scale(.58)">{@render roastDish(1)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if fridgeIn>0}<g transform="translate({155*(1-fridgeIn)} 0)" opacity={fridgeIn}>{@render fridge()}</g>{/if}
  {#if unload>0}<g transform="translate({x} {y}) scale({size})">{@render roastDish(1)}<g opacity={1-cool}>{@render steam(0,-24,t)}</g></g>{/if}
  {#if cool>0 && fridgeIn<1}<g opacity={Math.min(1,cool*5)*(1-fridgeIn)}>{@render timer('',cool)}</g>{/if}
{:else if step===19 || step===21}
  {@const door = ease(t,.015,.15)}
  {@const unload = ease(t,.16,.41)}
  {@const scatter = part(t,.42,.99)}
  {@const baked = step===19?.5:1}
  {#if unload<1}<g transform="translate(0 {-168*unload})"><KitchenOven setting={temperature} timing={step===19?'20 min':'15–20 min'} heat={1} {door}>
    {#if unload===0}<g transform="translate(160 99) scale(.58)">{@render ovenFood(baked)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if unload>0}
    <g transform="translate(160 {mix(99,119,unload)}) scale({mix(.58,1,unload)})">
      {#if step===21}<g transform="translate(0 26)" opacity={unload}>{@render rack()}</g>{/if}
      {@render pie(1,1,baked,step===19?scatter:1,step===21?scatter:0)}
      <g opacity={.75*unload*(1-.5*scatter)}>{@render steam(0,-22,t)}</g>
    </g>
  {/if}
{:else if step===22}
  {@const cool = ease(t,.02,.4)}
  {@const reframe = ease(t,.36,.57)}
  {@const x = mix(160,94,reframe)}
  {@const y = mix(119,103,reframe)}
  {@const size = mix(1,.75,reframe)}
  {@const cut1 = ease(t,.52,.62)}
  {@const cut2 = ease(t,.65,.75)}
  {@const lift = ease(t,.78,.85)-ease(t,.88,.94)}
  {@const serve = ease(t,.8,.94)}
  <defs>
    <g id="{id}-top">{@render pastry(1,1)}{@render filling(1,1,1,1,1)}</g>
    <clipPath id="{id}-rest"><path d={emptySector} /></clipPath>
    <clipPath id="{id}-slice"><path d={portion} /></clipPath>
  </defs>
  <g transform="translate({x} {y}) scale({size})">
    <g transform="translate(0 26)">{@render rack()}</g>
    {@render tin()}
    <g clip-path={serve>0||lift>0?`url(#${id}-rest)`:undefined}><use href="#{id}-top" /></g>
    {#if serve>0 || lift>0}<path d="M0 0 L91 -12 L89 0 L0 13Z" fill="#ebc980" stroke="#b59057" stroke-width="1.3" />{/if}
    {#if cut1>0}<path d="M0 0 L{91*cut1} {-12*cut1}" fill="none" stroke="#a07948" stroke-width="1.6" />{/if}
    {#if cut2>0}<path d="M0 0 L{49*cut2} {30*cut2}" fill="none" stroke="#a07948" stroke-width="1.6" />{/if}
    {#if t>=.49 && t<.78}
      {@const second = t>=.635}
      {@const pass = second?cut2:cut1}
      {@const down = second?ease(t,.635,.65)-ease(t,.75,.78):ease(t,.49,.52)-ease(t,.62,.635)}
      <g opacity={Math.min(1,ease(t,.49,.52)*4,1-ease(t,.75,.78))}><ChefKnife transform="translate({(second?49:91)*pass} {(second?30:-12)*pass-27*(1-down)}) rotate({second?31:-7}) scale(.74) translate(48 22)" /></g>
    {/if}
    <g opacity={1-cool}>{@render steam(4,-21,t)}</g>
  </g>
  {#if reframe>0}<g transform="translate({mix(389,234,reframe)} 150) scale(1.13)">{@render plate()}</g>{/if}
  {#if t>.75}
    {@const sx = mix(x,180,serve)}
    {@const sy = mix(y,118,serve)-26*lift}
    {@const sc = mix(size,1,serve)}
    {@const under = ease(t,.75,.79)-ease(t,.94,.995)}
    <g transform="translate({sx} {sy}) scale({sc})">
      {#if under>0}<g transform="translate({63+49*(1-under)} {21-8*(1-under)}) rotate(19) scale(.86)" opacity={under}>{@render spatula()}</g>{/if}
      {#if serve>0 || lift>0}
        <path d="M0 0 L49 30 Q82 23 93 1 L92 14 Q78 37 48 44 L0 13Z" fill="#ca8b48" stroke="#936b41" stroke-width="1.4" />
        <path d="M0 0 L49 30 L48 41 L0 11Z" fill="#f2d496" stroke="#ad894e" stroke-width="1.3" />
        <g transform="matrix(1 .60 0 .58 0 0)">{#each [11,25,39] as dx (dx)}<g transform="translate({dx} 9) scale(.63)">{@render cube(dx)}</g>{/each}</g>
        <path d="M51 35 q25 -7 33 -19 M2 13 l44 27" fill="none" stroke="#f3d09a" stroke-width="1.5" />
        <g clip-path="url(#{id}-slice)"><use href="#{id}-top" /></g>
      {/if}
    </g>
  {/if}
  {#if cool>0 && reframe<1}<g opacity={Math.min(1,cool*5)*(1-reframe)}>{@render timer('',cool)}</g>{/if}
{/if}
