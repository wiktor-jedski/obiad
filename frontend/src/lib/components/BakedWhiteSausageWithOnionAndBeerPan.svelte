<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { crescent, dish } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  const onions = sites(30);
  export { onionBed };
</script>

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, burner } from './KitchenWok.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { stream } from './OssobucoFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const foam = sites(14);
  function point(cx:number, cy:number, scale:number, angle:number, x:number, y:number) {
    const a=angle*Math.PI/180;
    return [cx+scale*(x*Math.cos(a)-y*Math.sin(a)), cy+scale*(x*Math.sin(a)+y*Math.cos(a))];
  }
  function sector(x:number,y:number) {
    return Math.floor((Math.atan2(y,x)+2*Math.PI+Math.PI/6)%(2*Math.PI)/(Math.PI/3));
  }
</script>

{#snippet liquor(wet:number, roast:number)}
  {#if wet>0}
    <ellipse cx={30*(1-wet)} rx={105*Math.sqrt(wet)} ry={32*Math.sqrt(wet)} fill={`hsl(${41-10*roast} 66% ${59-14*roast}%)`} fill-opacity={.78+.12*roast} stroke="none" />
    <path d="M-89 7 q7 5 17 6 M54 -17 q20 2 28 7" fill="none" stroke="#f2d995" stroke-width="2" opacity={wet*.82} />
  {/if}
{/snippet}

{#snippet onionBed(wet=1, roast=0)}
  {@render dish()}
  {@render liquor(wet,roast)}
  {#each onions as s (s.i)}
    <g transform="translate({94*s.x} {27*s.y}) rotate({s.angle*.64})">{@render crescent(1,roast)}</g>
  {/each}
{/snippet}

{#snippet fry()}
  {@const measures=part(p,.01,.35)*4}
  {@const count=Math.min(3,Math.floor(measures))}
  {@const f=measures-count}
  {@const oil=(count+ease(f,.65,.82))/4}
  {@const add=part(p,.36,.57)}
  {@const tilt=41*(ease(add,.01,.28)-ease(add,.84,1))}
  {@const leave=ease(add,.84,1)}
  {@const bx=72-80*leave}
  {@const by=50-30*leave}
  {@const cook=part(p,.56,.815)}
  {@const spin=4*Math.PI*cook}
  {@const soft=ease(cook)}
  {@render burner(.36)}
  <Skillet />
  {#if oil>0}
    <ellipse cx={mix(154,146,oil)} cy="120" rx={90*Math.sqrt(oil)} ry={27*Math.sqrt(oil)} fill="#ba9f58" fill-opacity=".4" stroke="none" />
    <path d="M67 124 q8 7 19 8 M192 103 q13 3 19 8" stroke="#efcf82" opacity={oil} fill="none" />
  {/if}
  {#if leave<1}<g transform="translate({bx} {by}) rotate({tilt})" opacity={1-leave}>{@render bowl()}</g>{/if}
  {#each onions as s (s.i)}
    {@const at=.06+.35*(1-s.x)/2}
    {@const slide=ease(add,at,at+.18)}
    {@const drop=ease(add,at+.15,at+.43)}
    {@const src=point(bx,by,1,tilt,mix(18*s.x,26,slide),mix(3*s.y-4,0,slide))}
    {@const a=.54*Math.sin(spin)}
    {@const x=146+81*(s.x*Math.cos(a)-s.y*Math.sin(a))}
    {@const y=120+23*(s.x*Math.sin(a)+s.y*Math.cos(a))}
    <g transform="translate({mix(src[0],x,drop)} {mix(src[1],y,drop*drop)}) rotate({mix(tilt+s.angle*.4,s.angle*.64+19*a,drop)}) scale({mix(.65,1,drop)})">{@render crescent(soft)}</g>
  {/each}
  {#if measures<4}{@render oilMeasure(f,154,120)}{/if}
  {#if p>.54 && p<.845}
    {@const contact=ease(p,.54,.58)-ease(p,.807,.845)}
    <g opacity={Math.min(1,contact*4)}><WoodenSpoon x={146+48*Math.sin(spin)} y={117-12*Math.cos(spin)-25*(1-contact)} angle={22+16*Math.sin(spin)} /></g>
  {/if}
  {#if p>.83}{@render seasoning(part(p,.83,.98),'salt',146,119,63)}{/if}
{/snippet}

{#snippet spread()}
  {@const lift=ease(p,.025,.25)}
  {@const empty=part(p,.25,.61)}
  {@const exit=ease(p,.61,.72)}
  {@const cx=mix(146,228,lift)+6*exit}
  {@const cy=mix(120,63,lift)-8*exit}
  {@const size=mix(1,.53,lift)}
  {@const angle=-19*lift*(1-exit)}
  {@const sweeps=part(p,.64,.97)*6}
  <g transform="translate(160 121)" opacity={lift}>
    {@render dish()}
  </g>
  <g transform="translate({cx} {cy}) rotate({angle}) scale({size}) translate(-146 -120)" opacity={1-exit}>
    <Skillet /><ellipse cx="146" cy="120" rx="90" ry="27" fill="#ba9f58" opacity={.4*(1-empty)} stroke="none" />
  </g>
  {#each onions as s (s.i)}
    {@const at=.03+.33*(s.x+1)/2}
    {@const slide=ease(empty,at,at+.25)}
    {@const drop=ease(empty,at+.24,at+.55)}
    {@const src=point(cx,cy,size,angle,mix(81*s.x,-96,slide),mix(23*s.y,2*s.y,slide))}
    {@const shove=ease(sweeps-sector(s.x,s.y),.08,.67)}
    {@const x=160+mix(18+25*s.x,94*s.x,shove)}
    {@const y=121+mix(11*s.y,27*s.y,shove)}
    <g transform="translate({mix(src[0],x,drop)} {mix(src[1],y,drop*drop)}) rotate({s.angle*.64+angle*(1-drop)}) scale({mix(size,1,drop)})">{@render crescent(1)}</g>
  {/each}
  {#if p>.615 && p<1}
    {@const n=Math.min(5,Math.floor(sweeps))}
    {@const f=sweeps-n}
    {@const push=ease(f,.04,.68)-ease(f,.73,1)}
    {@const rad=n*Math.PI/3}
    {@const contact=ease(p,.615,.65)-ease(p,.965,1)}
    <g opacity={Math.min(1,4*contact)}><WoodenSpoon x={mix(178,160+85*Math.cos(rad),push)} y={121+25*push*Math.sin(rad)-26*(1-contact)} angle={18+push*18*Math.cos(rad)} /></g>
  {/if}
{/snippet}

{#snippet pourBeer()}
  {@const tip=ease(p,.06,.26)-ease(p,.76,.9)}
  {@const wet=ease(p,.28,.77)}
  {@const flow=ease(p,.25,.32)-ease(p,.72,.78)}
  {@const leave=ease(p,.82,.98)}
  {@const x=190+56*leave}
  {@const y=61-12*(1-tip)-48*leave}
  {@const level=.5*(1-wet)}
  <g transform="translate(160 121)">{@render onionBed(wet)}</g>
  {@render stream(x,y,190,121,'#e1b34f',5.5,flow)}
  <g transform="translate({x} {y}) rotate({-61*tip}) scale(.93) translate(27 25)" opacity={1-leave}>
    {@render measuringCup(level,'#e0ad46')}
    {#if level>0}<path d="M-15 {19-38*level} q3 -3.4 6 -.8 q3 -2 5 .4" stroke="#fff0c7" fill="none" stroke-width={2.2*(1-wet)} />{/if}
  </g>
  {#each foam as b (b.i)}
    {@const at=.28+b.i*.021}
    {@const bubble=part(p,at,at+.27)}
    {#if bubble>0 && bubble<1}<ellipse cx={190+b.x*(4+17*bubble)} cy={121+b.y*6*bubble} rx={1+2*bubble} ry={.8+.6*bubble} fill="#f6e8b6" stroke="#e8cb86" stroke-width=".65" opacity={1-bubble} />{/if}
  {/each}
{/snippet}

{#if step===3}{@render fry()}
{:else if step===4}{@render spread()}
{:else if step===5}{@render pourBeer()}{/if}
