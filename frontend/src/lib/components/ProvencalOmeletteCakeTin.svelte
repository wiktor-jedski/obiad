<svelte:options namespace="svg" />
<script lang="ts">
  import { springform } from './QuarkAndRhubarbPieFood.svelte';
  import { filmSheet, spreader } from './BeefWellingtonFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { omelette, filling } from './ProvencalOmeletteCakeFood.svelte';
  import { finishedCake } from './ProvencalOmeletteCakeServe.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const levels=[0,1,2,3,4,5];
</script>

{#snippet metal()}
  <g transform="translate(0 -10) scale(1 .82)">{@render springform()}</g>
{/snippet}

{#snippet frontWall()}
  <path d="M-100 -10A100 45 0 0 0 100 -10V18A100 45 0 0 1 -100 18Z" fill="#80999e" stroke="#50696e" stroke-width="1.7"/>
  <path d="M-97 -8A98 43 0 0 0 97 -8 M-81 41Q-60 55-32 58" fill="none" stroke="#c1d3d2" stroke-width="2"/>
  <g transform="translate(60 40) rotate(-17)">
    <rect x="-10" y="-4" width="21" height="8" rx="2" fill="#b9c9c7" stroke="#586d72" stroke-width="1.3"/>
    <path d="M-5 -1h14l-2 3H-4Z" fill="#dbe4db" stroke="#6b7d7e" stroke-width="1"/>
  </g>
{/snippet}

{#snippet lining()}
  <path d="M-95 0 Q-91-28 -44-34 Q9-48 59-31 Q98-21 94 0 Q82 34 8 38 Q-73 39-95 0Z" fill="#d3eff0" fill-opacity=".34" stroke="#bed9da" stroke-width="1.3"/>
  <path d="M-89 -5 l14 14 -6 -16 M-75 -18l18 11-7-15 M67 -22l-13 13 21-7 M86 1l-9 10 M-60 20l22 4" fill="none" stroke="#f4ffff" stroke-width="1.7"/>
{/snippet}

{#snippet flaps(fold:number)}
  {#each [-1,1] as side,j (side)}
    {@const f=ease(fold,j*.24,.76+j*.24)}
    {@const outer=mix(129,-9,f)}
    {@const mid=mix(110,36,f)}
    <g transform="scale({side} 1)">
      <path d="M67 -29Q88-22 95-5Q98 13 64 28L{mid-7} {mix(53,26,f)-28*Math.sin(f*Math.PI)}L{outer+3} {mix(44,23,f)-40*Math.sin(f*Math.PI)}L{outer-1} {mix(6,-16,f)-49*Math.sin(f*Math.PI)}L{mid+6} {mix(-19,-29,f)-26*Math.sin(f*Math.PI)}Z" fill="#c6e8ed" fill-opacity=".52" stroke="#b9dbe0" stroke-width="1.25"/>
      <path d="M85 -18L{outer-4} {mix(14,-5,f)-42*Math.sin(f*Math.PI)} M72 23L{mid-4} {mix(39,20,f)-26*Math.sin(f*Math.PI)}l8 -1" fill="none" stroke="#f2ffff" stroke-width="1.65"/>
    </g>
  {/each}
{/snippet}

{#snippet disc(level:number,side=.20)}
  <g transform="translate(0 {15-level*4.8}) scale(.98 .76)">{@render omelette(level%2===0,1,side)}</g>
{/snippet}

{#snippet packed(fold:number)}
  {@render metal()}{@render lining()}
  {#each levels as level (level)}
    {#if level>0}<g transform="translate(0 {17-level*4.8})">{@render filling(1,88,21)}</g>{/if}
    {@render disc(level)}
  {/each}
  {@render frontWall()}
  {@render flaps(fold)}
{/snippet}

{#snippet line()}
  {@const lower=ease(p,.08,.51)}
  {@const mold=ease(p,.45,.90)}
  <g transform="translate(158 106)">
    {@render metal()}{@render frontWall()}
    {#if mold<1}<g transform="translate(0 {-57*(1-lower)}) scale(1.11 {.65+.25*lower})" opacity={1-mold}>{@render filmSheet()}</g>{/if}
    {#if mold>0}<g opacity={mold}>{@render lining()}
      <g transform="translate(0 {-7*(1-mold)}) scale(1 {.53+.47*mold})">{@render flaps(0)}</g>
    </g>{/if}
  </g>
{/snippet}

{#snippet first()}
  {@const place=ease(p,.18,.84)}
  {@const turn=ease(p,.24,.68)}
  {@const sy=Math.cos(Math.PI*turn)}
  <g transform="translate(158 106)">{@render metal()}{@render lining()}</g>
  <g transform="translate({mix(126,158,place)} {mix(47,121,place)-22*Math.sin(Math.PI*place)})">
    {#if place<1}<g transform="translate(37 6) scale(.8)" opacity={1-ease(p,.76,.9)}>{@render spatula()}</g>{/if}
    <g transform="scale(.98 {Math.max(.035,Math.abs(sy))*.76})">{@render omelette(true,1,sy>0?.88:.2)}</g>
  </g>
  <g transform="translate(158 106)">{@render frontWall()}{@render flaps(0)}</g>
{/snippet}

{#snippet build()}
  {@const time=5*part(p,.035,.965)}
  {@const i=Math.min(4,Math.floor(time))}
  {@const f=time-i}
  {@const spread=ease(f,.06,.47)}
  {@const drop=ease(f,.55,.95)}
  <g transform="translate(158 106)">
    {@render metal()}{@render lining()}
    {#each levels as z (z)}
      {#if z<=i}
        {@render disc(z)}
        <clipPath id="{id}-spread{z}"><rect x="-89" y="-32" width={178*(z<i?1:spread)} height="74"/></clipPath>
        <g transform="translate(0 {13-z*4.8})" clip-path="url(#{id}-spread{z})">{@render filling(1,88,21)}</g>
      {/if}
    {/each}
    {#if f<.55}<g transform="translate({-84+166*spread} {13-i*4.8-17*(1-ease(f,0,.06))-17*ease(f,.47,.54)}) rotate({-10+7*Math.sin(spread*Math.PI)}) scale(1.15)" opacity={ease(f,0,.05)-ease(f,.47,.55)}>{@render spreader()}</g>{/if}
    {#if f>.51}<g transform="translate({-27*(1-drop)} {15-(i+1)*4.8-74*(1-drop)}) rotate({4*(1-drop)}) scale(.98 .76)" opacity={ease(f,.51,.55)}>{@render omelette((i+1)%2===0,1,.20)}</g>{/if}
    {@render frontWall()}{@render flaps(0)}
  </g>
{/snippet}

{#snippet chill()}
  {@const fold=ease(p,.04,.48)}
  {@const camera=ease(p,.49,.75)}
  {@const insert=ease(p,.73,.97)}
  {@const size=mix(1,.53,camera)-.13*insert}
  <g transform="translate({330*(1-camera)} 0)">{@render fridge()}</g>
  <g transform="translate({mix(158,73,camera)+144*insert} {mix(106,122,camera)-8*insert-13*Math.sin(Math.PI*insert)}) scale({size})">{@render packed(fold)}</g>
{/snippet}

{#snippet unmold()}
  {@const open=ease(p,.025,.18)}
  {@const cap=ease(p,.19,.32)}
  {@const turn=ease(p,.32,.57)}
  {@const lift=ease(p,.60,.81)}
  {@const peel=ease(p,.79,.98)}
  {@const angle=Math.PI*turn}
  {@const c=Math.cos(angle)-.82*Math.sin(angle)}
  {@const edge=turn<1?23*Math.sin(angle):0}
  {@const plane=mix(98,145,turn)-21*Math.sin(Math.PI*turn)}
  {#if c>=0}
    {#if edge>0}<path transform="translate(158 {plane})" d="M-100 0H100V{edge}Q0 {edge+9} -100 {edge}Z" fill="#879ea2" stroke="#586f75"/>{/if}
    <g transform="translate(158 {plane}) scale(1 {Math.max(.03,c)})">{@render packed(1-open)}</g>
    {#if cap>0}<g transform="translate(158 {plane-10*c-65*(1-cap)}) scale(1.38 {-Math.max(.03,c)*1.76})" opacity={ease(cap,0,.2)}>{@render plate()}<ellipse rx="58" ry="15" fill="#d2dacf" stroke="#9eaaa2"/></g>{/if}
  {:else}
    <g transform="translate(158 {plane}) scale(1.38 {Math.max(.03,-c)*1.76})">{@render plate()}</g>
    <g transform="translate(158 {plane-46*(-c)}) scale(1 {Math.max(.03,-c)})">
      {@render finishedCake()}
      {#if peel<1}
        <g transform="translate({73*peel} {-62*peel}) rotate({20*peel})" opacity={1-ease(peel,.60,1)}>
          <path d="M-98 31 Q-102 5 -87 -12 Q-35-39 49-25 Q98-16 96 10L104 50 86 43 Q74 47 62 46L57 34Q-9 54-73 29L-83 47 -106 52Z" fill="#d6eef0" fill-opacity=".35" stroke="#c5e0e2" stroke-width="1.3"/>
          <path d="M-92 35l12-30-1 16 M-75 -13l20 7 M67-16l-12 8 18-3 M89 15l7 24" stroke="#eefafb" fill="none"/>
        </g>
      {/if}
    </g>
    {#if lift<1}
      {#if edge>0}<path transform="translate(158 {plane-5})" d="M-99 0H99v{edge}Q0 {edge+6} -99 {edge}Z" fill="#879ea2" stroke="#586f75"/>{/if}
      <g transform="translate({158-13*lift} {plane-5-64*lift}) scale(1 {Math.max(.03,-c)})" opacity={1-ease(lift,.75,1)}>
        <path d="M-99 -6v-36a99 36 0 0 1 198 0v36a99 36 0 0 1-198 0Z" fill="#8ba1a5" stroke="#526a73"/>
        <ellipse cy="-42" rx="99" ry="34" fill="#b8c7c7" stroke="#627d82"/><ellipse cy="-42" rx="84" ry="26" fill="none" stroke="#9caeb0"/>
      </g>
    {/if}
  {/if}
{/snippet}

{#if step===24}{@render line()}{:else if step===25}{@render first()}{:else if step===26}{@render build()}{:else if step===27}{@render chill()}{:else if step===28}{@render unmold()}{/if}
