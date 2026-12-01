<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner,ripples } from './CarbonaraFood.svelte';
  import { bowl,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { colander,basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { drips,liquid } from './KoshariFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { tipPose,feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { noodles,noodle } from './SteakVietnameseNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
</script>

{#snippet packet()}
  <path d="M-22 -35 l4 2 5 -2 5 2 5 -2 5 2 5 -2 5 2 5 -2 v69 l-5 -2 -5 2 -5 -2 -5 2 -5 -2 -5 2 -5 -2 -4 2Z" fill="#d5b279" stroke="#8f734d"/>
  <rect x="-18" y="-24" width="35" height="25" rx="3" fill="#dce4c6" stroke="#9b986f"/>
  <g transform="translate(0 -11) scale(.38 .77)">{@render noodle(0)}</g>
  <path d="M-15 13 h13 q-2 7 -6.5 7 t-6.5 -7 M-12 10 q-2 -2 0 -4 M-7 10 q-2 -2 0 -4 M3 8h13 M3 12h10 M3 16h12" fill="none" stroke="#756340" stroke-width="1.3"/>
  <text x="0" y="29" text-anchor="middle" font-size="8.5" font-family="sans-serif" fill="#6e5539" stroke="none">85 g</text>
{/snippet}

{#if step===9}
  {@const load=part(p,.035,.61)}
  {@const soft=ease(p,.34,.92)}
  <g transform="translate(0 5)">{@render burner(176,168,.85)}<g transform="translate(16 0)"><SoupVessel fill="#a4cbd0"/></g></g>
  <g transform="translate(58 107) rotate(-8)">{@render packet()}</g>
  <clipPath id="{id}-water"><ellipse cx="176" cy="117" rx="61" ry="15.5"/></clipPath>
  {#each noodles as b (b.i)}
    {@const move=ease(load,b.i*.04,.65+b.i*.04)}
    {@const x=mix(133+b.x*12,176+27*b.x,move)}
    {@const y=mix(59+b.y*6,117+4*b.y,move)}
    <g clip-path={move===1?`url(#${id}-water)`:undefined}><g transform="translate({x} {y}) scale(1 {1-.46*move}) rotate({mix(55,b.a*.32,move)}) scale(.69)">{@render noodle(soft)}</g></g>
  {/each}
  <g clip-path="url(#{id}-water)"><ellipse cx="176" cy="117" rx="62" ry="16" fill="#9ac8c7" opacity={.45*soft} stroke="none"/><g transform="translate(176 116)">{@render ripples(p,.88)}</g></g>
  {#if p<.74}<g transform="translate({mix(134,177,load)+23*ease(p,.60,.74)} {mix(59,115,load)-39*ease(p,.60,.74)}) scale(.76)" opacity={1-ease(p,.65,.74)}>{@render tongs(.13+.8*ease(load,.83,1))}</g>{/if}
  <g opacity={.55+.28*soft}>{@render steam(200,94,p)}</g>
{:else if step===10}
  {@const t=2*part(p,.035,.74)}
  {@const cool=ease(p,.70,.96)}
  {@const focus=ease(p,.77,.97)}
  {@const bx=220-59*focus}
  {@const by=132-7*focus}
  <g transform="translate({74-162*focus} 100) scale(.74) translate(-160 -112)"><SoupVessel fill="#a4cbd0"/></g>
  <g transform="translate({bx} {by}) scale({1+focus*.36} {1+focus*.11})">{@render bowl()}{@render liquid(0,0,63,14,1)}</g>
  <clipPath id="{id}-pot"><ellipse cx={74-162*focus} cy="100" rx="45" ry="11.5"/></clipPath>
  <clipPath id="{id}-bath"><ellipse cx={bx} cy={by} rx={63*(1+focus*.36)} ry={14*(1+focus*.11)}/></clipPath>
  {#each noodles as b (b.i)}
    {@const group=b.i%2}
    {@const f=part(t-group)}
    {@const grip=ease(f,.07,.2)-ease(f,.77,.91)}
    {@const move=ease(f,.20,.77)}
    {@const x=mix(74+b.x*(17-11*grip),bx+b.x*(31+13*focus)*(1-.83*grip),move)}
    {@const air=Math.sin(Math.PI*move)}
    {@const y=mix(100+b.y*(3-2*grip),by+b.y*(4+2*focus)*(1-.4*grip),move)-45*air}
    <g clip-path={move===0?`url(#${id}-pot)`:move===1?`url(#${id}-bath)`:undefined}><g transform="translate({x} {y}) scale(1 {.54+.46*air}) rotate({b.a*.32+31*air}) scale({.52+.16*move+.16*focus})">{@render noodle()}</g></g>
  {/each}
  <ellipse cx={74-162*focus} cy="100" rx="45" ry="11.5" fill="#9ac8c7" opacity=".45" stroke="none"/>
  <ellipse cx={bx} cy={by} rx={63*(1+focus*.36)} ry={14*(1+focus*.11)} fill="#79bdce" opacity=".48" stroke="none"/>
  <path d="M{bx-49} {by-4}q10 -4 19 -3m49 15q12 1 24 -4" stroke="#dcf6ef" fill="none" stroke-width="1.8"/>
  {#if t<2}
    {@const f=t%1}
    {@const move=ease(f,.20,.77)}
    {@const contact=ease(f,0,.09)-ease(f,.90,1)}
    <g transform="translate({mix(74,bx,move)} {mix(99,by-1,move)-45*Math.sin(Math.PI*move)-24*(1-contact)}) scale(.69)" opacity={contact}>{@render tongs(1-ease(f,.07,.20)+ease(f,.77,.91))}</g>
  {/if}
  <g opacity={.53*(1-focus)}>{@render steam(78-162*focus,86,p)}</g>
  <g opacity={.62*part(t,.45,1)*(1-cool)}>{@render steam(bx,by-18,p)}</g>
{:else if step===11}
  {@const t=part(p,.025,.79)}
  {@const shake=3.3*Math.sin(p*32*Math.PI)*(ease(p,.68,.77)-ease(p,.86,.95))}
  {@render basin()}
  {@render drips(174+shake,150,p,ease(t,.22,.46)-ease(p,.84,.97))}
  <g transform="translate({174+shake} 112) scale(1.19 .90)">{@render colander()}</g>
  {#if t<1}<g transform={tipPose(t,132,62,47,71)}>{@render bowl()}</g>{/if}
  {@render stream(132,62,151,110,'#9bced7',5.8,ease(t,.17,.27)-ease(t,.63,.74))}
  {#each noodles as b (b.i)}
    {@const land=ease(t,.24+.36*b.i/7,.43+.36*b.i/7)}
    <g transform="{feedPose(t,132,62,47,b.x*.66,b.y*.63,b.i/7,174+shake+b.x*33,111+b.y*7)} rotate({b.a*.37+20*(1-land)*ease(t,.04,.22)}) scale({.5+.23*land})">{@render noodle()}</g>
  {/each}
  {#if t<.64}<g transform={tipPose(t,132,62,47,71)}>{@render liquid(0,0,63,14,1-ease(t,.20,.64))}</g>{/if}
{/if}
