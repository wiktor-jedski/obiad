<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { coldCabinet, liddedBowl } from './PrawnFennelBisqueFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { measure } from './SzechuanBeefFood.svelte';
  import { ladle } from './CreamyCornSoupRecipeFood.svelte';
  import { soupBowl } from './MoroccanCarrotSoupFood.svelte';
  import { vessel, surface, stirrer, grains, blended, creamy, redMilk } from './CreamyTomatoSoupFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ice=[[-55,-2,-18],[-38,-10,14],[-15,-13,4],[32,-10,23],[55,-4,-16],[45,9,10],[13,13,-21],[-20,12,16],[-50,6,-6]];
  const bowls=[87,231];
</script>

{#snippet season()}
  {@const reach=ease(p,.02,.155)}
  {@const filled=ease(p,.151,.208)}
  {@const lift=ease(p,.205,.354)}
  {@const salt=part(p,.356,.476)}
  {@const pepper=part(p,.49,.617)}
  {@const sugar=part(p,.632,.805)}
  {@const stir=part(p,.797,.987)}
  {@render vessel()}{@render surface(id+'-taste',blended,1)}
  {#if p<.36}<g transform="translate({181-21*reach-83*lift} {53+59*reach-64*lift}) rotate({-14*reach+39*lift}) scale(.89)" opacity={1-ease(p,.319,.36)}>
    {@render spoon()}<ellipse rx={12*filled} ry={4.9*filled} transform="rotate(-20)" fill={blended} stroke="none"/>
  </g>{/if}
  {#each [false,true] as dark,j (dark)}
    {@const t=dark?pepper:salt}
    {@const x=143+31*j}
    {#if t>0 && t<1}<g opacity={ease(t,0,.10)-ease(t,.80,1)}>{@render shaker(x,dark,t)}</g>{/if}
    {#each grains as s (s.i)}
      {@const fall=part(t,.13+.030*s.i,.43+.030*s.i)}
      {#if fall>0}<path d="m-1 -.5 1.8 .7" transform="translate({x+mix(2*s.x,21*s.x,fall)+5*Math.sin(2*Math.PI*stir)*s.y} {mix(63,110+5*s.y,fall*fall)}) rotate({s.angle})" stroke={dark?'#604632':'#fff4d8'} stroke-width={dark?1.8:1.55} opacity={1-(dark?.65:.98)*ease(stir,.1,.84)}/>{/if}
    {/each}
  {/each}
  {#if sugar>0 && sugar<1}<g opacity={ease(sugar,0,.08)}>{@render measure(sugar,157,65,161,112,'#fff4d7',.56,true)}</g>{/if}
  {@render stirrer(stir)}
{/snippet}

{#snippet store()}
  {@const lower=ease(p,.02,.19)}
  {@const cool=ease(p,.185,.48)}
  {@const seal=ease(p,.48,.60)}
  {@render coldCabinet()}
  <g transform="translate(81 145) scale(1.02 .70)">
    {@render bowl()}<ellipse rx="63" ry="13.5" fill="#8ebec7" stroke="none"/>
    {#each ice as c (c)}<g transform="translate({c[0]} {c[1]}) rotate({c[2]})"><path d="m-6 -4 8 -2 5 4 -1 5 -9 2 -5 -4Z" fill="#daeee8" stroke="#82adb4" stroke-width="1"/><path d="m-4 -3 6 -1 3 2" stroke="#fffdf3" fill="none" stroke-width="1.3"/></g>{/each}
  </g>
  {#each [false,true] as freeze,i (freeze)}
    {@const move=ease(p,.61+.105*i,.845+.105*i)}
    {@const x=mix(48+64*i,freeze?213:216,move)}
    {@const y=mix(103+2*i+31*lower,freeze?38:123,move)-29*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) scale({mix(.44,freeze?.34:.53,move)})">{@render liddedBowl(blended,seal,freeze?move:0)}</g>
    {#if cool<1}<g transform="translate({x} {y-5}) scale(.74)">{@render steam(p+i,1-cool)}</g>{/if}
    {#if move>0}<g opacity={move} transform="translate({freeze?97:85} {freeze?39:83}) scale(1.13) translate(-97 -39)">{@render clock(97,39,freeze?'≤3 mo':'≤2 d',move)}</g>{/if}
  {/each}
{/snippet}

{#snippet reheat()}
  {@const heat=ease(p,.016,.29)}
  {@const tilt=ease(p,.09,.24)-ease(p,.54,.67)}
  {@const poured=ease(p,.235,.54)}
  {@const leave=ease(p,.57,.72)}
  {@const stirred=part(p,.34,.97)}
  {@const mixed=.23*poured+.77*ease(stirred,.19,.91)}
  {@const sx=191-8*tilt+42*leave}
  {@const sy=65-6*tilt-33*leave}
  {@const turn=4*Math.PI*part(stirred,.10,.86)}
  {@render vessel(.36*heat)}{@render surface(id+'-milk',redMilk(mixed),.80+.20*poured)}
  {#if poured>0 && mixed<1}<g transform="translate(160 111)" opacity={poured*(1-ease(mixed,.32,.94))} fill="none">
    <path d="M18 1q-2 -3 -12 -3t-17 5q-5 5 6 6t32 -2q18 -8 3 -12" stroke="#ffe4ca" stroke-width={4.2-1.6*mixed} pathLength="1" stroke-dasharray="{.16+.84*poured} 1" transform="translate({3*Math.sin(turn)} 0)"/>
    <path d="M18 2q-7 -1 -11 2t-22 3" stroke="#f7c09a" stroke-width="2.4"/>
  </g>{/if}
  {#if leave<1}<g opacity={1-leave}>
    {@render stream(sx,sy,178,112,'#fff2dc',5.8,ease(p,.22,.26)-ease(p,.519,.559))}
    <g transform="translate({sx} {sy}) rotate({-61*tilt}) scale(.96) translate(27 25)">{@render measuringCup(.87*(1-poured),'#fff2de')}</g>
    {#if p<.20}<g opacity={1-ease(p,.08,.20)}><rect x="207" y="115" width="48" height="16" rx="6" fill="#f1e4c9" stroke="#aa8c68" stroke-width="1"/><text x="231" y="126.5" font-size="10.8" font-family="sans-serif" font-weight="bold" text-anchor="middle" stroke="none" fill="#66523f">400 ml</text></g>{/if}
  </g>{/if}
  {@render stirrer(stirred)}
  <g transform="translate(147 91)">{@render steam(p,ease(p,.45,.95)*.62)}</g>
{/snippet}

<!-- Golden cheese and the browned sausage centre are visible at the cut end. -->
{#snippet sausageRoll()}
  <path d="M-24 6Q-27 -2 -19 -9L8 -15Q16 -18 21 -10Q26 -4 22 3L-4 13Q-18 17 -24 6Z" fill="#e2ac63" stroke="#95643b" stroke-width="1.5"/>
  <path d="M-14 -8Q-4 -7 -3 3m1 -14q8 0 11 10m0 -13q6 0 9 7" fill="none" stroke="#ab6d3d" stroke-width="1.8"/>
  <path d="m-13 -6 5 -2 2 2 6 -2m2 -3 6 -2 4 2" stroke="#f4c679" fill="none" stroke-width="2.7"/>
  <path d="M-25 3q0 -8 9 -10q8 -1 12 7q4 8 -4 12q-10 5 -15 -3Z" fill="#f4d296" stroke="#aa7b4e" stroke-width="1.2"/>
  <path d="M-21 2q2 -6 7 -5q7 -1 8 6q.4 6 -6 8q-8 1 -9 -5Z" fill="#a3543f" stroke="#854730" stroke-width="1.2"/>
  <path d="m-17 2 2 -.5 m2 4 3 -1 m-14 3 2 3" stroke="#d9986e" stroke-width="1.35"/>
{/snippet}

{#snippet serve()}
  {@const time=4*part(p,.015,.805)}
  {@const k=Math.min(3,Math.floor(time))}
  {@const f=time-k}
  {@const dish=Math.floor(k/2)}
  {@const scooped=ease(f,.11,.21)}
  {@const empty=ease(f,.53,.73)}
  {@const full=scooped*(1-empty)}
  {@const travel=ease(f,.20,.47)-ease(f,.77,.99)}
  {@const dip=ease(f,.015,.12)-ease(f,.20,.30)}
  {@const tipped=ease(f,.445,.55)-ease(f,.735,.81)}
  {@const away=ease(p,.805,.927)}
  {@const side=ease(p,.82,.965)}
  {@const rim=69}
  {@const px=117-24*away}
  {@const level=1-.12*(k+scooped)}
  {@const x=mix(px,bowls[dish],travel)}
  {@const y=mix(rim-26+26*dip+4*dip*(1-level),109,travel)-12*Math.sin(Math.PI*travel)}
  <g transform="translate({px} {rim}) scale(.66) translate(-160 -110)" opacity={1-away}>
    {@render vessel()}{@render surface(id+'-source',creamy,level)}
  </g>
  {#each bowls as bx,i (bx)}
    {@const fills=.5*ease(time-2*i,.56,.75)+.5*ease(time-2*i-1,.56,.75)}
    <g transform="translate({bx} 143) scale(.80 .86)">{@render soupBowl(id+'-bowl'+i,fills,creamy)}</g>
    {#if fills>.3}<g transform="translate({bx} 128) scale(.65)">{@render steam(p+i,.36*fills)}</g>{/if}
  {/each}
  {#if p<.824}
    {@const angle=-18+76*tipped}
    {@const radians=angle*Math.PI/180}
    {@render stream(x+13*Math.cos(radians),y+13*Math.sin(radians),bowls[dish]+4,144+(1-(k%2+empty)*.5)*7,creamy,4.4,ease(f,.51,.56)-ease(f,.70,.75))}
    <g opacity={1-ease(p,.776,.824)}>{@render ladle(x,y,angle,full,1,creamy)}</g>
  {/if}
  {#if side>0}<g transform="translate({mix(209,160,side)} 74)" opacity={side}>
    <g transform="scale(.89 .97)">{@render plate()}</g>
    <g transform="translate(-18 -4) rotate(-8) scale(.91)">{@render sausageRoll()}</g>
    <g transform="translate(15 3) rotate(9) scale(.86)">{@render sausageRoll()}</g>
  </g>{/if}
{/snippet}

{#if step===11}{@render season()}{:else if step===12}{@render store()}{:else if step===13}{@render reheat()}{:else if step===14}{@render serve()}{/if}
