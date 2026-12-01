<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam } from './PierogiFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { tin } from './RadishPieFood.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { penne, shavings } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { pasta, ham, cheese, seasoning, die, flake, saucepan, sauce } from './PastaCasseroleWithHamFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  type Food = 'pasta' | 'ham' | 'cheese';
  type Site = typeof pasta[number];
  const points = {pasta, ham, cheese};
  const crust = cheese.filter(s => s.i%3===0);
  const rise = pasta.filter(s => s.i%4===0);
  const peeks = ham.filter(s => s.i%3===1);
  const tx = (s:Site, kind:Food) => (kind==='pasta' ? 81 : 85)*s.x;
  const ty = (s:Site, kind:Food) => (kind==='pasta' ? 23 : 25)*s.y;
  const sunk = (i:number) => i%7===1 ? 1 : i%3===0 ? .62 : .08;
  const spread = $derived(part(p,.59,.94));
  const left = $derived(ease(spread,.04,.32));
  const right = $derived(ease(spread,.55,.88));
</script>

{#snippet morsel(kind:Food, i:number)}
  {#if kind==='pasta'}{@render penne(0)}
  {:else if kind==='ham'}{@render die(i)}
  {:else}{@render shavings(i)}{/if}
{/snippet}

{#snippet scattered(kind:Food)}
  {#each points[kind] as s (s.i)}
    <g transform="translate({tx(s,kind)} {ty(s,kind)+(kind==='cheese' ? 2*sunk(s.i) : 0)}) rotate({s.angle})" opacity={kind==='cheese' ? 1-sunk(s.i) : 1}>
      {@render morsel(kind,s.i)}
    </g>
  {/each}
{/snippet}

{#snippet load(kind:Food)}
  {@const noodle = kind==='pasta'}
  {@const t = noodle ? part(p,0,.60) : p}
  {@const sweep = part(t,.15,.73)}
  {@const leave = ease(t,.86,.99)}
  {@const reach = 66}
  {@const lipX = noodle ? -24-20*leave : reach*(2*sweep-1)+20*leave}
  {@const lipY = -67-25*leave}
  {@const tilt = .54*(ease(t,.01,.16)-ease(t,.83,.97))}
  {@const size = noodle ? .59 : .48}
  {#if leave<1}
    <g transform="translate({lipX} {lipY}) rotate({tilt*180/Math.PI}) scale({size}) translate(-71 0)" opacity={1-leave}>{@render bowl()}</g>
  {/if}
  {#each points[kind] as s (s.i)}
    {@const at = noodle ? .16+.55*s.i/(pasta.length-1) : .15+.58*(1+s.x)/2}
    {@const slide = ease(t,at-.14,at)}
    {@const fall = part(t,at,at+.135)}
    {@const dx = (54*s.x-71)*(1-slide)*size}
    {@const dy = 11*s.y*(1-slide)*size}
    {@const startX = fall>0 ? (noodle ? -24 : reach*s.x) : lipX+dx*Math.cos(tilt)-dy*Math.sin(tilt)}
    {@const startY = fall>0 ? -67 : lipY+dx*Math.sin(tilt)+dy*Math.cos(tilt)}
    {@const x = tx(s,kind)}
    {@const y = ty(s,kind)}
    {@const fan = noodle ? part((x<0 ? left : right)*85,Math.abs(x)*.27,Math.abs(x)+.01) : 1}
    {@const sink = kind==='cheese' ? sunk(s.i)*ease(t,at+.135,at+.229) : 0}
    <g transform="translate({mix(startX,x*mix(.27,1,fan),fall)} {mix(startY,y*mix(.49,1,fan)+2*sink,fall*fall)}) rotate({s.angle+tilt*180/Math.PI*(1-fall)}) scale({mix(size,1,fall)})" opacity={1-sink}>
      {@render morsel(kind,s.i)}
    </g>
  {/each}
  {#if noodle && p>=.565 && p<.99}
    {@const retract = ease(spread,.34,.45)-ease(spread,.49,.56)}
    {@const inDish = ease(p,.565,.61)-ease(p,.92,.99)}
    {@const x = -83*left+83*ease(spread,.34,.50)+85*right}
    <g opacity={Math.min(1,2*inDish)}><WoodenSpoon x={x} y={5-27*(1-inDish)-14*retract} angle={38-9*left+12*right} /></g>
  {/if}
{/snippet}

{#snippet flooded(wet:number)}
  {#if wet>0}
    <clipPath id="{id}-pool"><ellipse cx={mix(-68,0,wet)} rx={95*wet} ry={32*Math.sqrt(wet)} /></clipPath>
    <g clip-path="url(#{id}-pool)">
      <ellipse rx="94.1" ry="31.5" fill={sauce} opacity={.70+.23*wet} stroke="#cd855e" stroke-width=".8" />
      {#each seasoning as s (s.i)}
        <g transform="translate({83*s.x} {26*s.y}) rotate({s.angle}) scale(.72)">{@render flake(s.i,s.i%3===0)}</g>
        {#if s.i%2===0}<circle cx={-66*s.x} cy={23*s.y} r=".82" fill="#766052" stroke="none" />{/if}
      {/each}
      <path d="M-78 -7 q8 -5 19 -6 m74 37 q18 -1 33 -5 m4 -36 9 2" stroke="#f3bb91" stroke-width="1.7" fill="none" />
    </g>
  {/if}
{/snippet}

{#snippet bakeDish(baked:number)}
  {@render tin()}{@render scattered('pasta')}{@render scattered('ham')}{@render flooded(1)}
  {#if baked>0}
    <g opacity={baked}>
      <ellipse rx="94" ry="31.4" fill="#d68f4a" stroke="#b37945" stroke-width="1.1" />
      <path d="M-91 -1 Q-88 -11 -71 -16 Q-54 -24 -34 -25 Q-13 -32 7 -28 Q25 -31 40 -25 Q66 -25 80 -13 Q96 -7 89 2 Q90 13 70 17 Q56 24 40 24 Q23 30 10 26 Q-8 32 -27 25 Q-48 26 -68 17 Q-88 12 -91 -1Z" fill="#f2bf6e" stroke="#d7a254" stroke-width="1.1" />
      {#each rise as s (s.i)}
        <g transform="translate({tx(s,'pasta')} {ty(s,'pasta')}) rotate({s.angle}) scale(.91)">{@render penne(1,.68)}</g>
      {/each}
      {#each peeks as s (s.i)}
        <g transform="translate({tx(s,'ham')} {ty(s,'ham')}) rotate({s.angle}) scale(.85 .72)">{@render die(s.i)}</g>
      {/each}
      {#each crust as s (s.i)}
        <g transform="translate({tx(s,'cheese')} {ty(s,'cheese')}) rotate({s.angle*.5})">
          <path d="M-7 0 q-2 -2 1 -3 q4 -2 7 -1 q5 -2 6 1 q2 3 -3 4 q-4 3 -7 1Z" fill={s.i%2 ? '#f5cb79' : '#dda052'} stroke="#d7a15d" stroke-width=".7" />
          <path d="M-4 -.6 q3 -2 6 -1 l2 1.4 q-3 1 -5 1Z" fill={s.i%2 ? '#d29a55' : '#b57640'} stroke="none" />
        </g>
      {/each}
    </g>
  {/if}
  {#if baked<1}<g opacity={1-baked}>{@render scattered('cheese')}</g>{/if}
{/snippet}

{#if step===13}
  {@const insert = ease(p,.05,.26)}
  {@const shut = ease(p,.28,.39)}
  {@const open = ease(p,.73,.84)}
  {@const remove = ease(p,.84,.99)}
  {@const front = 1-insert+remove}
  {@const baked = ease(p,.39,.73)}
  <KitchenOven heat={1} setting="200°C" timing="≈30 min" door={1-shut+open}>
    <g transform="translate(160 {mix(94,127,front)}) scale({mix(.62,1.12,front)} {mix(.58,1,front)})">
      {@render bakeDish(baked)}
      {#if open>0}<g transform="translate(1 -25)">{@render steam(p,.74*open)}</g>{/if}
    </g>
  </KitchenOven>
{:else}
  <g transform="translate(160 127) scale(1.12 1)">
    {@render tin()}
    {#if step===2}{@render load('pasta')}{:else}{@render scattered('pasta')}{/if}
    {#if step===4}{@render load('ham')}{:else if step>=11}{@render scattered('ham')}{/if}
    {#if step===11}
      {@const wet = part(p,.265,.796)}
      {@const dry = part(p,.211,.754)}
      {@const move = ease(p,.265,.78)}
      {@const tip = ease(p,.045,.211)-ease(p,.766,.91)}
      {@const leave = ease(p,.83,.99)}
      {@const x = mix(-68,68,move)}
      {@const y = -49-12*(1-tip)-33*leave}
      {@render flooded(wet)}
      {@render stream(`M${x} ${y} Q${x+4} -42 ${x} 0`,.21,.81,p,sauce,6.6)}
      {@render stream(`M${x+1} ${y} Q${x+5} -42 ${x+1} 0`,.215,.804,p,'#f1b387',1.8)}
      {#if wet>0 && wet<1}<ellipse cx={x} rx={4.5+1.9*Math.sin(75*p)} ry="1.9" fill="none" stroke="#f7cfa4" stroke-width="1.3" />{/if}
      {#if leave<1}<g transform="translate({x+29*leave} {y}) rotate({-44*tip}) scale(.45) translate(65 0)" opacity={1-leave}>
        {@render saucepan(id,1-dry,sauce,tip)}
        {#if dry<.96}<g transform="translate({-50*tip*dry} 0) scale({.77*Math.sqrt(1-dry)})">
          {#each seasoning as s (s.i)}<g transform="translate({60*s.x} {12*s.y}) rotate({s.angle})">{@render flake(s.i,s.i%3===0)}</g>{/each}
        </g>{/if}
      </g>{/if}
    {:else if step===12}
      {@render flooded(1)}{@render load('cheese')}
    {/if}
  </g>
{/if}
