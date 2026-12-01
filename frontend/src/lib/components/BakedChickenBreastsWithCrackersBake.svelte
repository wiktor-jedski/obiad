<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { dish } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { spreader } from './BeefWellingtonFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { bread, plate, steam } from './BreadOmeletteFood.svelte';
  import { fillet, inDish, inBowl, filletScale, marinadeBowl, casserole, crust, crumb, spread } from './BakedChickenBreastsWithCrackersFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const arc=(f:number)=>Math.sin(Math.PI*f);
  const spoonCrumbs=Array.from({length:13},(_,i)=>({x:9*Math.cos(i*2.4)*Math.sqrt(i/13),y:3.5*Math.sin(i*2.4)*Math.sqrt(i/13)}));
</script>

{#snippet transfer()}
  {@const t=4*part(p,.035,.68)}
  {@const lift=ease(p,.69,.79)}
  {@const tip=ease(p,.765,.885)}
  {@const emptied=ease(p,.80,.91)}
  {@const gone=ease(p,.91,.995)}
  {@const dx=mix(221,160,gone)}
  {@const dy=mix(125,122,gone)}
  {@const size=mix(.72,1,gone)}
  {#if lift>0 && gone<1}<g transform="translate({31-132*gone} 144)" opacity={lift}>
    <path d="M-19 0 H19 L15 29 Q1 35 -15 29Z" fill="#87938e" stroke="#5d6863"/>
    <ellipse rx="19" ry="6" fill="#485657" stroke="#afbbb0"/>
    <path d="M-8 9 l1 14 m12 -14 -1 14" fill="none" stroke="#afbbb0"/>
  </g>{/if}
  {#if gone<1}<g transform="translate({67-80*gone} {102-29*lift-22*gone}) rotate({-44*tip}) scale(.6 .68)">{@render marinadeBowl(1-emptied)}</g>{/if}
  {#if emptied>0 && emptied<1}<path d="M{67-62*Math.cos(44*tip*Math.PI/180)} {73+62*Math.sin(44*tip*Math.PI/180)} Q18 130 27 {129+15*ease(p,.80,.82)}" fill="none" stroke="#b68444" stroke-width={3.5*Math.sin(emptied*Math.PI)}/>{/if}
  <g transform="translate({dx} {dy}) scale({size}) translate(-160 -123)">{@render dish()}</g>
  {#each inDish as s,i (s)}
    {@const f=t-i}
    {@const carry=ease(f,.16,.76)}
    {@const x=mix(67+inBowl[i][0]*.60,dx+s[0]*size,carry)}
    {@const y=mix(102+inBowl[i][1]*.68,dy+s[1]*size,carry)-51*arc(carry)}
    <g transform="translate({x} {y}) rotate({-10*arc(carry)}) scale({mix(.63*.60,.76*size,carry)} {mix(.40*.68,.46*size,carry)})">{@render fillet(id,1)}</g>
    {#if f>0 && f<1}
      {@const grip=ease(f,0,.15)-ease(f,.77,1)}
      <g transform="translate({x-8} {y-2-26*(1-grip)}) scale(.64)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
{/snippet}

{#snippet mustard()}
  <path d="M-12 0 Q-10 -5 -5 -5 Q-2 -10 3 -8 Q5 -6 9 -5 Q14 -2 12 1 Q4 5 -4 3 Q-12 4 -12 0Z" fill="#d3a13b" stroke="#a47730" stroke-width="1.1"/>
  <path d="m-7 -1 1.3 -.5 m6 -2 1 .5 m4 2 .8 -.5" stroke="#957131" stroke-width="1.1"/>
{/snippet}

{#snippet cheeseBowl()}
  {@const scoop=ease(p,.045,.15)}
  {@const carry=ease(p,.145,.32)}
  {@const drop=ease(p,.295,.355)}
  {@const leave=ease(p,.31,.42)}
  {@const add=ease(p,.40,.55)}
  {@const slip=ease(p,.52,.59)}
  {@const stir=ease(p,.61,.955)}
  {@const a=stir*5.5*Math.PI}
  <g transform="translate({64-124*leave} 93)" opacity={1-leave}>
    <!-- The peeled-back foil reveals soft cheese rather than a block for grating. -->
    <path d="M-34 -8 -29 -33 Q-28 -38 -22 -35 L23 -31 30 -9Z" fill="#c6d3cd" stroke="#8d9f9e"/>
    <path d="m-25 -29 25 4 17 10 m-30 -14 30 7" fill="none" stroke="#eff2dd"/>
    <path d="M-34 -9 H32 L27 17 Q0 25 -28 16Z" fill="#b4cbc2" stroke="#6e9290"/>
    <rect x="-34" y="-15" width="67" height="16" rx="6" fill="#f7edce" stroke="#93a9a0"/>
    <g transform="translate(-1 -8) scale(.66 .48)" opacity={1-.65*scoop}>{@render spread(0)}</g>
    <path d="m-8 6 8 -4 9 2 -2 7 -14 1Z" fill="#ecd28d" stroke="#b79c62" stroke-width="1.1"/>
  </g>
  <g transform="translate(169 128) scale(1.14 1.17)">{@render bowl()}</g>
  {#if drop>0}<g transform="translate(169 127) scale({drop*(1+.08*stir)} {drop})">{@render spread(stir)}</g>{/if}
  {#if p<.41}
    <g transform="translate({mix(62,157,carry)+15*leave} {mix(86,120,carry)-19*(1-scoop)-29*arc(carry)-41*leave}) rotate({-5-26*drop}) scale(.9)" opacity={1-leave}>
      {@render spoon()}<g transform="scale({.55*scoop*(1-drop)} {.52*scoop*(1-drop)})">{@render spread(0)}</g>
    </g>
  {/if}
  {#if p>.36 && p<.64}
    {@const up=ease(p,.59,.64)}
    <g transform="translate({mix(218,175,add)} {mix(63,112,add)-21*up}) rotate({-39*slip})" opacity={ease(p,.36,.4)-up}>
      {@render spoon()}<g transform="scale({1-slip})">{@render mustard()}</g>
    </g>
  {/if}
  {#if slip>0 && stir<1}
    <g transform="translate({175+18*Math.sin(a)*stir} {111+15*slip+3*Math.cos(a)*stir}) rotate({a*24}) scale({slip*(1+stir)} {slip*(1-.65*stir)})" opacity={1-stir}>{@render mustard()}</g>
  {/if}
  {#if p>.575 && p<.995}
    {@const down=ease(p,.575,.62)-ease(p,.954,.995)}
    <g opacity={Math.min(1,down*4)}><WoodenSpoon x={168+28*Math.sin(a)} y={128+5*Math.cos(a)-35*(1-down)} angle={26+15*Math.sin(a)}/></g>
  {/if}
{/snippet}

{#snippet crumbBag(remains:number)}
  <path d="M-33 -20 Q-4 -28 30 -22 L34 21 Q28 26 15 24 L-24 26 Q-36 24 -34 17Z" fill="#d0e6df" fill-opacity=".36" stroke="#a0c1c0"/>
  {#each spoonCrumbs as b,i (b)}{#if remains>i/14}<g transform="translate({b.x*3} {12+b.y*1.6}) rotate({31*i}) scale(1.2)">{@render crumb(i)}</g>{/if}{/each}
  <path d="M-33 -20 Q-4 -12 30 -22 M-32 -16 Q-4 -9 30 -18" stroke="#5c9e9c" fill="none" stroke-width="2.2"/>
  <path d="m-30 -7 2 15 m56 5 -3 8 -12 1" stroke="#d7e8e2" fill="none"/>
{/snippet}

{#snippet topBreasts(cheese:boolean)}
  {@const t=4*part(p,.035,.95)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const load=ease(f,.035,.13)}
  {@const carry=ease(f,.13,.32)}
  {@const coat=ease(f,.32,.80)}
  {@const scatter=part(f,.33,.84)}
  {@const back=ease(f,.83,1)}
  {@const gone=ease(p,.95,1)}
  {@const bx=160+inDish[k][0]}
  {@const by=122+inDish[k][1]}
  {@const landingX=cheese?bx-41.8+82*coat:bx+(.76*(-27+54*part(scatter,0,.72)))}
  {@const landingY=cheese?by-5+11*coat:by-42.3}
  {@const ox=59}
  {@const oy=cheese?56:65}
  {@const x=mix(mix(ox,landingX,carry),ox,back)}
  {@const y=mix(mix(oy-17*(1-load),landingY,carry)-13*arc(carry),oy-17,back)-16*arc(back)}
  <g transform="translate(160 122) translate(-160 -123)">{@render dish()}</g>
  {#each inDish as xy,i (xy)}
    <g transform="translate({160+xy[0]} {122+xy[1]}) {filletScale}">
      {@render fillet(id,1,cheese?ease(t-i,.32,.80):1)}
      {#if !cheese}{@render crust(part(t-i,.33,.84))}{/if}
    </g>
  {/each}
  <g transform="translate({ox-99*gone} {cheese?56:55}) scale(.57)">
    {#if cheese}{@render bowl()}<g transform="scale({Math.sqrt(Math.max(0,1-(k+load)/4))})">{@render spread(1)}</g>
    {:else}{@render crumbBag(1-(k+load)/4)}{/if}
  </g>
  {#if gone<1}<g transform="translate({x-99*gone} {y}) rotate({cheese?-7+11*coat:-9-28*scatter}) scale({cheese?.8:.76})" opacity={1-gone}>
    {#if cheese}{@render spreader()}<g transform="scale({.34*load*(1-coat)} {.36*load*(1-coat)})">{@render spread(1)}</g>
    {:else}{@render spoon()}
      {#each spoonCrumbs as b,i (b)}{#if load>i/14 && scatter<.07+.66*(i/13)}<g transform="translate({b.x} {b.y}) rotate({i*33}) scale(.84)">{@render crumb(i)}</g>{/if}{/each}
    {/if}
  </g>{/if}
{/snippet}

{#snippet bake()}
  {@const inside=ease(p,.025,.25)-ease(p,.69,.845)}
  {@const closed=ease(p,.26,.38)-ease(p,.565,.685)}
  {@const brown=ease(p,.375,.63)}
  {@const size=mix(.91,.67,inside)}
  {@const x=mix(144,160,inside)}
  {@const y=mix(151,111,inside)}
  <KitchenOven setting="180°C" timing="≈40 min" heat={1} door={1-closed}>
    <g transform="translate({x} {y}) scale({size} {size*.76})">{@render casserole(id,1,1,brown)}</g>
  </KitchenOven>
  {#if p>.835}<g transform="translate({144+.91*(46-15)-171} {151+.91*.76*(14-2)-134})">
    {@render thermometer(.66+.34*part(p,.835,.98),'74°C')}
  </g>{/if}
{/snippet}

{#snippet serve()}
  {@const move=ease(p,.13,.53)}
  {@const settle=ease(p,.52,.82)}
  {@const px=mix(218,161,settle)}
  {@const py=mix(145,133,settle)}
  {@const scale=mix(.89,1.30,settle)}
  {@const tx=79-184*settle}
  {@const ty=79-21*settle}
  {@const dip=ease(p,.65,.95)}
  <g transform="translate({tx} {ty}) scale(.55)">{@render casserole(id,1,1,1,2)}</g>
  <g transform="translate({px} {py}) scale({scale} {scale*1.18})">
    {@render plate()}
    <g transform="translate(45 -3) rotate(-17) scale(.68 .72)">{@render bread()}</g>
    <g transform="translate(48 6) rotate(7) scale(.69 .72)">{@render bread()}</g>
  </g>
  {@const x=mix(tx+inDish[2][0]*.55,px-22*scale,move)}
  {@const y=mix(ty+inDish[2][1]*.55,py-2*scale,move)-44*arc(move)}
  {#if p<.64}
    {@const slide=ease(p,.005,.14)-ease(p,.53,.64)}
    <g transform="translate({x+6+24*(1-slide)} {y+3-18*(1-slide)}) scale(.72)" opacity={Math.min(1,slide*4)}>{@render spatula()}</g>
  {/if}
  <g transform="translate({x} {y}) rotate({-8*arc(move)}) scale({mix(.76*.55,.87*scale,move)} {mix(.46*.55,.56*scale,move)})">
    {@render fillet(id,1,1,1)}{@render crust(1,1)}
  </g>
  <g transform="translate({mix(-33,74,dip)} {mix(84,92,dip)-5*arc(dip)}) scale(.36 .42)">
    {@render bowl()}<ellipse rx="62" ry="13" fill="#f3e8cd" stroke="#cabb9d"/>
    <path d="M-38 0 q17 -8 35 -4 t30 1" fill="none" stroke="#d9c9a7" stroke-width="2.7"/>
    <path d="m-29 1 4 -1 m13 -7 5 1 m6 9 4 -1 m15 -4 2 -2" fill="none" stroke="#859363" stroke-width="3"/>
  </g>
  {#if settle>0}<g transform="translate({x} {y-15}) scale(.64)" opacity={settle}>{@render steam(p)}</g>{/if}
{/snippet}

{#if step===8}{@render transfer()}
{:else if step===9}{@render cheeseBowl()}
{:else if step===10 || step===11}{@render topBreasts(step===10)}
{:else if step===12}{@render bake()}
{:else if step===13}{@render serve()}{/if}
